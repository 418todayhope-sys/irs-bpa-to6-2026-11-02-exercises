"""The measurement behind week 4's Wednesday to Friday: run it on any computer, no Databricks needed.

    uv run --no-project --python 3.12 --with scikit-learn==1.5.2 --with pandas==3.1.1 --with shap==0.46.0 python week-04/setup/day-03-model-check.py

It reads day-01-course-data.py beside it and fits Tuesday's two candidates exactly as Tuesday's
given cells do (logistic regression with the amounts scaled first; a decision tree three questions
deep, random_state 0) on model_train's 400 examined returns, then prints every number Wednesday,
Thursday and Friday put on a slide or in a check:

  Wednesday: the ten returns at 0.5; both candidates' confusion matrices at 0.5 on model_valid's
  200 examined returns, with precision and recall; the baseline's; the threshold for an examiner
  capacity of k, and precision at k.
  Thursday: each candidate's ranked features; case 123's SHAP values under the logistic regression,
  and another case's for the demo; the selection rate in each made-up channel at 0.5 and at the
  capacity threshold.
"""
import os
import warnings

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings("ignore", message="Unknown solver options: iprint")
course = {"__name__": "course_data"}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "day-01-course-data.py"), encoding="utf-8").read(), course)
FEATURES = course["FEATURES"]
SEED = course["SEED"]
CAPACITY = 25   # Wednesday's scenario: the examiners can take 25 of the 250 validation returns
DEMO_CAPACITY = 40   # the demo's other capacity


def frame(name: str) -> pd.DataFrame:
    df = pd.DataFrame(course["set_rows"](name, SEED))
    return df.assign(deduction_missing=df["deduction_amt"].isna().astype(int))


train = frame("model_train")
valid_all = frame("model_valid")
t = train[train.exam_changed_tax.notna()]
v = valid_all[valid_all.exam_changed_tax.notna()].copy()
Xt, yt = t[FEATURES].fillna(0), (t.exam_changed_tax == "yes").astype(int)
Xv, yv = v[FEATURES].fillna(0), (v.exam_changed_tax == "yes").astype(int)
lr = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xt, yt)
dt = DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xt, yt)
v["lr"] = lr.predict_proba(Xv)[:, 1]
v["dt"] = dt.predict_proba(Xv)[:, 1]
valid_all["lr"] = lr.predict_proba(valid_all[FEATURES].fillna(0))[:, 1]
valid_all["dt"] = dt.predict_proba(valid_all[FEATURES].fillna(0))[:, 1]


def cells(score: pd.Series, y: pd.Series, at: float) -> dict:
    pred = (score >= at).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return {"TP": int(tp), "FP": int(fp), "FN": int(fn), "TN": int(tn),
            "precision": precision_score(y, pred, zero_division=0), "recall": recall_score(y, pred, zero_division=0),
            "accuracy": float((pred == y).mean()), "selected": int(pred.sum())}


def show(name: str, c: dict) -> str:
    return (f"{name}: TP {c['TP']}, FP {c['FP']}, FN {c['FN']}, TN {c['TN']}; selected {c['selected']}; "
            f"accuracy {c['accuracy']:.3f}, precision {c['precision']:.3f}, recall {c['recall']:.3f}")


print(f"W0. accuracy on the 200 examined of model_valid: logistic {(((v.lr >= 0.5).astype(int)) == yv).mean():.3f}, "
      f"tree {(((v.dt >= 0.5).astype(int)) == yv).mean():.3f}; yes {int(yv.sum())} of {len(yv)}")
ten = v[v.case_id.isin(course["WEDNESDAY_TEN"])].sort_values("case_id")
print("W1. Wednesday's ten, logistic at 0.5: " + "; ".join(
    f"{int(r.case_id)} {r.return_id} label {r.exam_changed_tax} score {r.lr:.2f}" for r in ten.itertuples()))
print("W1. " + show("the ten, logistic at 0.5", cells(ten.lr, (ten.exam_changed_tax == 'yes').astype(int), 0.5)))
print("W1. " + show("the ten, logistic at 0.7", cells(ten.lr, (ten.exam_changed_tax == 'yes').astype(int), 0.7)))
print("W2. " + show("logistic at 0.5", cells(v.lr, yv, 0.5)))
print("W2. " + show("tree at 0.5", cells(v.dt, yv, 0.5)))
print("W2. " + show("baseline (always no)", cells(pd.Series(0.0, index=yv.index), yv, 0.5)))
print(f"W2. tree's distinct scores: {sorted(round(s, 3) for s in v.dt.unique())}")
for k in (CAPACITY, DEMO_CAPACITY):
    ranked = valid_all.sort_values("lr", ascending=False).reset_index(drop=True)
    thr = ranked.lr.iloc[k - 1]
    top = ranked.iloc[:k]
    examined = top[top.exam_changed_tax.notna()]
    right = int((examined.exam_changed_tax == "yes").sum())
    has123 = 123 in set(top.case_id)
    print(f"W3. capacity k={k} over all 250 of model_valid, logistic: threshold {thr:.3f} (the {k}th score; "
          f"next {ranked.lr.iloc[k]:.3f}); of the {k}: {len(examined)} examined, {right} yes; case 123 among them: {has123}")
    print("W3. " + show(f"logistic at {thr:.3f} on the 200 examined", cells(v.lr, yv, thr)))
print(f"W3. case 123 rank over all 250: {int((valid_all.lr > float(valid_all.loc[valid_all.case_id == 123, 'lr'].iloc[0])).sum()) + 1}")

coef = pd.Series(lr[1].coef_[0], index=FEATURES)
print("T1. logistic weights on scaled features, by size: " + ", ".join(
    f"{k} {coef[k]:+.2f}" for k in coef.abs().sort_values(ascending=False).index))
imp = pd.Series(dt.feature_importances_, index=FEATURES).sort_values(ascending=False)
print("T1. tree feature importance: " + ", ".join(f"{k} {val:.3f}" for k, val in imp.items() if val > 0))

try:
    import shap
    explainer = shap.LinearExplainer(lr[1], lr[0].transform(Xt))
    sv = explainer(lr[0].transform(valid_all[FEATURES].fillna(0)))
    base = float(np.ravel(sv.base_values)[0])
    meanabs = pd.Series(np.abs(sv.values).mean(axis=0), index=FEATURES).sort_values(ascending=False)
    print(f"T1. SHAP mean |push| over all 250 (log-odds): " + ", ".join(f"{k} {x:.2f}" for k, x in meanabs.items()))
    for cid in (123, 205, 463):
        i = int(np.where(valid_all.case_id.to_numpy() == cid)[0][0])
        row = pd.Series(sv.values[i], index=FEATURES)
        order = row.abs().sort_values(ascending=False).index
        lo = base + row.sum()
        print(f"T2. case {cid} ({valid_all.return_id.iloc[i]}, label {valid_all.exam_changed_tax.iloc[i]}): base {base:.2f} log-odds "
              f"(probability {1 / (1 + np.exp(-base)):.3f}), sum {lo:.2f} (probability {1 / (1 + np.exp(-lo)):.3f}); pushes "
              + ", ".join(f"{k} {row[k]:+.2f}" for k in order))
    print(f"T2. shap {shap.__version__}")
except ImportError:
    print("T2. shap not installed: run with --with shap")

for at_name, at in (("0.5", 0.5),):
    sel = valid_all.assign(s=(valid_all.lr >= at).astype(int)).groupby("made_up_channel")["s"].agg(["sum", "count"])
    print(f"T3. logistic at {at_name}, all 250: " + ", ".join(
        f"channel {g} {int(r['sum'])} of {int(r['count'])} ({r['sum'] / r['count']:.1%})" for g, r in sel.iterrows()))
ranked = valid_all.sort_values("lr", ascending=False).reset_index(drop=True)
thr = ranked.lr.iloc[CAPACITY - 1]
sel = valid_all.assign(s=(valid_all.lr >= thr).astype(int)).groupby("made_up_channel")["s"].agg(["sum", "count"])
print(f"T3. logistic at the capacity threshold {thr:.3f}, all 250: " + ", ".join(
    f"channel {g} {int(r['sum'])} of {int(r['count'])} ({r['sum'] / r['count']:.1%})" for g, r in sel.iterrows()))
demo = valid_all[valid_all.case_id.isin(course["WEDNESDAY_TEN"])].sort_values("case_id")
print("T3. the ten by channel at 0.5: " + "; ".join(f"{int(r.case_id)} {r.made_up_channel} {'selected' if r.lr >= 0.5 else 'not'}" for r in demo.itertuples()))

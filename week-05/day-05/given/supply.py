"""Given code for the week 5 Challenge. The notebook's cells run it; you do not need to read it.

It only reads, except where a function's docstring says it writes:
- `candidate_run` logs one run in your own experiment (part 2);
- `register_once` registers that run as a new version of your own model (part 2);
- `burst`, `compare` and `write_readback` write files in this folder (parts 4, 5 and 6).
It changes no endpoint, no table and nothing outside your schema and your experiment. The replayed batch
for part 5 is built in memory by given/replay.py.
"""
from __future__ import annotations

import json
import os
import re
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator
from unittest import mock

import requests

HERE = Path(__file__).resolve().parent.parent  # the Challenge folder: week-05/day-05
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
            "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
CLASS_ENDPOINT = "trainer-case-selection"            # the one endpoint the trainer runs and every learner calls
SECRET_SCOPE, SECRET_KEY = "course-week-05", "endpoint-token"
TRAIN = "course.returns.model_train"
CANDIDATE_RUN = "challenge-5-candidate"
LEFT_OUT = "other_income_amt"                        # the field the candidate is trained without

# Part 4: the three broken calls, by their place in the burst, and how each is broken.
BROKEN = {4: "a wrong token", 11: "a required field left out", 17: "a timeout far too short"}
WRONG_TOKEN = "not-the-class-token"
FIELD_LEFT_OUT = "agi_amt"
TOO_SHORT_SECONDS = 0.001


def model_name_for(spark: Any, schema: str) -> str:
    """Return your model's three-part name, after checking that your schema exists.

    Args:
        spark: the notebook's Spark session.
        schema: your schema in the course catalog, such as learner_07.

    Returns:
        course.<schema>.case_selection_model.

    Raises:
        ValueError: when the schema is not in the course catalog, so that a typo makes nothing.
    """
    if not re.fullmatch(r"[a-z0-9_]+", schema) or "nn" in schema:
        raise ValueError("Put your own schema in cell 1, such as learner_07.")
    if not spark.sql(f"SHOW SCHEMAS IN course LIKE '{schema}'").collect():
        raise ValueError(f"No schema course.{schema}. Check the name in cell 1. If it is right, tell the trainer.")
    return f"course.{schema}.case_selection_model"


def client():
    """Return an MLflow client on the Unity Catalog registry."""
    import mlflow

    mlflow.set_registry_uri("databricks-uc")
    return mlflow.MlflowClient()


def champion_line(model_name: str) -> str:
    """Return one line: the version champion names, or what to do when no version has it."""
    from mlflow.exceptions import MlflowException

    try:
        v = client().get_model_version_by_alias(model_name, "champion")
    except MlflowException:
        return (f"No version of {model_name} has the alias champion. Finish week 5 day 1 exercise 1 first, "
                "then run this cell again.")
    return f"champion names version {v.version} of {model_name} (run {v.run_id})."


def candidate_run(spark: Any, experiment: str) -> str:
    """Return the ID of the candidate's run, logging it now in your experiment if it isn't there yet.

    Writes: one MLflow run named challenge-5-candidate, once. Run again, it returns the same run.
    The candidate is week 4's logistic regression trained without the other income field.
    """
    import mlflow

    mlflow.set_experiment(experiment)
    found = mlflow.search_runs(experiment_names=[experiment],
                               filter_string=f"tags.mlflow.runName = '{CANDIDATE_RUN}'", output_format="list")
    if found:
        return found[0].info.run_id
    from mlflow.models import infer_signature
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    df = spark.table(TRAIN).toPandas()
    df["deduction_missing"] = df["deduction_amt"].isna().astype(int)
    df = df[df["exam_changed_tax"].notna()]
    features = [f for f in FEATURES if f != LEFT_OUT]
    X, y = df[features].fillna(0).astype(float), df["exam_changed_tax"]
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)
    with mlflow.start_run(run_name=CANDIDATE_RUN) as run:
        signature = infer_signature(X.head(5), model.predict(X.head(5)))
        try:
            mlflow.sklearn.log_model(model, name="model", signature=signature, input_example=X.head(1))
        except TypeError:  # an older MLflow names it artifact_path
            mlflow.sklearn.log_model(model, artifact_path="model", signature=signature, input_example=X.head(1))
        return run.info.run_id


def register_once(model_name: str, run_id: str) -> str:
    """Register the run's model as a new version of your model, once, and return that version.

    Writes: one model version in your schema, once. A second call returns the same version.
    """
    import mlflow

    c = client()
    before = [v.version for v in c.search_model_versions(f"name='{model_name}'") if v.run_id == run_id]
    return str(before[0] if before else mlflow.register_model(f"runs:/{run_id}/model", model_name).version)


def connect(scoring: Any, host: str, secret_token: str) -> str:
    """Point scoring.get_score at the class's endpoint, with the token from the secret. Returns the address."""
    host = host.replace("https://", "").rstrip("/")
    scoring.ENDPOINT_URL = f"https://{host}/serving-endpoints/{CLASS_ENDPOINT}/invocations"
    scoring.token = secret_token
    scoring.COLUMNS = list(FEATURES)
    return scoring.ENDPOINT_URL


@contextmanager
def _watch() -> Iterator[dict]:
    """Note the status code of each response, without changing the call."""
    seen: dict = {"status": None}
    post = requests.post

    def noting(*args: Any, **kwargs: Any) -> Any:
        r = post(*args, **kwargs)
        seen["status"] = r.status_code
        return r

    with mock.patch.object(requests, "post", noting):
        yield seen


def burst(spark: Any, scoring: Any) -> dict:
    """Send twenty calls with your get_score, three broken on purpose, and keep them in calls.json.

    Writes: calls.json in this folder.

    Returns:
        {"started", "ended" (UTC times to set the Metrics range), "broken": 3,
         "unbroken_failed_share": the share of the 17 unbroken calls that got no score}.
    """
    train = spark.table(TRAIN).limit(20).toPandas()
    train["deduction_missing"] = train["deduction_amt"].isna().astype(int)
    cases = train[FEATURES].fillna(0).astype(float).values.tolist()
    calls, started = [], datetime.now(timezone.utc)
    for n in range(1, 21):
        saved = (scoring.token, list(scoring.COLUMNS), scoring.TIMEOUT_SECONDS)
        case, kind = list(cases[(n - 1) % len(cases)]), BROKEN.get(n)
        if kind == "a wrong token":
            scoring.token = WRONG_TOKEN
        elif kind == "a required field left out":
            place = scoring.COLUMNS.index(FIELD_LEFT_OUT)
            scoring.COLUMNS = scoring.COLUMNS[:place] + scoring.COLUMNS[place + 1:]
            case = case[:place] + case[place + 1:]
        elif kind == "a timeout far too short":
            scoring.TIMEOUT_SECONDS = TOO_SHORT_SECONDS
        t0 = time.monotonic()
        try:
            with _watch() as seen:
                result = scoring.get_score(case)
        finally:
            scoring.token, scoring.COLUMNS, scoring.TIMEOUT_SECONDS = saved
        calls.append({"call": n, "broken": kind, "status": seen["status"], "result": result,
                      "ms": round((time.monotonic() - t0) * 1000)})
    ended = datetime.now(timezone.utc)
    unbroken = [c for c in calls if not c["broken"]]
    failed = sum(1 for c in unbroken if c["result"] == scoring.NO_SCORE)
    summary = {"started": started.isoformat(timespec="seconds"), "ended": ended.isoformat(timespec="seconds"),
               "broken": len(BROKEN), "unbroken_failed_share": round(failed / len(unbroken), 3)}
    (HERE / "calls.json").write_text(json.dumps({"summary": summary, "calls": calls}, indent=2), encoding="utf-8")
    return summary


def compare(spark: Any):
    """Return a table of each feature's training and batch averages, the change, and its share.

    Reads the training data; the replayed batch is built from it by given/replay.py. Writes: comparison.csv.
    """
    import pandas as pd
    from given import replay

    def as_read(frame):
        frame = frame.copy()
        if "deduction_missing" not in frame.columns:
            frame["deduction_missing"] = frame["deduction_amt"].isna().astype(int)
        return frame[FEATURES].fillna(0).astype(float)

    raw = spark.table(TRAIN).toPandas()
    labelled = raw[raw["exam_changed_tax"].notna()]
    train = as_read(labelled)
    rows = []
    for text in replay.requests_of(replay.batch_rows(labelled, FEATURES), FEATURES):
        split = json.loads(text)["dataframe_split"]
        rows += [dict(zip(split["columns"], r)) for r in split["data"]]
    batch = as_read(pd.DataFrame(rows))
    t, b = train.mean(), batch.mean()
    out = pd.DataFrame({"training_average": t.round(4), "batch_average": b.round(4)})
    out["change"] = (b - t).round(4)
    out["share_of_change"] = ((b - t).abs() / t.abs().where(t.abs() > 0)).round(4)
    out = out.sort_values("share_of_change", ascending=False)
    out.to_csv(HERE / "comparison.csv", index_label="feature")
    return out


def write_drift(record: dict) -> str:
    """Write your drift record as drift.json in this folder. Writes: drift.json."""
    (HERE / "drift.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    return "drift.json written."


def _aliases(model) -> dict:
    """The model's aliases as {alias: version}. MLflow returns a dict on Unity Catalog, a list of objects elsewhere."""
    found = model.aliases or {}
    if isinstance(found, dict):
        return {str(k): str(v) for k, v in found.items()}
    return {a.alias: str(a.version) for a in found}


def write_readback(model_name: str) -> dict:
    """Read your model's versions, alias and descriptions, and keep them in readback.json.

    Reads your model only. Writes: readback.json in this folder.
    """
    c = client()
    model = c.get_registered_model(model_name)
    versions = sorted(c.search_model_versions(f"name='{model_name}'"), key=lambda v: int(v.version))
    readback = {
        "model": model_name,
        "model_description": model.description,
        "aliases": _aliases(model),
        "versions": [{"version": str(v.version), "run_id": v.run_id, "description": v.description}
                     for v in versions],
        "read_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    (HERE / "readback.json").write_text(json.dumps(readback, indent=2), encoding="utf-8")
    return readback


def run_tests() -> list[str]:
    """Run every test_ function in test_scoring.py; return one line per failing test (none when all pass)."""
    import importlib
    import sys

    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import scoring
    import test_scoring

    saved = (scoring.ENDPOINT_URL, scoring.token, list(scoring.COLUMNS), scoring.TIMEOUT_SECONDS)
    importlib.reload(scoring)  # test the file as saved, not an older copy in memory
    importlib.reload(test_scoring)
    failures = []
    try:
        for name in sorted(n for n in dir(test_scoring) if n.startswith("test_")):
            try:
                getattr(test_scoring, name)()
            except Exception as e:  # a failed assert or an error both count as a failing test
                failures.append(f"{name}: {type(e).__name__}")
    finally:
        scoring.ENDPOINT_URL, scoring.token, scoring.COLUMNS, scoring.TIMEOUT_SECONDS = saved
    return failures


TOKEN_PATTERNS = [re.compile(r"dapi[0-9a-f]{20,}"), re.compile(r"Bearer\s+[A-Za-z0-9._-]{20,}")]


def check(secret_token: str = "") -> list[str]:
    """Return one line per part: Done or Not yet, with what is missing. Reads files in this folder only."""
    lines = []

    def read(name):
        p = HERE / name
        return p.read_text(encoding="utf-8") if p.exists() else ""

    rb = json.loads(read("readback.json") or "{}")
    champ = rb.get("aliases", {}).get("champion")
    versions = {v["version"]: v for v in rb.get("versions", [])}
    ok1 = bool(champ and rb.get("model_description") and (versions.get(champ) or {}).get("description"))
    lines.append(("Done" if ok1 else "Not yet") + ": part 1, champion and both descriptions in readback.json")
    newer = [v for k, v in versions.items() if champ and int(k) > int(champ)]
    ok2 = any(v.get("description") and re.search(r"CS-2026-04\d\d|other income|line 8", v["description"], re.I)
              for v in newer)
    lines.append(("Done" if ok2 else "Not yet") + ": part 2, a newer version rolled back, its description naming the evidence")
    test_text = read("test_scoring.py")
    unfilled = re.search(r"^\s*\.\.\.\s*$", test_text, re.M) is not None
    failures = run_tests() if not unfilled else ["a test still holds only ..."]
    scoring_ok = "...  # yours" not in read("scoring.py")
    contract = read("contract.md")
    ok3 = not failures and scoring_ok and all(f in contract for f in FEATURES) and "200" in contract
    why3 = "" if ok3 else " (" + "; ".join(failures or ["scoring.py or contract.md not finished"]) + ")"
    lines.append(("Done" if ok3 else "Not yet") + ": part 3, scoring.py and five passing tests, contract.md filled" + why3)
    ok4 = (HERE / "calls.json").exists() and re.search(r"^Verdict:\s*(yes|no)\b", read("health.md"), re.I | re.M) is not None
    lines.append(("Done" if ok4 else "Not yet") + ": part 4, calls.json and health.md with a verdict")
    drift = json.loads(read("drift.json") or "{}")
    ok5 = {"feature", "training_average", "batch_average", "action", "reason"} <= set(drift) and (HERE / "comparison.csv").exists()
    lines.append(("Done" if ok5 else "Not yet") + ": part 5, comparison.csv, and drift.json with feature, averages, action and reason")
    texts = "".join(read(p.name) for p in HERE.iterdir() if p.is_file() and p.suffix in {".py", ".md", ".json", ".ipynb"})
    leaked = any(p.search(texts) for p in TOKEN_PATTERNS) or (len(secret_token) > 8 and secret_token[:8] in texts)
    lines.append(("Not yet: a token is in a file. Remove it" if leaked else "Done: no token in any file"))
    return lines

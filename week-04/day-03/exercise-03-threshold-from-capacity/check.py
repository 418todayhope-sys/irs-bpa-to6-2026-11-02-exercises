"""The done check for exercise 3. In Databricks, cell 7 of the notebook runs it with the values of
cells 2, 3, 4 and 6. It fits Tuesday's logistic regression again, sorts the 250 returns of
course.returns.model_valid by score and reads the threshold for the scenario's capacity, then
compares. No model is called. Without Databricks: week-04/day-03/answers/stand_in.py runs the
whole notebook.
"""
import re

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
CAPACITY = 25      # the scenario's k: the examiners can take 25 of the 250 validation returns
FIRST = 0.5        # the threshold used first, which the capacity threshold is compared with
ERRORS = ("false positive", "false negative")
MEASURES = ("precision", "recall")
WORDS = 5          # the fewest words of a reason or a sentence


def scored(spark: object) -> "pandas.DataFrame":
    """Fit the two candidates as cell 1 does, and return the validation set with each one's scores.

    Args:
        spark: the notebook's Spark session.

    Returns:
        course.returns.model_valid as a pandas table, with the columns logistic_score and tree_score.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.tree import DecisionTreeClassifier

    train = spark.table(TRAIN).toPandas()
    valid = spark.table(VALID).toPandas()
    train["deduction_missing"] = train["deduction_amt"].isna().astype(int)
    valid["deduction_missing"] = valid["deduction_amt"].isna().astype(int)
    train = train[train[LABEL].notna()]
    x_train, y_train = train[FEATURES].fillna(0), train[LABEL]
    logistic = make_pipeline(StandardScaler(), LogisticRegression()).fit(x_train, y_train)
    tree = DecisionTreeClassifier(max_depth=3, random_state=0).fit(x_train, y_train)
    valid["logistic_score"] = logistic.predict_proba(valid[FEATURES].fillna(0))[:, 1]
    valid["tree_score"] = tree.predict_proba(valid[FEATURES].fillna(0))[:, 1]
    return valid

def facts(valid: "pandas.DataFrame") -> dict:
    """Sort by the logistic regression's score, as cell 3 does, and read what the check compares with.

    Returns:
        scores (all 250, to 3 places, highest first), threshold (the score at rank CAPACITY), below
        (the next score), and precision and recall as (true positives, total) at FIRST and at the
        threshold, on the examined returns.
    """
    ranked = valid.sort_values("logistic_score", ascending=False).reset_index(drop=True)
    ranked["score"] = ranked["logistic_score"].round(3)
    judged = ranked[ranked[LABEL].notna()]
    yes = judged[LABEL] == "yes"
    out = {"scores": [float(s) for s in ranked["score"]], "threshold": float(ranked["score"].iloc[CAPACITY - 1]),
           "below": float(ranked["score"].iloc[CAPACITY])}
    for key, at in (("first", FIRST), ("capacity", out["threshold"])):
        selected = judged["score"] >= at
        tp = int((selected & yes).sum())
        out[key] = {"precision": (tp, int(selected.sum())), "recall": (tp, int(yes.sum()))}
    return out


def clean(value: object) -> str:
    """Lower-case a typed answer and close up its spaces: " False  Negative " reads as "false negative"."""
    return " ".join(str(value).strip().lower().replace("-", " ").split())


def as_number(value: object) -> float | None:
    """Read a threshold as a number: 0.844 and "0.844" both read as 0.844; else None."""
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return None


def fell(found: dict) -> list[str]:
    """Name each measure that is lower at the capacity threshold than at FIRST."""
    out = []
    for measure in MEASURES:
        (a, b), (c, d) = found["first"][measure], found["capacity"][measure]
        if b and d and c * b < a * d:
            out.append(measure)
    return out


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: the sorted scores, the capacity threshold and the measures, from facts().
        values: costs_more, reason, k, threshold, gives_up and sentence, as cells 2, 3, 4 and 6 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if clean(values["costs_more"]) not in ERRORS:
        out.append('Cell 2: type "false positive" or "false negative" after costs_more =. Step 2.')
    if len(str(values["reason"]).split()) < WORDS:
        out.append(f"Cell 2: write your reason after reason =, one sentence of {WORDS} words or more. Step 2.")
    if as_number(values["k"]) != CAPACITY:
        out.append(f"Cell 3: change k to {CAPACITY}, the capacity in this scenario. Then run cells 3 to 5 again. Step 3.")
    threshold = as_number(values["threshold"])
    selected = None if threshold is None else sum(1 for s in found["scores"] if s >= threshold)
    if selected is None:
        out.append("Cell 4: type the threshold after threshold =, a number such as 0.5. Step 4.")
    elif threshold == found["below"]:
        out.append(f"Cell 4: {threshold} is the score of rank {CAPACITY + 1}, the first return below the line. "
                   f"Type the score of rank {CAPACITY}. Step 4.")
    elif selected != CAPACITY:
        out.append(f"Cell 4: {selected} returns have a score at or above {threshold}. The count must be {CAPACITY}: "
                   f"type the score of rank {CAPACITY} from cell 3's rows, with k = {CAPACITY}. Step 4.")
    falls = fell(found)
    if clean(values["gives_up"]) not in MEASURES:
        out.append('Cell 6: type "precision" or "recall" after gives_up =. Step 6.')
    elif falls and clean(values["gives_up"]) not in falls:
        out.append("Cell 6: that measure did not fall. Compare cell 5's two lines: which share is lower at your threshold? Step 6.")
    sentence = str(values["sentence"])
    if len(sentence.split()) < WORDS:
        out.append(f"Cell 6: write your sentence after sentence =, {WORDS} words or more. Step 6.")
    else:
        numbers = [float(n) for n in re.findall(r"\d*\.\d+|\d+", sentence)]
        tp, total = found["capacity"]["recall"]
        if not any(abs(n - found["threshold"]) < 0.0005 for n in numbers):
            out.append("Cell 6: your sentence does not yet give the threshold, the number you typed in cell 4. Step 6.")
        if total - tp not in numbers:
            out.append(f"Cell 6: your sentence does not yet say how many of the {total} non-compliant returns stay "
                       "unopened: the false negatives at your threshold, in cell 5's second line. Step 6.")
    return out


def report(found: dict, values: dict) -> str:
    """Return what cell 7 prints: Done, or Not yet with each thing left."""
    out = left(found, values)
    if not out:
        first, capacity = found["first"], found["capacity"]
        return (f"Done: for a capacity of {CAPACITY}, the threshold is {found['threshold']}: exactly {CAPACITY} of the "
                f"{len(found['scores'])} returns have a score at or above it. On the examined returns it has precision "
                f"{capacity['precision'][0]} of {capacity['precision'][1]} and recall {capacity['recall'][0]} of {capacity['recall'][1]}, "
                f"against {first['precision'][0]} of {first['precision'][1]} and {first['recall'][0]} of {first['recall'][1]} at {FIRST}: "
                f"it gives up {clean(values['gives_up'])}. You said that a {clean(values['costs_more'])} costs more.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + line for line in out])


def in_notebook(spark: object, values: dict) -> str:
    """Sort the returns again with spark, then return what cell 7 prints.

    Args:
        spark: the notebook's Spark session.
        values: costs_more, reason, k, threshold, gives_up and sentence, as cells 2, 3, 4 and 6 hold them.

    Returns:
        The Done or Not yet text.
    """
    return report(facts(scored(spark)), values)

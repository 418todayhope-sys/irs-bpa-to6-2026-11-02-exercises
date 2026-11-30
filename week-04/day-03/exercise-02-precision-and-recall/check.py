"""The done check for exercise 2. In Databricks, cell 7 of the notebook runs it with the values of
cells 2, 4, 5 and 6. It fits Tuesday's two candidates again and counts each one's confusion matrix
at 0.5 on the examined returns of course.returns.model_valid, then compares. No model is called.
Without Databricks: week-04/day-03/answers/stand_in.py runs the whole notebook.
"""

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
THRESHOLD = 0.5
# Each candidate: the start of its values' names, its score column, and its cell in the notebook.
CANDIDATES = {"logistic regression": ("lr", "logistic_score", 4), "decision tree": ("tree", "tree_score", 5)}
PLACES = {"tp": "row label yes, column selected", "fp": "row label no, column selected",
          "fn": "row label yes, column not selected"}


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

def matrices(valid: "pandas.DataFrame") -> dict:
    """Count each candidate's cells at 0.5 on the examined returns: {name: {"tp": n, "fp": n, "fn": n, "tn": n}}."""
    judged = valid[valid[LABEL].notna()]
    yes = judged[LABEL] == "yes"
    out = {}
    for name, (_, column, _) in CANDIDATES.items():
        selected = judged[column] >= THRESHOLD
        out[name] = {"tp": int((selected & yes).sum()), "fp": int((selected & ~yes).sum()),
                     "fn": int((~selected & yes).sum()), "tn": int((~selected & ~yes).sum())}
    return out


def as_count(value: object) -> int | None:
    """Read a value as a whole number: 34, 34.0 and "34" all read as 34; else None."""
    try:
        number = float(str(value).strip())
    except (TypeError, ValueError):
        return None
    return int(number) if number == int(number) else None


def higher_on_both(found: dict) -> list[str]:
    """Name each candidate whose precision and recall are both at least the other candidate's."""
    def measures(c: dict) -> tuple[float, float]:
        return (c["tp"] / (c["tp"] + c["fp"]) if c["tp"] + c["fp"] else 0.0,
                c["tp"] / (c["tp"] + c["fn"]) if c["tp"] + c["fn"] else 0.0)
    return [name for name in found
            if all(a >= b for other in found for a, b in zip(measures(found[name]), measures(found[other])))]


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: each candidate's four counts at 0.5, from matrices().
        values: prediction, the six counts and chosen, as cells 2, 4, 5 and 6 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    first = found["logistic regression"]
    non_compliant = first["tp"] + first["fn"]
    guess = as_count(values["prediction"])
    if guess is None or not 0 <= guess <= non_compliant:
        out.append(f"Cell 2: type your guess after prediction =, a whole number from 0 to {non_compliant}. Step 2.")
    for name, (short, _, cell) in CANDIDATES.items():
        for key, place in PLACES.items():
            typed = as_count(values[f"{short}_{key}"])
            if typed == found[name][key]:
                continue
            if not typed:  # still the notebook's 0, or not a number: nothing typed yet
                out.append(f"Cell {cell}: type {short}_{key}, the count in the {name}'s matrix at {place}. Step {cell}.")
            else:
                out.append(f"Cell {cell}: {short}_{key} is not the count in the {name}'s matrix at {place}. Step {cell}.")
    best = higher_on_both(found)
    chosen = " ".join(str(values["chosen"]).strip().lower().split())
    if chosen not in CANDIDATES:
        out.append('Cell 6: type "logistic regression" or "decision tree" between the quotes. Step 6.')
    elif best and chosen not in best:
        out.append("Cell 6: the other candidate is higher on precision and on recall. Compare the lines of cells 4 and 5. Step 6.")
    return out


def report(found: dict, values: dict) -> str:
    """Return what cell 7 prints: Done, or Not yet with each thing left."""
    out = left(found, values)
    if not out:
        parts = [f"the {name} has precision {c['tp']} of {c['tp'] + c['fp']} ({c['tp'] / (c['tp'] + c['fp']):.3f}) "
                 f"and recall {c['tp']} of {c['tp'] + c['fn']} ({c['tp'] / (c['tp'] + c['fn']):.3f})"
                 for name, c in found.items()]
        first = found["logistic regression"]
        chosen = " ".join(str(values["chosen"]).strip().lower().split())
        return (f"Done: at {THRESHOLD} on the {sum(first.values())} examined returns, " + "; ".join(parts)
                + f". You chose the {chosen}. Your prediction was {as_count(values['prediction'])} of "
                + f"{first['tp'] + first['fn']}; the logistic regression selects {first['tp']} of them.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + line for line in out])


def in_notebook(spark: object, values: dict) -> str:
    """Count both matrices again with spark, then return what cell 7 prints.

    Args:
        spark: the notebook's Spark session.
        values: prediction, the six counts and chosen, as cells 2, 4, 5 and 6 hold them.

    Returns:
        The Done or Not yet text.
    """
    return report(matrices(scored(spark)), values)

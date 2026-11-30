"""The done check for exercise 1. In Databricks, cell 7 of the notebook runs it with the values of
cells 3, 4 and 6. It fits Tuesday's logistic regression again, scores the ten returns and sorts
them at 0.5, then compares. No model is called. Without Databricks:
week-04/day-03/answers/stand_in.py runs the whole notebook.
"""

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
TEN = [4, 11, 37, 50, 123, 205, 224, 463, 471, 905]   # the ten returns the notebook prints
THRESHOLD = 0.5
LISTS = {"TP": "true_positive", "FP": "false_positive", "FN": "false_negative", "TN": "true_negative"}
# What each cell means for an examiner, by the letter of its sentence in cell 6.
MEANING = {"TP": "B", "FP": "D", "FN": "C", "TN": "A"}
NAMES = {"true positive": "TP", "false positive": "FP", "false negative": "FN", "true negative": "TN"}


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

def cells(valid: "pandas.DataFrame") -> dict:
    """Sort the ten returns at 0.5 by the logistic regression's score: {case number: "TP", ...}."""
    out = {}
    for row in valid[valid["case_id"].isin(TEN)].itertuples():
        selected = row.logistic_score >= THRESHOLD
        yes = row.exam_changed_tax == "yes"
        out[int(row.case_id)] = ("T" if selected == yes else "F") + ("P" if selected else "N")
    return out


def as_cell(value: object) -> str | None:
    """Read a prediction as a cell: "TP", "tp" and "true positive" all read as "TP"; else None."""
    text = " ".join(str(value).strip().lower().replace("-", " ").split())
    text = NAMES.get(text, text).upper()
    return text if text in LISTS else None


def as_cases(value: object) -> list[int]:
    """Read one list of cell 4 as case numbers; a value that is not a whole number is left out."""
    out = []
    for item in value if isinstance(value, (list, tuple, set)) else [value]:
        try:
            out.append(int(str(item).strip()))
        except (TypeError, ValueError):
            continue
    return out


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: each of the ten case numbers and its cell at 0.5, from cells().
        values: prediction, the four lists and meaning, as cells 3, 4 and 6 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if as_cell(values["prediction"]) is None:
        out.append('Cell 3: type your guess for case 123 between the quotes: "TP", "FP", "FN" or "TN". Step 3.')
    placed = {}
    for name in LISTS.values():
        for case in as_cases(values[name]):
            placed.setdefault(case, []).append(name)
    for case in sorted(placed):
        if case not in found:
            out.append(f"Cell 4: {case} is not one of the ten case numbers in cell 2's rows. Remove it. Step 4.")
    for case in sorted(found):
        lists = placed.get(case, [])
        if not lists:
            out.append(f"Cell 4: case {case} is in no list yet. Step 4.")
        elif len(lists) > 1:
            out.append(f"Cell 4: case {case} is in {len(lists)} lists. A return is in one cell only. Step 4.")
        elif lists[0] != LISTS[found[case]]:
            out.append(f"Cell 4: case {case} is not a {lists[0].replace('_', ' ')}. Ask the two questions again: "
                       "is its score at or above 0.5, and does that match its label? Step 4.")
    meaning = values["meaning"] if isinstance(values["meaning"], dict) else {}
    for cell, letter in MEANING.items():
        typed = str(meaning.get(cell, "")).strip().upper()
        if not typed:
            out.append(f"Cell 6: {cell} has no letter yet. Step 6.")
        elif typed not in "ABCD" or len(typed) != 1:
            out.append(f"Cell 6: {typed} is not one of the sentences. Type a letter from A to D for {cell}. Step 6.")
        elif typed != letter:
            out.append(f"Cell 6: {cell} does not mean sentence {typed}. Was the return selected, and is its label yes? Step 6.")
    return out


def report(found: dict, values: dict) -> str:
    """Return what cell 7 prints: Done, or Not yet with each thing left."""
    out = left(found, values)
    if not out:
        counts = {cell: sum(1 for c in found.values() if c == cell) for cell in LISTS}
        names = {code: name for name, code in NAMES.items()}
        return (f"Done: at {THRESHOLD} the ten returns sort into TP {counts['TP']}, FP {counts['FP']}, FN {counts['FN']} "
                f"and TN {counts['TN']}, and each cell has its meaning for an examiner. Case 123 is a "
                f"{names[found[123]]}. Your prediction was {as_cell(values['prediction'])}.")
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + line for line in out])


def in_notebook(spark: object, values: dict) -> str:
    """Score and sort the ten returns again with spark, then return what cell 7 prints.

    Args:
        spark: the notebook's Spark session.
        values: prediction, the four lists and meaning, as cells 3, 4 and 6 hold them.

    Returns:
        The Done or Not yet text.
    """
    return report(cells(scored(spark)), values)

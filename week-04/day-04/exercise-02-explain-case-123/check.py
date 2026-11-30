"""The done check for exercise 2. In Databricks, cell 6 of the notebook runs it with the values of
cells 3, 4 and 5. It fits Tuesday's logistic regression again, computes each feature's push for each
of the 250 returns of course.returns.model_valid with SHAP, reads the two largest pushes of the
exercise's case, then compares. It reads the two sentences for their parts, never for their exact
words. No model is called. Without Databricks: week-04/day-04/answers/stand_in.py runs the whole
notebook.
"""
import re

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
CASE = 123         # the case that the exercise explains
WORDS = 8          # the fewest words of each sentence
# What the sentences must name for each feature, in an examiner's words: one of these parts.
MEASURES = {"filing_status": ("filing status",), "wages_amt": ("wage", "salar"), "taxable_interest_amt": ("interest",),
            "other_income_amt": ("other income", "additional income", "business income"),
            "total_income": ("total income",), "agi_amt": ("adjusted gross income", "agi"),
            "deduction_amt": ("deduction",), "deduction_missing": ("deduction", "blank", "missing", "empty"),
            "total_tax_amt": ("total tax",), "withholding_amt": ("withh",), "tax_to_agi": ("tax",),
            "deduction_to_agi": ("deduction",)}
# The sentences give the direction of a push with one of these words.
WAYS = {"up": ("up", "rais", "rise", "increas", "higher", "lift"), "down": ("down", "lower", "reduc", "decreas")}
# Words that say the return is wrong, not what the model did. "not wrong" and the like are left alone.
CLAIM = re.compile(r"\b(?:fraud\w*|cheat\w*|(?:is|was) (?:wrong|false|incorrect|non-?compliant))")


def scored(spark: object) -> tuple:
    """Fit the logistic regression as cell 1 does, and score the validation set.

    Args:
        spark: the notebook's Spark session.

    Returns:
        The fitted pipeline, the training features, and course.returns.model_valid as a pandas table
        with the column logistic_score.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    train = spark.table(TRAIN).toPandas()
    valid = spark.table(VALID).toPandas()
    train["deduction_missing"] = train["deduction_amt"].isna().astype(int)
    valid["deduction_missing"] = valid["deduction_amt"].isna().astype(int)
    train = train[train[LABEL].notna()]
    x_train, y_train = train[FEATURES].fillna(0), train[LABEL]
    logistic = make_pipeline(StandardScaler(), LogisticRegression()).fit(x_train, y_train)
    valid["logistic_score"] = logistic.predict_proba(valid[FEATURES].fillna(0))[:, 1]
    return logistic, x_train, valid


def pushes(logistic: object, x_train: "pandas.DataFrame", valid: "pandas.DataFrame") -> tuple:
    """Compute each feature's push for each validation return, as cell 2 does.

    Returns:
        The average score in log-odds, where every return starts, and a table of pushes: one row for
        each return, one column for each feature.
    """
    import numpy as np
    import pandas as pd
    import shap

    explainer = shap.LinearExplainer(logistic[1], logistic[0].transform(x_train))
    computed = explainer(logistic[0].transform(valid[FEATURES].fillna(0)))
    return float(np.ravel(computed.base_values)[0]), pd.DataFrame(computed.values, columns=FEATURES)


def facts(spark: object) -> dict:
    """Read the exercise's case as cell 3 prints it.

    Returns:
        start and end (log-odds), score (0 to 1), and pushes: (feature, push) for each of the twelve
        features, the largest first, whether up or down.
    """
    logistic, x_train, valid = scored(spark)
    start, table = pushes(logistic, x_train, valid)
    row = int((valid["case_id"] == CASE).to_numpy().argmax())
    one = table.iloc[row]
    one = one[one.abs().sort_values(ascending=False).index]
    return {"start": start, "end": start + float(one.sum()), "score": float(valid["logistic_score"].iloc[row]),
            "pushes": [(name, float(push)) for name, push in one.items()]}


def clean(value: object) -> str:
    """Lower-case a typed answer and close up its spaces: " Wages_Amt " reads as "wages_amt"."""
    return " ".join(str(value).strip().lower().split())


def names_a_column(sentence: str) -> list[str]:
    """Return each column name that a sentence uses, such as other_income_amt."""
    return [name for name in FEATURES if name in sentence.lower()]


def has_one(sentence: str, parts: tuple) -> bool:
    """Say if a sentence holds one or more of the parts, in any capitals."""
    return any(part in sentence.lower() for part in parts)


def way(push: float) -> str:
    """Say a push in words: 3.73 reads as "up by 3.73"."""
    return f"{'up' if push > 0 else 'down'} by {abs(push):.2f}"


def says(sentence: str, words: tuple) -> bool:
    """Say if a word of the sentence starts with one of the words: "up" is read in "up", not in "supports"."""
    return re.search(r"\b(?:" + "|".join(words) + ")", sentence.lower()) is not None


def claims_wrong(sentence: str) -> bool:
    """Say if the sentence says the return is wrong, with no "not" or "no" in the five words before."""
    text = sentence.lower()
    for match in CLAIM.finditer(text):
        before = text[:match.start()].split()[-5:]
        if not any(word in ("not", "no", "never") or word.endswith("n't") for word in before):
            return True
    return False


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: the case's start, end and pushes, from facts().
        values: case_id, largest, second and sentences, as cells 3, 4 and 5 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if str(values["case_id"]).strip() != str(CASE):
        out.append(f"Cell 3: change the case number to {CASE}. Then run cells 3 to 5 again. Step 3.")
    (first, first_push), (second, second_push) = found["pushes"][:2]
    if clean(values["largest"]) != first:
        out.append(f"Cell 4: after largest =, type the name on the first push line of case {CASE} in cell 3. Step 4.")
    if clean(values["second"]) != second:
        out.append(f"Cell 4: after second =, type the name on the second push line of case {CASE} in cell 3. Step 4.")
    sentences = [str(sentence) for sentence in values["sentences"]]
    short = [n for n, sentence in enumerate(sentences, 1) if len(sentence.split()) < WORDS]
    both = " ".join(sentences)
    for n in short:
        out.append(f"Cell 5: write sentence_{n}, {WORDS} words or more. Step 5.")
    if not short:
        if names_a_column(both):
            out.append(f"Cell 5: your sentences use the column name {names_a_column(both)[0]}. "
                       "Name the line of the return in an examiner's words. Step 5.")
        for feature in (first, second):
            if not has_one(both, MEASURES[feature]):
                out.append(f"Cell 5: your sentences do not yet name the line of the return that {feature} holds. Step 5.")
        ways = sorted({"up" if push > 0 else "down" for push in (first_push, second_push)})
        if not all(says(both, WAYS[direction]) for direction in ways):
            out.append(f"Cell 5: your sentences do not yet give the direction of the pushes: {' and '.join(ways)}. Step 5.")
        if claims_wrong(both):
            out.append("Cell 5: your sentences say that the return is wrong. Say what the model did: a clear explanation "
                       "is not evidence that the model was correct. Step 5.")
    return out


def done(found: dict, values: dict) -> str:
    """Return the Done line: the case's start and end, and its two largest pushes."""
    (first, first_push), (second, second_push) = found["pushes"][:2]
    return (f"Done: case {CASE} starts at {found['start']:.2f} and ends at {found['end']:.2f}, a score of {found['score']:.2f}. "
            f"Its two largest pushes are {first} ({way(first_push)}) and {second} ({way(second_push)}). Your two sentences "
            "name the two lines in an examiner's words and give the direction.")


def report(found: dict, values: dict) -> str:
    """Return what cell 6 prints: Done, or Not yet with each thing left."""
    out = left(found, values)
    if not out:
        return done(found, values)
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + line for line in out])


def in_notebook(spark: object, values: dict) -> str:
    """Compute the facts again with spark, then return what cell 6 prints.

    Args:
        spark: the notebook's Spark session.
        values: what the learner's cells hold.

    Returns:
        The Done or Not yet text.
    """
    return report(facts(spark), values)

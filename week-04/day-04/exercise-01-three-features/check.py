"""The done check for exercise 1. In Databricks, cell 7 of the notebook runs it with the values of
cells 3, 4 and 6. It fits Tuesday's logistic regression again, computes each feature's push for each
of the 250 returns of course.returns.model_valid with SHAP, ranks the features by the average size
of the push, then compares. It reads each sentence for its parts, never for its exact words. No
model is called. Without Databricks: week-04/day-04/answers/stand_in.py runs the whole notebook.
"""
import re

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
TOP = 3            # the number of features to name
WORDS = 6          # the fewest words of a sentence
# What a sentence must name for each feature, in an examiner's words: one of these parts.
MEASURES = {"filing_status": ("filing status",), "wages_amt": ("wage", "salar"), "taxable_interest_amt": ("interest",),
            "other_income_amt": ("other income", "additional income", "business income"),
            "total_income": ("total income", "income"), "agi_amt": ("adjusted gross income", "agi"),
            "deduction_amt": ("deduction",), "deduction_missing": ("deduction", "blank", "missing", "empty"),
            "total_tax_amt": ("tax",), "withholding_amt": ("withh",), "tax_to_agi": ("tax",),
            "deduction_to_agi": ("deduction",)}
# A sentence says which way the feature moves the score with a word that starts with one of these.
SIZE = {"high": ("high", "large", "big", "more", "above", "great", "much"), "low": ("low", "small", "less", "little", "below")}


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
    """Rank the features as cell 3 does for the logistic regression.

    Returns:
        ranking (each feature's average size of push, largest first) and raises (for each feature,
        "high" when its weight has a plus sign, "low" when it has a minus sign).
    """
    logistic, x_train, valid = scored(spark)
    _, table = pushes(logistic, x_train, valid)
    ranking = table.abs().mean().sort_values(ascending=False)
    raises = {name: "high" if weight > 0 else "low" for name, weight in zip(FEATURES, logistic[1].coef_[0])}
    return {"ranking": [(name, float(size)) for name, size in ranking.items()], "raises": raises}


def clean(value: object) -> str:
    """Lower-case a typed answer and close up its spaces: " Wages_Amt " reads as "wages_amt"."""
    return " ".join(str(value).strip().lower().split())


def names_a_column(sentence: str) -> list[str]:
    """Return each column name that a sentence uses, such as other_income_amt."""
    return [name for name in FEATURES if name in sentence.lower()]


def has_one(sentence: str, parts: tuple) -> bool:
    """Say if a sentence holds one or more of the parts, in any capitals."""
    return any(part in sentence.lower() for part in parts)


def says(sentence: str, words: tuple) -> bool:
    """Say if a word of the sentence starts with one of the words: "low" is read in "lower", not in "below" or "allowed"."""
    return re.search(r"\b(?:" + "|".join(words) + ")", sentence.lower()) is not None


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: the ranking and the directions, from facts().
        values: model, top_three and sentences, as cells 3, 4 and 6 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    if clean(values["model"]) != "logistic":
        out.append('Cell 3: change the name after model = to "logistic", the model that Wednesday chose. '
                   "Then run cells 3 to 6 again. Step 3.")
    top = [name for name, _ in found["ranking"][:TOP]]
    typed = [clean(name) for name in values["top_three"]]
    if sorted(typed) != sorted(top):
        wrong = [name for name in typed if name and name not in top]
        out.append(f"Cell 4: type the first {TOP} names of the logistic regression's list in cell 3, largest first. "
                   + (f"Not among them: {', '.join(wrong)}. " if wrong else "") + "Step 4.")
    elif typed != top:
        out.append(f"Cell 4: these are the right {TOP} names, but not largest first. Type them in the order of cell 3's list. Step 4.")
    for n, sentence in enumerate(values["sentences"], 1):
        feature = typed[n - 1] if n <= len(typed) and typed[n - 1] in MEASURES else top[n - 1]
        sentence = str(sentence)
        if len(sentence.split()) < WORDS:
            out.append(f"Cell 6: write sentence_{n}, one sentence of {WORDS} words or more on {feature}. Step 6.")
        elif names_a_column(sentence):
            out.append(f"Cell 6: sentence_{n} uses the column name {names_a_column(sentence)[0]}. "
                       "Say what it measures in an examiner's words. Step 6.")
        elif not has_one(sentence, MEASURES[feature]):
            out.append(f"Cell 6: sentence_{n} does not yet say what {feature} measures on the return. Read its line in cell 5. Step 6.")
        elif not any(says(sentence, words) for words in SIZE.values()):
            out.append(f"Cell 6: sentence_{n} does not yet say if a high value or a low value raises the score. "
                       "Read its line in cell 5. Step 6.")
        elif found["raises"].get(feature) and not says(sentence, SIZE[found["raises"][feature]]):
            out.append(f"Cell 6: sentence_{n} says which value raises the score the other way round from cell 5. "
                       f"Read the sign of {feature}'s weight in cell 5 again. Step 6.")
    return out


def done(found: dict, values: dict) -> str:
    """Return the Done line: the three features, each with its number and its direction."""
    parts = [f"{name} ({size:.2f}; a {found['raises'][name]} value raises the score)" for name, size in found["ranking"][:TOP]]
    return (f"Done: the logistic regression leans most on {parts[0]}, {parts[1]} and {parts[2]}, by the average size of each "
            f"feature's push over the validation returns. Each of your {TOP} sentences says what its feature measures and "
            "which way it moves the score.")


def report(found: dict, values: dict) -> str:
    """Return what cell 7 prints: Done, or Not yet with each thing left."""
    out = left(found, values)
    if not out:
        return done(found, values)
    return "\n".join([f"Not yet: {len(out)} left."] + ["- " + line for line in out])


def in_notebook(spark: object, values: dict) -> str:
    """Compute the facts again with spark, then return what cell 7 prints.

    Args:
        spark: the notebook's Spark session.
        values: what the learner's cells hold.

    Returns:
        The Done or Not yet text.
    """
    return report(facts(spark), values)

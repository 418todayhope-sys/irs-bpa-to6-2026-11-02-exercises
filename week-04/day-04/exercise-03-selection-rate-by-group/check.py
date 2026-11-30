"""The done check for exercise 3. In Databricks, cell 6 of the notebook runs it with the values of
cells 2 to 5. It fits Tuesday's logistic regression again, scores the 250 returns of
course.returns.model_valid, reads Wednesday's threshold for the scenario's capacity and counts the
selection rate of each made-up channel at it, then compares. It reads the sentence for its numbers,
never for its exact words. No model is called. Without Databricks:
week-04/day-04/answers/stand_in.py runs the whole notebook.
"""
import re

TRAIN = "course.returns.model_train"
VALID = "course.returns.model_valid"
LABEL = "exam_changed_tax"
FEATURES = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income",
            "agi_amt", "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt",
            "tax_to_agi", "deduction_to_agi"]
GROUP = "made_up_channel"   # the group column: a filing channel that the course invented
CAPACITY = 25      # Wednesday's scenario: the examiners can take 25 of the 250 validation returns
NEAR = 0.15        # how far a typed rate may be from the counted one, in points
EXACT = 0.05       # how far a typed gap may be from the counted one: the same to 1 decimal place
WORDS = 12         # the fewest words of the sentence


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


def facts(spark: object) -> dict:
    """Count the selection rate of each channel at Wednesday's threshold, as cells 2 and 3 do.

    Returns:
        scores (all 250, to 3 places, highest first), threshold (the score at rank CAPACITY), groups
        (for each channel: selected, total and rate in percent), more (the channel with the highest
        rate) and gap (the highest rate less the lowest, in points).
    """
    _, _, valid = scored(spark)
    valid["score"] = valid["logistic_score"].round(3)
    scores = sorted((float(s) for s in valid["score"]), reverse=True)
    threshold = scores[CAPACITY - 1]
    groups = {}
    for group, rows in valid.groupby(GROUP):
        selected, total = int((rows["score"] >= threshold).sum()), len(rows)
        groups[str(group)] = {"selected": selected, "total": total, "rate": 100 * selected / total}
    rates = {group: g["rate"] for group, g in groups.items()}
    return {"scores": scores, "threshold": threshold, "groups": groups, "more": max(rates, key=rates.get),
            "gap": max(rates.values()) - min(rates.values())}


def as_number(value: object) -> float | None:
    """Read a typed number: 2.1 and "2.1" both read as 2.1; else None."""
    try:
        return float(str(value).strip().rstrip("%"))
    except (TypeError, ValueError):
        return None


def numbers(sentence: str) -> list[float]:
    """Return every number that a sentence holds: "15 of 162 (9.3%)" gives 15, 162 and 9.3."""
    return [float(n) for n in re.findall(r"\d+(?:\.\d+)?", sentence.replace(",", ""))]


def missing(found: dict, sentence: str) -> list[str]:
    """Name each part of the sentence that its numbers do not yet show."""
    held = numbers(sentence)
    out = []
    if found["threshold"] not in held:
        out.append(f"the threshold, {found['threshold']}")
    for group, g in found["groups"].items():
        counts = g["selected"] in held and g["total"] in held
        if not counts or not any(abs(n - g["rate"]) <= NEAR for n in held):
            out.append(f"channel {group}'s rate with its counts")
    if not any(abs(n - found["gap"]) <= EXACT for n in held):
        out.append("the gap in points")
    return out


def left(found: dict, values: dict) -> list[str]:
    """Return what is left: one line for each thing that is not yet right.

    Args:
        found: the threshold, the rates and the gap, from facts().
        values: threshold, group_column, selected_more, gap_points and sentence, as cells 2 to 5 hold them.

    Returns:
        One line per problem; an empty list when the exercise is done.
    """
    out = []
    threshold = as_number(values["threshold"])
    selected = None if threshold is None else sum(1 for s in found["scores"] if s >= threshold)
    if selected != CAPACITY:
        out.append(f"Cell 2: change the threshold to {found['threshold']}, Wednesday's threshold, which selects {CAPACITY} returns. "
                   "Then run cells 2 and 3 again. Step 2.")
    if str(values["group_column"]).strip() != GROUP:
        out.append(f'Cell 3: change the column name after group_column = to "{GROUP}". Step 3.')
    if str(values["selected_more"]).strip().upper() != found["more"]:
        out.append('Cell 4: after selected_more =, type "A" or "B": the channel with the higher percentage in cell 3. Step 4.')
    gap = as_number(values["gap_points"])
    if gap is None or abs(gap - found["gap"]) > EXACT:
        out.append("Cell 4: after gap_points =, type the higher percentage of cell 3 less the lower, to 1 decimal place. Step 4.")
    sentence = str(values["sentence"])
    if len(sentence.split()) < WORDS:
        out.append(f"Cell 5: write your sentence after sentence =, {WORDS} words or more. Step 5.")
    elif missing(found, sentence):
        out.append("Cell 5: your sentence does not yet give " + "; ".join(missing(found, sentence)) + ". Step 5.")
    return out


def done(found: dict, values: dict) -> str:
    """Return the Done line: each channel's rate with its counts, and the gap."""
    parts = [f"{g['selected']} of channel {group}'s {g['total']} returns ({g['rate']:.1f}%)" for group, g in found["groups"].items()]
    return (f"Done: at a threshold of {found['threshold']} the model selects {' and '.join(parts)}: a gap of "
            f"{found['gap']:.1f} points, with channel {found['more']} selected more often. Your sentence gives the threshold, "
            "the two rates and the gap. The check does not read its other words.")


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

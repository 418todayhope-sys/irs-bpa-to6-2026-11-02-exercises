"""Given code for part 5: the replayed batch. You do not need to read it.

It stands in for an inference table: 500 requests, as they would reach the endpoint during a later
season, built from the course's training returns with a fixed seed so every learner gets the same batch.
It reads course.returns.model_train only and writes nothing.
"""
import json

ROWS, SEED = 500, 20261211
_SHIFT = {"name": "other_income_amt", "times": 1.8, "floor": 6000.0}


def batch_rows(train, features):
    """Return the batch as a pandas DataFrame with the given feature columns, each a number."""
    frame = train.sample(n=ROWS, replace=len(train) < ROWS, random_state=SEED).copy()
    if "deduction_missing" not in frame.columns:
        frame["deduction_missing"] = frame["deduction_amt"].isna().astype(int)
    frame = frame.fillna({c: 0 for c in features if c in frame.columns})
    col = _SHIFT["name"]
    before = frame[col].astype(float)
    after = (before * _SHIFT["times"]).clip(lower=_SHIFT["floor"])
    delta = after - before
    frame[col] = after
    frame["total_income"] = frame["total_income"].astype(float) + delta
    frame["agi_amt"] = frame["agi_amt"].astype(float) + delta
    agi = frame["agi_amt"].where(frame["agi_amt"] > 0)
    frame["tax_to_agi"] = (frame["total_tax_amt"].astype(float) / agi).fillna(0).round(4)
    frame["deduction_to_agi"] = (frame["deduction_amt"].astype(float) / agi).fillna(0).round(4)
    return frame[features].astype(float)


def requests_of(frame, features):
    """Return one request's JSON text per row, as an inference table keeps it."""
    return [json.dumps({"dataframe_split": {"columns": features, "data": [row]}}) for row in frame.values.tolist()]

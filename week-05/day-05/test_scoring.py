"""Tests of get_score and its contract (part 3).

These tests never call the real endpoint. `answer` below makes a stand-in response, so each test
decides exactly what the endpoint "says". The first test is written for you; write the other four
the same way. Cell 9 runs every function whose name starts with test_.
"""
from unittest import mock

import requests

import scoring

FIELDS = ["filing_status", "wages_amt", "taxable_interest_amt", "other_income_amt", "total_income", "agi_amt",
          "deduction_amt", "deduction_missing", "total_tax_amt", "withholding_amt", "tax_to_agi", "deduction_to_agi"]
ONE_RETURN = [2, 33840, 1470, 22860, 58170, 56430, 25900, 0, 3969, 4230, 0.0703, 0.459]  # made up


def answer(status, body=None):
    """Return a stand-in response with this status code and JSON body."""
    r = mock.Mock(status_code=status)
    r.json.return_value = body if body is not None else {}
    return r


def setup_module(module=None):
    """Point get_score at a made-up address, so no test can reach a real endpoint."""
    scoring.ENDPOINT_URL = "https://example.invalid/serving-endpoints/stand-in/invocations"
    scoring.token = "stand-in-token"
    scoring.COLUMNS = list(FIELDS)


def test_a_score_comes_back():
    """Written for you: on 200 with a prediction, get_score returns that prediction."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": [1]})):
        assert scoring.get_score(ONE_RETURN) == 1


def test_a_refused_call_gives_no_score_now():
    """Yours: a 401 response (one test is enough; a 403 is handled the same way). Assert get_score returns scoring.NO_SCORE."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(401)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_a_bad_request_gives_no_score_now():
    """Yours: a 400 response, as when a required field is left out. Assert scoring.NO_SCORE."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(400)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_no_answer_in_time_gives_no_score_now():
    """Yours: requests.post raises requests.exceptions.Timeout. Hint: mock.patch.object(requests, "post",
    side_effect=requests.exceptions.Timeout). Assert scoring.NO_SCORE."""
    setup_module()
    with mock.patch.object(requests, "post", side_effect=requests.exceptions.Timeout):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_the_call_keeps_its_contract():
    """Yours: check what get_score SENDS, as contract.md says. Capture the call with
    mock.patch.object(requests, "post", return_value=answer(200, {"predictions": [0]})) as post, call
    get_score once, then read post.call_args.kwargs: assert the body's columns are the twelve FIELDS,
    that a timeout is set (any value), and that the Authorization header starts with "Bearer "."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": [0]})) as post:
        scoring.get_score(ONE_RETURN)
    sent = post.call_args.kwargs
    assert sent["json"]["dataframe_split"]["columns"] == FIELDS
    assert sent["timeout"]
    assert sent["headers"]["Authorization"].startswith("Bearer ")

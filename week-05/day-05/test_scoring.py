"""Tests of get_score and its contract (part 3).

These tests never call the real endpoint. `answer` below makes a stand-in response, so each test
decides exactly what the endpoint "says". The first test is written for you; write the other four
the same way. Cell 9 runs every function whose name starts with test_.

How a test works: inside the `with` block, mock.patch.object(requests, "post", ...) swaps the real call for a
stand-in, so get_score gets the answer you choose. answer(401) is a response with status 401. Each test is
setup_module(), one `with` line, and one `assert` indented under it. Line `with` up under setup_module();
IndentationError means a line is too far in or out.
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
    """Written for you: on 200 with a prediction, get_score returns that prediction (the endpoint answers "yes" or "no")."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": ["yes"]})):
        assert scoring.get_score(ONE_RETURN) == "yes"


def test_a_refused_call_gives_no_score_now():
    """Yours: a 401 response (one test is enough; a 403 is handled the same way). Start from the first test: copy its
    two lines, change answer(200, {...}) to answer(401), and assert scoring.NO_SCORE instead of "yes"."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(401)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_a_bad_request_gives_no_score_now():
    """Yours: a 400 response, as when a required field is left out. Start from the first test: copy its two lines,
    change answer(200, {...}) to answer(400), and assert scoring.NO_SCORE instead of "yes"."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(400)):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_no_answer_in_time_gives_no_score_now():
    """Yours: here the call never answers: requests.post raises requests.exceptions.Timeout. So use side_effect
    instead of return_value: mock.patch.object(requests, "post", side_effect=requests.exceptions.Timeout).
    Assert scoring.NO_SCORE."""
    setup_module()
    with mock.patch.object(requests, "post", side_effect=requests.exceptions.Timeout):
        assert scoring.get_score(ONE_RETURN) == scoring.NO_SCORE


def test_the_call_keeps_its_contract():
    """Yours: check what get_score SENDS, as contract.md says.
    1) Capture the call: with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": ["no"]}))
       as post:, and call get_score(ONE_RETURN) under it.
    2) After the `with`, post.call_args.kwargs holds what get_score passed to requests.post: its "json", "timeout"
       and "headers".
    3) Assert three things: the columns inside json's "dataframe_split" equal FIELDS; a timeout is set (any value);
       headers' "Authorization" starts with "Bearer "."""
    setup_module()
    with mock.patch.object(requests, "post", return_value=answer(200, {"predictions": [0]})) as post:
        scoring.get_score(ONE_RETURN)
    sent = post.call_args.kwargs
    assert sent["json"]["dataframe_split"]["columns"] == FIELDS
    assert sent["timeout"]
    assert sent["headers"]["Authorization"].startswith("Bearer ")

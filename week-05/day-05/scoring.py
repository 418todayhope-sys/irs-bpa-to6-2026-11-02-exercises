"""get_score: one return in, its score or 'no score now' out (part 3).

This is Tuesday's function, moved into a file so the case page, the tests and the notebook all use the
same one. Cell 7 sets the four names it reads. Finish the two lines marked "yours".

Each `...` becomes one line that returns the constant NO_SCORE (defined above get_score). Keep its indent,
and change nothing else. How get_score works: it sends the return and waits at most TIMEOUT_SECONDS. If no
answer comes in time, the `except` block runs. If an answer comes but its status code isn't 200 (401 or 403:
refused; 400: a bad request), the `if` block runs. Otherwise the score is the first value under "predictions".
"""
import requests

ENDPOINT_URL = ""      # the endpoint's address; cell 7 sets it
token = ""             # the token, read from the secret by cell 7; never type it here
COLUMNS: list = []     # the twelve field names, in the order of the model's signature
TIMEOUT_SECONDS = 30   # how long the call waits for the response: the course's choice

NO_SCORE = "no score now"


def get_score(case):
    """Send one return to the endpoint and return its score, or 'no score now' when the call fails.

    Args:
        case: one return's values, in the order of COLUMNS.

    Returns:
        The first value under predictions in the response; 'no score now' when no answer came in time,
        and when the status code is not 200 (a refused call, 401 or 403; a bad request, another 4xx).
    """
    try:
        r = requests.post(
            ENDPOINT_URL,
            headers={"Authorization": f"Bearer {token}"},
            json={"dataframe_split": {"columns": COLUMNS, "data": [case]}},
            timeout=TIMEOUT_SECONDS,
        )
    except requests.exceptions.Timeout:
        return NO_SCORE
    if r.status_code != 200:
        return NO_SCORE
    return r.json()["predictions"][0]

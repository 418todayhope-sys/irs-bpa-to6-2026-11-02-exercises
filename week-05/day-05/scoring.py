"""get_score: one return in, its score or 'no score now' out (part 3).

This is Tuesday's function, moved into a file so the case page, the tests and the notebook all use the
same one. Cell 7 sets the four names it reads. Finish the two lines marked "yours".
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
        ...  # yours: what get_score returns when no answer came in time (the constant above)
    if r.status_code != 200:
        ...  # yours: what get_score returns for a refused call or a bad request (the constant above)
    return r.json()["predictions"][0]

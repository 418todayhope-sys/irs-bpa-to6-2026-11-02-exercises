# Exercise 1: decisions

For the trainer. Exercise 1, "Call the class's endpoint from Python, and print the status code and the score (we do)", follows the worked example of the same call on the class's endpoint (the day's deck, slide 20; the exercise is slide 21, its debrief slide 22). Modelled on Microsoft Learning's exercise DS-07, "Manage a machine learning model using Azure Databricks" (https://microsoftlearning.github.io/mslearn-databricks/Instructions/Exercises/DS-07-Machine-learning-in-production.html): its "query the endpoint, read the prediction" step only, shape "Follow and confirm"; no proven exercise makes the call from Python (the search of 2026-12-02, in the Domain's `sourcing.md` § Exercises). The check is `check.py` in the exercise folder; cell 4 runs it.

## 1. Cell 1: the endpoint's name

- **The answer.** Given: `trainer-case-selection`, the class's endpoint. From week 5, the trainer runs one serving endpoint that every learner calls (decided 2026-12-04), so cell 1 names it and the learner types nothing. The trainer's guide to it is `/Shared/to6-trainer/README.md` in the workspace.
- **Reason.** The address names the endpoint: "a POST request ... sent to an address of the form `https://<databricks-instance>/serving-endpoints/<endpoint-name>/invocations`" (the day's curated file, § Send one return to the endpoint from Python). Cell 1 builds the rest of the address from the workspace and reads the token by its scope and key.
- **What else the check accepts.** Any name, once cell 1 has run; a name changed by mistake shows as cell 2's 404 (the exercise's "If cell 2 does not print 200").

## 2. Cell 2: the status code, then the score

- **The answer.** Two lines: `200`, then the score, the first value under `predictions`. The class's endpoint, in Databricks on 2026-12-04, returned `{"predictions": ["yes"]}` for the course's return in `request.json`, so the score prints as `yes` (a learner's own model returned `no` for it on 2026-12-01, day 1's exercise 2, decisions.md); the open question of whether the served model returns a class or a probability is the program owner's (judgment-calls 2026-12-02 04:20), and no text of this exercise states the score's range.
- **Reason.** "The 200 (OK) status code indicates that the request has succeeded." and "The response from the endpoint contains the output from your model, serialized with JSON, wrapped in a `predictions` key." (the day's curated file, § Send one return to the endpoint from Python). The cell is the curated file's cell, word for word, so the slide (deck slide 18) and the exercise show one call.

## 3. Cell 3: why the status code comes first

- **A good answer.** "A failed call can also send back a JSON body, so only a 200 says that the body holds a score."
- **Reason.** "It should be noted that the success of the call to `r.json()` does **not** indicate the success of the response." and "a server may put error details in a JSON body, which decodes like any other" (the day's curated file, § Send one return to the endpoint from Python; deck slide 17).
- **What else the check accepts.** Any sentence that names the status code: one of the words `status`, `code`, `error` or `fail`, or a code such as `200` or `4xx`. The check reads nothing else. The debrief's first question asks it aloud.

## 4. Optional: the call as a function

- **The answer.** The answer notebook's cell 5: cell 2's call under `def get_score(case):`, returning the first value under `predictions`. It prints the score twice. Not checked. It reads no status code; exercise 3 gives the function that does.

## Where it ran

- **In Databricks, 2026-12-04,** against trainer-case-selection (`course.trainer.case_selection_model` version 1), each notebook run in order as a one-time job, its files imported into the trainer's workspace folder: the answer notebook printed `200`, `yes`, and cell 4 printed `Done: your call to trainer-case-selection came back with status code 200, and its score is 'yes'.`; cell 5 printed `yes` twice. The notebook as the course gives it printed `200` and `yes`, cell 4 printed `Not yet: 1 left.` with the step 3 line, and cell 5 printed `Ellipsis` twice. `values.json` holds the answer notebook's values from that run.
- **Without Databricks:** `commands.sh` prints `Not yet: 2 left.` (cells 2 and 3) on the starting values, and the `Done:` line above on `values.json`. Before the class's endpoint, on 2026-12-02, the notebooks ran on the author's computer against a stand-in endpoint; that run is replaced by the one above.
- The pages behind each step: the request and its response, https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints; reading a secret, https://docs.databricks.com/aws/en/security/secrets/; the workspace's address from the SDK, https://databricks-sdk-py.readthedocs.io/en/latest/authentication.html.

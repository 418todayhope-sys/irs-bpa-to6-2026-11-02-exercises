# Exercise 3: decisions

For the trainer. Each answer, its reason in plain words, then the line it rests on. Quotes come from
the day's curated file, `domains/irs-bpa-to6-serving-the-model/days/day-01/curated.md` in the Program
repository, and the deck, `days/day-01/deck.json`. The exercise is deck slide 49; its debrief is slide 50.

## The given return

`request.json` is case 138 of the course's made-up returns (tax year 2023, `course.returns.model_test`,
written by `week-04/setup/day-01-course-data.py`), its twelve features in the order of the model's
signature, as `supply.py` of exercises 1 and 2 logs it. It is not case #123, which week 4 followed, so
the exercise says nothing about week 4's number for that case. Values are whole numbers where the
table holds whole numbers; MLflow's scoring server casts them to the signature's double type (local
run below; a pandas frame built directly from them is refused, "Can not safely convert int64 to
float64").

## The answers

| Cell 2 | Answer (Databricks, 2026-12-03) | Reason | Rests on |
|---|---|---|---|
| `first_score` | `yes` | the value under `predictions` for the given body; cell 3 asks the endpoint again and compares | curated § 4, "The response is also JSON. It holds the model's output under a key named predictions." |
| `changed_field`, `second_score` | `other_income_amt` to 0: `no` | any field of `columns` is accepted; the score may stay or move | week 4 day 4 curated, opening list: "Push: how far one feature moves one return's score up or down." |
| `i_expect` | `a message` | a model with a signature checks every request | curated § 4, the signature as "a contract"; "If a signature is provided, model inputs are checked at inference and an error is reported if the inputs do not match the signature." |
| `removed_field` | `deduction_to_agi` | the last field, the simplest to delete with its comma | curated § 4, "What you do" item 3 |
| `message` | `Model is missing inputs ['deduction_to_agi'].`, the last sentence of the endpoint's message | validation fails on a missing required field; the step asks for the last sentence because the whole message also names the field in its list of required fields | curated § 4, MLflow: a required field "Must be present or validation fails" |

What else the check accepts. `first_score`: the endpoint's score with brackets, quotes, spaces or a full
stop around it, in any case, such as `["yes"]` or `Yes.`. `second_score`: `yes` or `no`, written the same
ways. `i_expect`: `score`, `message`, `a score` or `a message`, written the same ways. `message`: any text
that holds `missing inputs`, in any case; a learner who copies another part of the message, such as
`'deduction_to_agi': double (required)`, gets `Not yet` and is asked for the last sentence.
`removed_field`: a field of `columns` that the message names; a field the message does not name gets
`Not yet`.

Single changes, from the given body, the same in the local run and in Databricks: `other_income_amt` 0 and `deduction_amt` 0 move
the score; `withholding_amt` 8000, `filing_status` 1 and `wages_amt` 60000 leave it as it was. Debrief
question 1 is answered with the learner's own pair of scores and week 4's word push.

The served value is what the endpoint returns; the course calls it the score. The model that
exercise 2's `supply.py` logs returns the class, `yes` or `no`, not a probability: Databricks Model
Serving returned `{"predictions": ["yes"]}` on 2026-12-03. Step 1 therefore says that this score is a
word, not a number from 0 to 1, as week 4's scores were.

## Where it ran

- 2026-12-02 UTC, locally, not in Databricks (no workspace action is allowed in this run): exercise 1's
  stand-in registry (MLflow 3.18, SQLite) with the course model as champion of
  `course.learner_07.case_selection_model`; a stand-in endpoint that loads the champion and parses each
  body with MLflow's scoring-server parser (`mlflow.pyfunc.scoring_server.infer_and_parse_data`). Start:
  cell 3 `Not yet: 5 left.` Answer: cell 3 `Done: learner-07-case-selection gives yes for the given
  return, no after other_income_amt changed, and a message without deduction_to_agi.`
- The missing-field body raised `MlflowException ... Error: Model is missing inputs ['deduction_to_agi'].`;
  a misspelt field (`wage_amt`) raised `Model is missing inputs ['wages_amt']. Note that there were extra
  inputs: ['wage_amt'].`
- 2026-12-03 UTC, in the class's Databricks workspace, under test names that were deleted after the
  run: schema `course.verify_w5d1_ex3`, the course model logged with a signature by exercise 2's
  `supply.py` as version 1 with the alias champion, served on the endpoint
  `verify-w5d1-ex3-case-selection` (Small, CPU, scale to zero on; Ready about 8 minutes after it was
  created). Requests went by the REST call that Query endpoint makes,
  `POST /serving-endpoints/<name>/invocations`:
  - the given body: HTTP 200, `{"predictions": ["yes"]}`;
  - `other_income_amt` set to 0: `{"predictions": ["no"]}`;
  - `deduction_to_agi` left out: HTTP 400, `{"error_code": "BAD_REQUEST", "message": "Failed to
    enforce schema of data '   filing_status  wages_amt  ...  withholding_amt  tax_to_agi ... [1 rows x
    11 columns]' with schema '['filing_status': double (required), ..., 'deduction_to_agi': double
    (required)]'. Error: Model is missing inputs ['deduction_to_agi']."}`;
  - a misspelt field (`wage_amt`): HTTP 400, ending `Model is missing inputs ['wages_amt']. Note that
    there were extra inputs: ['wage_amt']`.

  The notebooks ran as one-time jobs on serverless compute, environment version 4, in a copy of the
  Git folder's layout. The learner notebook as given: cell 3 `Not yet: 5 left.` With the answers typed
  (`first_score` typed as `["yes"]`): `Done: verify-w5d1-ex3-case-selection gives yes for the given
  return, no after other_income_amt changed, and a message without deduction_to_agi.` With
  `first_score` `no`: `Not yet: 1 left.` and `Your first score is "no", but the endpoint gives "yes"
  for the given body. Type the value under predictions. Step 1.` The answer notebook, from its own
  folder `answers/exercise-03-send-one-return/` with only the endpoint's name changed: cell 1 found
  `request.json` in the exercise's folder, and cell 3 printed the same `Done:` line. As kept, with
  `learner-07-case-selection`, which does not exist: `Not yet: 1 left.`, "Cell 3 could not ask
  learner-07-case-selection (error: The given endpoint does not exist, ...)".
- Not seen in this run: the Query endpoint page itself (labels and places, gap 2 below).

## Trainer gaps

1. Closed on 2026-12-03: the message that Databricks Model Serving returns for a missing field is
   the JSON error above, whose message ends with MLflow's `Model is missing inputs
   ['deduction_to_agi'].` Step 4 describes it and asks for that last sentence.
2. Query endpoint's labels and places (Query endpoint at the top right of the endpoint's page; the
   Browser tab; the request box; Send Request), from
   https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints and
   Microsoft Learning's DS-07 ("Query endpoint", "Browser" tab, "Send Request"). Proposed: as written.
   Still open: the run of 2026-12-03 sent the same requests by the REST API, not from that page.

Before the day, not a gap: the class's endpoint. From 2026-12-04 the class shares one endpoint,
`trainer-case-selection`, which the trainer runs (program owner, 2026-12-04: "Trainer demos, learners
read"). Cell 1 names it, so the learner no longer types an endpoint's name in cell 2, and the spare
endpoint of the earlier text is gone.

- 2026-12-04 UTC, in the class's Databricks workspace, against `trainer-case-selection`, as one-time
  jobs from copies of the two notebooks: the learner notebook as given, cell 1 printed `The class's
  endpoint: trainer-case-selection` and the body, and cell 3 printed `Not yet: 4 left.`, its first line
  `Your first score is "", but the endpoint gives "yes" for the given body.`; the answer notebook, from
  its own folder, cell 3 printed `Done: trainer-case-selection gives yes for the given return, no after
  other_income_amt changed, and a message without deduction_to_agi.`

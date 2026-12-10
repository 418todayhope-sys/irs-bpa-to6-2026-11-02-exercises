# Week 5 Challenge: a score the examination group can rely on, change and undo

Made up by the course. The examination group, its cases and its returns are not real.

## What this is for

The Lakeview examination group (made up) shows each case's score on its case page. A score is a **relative risk indicator for training**. It is never a finding about a taxpayer, and the model never detects fraud.

The group asks for four things before it relies on the score:

1. Say which model version scores its cases.
2. Make sure a failed call never hangs the case page.
3. Show that a bad version can be taken back, with the reason written down.
4. Check that the model is still answering, and still sees inputs like the ones it was trained on.

This Challenge is the week's work on that request: serve the model, call it safely from code, change it with a way back, and watch it. Weeks 6 to 10 and the team capstone build on each piece.

## How it is graded

One score, from the files in your fork. Each of the six parts below says which file is checked and what it must hold. A part you leave out scores nothing; the other parts still count.

## Before you start

- **Time:** about three hours. Finish what is still open from the week first (Wednesday's rollback, then the case page).
- **Where you work:** `challenge.ipynb` in this folder, in your Git folder of the course in Databricks, attached to the compute the trainer names. Part 3's optional case page is on the Workstation.
- **Sync your fork first.** `SUBMISSION.md`, step 1, says how. Without it, this folder isn't in your copy.
- **Using Codex?** Turn on session capture first (`SUBMISSION.md`, step 1b). The record isn't graded, but the course keeps it.
- **Cells:** a cell's number is the `# N.` comment on its first line, not the gray number Databricks shows.

## The six parts

| Part | What you do | The file that is checked | What it must hold |
|---|---|---|---|
| 1 | Describe your model and the version in use | `readback.json` (written in part 6) | `champion` on a version from your own run; a description on the model and on that version |
| 2 | Put a new version in use, read the case review team's message, then roll back | `readback.json` | the new version is no longer `champion`; its description says why, and names the evidence from `case-review-message.md` |
| 3 | Finish `get_score` and test it; write the call's contract | `scoring.py`, `test_scoring.py`, `contract.md` | a timeout; "no score now" when the call is refused, gets a bad request, or gets no answer in time; one test for each of those three, one for a score, and one for the contract (five in all); the contract names the twelve fields, which are required, and what comes back on success; no token in any file |
| 4 | Send twenty known calls, three broken on purpose, then judge the endpoint's health | `health.md`, `calls.json` | the request rate, error rate, P50 and P99 latency, each with its unit; how many failures you caused; a yes or no verdict against the limits below |
| 5 | Compare the replayed batch (500 requests from a later season, built by cell 12) with the training data; record what you do about drift | `drift.json`, `comparison.csv` (cell 12 writes it) | the feature that moved most, its two averages as `comparison.csv` shows them, your action (retrain, roll back or accept) and a reason that names the feature and what you will watch next. For "what you will watch next", you might name a second feature, or say you'll check whether one feature starts deciding the score on its own |
| 6 | Read your model back into the fork, run the check, hand in | `readback.json` | written by cell 13; run it again after any alias move |

## Why each part matters, and where it goes next

| Part | Why it matters | Where it goes next |
|---|---|---|
| 1 | A reviewer must know which model made each score. Without a named version and a description, nobody can say what a score came from. | In weeks 9 and 10, your team serves its own model in the capstone, and says which version is in use. |
| 2 | A new version can be worse. The case review team's message is the evidence, and a rollback with a written reason gets the group back to the last good version. | In weeks 9 and 10, the capstone is scored partly on your model's evaluation results, so you'll decide on evidence which version to keep. |
| 3 | The case page must never hang or show a made-up score. The timeout and "no score now" protect it, and the tests and contract show that they do. | In weeks 9 and 10, your team's Python application calls its served model, and the capstone is checked with tests. |
| 4 | A model that doesn't answer, or answers slowly, is no use to the group. Numbers with units and a verdict against limits turn "it seems fine" into a check someone can repeat. | In weeks 9 and 10, the capstone must show its deployment and monitoring. |
| 5 | Returns change from season to season. A model trained on last season can meet inputs it never saw, and comparing averages shows when that happens. | In weeks 9 and 10, the capstone's final grading uses returns your model never trained on. Checking new returns against the training data is the habit you need there. |

**Health limits for part 4** (set by the course for this Challenge):
- no more than 15% of **your own** unbroken calls fail;
- P99 latency under 30,000 ms.

The class's endpoint is shared, so its charts count everyone's calls. Judge the share of your own calls.

**Doing more** (a stronger answer; never required, and the score doesn't depend on it):
- `get_score` also prints which of the three failures happened, and still returns "no score now";
- your contract test also fails when the answer's shape changes;
- your code loads the model by its alias, `@champion`;
- the case page shows the score or "no score now" (week 5 day 3 exercise 2, `reference-app/scoring.py`).

## Words

These words keep their week 5 meanings:
- **champion:** the alias on the version in use.
- **no score now:** what `get_score` returns, and the case page shows, for any failed call.
- **drift:** a feature's average in the requests moving away from its training average.

Any sentence you write about a score says "relative risk indicator", or the plainer "score". Never write that the model finds, detects or proves anything about a taxpayer.

## What you may not do

- Change the class's endpoint, `trainer-case-selection`, or another learner's schema.
- Put the token in any cell or file; read it from the secret `course-week-05`, key `endpoint-token`.
- Create a serving endpoint.

## Done when

Cell 14 prints `Done:` for all six parts, and `SUBMISSION.md`'s steps are complete.

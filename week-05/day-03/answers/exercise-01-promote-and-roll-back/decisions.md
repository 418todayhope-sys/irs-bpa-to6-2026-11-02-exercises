# Exercise 1: decisions

For the trainer. Exercise 1, "Register version 2, move the champion alias to it, then roll back to version 1 and record why (we do)", follows the worked example, where the trainer does the same steps on the class's endpoint (the day's deck, slide 22; the exercise is slide 23, its debrief slide 24). No proven exercise was found for an alias promotion and rollback (the day's proven-exercise search, 2026-12-01); the shape is "Follow and confirm", with one prediction. The check is `check.py` in the exercise folder; cell 7 runs it.

## 1. The start: cell 2

- **The answer.** Cell 2 prints `Version to roll back to: 1` and `The class's endpoint, trainer-case-selection, serves version 1 of course.trainer.case_selection_model. It is not changing.`
- **Reason.** The exercise needs version 1 with champion on the learner's own model and a retrained model to register. A learner with Monday's model keeps it. A learner without it gets the course's model (week 4's logistic regression on its twelve features) from `supply.py` as version 1 with champion. The retrained model is week 4's model trained again with one feature added, `withholding_to_tax` (withholding divided by total tax, 0 where there is no tax), logged with a signature in a run named `retrained-for-week-05-day-03`. A trainer who prepared another retrained model gives it that run name in the learner's experiment, and cell 2 uses it.
- **One endpoint for the class (2026-12-04).** The trainer runs one endpoint, `trainer-case-selection`, serving `course.trainer.case_selection_model`; every learner may query it and read its state, and none may change it. So the learner promotes and rolls back the alias on their own model, which needs no endpoint, and the trainer promotes and rolls back the class's endpoint in the worked example. `supply.py` makes no endpoint; it only reads the class's endpoint, so a typo in cell 1 can make nothing billed.
- **The reading's line.** "You register the retrained model that the trainer prepared." (the day's curated file, § Promote version 2 by moving the champion alias)

## 2. Cell 3: register version 2

- **The answer.** `Registered version 2 of course.learner_NN.case_selection_model`. A learner whose model had more versions sees a higher number; the check uses that number. A second run of cell 3 registers nothing (it looks for a version from the retrained run first).
- **The reading's line.** "Your second registration becomes version 2. At this point version 2 exists and nothing uses it." (§ Promote version 2 by moving the champion alias; deck slide 14)

## 3. Cells 4 and 5: the promotion, and the prediction

- **The answer.** Cell 4 prints `champion names version 2 of course.learner_NN.case_selection_model.` Cell 5: `i_expect = "no"`; it prints `The class's endpoint, trainer-case-selection, serves version 1 of course.trainer.case_selection_model. It is not changing.`
- **Reason.** An alias is a label inside one registered model; moving it points no endpoint. The class's endpoint serves the trainer's model at the version the trainer pointed it at, and an endpoint that served the learner's own model would also keep its version until it is pointed again. The prediction is the block's hint, turned to the shared endpoint: "Which version does the endpoint serve now, not which one does the alias name?"
- **The reading's lines.** "In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at." (Monday's reading) and the zero-downtime sentence, which the learner sees only if cell 5 runs while the trainer's demo changes the endpoint (the day's curated file, § Promote version 2 by moving the champion alias; deck slides 13 to 15).
- **What else the check accepts.** `no`, in any case, with or without a full stop. `yes` or nothing gives `In cell 5, type yes or no: does the class's endpoint serve your new version now? Step 3.` A cell 5 that never ran gives `Run cell 5: it reads which version the class's endpoint serves. Step 3.`

## 4. Cell 6: the rollback

- **The answer.** Cell 6 prints `champion names version 1 of course.learner_NN.case_selection_model.`
- **Reason.** On the learner's model the rollback is one alias move, done at once. The rollback that takes minutes, because an endpoint takes one change at a time and starts the old version again, is the trainer's, on the class's endpoint, in the worked example (the vendor's page: "While there is an update in progress, another update cannot be made.").
- **The reading's line.** "You run the same given cell with version 1: the alias champion moves back, and the endpoint is pointed at the version the alias names." (§ Roll back to the last good version; deck slide 18). In class the learner does the first half; the trainer's demo does both.

## 5. The reason on version 2

- **The answer.** In Catalog Explorer, version 2's Description: "Version 2 is not in use. The case review team found that it missed 5 returns with an empty deduction line that version 1 selected. champion is back on version 1."
- **Reason.** The reason goes on the version left, for the next person who opens it. Its three parts follow the deck's filled example (which version, what was seen, what was done). The evidence is the made-up message `missed-cases.md`: all 5 missed returns have an empty deduction line.
- **The reading's lines.** "You can include a text description for any model or model version in Unity Catalog." and "You write the reason on version 2, the version you left, so the next person who opens it knows why it is not in use." (§ Roll back to the last good version; deck slides 19 and 20)
- **What else the check accepts.** Any wording that says the new version is not in use (`not`, `n't`, `no longer` or `rolled back` in a sentence that names `version 2` or `v2`, with the number cell 3 printed), names the version back in use (`version 1` or `v1`) and holds the word `deduction`. It does not judge the rest. A reason that says the new version is in use, such as "Version 2 is in use now", gives `The reason does not say that version 2 is not in use. Step 5.` (added after the retest on main, 2026-12-05).

## 6. Optional: the measurement

- **A good answer.** "Recall on the returns with an empty deduction line, for version 1 and version 2 on the same test cases." The question names week 4's measures, so the learner picks recall (missed cases are false negatives) and the returns the message names. Not checked. The reading's line: "The first step before deploying the new model is to confirm that it performs at least as well as the current production model." (§ Promote version 2 by moving the champion alias)

## Debrief, what to listen for

1. `get_score` asks for the endpoint by its address, never a version; when the trainer changed the class's endpoint, the endpoint did the changing.
2. The next person who opens version 2 reads why it is not in use, and does not promote it again by mistake.
3. The alias moved on the learner's model, and the class's endpoint kept serving the trainer's version: an endpoint serves the version it was pointed at, and someone has to point it, as the trainer did.

## Where it ran

- **Not in Databricks.** No workspace call was made for this exercise (the run's limits). The run where it is taught is a trainer gap (the block's Trainer input).
- **On the author's computer, 2026-12-02 (UTC), with stand-ins:** the notebook's cells ran in a Jupyter kernel (nbclient), with a stand-in `mlflow` and a stand-in `databricks.sdk` that keep the registry and the endpoint in a file, and a stand-in `spark` with a small made-up table, so `supply.py` trained both models for real. The install cell was not run. Three starts: Monday's model and endpoint; nothing from Monday (cell 2 registered version 1 and made the endpoint); cell 6 run before the promotion finished (it moved champion, left the endpoint, and said to run it again). Each ended in `Done:` after the reason was written and the endpoint's update finished. A second run of cell 3 registered nothing.
- **After cold read 1, 2026-12-02 (UTC):** the text was changed (where the notebook is opened and pulled, what the learner changes, the prediction's accepted answer and reason, no reset needed, the spare endpoint, the update's time left to the trainer, outputs shown whole, Catalog Explorer's tree in words, shorter check lines). The three starts ran again by nbclient and each reached `Done:`. Reading count with one `Not yet:` round: 1,458, 1,471 and 1,487 words.
- **After cold read 2, 2026-12-02 (UTC):** the prediction's accepted answer and its reason moved after cell 5's run; the folded example reason no longer says the endpoint serves version 1 while it still changes; step 4 says why the rollback waits (an endpoint takes one change at a time); cell 3 registers through `promote.register_once` and says it need not be read; the compute menu, the deduction line and the catalog `course` are explained at first use; cell 6's busy line and the `Not yet:` lines are shown whole. The three starts ran again by nbclient and each reached `Done:`. Reading count: 1,469, 1,482 and 1,484 words with one `Not yet:` round; the early-rollback path with two rounds is 1,516.
- **`commands.sh`** printed `Not yet: 2 left.` on the start and `Done:` on `values.json`, on Python 3.10 and 3.12.
- **Changed for the class's endpoint, 2026-12-04:** cells 2 and 4 to 7 no longer make or change an endpoint; cell 5 reads `trainer-case-selection`. The runs above were of the earlier version, which pointed each learner's own endpoint.

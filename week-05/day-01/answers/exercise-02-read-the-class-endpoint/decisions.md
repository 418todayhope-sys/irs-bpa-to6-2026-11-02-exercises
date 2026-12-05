# Exercise 2: decisions

For the trainer. Exercise 2, "Read the class's endpoint: what it serves, its settings and its state (we do)", follows the worked example in which the trainer shows how the class's endpoint was made on the Serving page (the day's deck: the worked example before exercise 2, the exercise slide after it, and its debrief). Modelled on Microsoft Learning's exercise DS-07, "Manage a machine learning model using Azure Databricks" (https://microsoftlearning.github.io/mslearn-databricks/Instructions/Exercises/DS-07-Machine-learning-in-production.html): its serve step, read back instead of done, shape "Follow and confirm". The check is `check.py` in the exercise folder; cells 3 and 5 run it.

## Why the exercise reads the endpoint instead of making one

From week 5, the class shares one endpoint, `trainer-case-selection`, which the trainer runs (program owner, 2026-12-04: "the instructor will manage one databricks hosted service that all students will use", and the choice "Trainer demos, learners read"). Learners have Can Query on it: they may read it and send requests, not change it. So the trainer makes the endpoint as the worked example, and each learner reads every setting the trainer chose on the endpoint's page. This exercise used to be "Serve your champion version on an endpoint, and note its state until it is ready", in the folder `exercise-02-serve-your-champion`, in which each learner made an endpoint of their own.

## 1. Cell 1: the endpoint, the model and champion

- **The answer.** Cell 1 prints `The class's endpoint: trainer-case-selection`, `The trainer's model: course.trainer.case_selection_model` and `The alias champion names version 1`.
- **Reason.** The trainer's model is the course's week 4 model, registered by the same code as exercise 1's (`supply.py`), so it is the model the learner registered in exercise 1, in the trainer's schema. Cell 1 reads champion through the workspace's own client (`model_versions.get_by_alias`), so no install cell is needed.
- **Permissions it needs.** Learners (the group `training-students`) have USE SCHEMA on `course.trainer` and EXECUTE on the model, granted 2026-12-04, for this cell.

## 2. Cell 2: what the endpoint's page shows

- **The answer.** `state = "Ready"`, `served_model = "course.trainer.case_selection_model"`, `served_version = "1"`, `size = "Small"`, `scale_to_zero = "yes"`, `serves_champion = "yes"`.
- **Reason.** "The steps on the Databricks page are: click Serving in the sidebar, click Create serving endpoint, give the endpoint a name, select the model and the version, select the size of the compute, and say if the endpoint scales to zero." (the day's curated file, § 3, Serve one version on an endpoint) Each setting the trainer selects there is one value the learner reads back.
- **What else the check accepts.** Any case, quotes, spaces or a full stop around a value; `Not Ready` or `not_ready` for the state; `Version 1` or `1` for the version; `yes`, `on` or `true` for scale to zero and for `serves_champion` (and `no`, `off`, `false`). `serves_champion` is checked against the endpoint as it is: if the trainer has moved champion without moving the endpoint, the answer is `no`.

## 3. Cell 3: the workspace's own record

- **The answer.** `trainer-case-selection: READY, update NOT_UPDATING. Serves course.trainer.case_selection_model version 1, size Small, scale to zero on.`
- **Reason.** The workspace's state has two parts: `ready` (NOT_READY, then READY) and `config_update` (IN_PROGRESS while a change is being made, then NOT_UPDATING). "After you click Create, the page shows the endpoint's state as Not Ready." (the day's curated file, § 3)

## 4. Cell 4: what moving the alias changes

- **The answer.** "Version 1: the endpoint serves the version it was pointed at, and moving the alias does not point it at version 2."
- **Reason.** "In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at." (the day's curated file, § 2, Name the version in use with an alias)
- **What the check accepts.** A sentence that holds the number the endpoint serves now (1) and a reason word (because, since, point, still, stay, alias, touch, unchanged, not move, not change). It fails a sentence that says the endpoint serves version 2, such as "It serves version 2, not 1, because champion moved.", and a bare "1" (both passed before the retest of 2026-12-05). It does not judge whether the reason is right, so the trainer asks for it in the debrief.
- **The text cell.** Not checked. It asks "Which application in your work would ask such an endpoint, and when?", the third question after the exercise. A good answer names an application and a moment, such as: "The case workbench's case page asks it when an examiner opens a case, for the score of that one return."

## 5. Optional: a batch run once a night

- **A good answer.** "A batch run once a night scores only the returns it had last night, so a return that came in today has no score when the examiner opens its case." The reading's line: "Users do not get the most up-to-date predictions." (the day's curated file, § 3) Not checked.

## Trainer gaps

1. The labels on the endpoint's page: the state near the top, then **Active configuration** with Entity, Version, Name, State, Compute and Traffic, as a tester saw it on 2026-12-04/05. The page has no scale-to-zero line; Compute shows `CPU (4 GB/worker), Small 0-4 concurrency`, and the 0 in `0-4` means scale to zero is on. Step 2 says so (it said **Served entities**, the create form's name, before).
2. Cell 1 as a learner: run on 2026-12-04 as an administrator only. If it stops with a permission message for a learner, the grants in § 1 are the place to look.

## Where it ran

- **In the course's Databricks workspace, 2026-12-04 (UTC),** as an administrator's account, against `trainer-case-selection`, as one-time jobs on serverless compute from copies of the two notebooks in the repository's layout (`/Users/<trainer>/to6-verify-shared/week-05/day-01/`):
  - The learner notebook as given: cell 1 printed the endpoint, the model and `The alias champion names version 1`; cell 3 printed `trainer-case-selection: READY, update NOT_UPDATING. Serves course.trainer.case_selection_model version 1, size Small, scale to zero on.`; cell 5 printed `Not yet: 7 left.` with the six cell 2 lines and the cell 4 line.
  - The answer notebook, run from its own folder: cell 1 found `check.py` in the exercise's folder; cell 5 printed `Done: trainer-case-selection serves course.trainer.case_selection_model version 1, size Small, scale to zero on; moving champion does not change it.`
- **The check, offline, 2026-12-04:** loose forms (`ready.`, ` small `, `On`, `'yes'`) pass; a wrong version, `serves_champion` `no`, a cell 4 sentence without the number 1, and `Ready` typed while the endpoint is not ready each give `Not yet: 1 left.`; with champion moved to 2 and the endpoint left on 1, `serves_champion` `no` passes.
- **On the author's computer, 2026-12-04:** `commands.sh` printed `Not yet: 7 left.` on the starting values and the `Done:` line on `values.json`.

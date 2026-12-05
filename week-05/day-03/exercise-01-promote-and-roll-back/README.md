# Exercise 1: Register a new version, move the champion alias to it, then roll back to version 1 and record why (we do)

**Goal:** After this exercise, you can promote a new version by moving the alias champion, roll back to the last good version, and record why.

**Scenario:** A retrained model is ready. You put it in use on your own model. Then a message says that it misses cases that version 1 caught. You put version 1 back and write down why. The class's endpoint, `trainer-case-selection`, is run by the trainer: you read which version it serves, and you change nothing on it.

**Where you work:** this notebook, `week-05/day-03/exercise-01-promote-and-roll-back/exercise.ipynb`, then Catalog Explorer, both in Databricks. The notebook is in the course's Git folder, your copy of the course's files in Databricks. To get today's files, click the branch name beside the notebook's name. Then click **Pull**.

**Done when:** On your model, version 1 has champion and the new version holds your reason, and cell 5 has read which version the class's endpoint serves. The new version is the number cell 3 prints: 2, or higher if your model already had more versions.

Cell 7 prints `Done:` when these are true and cell 5 holds the right prediction.

**What you change:** two values only: your schema in cell 1 and your prediction in cell 5. You change no endpoint: only the trainer changes the class's endpoint.

**The day's reading:** today's text on the week page.

**What you have:**

- `missed-cases.md`: a message from the case review team, the examiners who check selected returns. The course made it up.
- The class's endpoint, `trainer-case-selection`: one endpoint that the trainer runs and every learner calls. It serves `course.trainer.case_selection_model`, the trainer's copy of the course's model. You may read its state; you cannot change it. In the worked example, the trainer promoted it to a new version and rolled it back.

**Start from:** this notebook, pulled today, attached to compute, the machine that runs the cells. At the top of the notebook, open the compute menu. Select the compute that the trainer names. Cell 2 supplies your model and the retrained model if missing. You need no earlier exercise.

**To start again:** you need no reset. Cell 6 puts version 1 back at any time.

### Before step 1. Pull today's files

Why: the course changes its exercises between days, and only a pull brings the current version into your copy.

1. In your Git folder of the course, click the branch name beside the notebook's name.
2. Click **Pull**. Then close the dialog.

You should see the folder `exercise-01-promote-and-roll-back` under `week-05/day-03`, and this notebook, `exercise.ipynb`, in it. If the folder has another name, your copy is out of date: pull again, or ask the trainer.

### Step 1. Install, then find your model

1. Run the install cell.
2. Run the restart cell.
3. In cell 1, type your schema in place of `learner_NN`. Your schema is your part of `course`, the course catalog, such as `learner_07`. The trainer gives you its number.
4. Run cell 1.
5. Run cell 2. It can take two minutes.

You should see:

```text
Version to roll back to: 1
The class's endpoint, trainer-case-selection, serves version 1 of course.trainer.case_selection_model. It is not changing.
```

If the trainer is still changing the class's endpoint, the second line ends `It is changing to version 2.` instead. That is fine.

If the notebook loses its compute, run these again, in order:

- the install cell
- the restart cell
- cells 1, 2, 3 and 5

Do not run cell 4 again. A cell's number is its `# N.` comment, not the gray number.

These are expected, and need nothing from you:

- the install cell: a red line `Note: you may need to restart the kernel to use updated packages.` and an orange box `Core Python package version(s) changed`. The restart cell is the restart.
- cells 2 and 3: lines about MLflow Tracing, `WARNING` lines about resolving tags, progress bars, and in cell 3 `WARNING ... has no artifacts at artifact path 'model', registering model based on models:/m-... instead`.

Notebook install cell:

```python
%pip install --quiet mlflow scikit-learn
```

Notebook cell after it:

```python
# Restart Python after the install. You do not need to change this cell.
dbutils.library.restartPython()
```

Notebook cell 1:

```python
# 1. Your schema in the course catalog. Type yours in place of learner_NN.
schema = "learner_NN"

import os, sys
sys.path.insert(0, os.getcwd())
assert schema != "learner_NN", "Type your schema."
```

Notebook cell 2:

```python
# 2. The start. You do not need to change this cell. It runs supply.py.
import supply

user = spark.sql("SELECT current_user()").first()[0]
given = supply.supply(spark, schema, f"/Users/{user}/week-05-course-model")
model_name = given["model"]
print("Version to roll back to:", given["last_good"])
print(given["endpoint_line"])
```

### Step 2. Register the retrained model as a new version

> Your second registration becomes version 2. (the day's reading)

1. Run cell 3.

You should see `Registered version 2 of course.learner_07.case_selection_model`, with your schema. If your model already had more versions, the number is higher, such as `Registered version 8`. That number is your new version: use it wherever this exercise says version 2. A second run shows the same line and registers nothing new.

Notebook cell 3:

```python
# 3. Register the retrained model as a new version. You do not need to read this code.
import promote
client, new_version = promote.register_once(model_name, given["run_id"])
print("Registered version", new_version, "of", model_name)
```

### Step 3. Promote: move champion to the new version

> In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at. (Monday's reading)

1. Run cell 4. You should see `champion names version 2 of course.learner_07.case_selection_model.`, with your new version's number and your schema.
2. Predict: does the class's endpoint serve your new version now? In cell 5, type `yes` or `no` between the quotes.
3. Run cell 5.

Notebook cell 4:

```python
# 4. Promote: move champion to the new version, on your model. Run it once.
version = new_version

client.set_registered_model_alias(model_name, "champion", version)
print(promote.alias_line(client, model_name))
```

Notebook cell 5:

```python
# 5. The class's endpoint now. Before the first run, type your prediction: yes or no.
i_expect = ""

endpoint_now = promote.served(given["endpoint"])  # read only: no endpoint changes
print(endpoint_now)
```

You should see `The class's endpoint, trainer-case-selection, serves version 1 of course.trainer.case_selection_model. It is not changing.`

Cell 7 reads your prediction. It accepts only `no`. The reason: an alias is a label inside one registered model, and moving it points no endpoint at anything. The class's endpoint serves the trainer's model, at the version the trainer pointed it at. Even an endpoint that serves your own model would keep its version until someone points it at another one, as the trainer did in the worked example.

If you run cell 5 while the trainer changes the class's endpoint, you see `It is changing to version 2.` The day's reading says why the old version still answers then:

> Databricks says that its serving product "executes a zero-downtime update by keeping the existing configuration running until the new one is ready". So check which version the endpoint serves before you trust a score from version 2. (the day's reading)

If you typed `yes`, change it to `no`. Then run cell 5 again.

### Step 4. Read the message, then roll back to version 1

1. In the file list of the Git folder, click `missed-cases.md`. You should see 5 returns that the new version missed. Each has an empty deduction line, the line of the filed return for deductions.
2. Run cell 6. You should see `champion names version 1 of course.learner_07.case_selection_model.`, with your schema.

On your model, the rollback is done at once: an alias moves in one step. The trainer's rollback of the class's endpoint, in the worked example, took minutes, because the endpoint had to start the old version again.

Notebook cell 6:

```python
# 6. Roll back: the same code as cell 4, with version 1.
version = given["last_good"]

client.set_registered_model_alias(model_name, "champion", version)
print(promote.alias_line(client, model_name))
```

### Step 5. Write why on the new version

> You write the reason on version 2, the version you left, so the next person who opens it knows why it is not in use. (the day's reading)

Your reason says three things:

| It says | Why |
|---|---|
| The new version is not in use. | The next reader sees that you left it. Cell 7 looks for `not` in a sentence that names your new version. |
| Which returns it missed, and what they share. | The evidence. Cell 7 looks for `deduction`. |
| Which version is in use now. | Cell 7 looks for `version 1`. |

<details><summary>Stuck? One way to say it</summary>

Version 2 is not in use. It missed 5 returns with an empty deduction line that version 1 selected. champion is back on version 1.

Put your new version's number in place of 2.

</details>

1. In the left sidebar, click **Catalog**. Catalog Explorer opens, with a tree at the left.
2. In the tree, open `course`.
3. Open your schema.
4. Under **Models**, click `case_selection_model`. Its page lists its versions.
5. Click your new version, the number cell 3 printed. The reason goes on that version, not on version 2 unless cell 3 printed 2.
6. Click **Add description**. If the version already has a description, click the pencil icon beside it.
7. Type your reason.
8. Click **Save**.

You should see your reason under **Description**. To see the alias, click `case_selection_model` in the tree. On its page, champion is in the row of version 1.

### Step 6. Check

1. Run cell 7.

You should see `Done: champion names version 1, version 2 holds your reason, and you read which version the class's endpoint serves.`, with your new version's number. Else it shows what you must still do, such as:

```text
Not yet: 2 left.
- champion names version 2, not version 1. Run cell 6. Step 4.
- Version 2 has no reason yet. Write it on version 2, the number cell 3 printed. Step 5.
```

Notebook cell 7:

```python
# 7. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### Finished early?

Optional: cell 7 does not check it.

> The first step before deploying the new model is to confirm that it performs at least as well as the current production model. (the day's reading)

1. In cell 8, write one sentence: which week 4 measure (precision or recall), counted on which returns, would show the missed cases before the promotion?
2. Run cell 8.

Notebook cell 8:

```python
# 8. Optional: one sentence on the measure that would show the missed cases.
measurement = ""

print(measurement or "Write your sentence between the quotes.")
```

### Afterwards, together

1. In the worked example, the class's endpoint changed version. Why did `get_score` need no change?
2. Why write the reason on the new version and not only tell your team?
3. You moved champion on your model. Why did the class's endpoint not serve your new version, and what would have to happen for an endpoint to serve it?

The answer, after you try: [`answers/exercise-01-promote-and-roll-back`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-03/answers/exercise-01-promote-and-roll-back).

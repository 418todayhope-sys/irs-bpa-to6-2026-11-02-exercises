# Exercise 2: Serve your champion version on an endpoint, and note its state until it is ready (we do)

**Goal:** After this exercise, you can create a small serving endpoint for one registered version and read its state until it is ready.

**Scenario:** An examiner has one return open on the case page and needs its score now. You put the version in use on a serving endpoint: a web address that answers each request with a score, at any hour.

**(we do):** you do the steps that the trainer just showed, on your own model.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-01/exercise-02-serve-your-champion/exercise.ipynb`, in your Git folder of the course in Databricks. You type in cell 1, cell 3 and the text cell under cell 4, and in cell 6 if you do the optional part. Step 3 alone is on the workspace's **Serving** page, because an endpoint is created there. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need. If a cell shows Genie Code's **Quick Fix** with **Accept & Run**, click **Reject**. In testing it rewrote a typed model name to a placeholder and a typed version to the answer.

**Done when:** cell 5 prints `Done:`. It prints it when cell 3 holds the version number that champion names, and your endpoint serves that version, at size Small with scale to zero on, and is ready.

**Cells:** a cell's number is the `# N.` comment on its first line, not the gray number that Databricks shows.

**The day's reading:** today's text on the week page, which the trainer taught from.

**Optional part:** Finished early? Cell 6 asks one more question.

**What you need to know first:**

- A registered model is a model kept in Unity Catalog, the workspace's catalog of tables and models. Each time a model is registered, it gets the next version number: 1, then 2, and so on.
- An alias is a name for one version. The alias champion names the version in use.
- An endpoint runs one version on compute, the computers that Databricks starts for it. Its state is Not Ready while Databricks makes it, then Ready.
- Size Small means that the endpoint answers up to 4 requests at the same time. Scale to zero means that it stops its compute while no request comes. The next request then waits while the compute starts again.

**What you have:**

- Your schema, `course.learner_NN`: your own part of the course catalog. NN is your number, which the trainer gives you.
- `supply.py` and `check.py`, given code beside this notebook. Cell 2 runs `supply.py`. Cell 5 runs `check.py`.
- A spare endpoint that the trainer started before class. The trainer gives you its name if yours does not become ready.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. Cell 2 makes sure that your model, `course.learner_NN.case_selection_model`, has a version with the alias champion. If no version has it, cell 2 registers the course's model (the model week 4 trained) and gives it champion, so no earlier exercise is needed. To start again, copy cells 1, 3 and 6 from their code blocks in this exercise's `README.md`, and delete your endpoint as "If a setting is wrong" shows.

### Before step 1. Pull today's files

Why: the course changes its exercises between days, and only a pull brings the current version into your copy.

1. In your Git folder of the course, click the branch name beside the notebook's name.
2. Click **Pull**. Then close the dialog.

You should see the folder `exercise-02-serve-your-champion` under `week-05/day-01`, and this notebook, `exercise.ipynb`, in it. If the folder has another name, your copy is out of date: pull again, or ask the trainer.

### Step 1. Install, then find your model and your endpoint's name

Why: cell 2 needs two libraries, code that others wrote. Cell 2 gives you the names that the later steps use.

1. Run the install cell, `%pip install --quiet mlflow scikit-learn`. MLflow registers models, and scikit-learn fits them. The cell can print a red `ERROR` about dependency conflicts, a red line `Note: you may need to restart the kernel`, or an orange box, **Core Python package version(s) changed**. They change nothing you need: close the box and go on.
2. Run the restart cell after it. The restart starts Python again, so that it uses the new libraries.
3. In cell 1, type your schema in place of `learner_NN`, such as `learner_07`.
4. Run cell 1.
5. Run cell 2. It can take a minute. The first time, it prints some lines about the model it registers before its own lines.

You should see these three lines at the end of cell 2's output:

1. `Your model: course.learner_07.case_selection_model`, with your number.
2. `The alias champion names version 1`, or another number if your model has more versions.
3. `Name your endpoint: learner-07-case-selection`.

If you attach the notebook again later, do items 1 to 5 again, then run cell 3 again: the restart clears its number. Your endpoint stays. Your notes in cell 4 start again.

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
sys.path.insert(0, os.getcwd())  # the folder of this notebook, which holds supply.py and check.py
assert schema.strip() and schema.strip().lower() != "learner_nn", "Type your own schema, such as learner_07, in place of learner_NN."
print("Your schema:", f"course.{schema}")
```

Notebook cell 2:

```python
# 2. Your model and the version champion names. You do not need to change this cell. It runs supply.py.
# Its code is in the notebook.
```

### Step 2. Say which version your endpoint will serve

Why: the Serving page's form asks for a version number, not the alias. Cell 5 compares the number in cell 3 with your endpoint. The day's reading gives the reason:

> In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at.

1. In cell 3, type that number between the quotes, as cell 2 printed it.
2. Run cell 3.

You should see `You will serve version 1.`, or the number cell 2 printed.

Notebook cell 3:

```python
# 3. The version your endpoint will serve: the number the alias champion names, as cell 2 printed it.
version_to_serve = ""

print(f"You will serve version {version_to_serve}." if version_to_serve else "Type the version number between the quotes.")
```

### Step 3. Create the endpoint on the Serving page

Why: an endpoint is created on the Serving page, whose form shows each setting by name.

1. In the workspace's left sidebar, click **Serving**.
2. Click **Create serving endpoint**.
3. In **Name**, type the name cell 2 printed, such as `learner-07-case-selection`. Cell 5 finds your endpoint by this name.
4. Click the **Entity** box. **Entity** is where you choose what the endpoint serves.
5. In the dialog that opens, **Select served entity**, select **My models** under **Source**.
6. Type `case_selection_model` in the search box, and select `course.learner_NN.case_selection_model` with your number. Click **Confirm**.
7. Back on the form, in the **Version** box beside **Entity**, select the number you typed in cell 3. The endpoint serves the version you select. It does not follow the alias by itself.
8. Under **Compute scale-out**, the form starts on **Custom**. Change it to **Small**; the list holds Small, Medium, Large and Custom. Up to 4 requests at the same time is enough for you.
9. Select **Scale to zero**.
10. Leave every other setting as the page gives it.
11. Click **Create**.

You should see your endpoint's page, with its state **Not Ready**.

The day's reading on scale to zero:

> The class uses scale to zero because a class endpoint is asked a few times in a day.

> Scale to zero is not recommended for production endpoints, as capacity is not guaranteed when scaled to zero.

If **Create** shows a message about a permission, tell the trainer. Then go to "If your endpoint does not become ready", after cell 5.

### Step 4. Note its state until it is ready

Why: an endpoint takes minutes to become ready. Cell 4 keeps one line, with the time, for each reading of its state, so you see how long it took. The Serving page shows only the state now.

1. Run cell 4. It adds a line: the time in UTC, not your local time, then the state. You should see `NOT_READY, update IN_PROGRESS`. After `update`, `IN_PROGRESS` means Databricks is still making the endpoint; `NOT_UPDATING` means it is done. Red wavy lines under `endpoint.state.ready.value` or `config_update.value` in cell 4 are the editor's hints about types: they change nothing.
2. While you wait, write in the text cell under cell 4: Which application in your work would ask such an endpoint, and when? Cell 5 does not check it.
3. Run cell 4 again every two or three minutes. You should see one more line each time.
4. Stop when the last line shows `READY, update NOT_UPDATING`. In the course's test runs, this took about 8 minutes.

Notebook cell 4:

```python
# 4. Your endpoint's state now. Run this cell again every two or three minutes, until it shows READY.
# Its code is in the notebook.
```

Notebook text cell, under cell 4: Which application in your work would ask such an endpoint, and when?

### Step 5. Check

Why: cell 5 reads your endpoint from the workspace and compares it with cell 3, so you know that every setting is right.

1. Run cell 5. It prints `Done:`, or `Not yet:` with the number of things left. Under `Not yet:`, each line names one thing and the step or section that fixes it.
2. If it says that the endpoint is not ready yet, or that it is updating, wait a few minutes.
3. Run cell 4 again.
4. Run cell 5 again.

You should see a line that starts with `Done:` and names your endpoint, your model and the version it serves.

Notebook cell 5:

```python
# 5. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If your endpoint does not become ready

Do this if one of these is true: cell 4 still shows `NOT_READY` 15 minutes after you clicked **Create**; cell 4 shows `UPDATE_FAILED`; or **Create** showed a permission message.

1. Tell the trainer.
2. Write down the name of the spare endpoint that the trainer gives you. The spare endpoint serves the same course model, and you send your requests to it in the next exercise.
3. Go on to the section "Afterwards, together", at the end of this exercise. Cell 5 checks only your own endpoint, so it still prints `Not yet:`.

### If a setting is wrong

If cell 5 says to type the version number in cell 3, the wrong setting is in cell 3, not on the endpoint. Type the number that cell 2 printed for champion in cell 3. Run cell 3. Run cell 5.

If cell 5 says that your endpoint serves another model or version, or that its size or scale to zero is wrong, do the steps below. You cannot fix the endpoint in place in this exercise: you delete it and create it again.

1. On the **Serving** page, click your endpoint's name.
2. On your endpoint's page, open the menu at the top right (the three dots).
3. Click **Delete**.
4. Confirm the delete.
5. Do step 3 again, with the setting that cell 5 named.
6. Run cell 4 again until it shows `READY`.

### Finished early?

Optional: cell 5 does not check it.

The day's reading quotes lecture notes on the batch pattern:

> Batch prediction means that you train the models offline, dump the results into a database, then run the rest of the application normally.

1. In cell 6, write one sentence: why would a batch run once a night not do for an examiner working a case?
2. Run cell 6.

Notebook cell 6:

```python
# 6. Optional: one sentence on a batch run once a night.
batch_once_a_night = ""

print(batch_once_a_night or "Write your sentence between the quotes.")
```

### Afterwards, together

1. Why does a request to an endpoint that has scaled to zero wait?
2. Why is scale to zero fine here, not in production?
3. Which application in your work would ask such an endpoint, and when?

The answer, after you try: [`answers/exercise-02-serve-your-champion`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-02-serve-your-champion).

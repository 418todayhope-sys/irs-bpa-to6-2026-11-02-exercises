# Exercise 2: Read the class's endpoint: what it serves, its settings and its state (we do)

**Goal:** After this exercise, you can read a serving endpoint's page and say which registered version it serves, at what size, whether it scales to zero, and whether it is ready.

**Scenario:** An examiner has one return open on the case page and needs its score now. The class has one serving endpoint for that, `trainer-case-selection`: a web address that answers each request with a score, at any hour. The trainer made it and runs it. Before Tuesday's code sends requests to it, you check what it serves.

**(we do):** you read, on the class's endpoint, what the trainer just showed when they made it.

**AI tool:** none.

**Where you work:** this notebook, `week-05/day-01/exercise-02-read-the-class-endpoint/exercise.ipynb`, in your Git folder of the course in Databricks, and the endpoint's page on the workspace's **Serving** page. You type in cell 2, cell 4 and the text cell under cell 4, and in cell 6 if you do the optional part. You only read the endpoint: you cannot change it, and you do not need to. Close each tip, environment version question or Genie Code offer that Databricks shows. They change nothing you need. If a cell shows Genie Code's **Quick Fix** with **Accept & Run**, click **Reject**. It can rewrite what you typed.

**Done when:** cell 5 prints `Done:`. It prints it when cell 2 holds what the endpoint's page shows (its state, the model and version it serves, its size, scale to zero, and whether that version is the one champion names), and cell 4 names the version the endpoint serves after the alias moves, and why.

**Cells:** a cell's number is the `# N.` comment on its first line, not the gray number that Databricks shows.

**The day's reading:** today's text on the week page, which the trainer taught from.

**Optional part:** Finished early? Cell 6 asks one more question.

**What you need to know first:**

- A registered model is a model kept in Unity Catalog, the workspace's catalog of tables and models. Each time a model is registered, it gets the next version number: 1, then 2, and so on.
- An alias is a name for one version. The alias champion names the version in use.
- An endpoint runs one version on compute, the computers that Databricks starts for it. Its state is Not Ready while Databricks makes it, then Ready.
- Size Small means that the endpoint answers up to 4 requests at the same time. Scale to zero means that it stops its compute while no request comes. The next request then waits while the compute starts again.
- The class shares one endpoint, `trainer-case-selection`. It serves the trainer's registered model, `course.trainer.case_selection_model`: the course's week 4 model, the same model as yours from exercise 1. You may read the endpoint and send requests to it. Only the trainer changes it.

**What you have:**

- `check.py`, given code beside this notebook. Cells 3 and 5 run it.
- The class's endpoint, `trainer-case-selection`, which the trainer started before class.

**Start from:** this notebook, pulled today, as the course gives it, attached to the compute the trainer names. No earlier exercise is needed. To start again, copy cells 2, 4 and 6 from their code blocks in this exercise's `README.md`.

### Before step 1. Pull today's files

Why: the course changes its exercises between days, and only a pull brings the current version into your copy.

1. In your Git folder of the course, click the branch name beside the notebook's name.
2. Click **Pull**. Then close the dialog.

You should see the folder `exercise-02-read-the-class-endpoint` under `week-05/day-01`, and this notebook, `exercise.ipynb`, in it. If the folder has another name, your copy is out of date: pull again, or ask the trainer.

### Step 1. Find the endpoint and the version champion names

Why: cell 1 names the class's endpoint and the trainer's model, and reads which version the alias champion names. The later steps compare the endpoint with that number.

1. Run cell 1.

You should see three lines:

1. `The class's endpoint: trainer-case-selection`.
2. `The trainer's model: course.trainer.case_selection_model`.
3. `The alias champion names version 1`, or another number if the trainer has moved it.

If cell 1 stops with a message about a permission, tell the trainer.

Notebook cell 1:

```python
# 1. The class's endpoint and the trainer's model. You do not need to change this cell.
ENDPOINT = "trainer-case-selection"            # the one endpoint the class calls; the trainer runs it
MODEL = "course.trainer.case_selection_model"  # the trainer's registered model: the course's week 4 model

import os, sys
folder = os.getcwd()  # this notebook's folder; the answer's copy uses the exercise's folder
if not os.path.exists(os.path.join(folder, "check.py")):
    folder = os.path.join(folder, "..", "..", "exercise-02-read-the-class-endpoint")
sys.path.insert(0, folder)  # for cells 3 and 5
from databricks.sdk import WorkspaceClient

champion = str(WorkspaceClient().model_versions.get_by_alias(MODEL, "champion").version)
print("The class's endpoint:", ENDPOINT)
print("The trainer's model:", MODEL)
print("The alias champion names version", champion)
```

### Step 2. Read the endpoint's page

Why: the endpoint's page shows each of its settings by name. This is where you look when you need to know what an endpoint serves.

1. In the workspace's left sidebar, click **Serving**.
2. Click `trainer-case-selection`. You should see its page.
3. Near the top, read its state: **Ready** or **Not Ready**.
4. Under **Active configuration**, read the model it serves (**Entity**), its version (**Version**) and its size: the word Small, Medium or Large under **Compute**, as in `Small 0-4 concurrency`. The page has no line for scale to zero: a concurrency that starts at 0, as in `0-4`, means that scale to zero is on.
5. In cell 2, type each value between the quotes, as the page shows it.
6. For `serves_champion`, type `yes` if the version it serves is the number cell 1 printed for champion, or `no`.
7. Run cell 2.

You should see your six values on one line each. The page shows the endpoint as the trainer set it: you cannot change a setting there.

Notebook cell 2:

```python
# 2. What the endpoint's page shows. Type each value between the quotes, as the page shows it.
state = ""            # step 2: Ready or Not Ready
served_model = ""     # step 2: the model it serves, with its three parts: catalog.schema.model
served_version = ""   # step 2: the version number it serves
size = ""             # step 2: Small, Medium or Large
scale_to_zero = ""    # step 2: yes or no
serves_champion = ""  # step 2: yes or no: is it the version cell 1 printed for champion?

for name in ["state", "served_model", "served_version", "size", "scale_to_zero", "serves_champion"]:
    print(f"{name}: {globals()[name].strip() or '(empty)'}")
```

### Step 3. Compare with the workspace's own record

Why: cell 3 asks the workspace for the same endpoint, so you see the page and the record agree, in the names that code uses.

1. Run cell 3.

You should see one line such as `trainer-case-selection: READY, update NOT_UPDATING. Serves course.trainer.case_selection_model version 1, size Small, scale to zero on.` Compare it with your cell 2. `NOT_UPDATING` means that no change to the endpoint is in progress.

Notebook cell 3:

```python
# 3. The endpoint as the workspace holds it. You do not need to change this cell. It runs check.py.
import check

found = check.endpoint_facts(ENDPOINT)
print(check.describe(ENDPOINT, found))
```

### Step 4. Say what moving the alias changes

Why: the alias and the endpoint answer two different questions. The day's reading gives the reason:

> In this training's reading, the alias names the version that code loads, and the endpoint serves the version it was pointed at.

1. In cell 4, write one sentence. There are two aliases named champion: yours, on your model, and the trainer's, on the model this endpoint serves. On Wednesday the trainer moves the trainer's champion to version 2, then points the endpoint at it. Between the two moves, which version does the endpoint serve, and why?
2. Run cell 4.
3. In the text cell under cell 4, write one or two sentences: which application in your work would ask such an endpoint, and when? Cell 5 does not check it.

You should see your sentence.

Notebook cell 4:

```python
# 4. Your sentence: champion moves to version 2, and the endpoint is not touched. Which version does it serve, and why?
after_the_move = ""

print(after_the_move.strip() or "Write your sentence between the quotes.")
```

Notebook text cell, under cell 4: Which application in your work would ask such an endpoint, and when?

### Step 5. Check

Why: cell 5 reads the endpoint from the workspace again and compares it with what you typed, so you know that you read each setting right.

1. Run cell 5. It prints `Done:`, or `Not yet:` with the number of things left. Under `Not yet:`, each line names one thing and the step that fixes it.
2. Do that step again, then run cell 5 again.

You should see a line that starts with `Done:` and names the endpoint, the model and the version it serves.

Notebook cell 5:

```python
# 5. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If the endpoint is not ready

Do this if the endpoint's page, or cell 3, shows **Not Ready**, or if cell 3 shows `UPDATE_FAILED`.

1. Tell the trainer.
2. Type what the page shows in cell 2 anyway, `Not Ready` too: cell 5 compares your values with the endpoint as it is now.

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

print(batch_once_a_night.strip() or "Write your sentence between the quotes.")
```

### Afterwards, together

1. Why does a request to an endpoint that has scaled to zero wait?
2. Why is scale to zero fine here, not in production?
3. Which application in your work would ask such an endpoint, and when?

The answer, after you try: [`answers/exercise-02-read-the-class-endpoint`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-02-read-the-class-endpoint).

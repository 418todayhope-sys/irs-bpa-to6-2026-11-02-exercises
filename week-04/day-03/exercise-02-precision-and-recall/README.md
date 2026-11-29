# Exercise 2: Count both candidates' matrices at 0.5, then compute precision and recall by hand (we do)

**Goal:** After this exercise, you can compute precision and recall from a confusion matrix, and compare two candidates by them.

**Scenario:** Tuesday left one number for each candidate, its accuracy. The examination group asks two more questions. Of the returns a candidate selects, how many need an examination? Of the returns that need one, how many does it select?

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-03/exercise-02-precision-and-recall/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 2.`, `# 4.`, `# 5.` and `# 6.`. Cell 7 checks what you typed.

**Done when:** cell 7 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Work out the baseline's recall by hand, in cell 8.

**What you need to know first:** Precision answers "of the returns the model selected, what share are non-compliant?" Recall answers "of the returns that are non-compliant, what share did the model select?" A non-compliant return is a return with the label `yes`.

**What you have:**

- `course.returns.model_train` and `course.returns.model_valid` in Unity Catalog. The course made up every row.
- Cell 1, which fits Tuesday's two candidates again, so you can go on even if you missed Tuesday.
- `check.py`, given code that cell 7 runs.

**Start from:** this notebook as the course gives it, attached to the compute the trainer names. To start again, copy each cell that you changed from its code block in this exercise's `README.md`.

### Step 1. Fit the two candidates

Why: a score comes from a fitted model. To fit a model is to train it.

Run cell 1. It takes some seconds. You should see `Fitted 2 candidates on 400 training returns. Scored 250 validation returns.` The 400 are the training returns that have a label.

Notebook cell 1:

```python
# 1. Read the two sets and fit Tuesday's two candidates again. You do not need to read or change this cell.
# Its code is in the notebook: Tuesday's fit, repeated.
```

### Step 2. Predict how many the logistic regression finds

Why: a guess that you write first shows what you expected.

Of the 200 examined validation returns, 40 have the label `yes`. Guess how many of the 40 the logistic regression selects at 0.5. In cell 2, replace `None` with a whole number from 0 to 40. The check accepts each such number. Run cell 2. You should see your guess printed.

Notebook cell 2:

```python
# 2. Your guess: how many of the 40 non-compliant returns the logistic regression selects at 0.5.
prediction = None
print("Your prediction:", prediction, "of 40")
```

### Step 3. Count each candidate's matrix

Why: precision and recall are read from the four cells.

Run cell 3. It counts each candidate's four cells at 0.5 on the 200 examined returns, in the course's layout: label `no` in the first row, the selected returns in the second column.

You should see two matrices. Logistic regression: 157 and 3, then 6 and 34. Decision tree: 148 and 12, then 9 and 31.

Notebook cell 3:

```python
# 3. Count each candidate's four cells at 0.5. You do not need to change this cell.
# Its code is in the notebook.
```

### Step 4. Compute the logistic regression's precision and recall

Why: the second column is every return the model selected. The second row is every non-compliant return.

In cell 4, type three counts from the logistic regression's matrix.

| Value | Type this | Where it is | Why |
|---|---|---|---|
| `lr_tp` | `34` | row `label yes`, column `selected` | Selected, and the tax changed. |
| `lr_fp` | `3` | row `label no`, column `selected` | Selected, with no change: "precision = TP divided by (TP + FP)". |
| `lr_fn` | `6` | row `label yes`, column `not selected` | Non-compliant, not selected: "recall = TP divided by (TP + FN)". |

Run cell 4. It divides for you. You should see `Precision: 34 of 37 selected returns = 0.919` and `Recall: 34 of 40 non-compliant returns = 0.850`.

Notebook cell 4:

```python
# 4. The logistic regression: type three counts from its matrix.
lr_tp = 0    # true positives
lr_fp = 0    # false positives
lr_fn = 0    # false negatives
if lr_tp:
    print(f"Precision: {lr_tp} of {lr_tp + lr_fp} selected returns = {lr_tp / (lr_tp + lr_fp):.3f}")
    print(f"Recall: {lr_tp} of {lr_tp + lr_fn} non-compliant returns = {lr_tp / (lr_tp + lr_fn):.3f}")
else:
    print("Type the three counts, then run this cell again.")
```

### Step 5. Compute the decision tree's precision and recall

Why: two candidates are compared on the same measures, at the same threshold.

In cell 5, type the same three counts from the decision tree's matrix, each from the same place. Run cell 5. You should see `Precision: 31 of 43 selected returns = 0.721` and `Recall: 31 of 40 non-compliant returns = 0.775`.

Notebook cell 5:

```python
# 5. The decision tree: type three counts from its matrix.
tree_tp = 0    # true positives
tree_fp = 0    # false positives
tree_fn = 0    # false negatives
if tree_tp:
    print(f"Precision: {tree_tp} of {tree_tp + tree_fp} selected returns = {tree_tp / (tree_tp + tree_fp):.3f}")
    print(f"Recall: {tree_tp} of {tree_tp + tree_fn} non-compliant returns = {tree_tp / (tree_tp + tree_fn):.3f}")
else:
    print("Type the three counts, then run this cell again.")
```

### Step 6. Choose a candidate

Why: the next exercise sets a threshold for one candidate.

Compare the two precision lines. Compare the two recall lines. The logistic regression is higher on both: 0.919 against 0.721, and 0.850 against 0.775.

In cell 6, type the name of the candidate that is higher on both measures: `logistic regression` or `decision tree`. Capital letters do not matter. Run cell 6. You should see your choice printed.

Notebook cell 6:

```python
# 6. The candidate that is higher on precision and on recall at 0.5.
chosen = ""
print("You chose:", chosen)
```

### Step 7. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 7. You should see `Done:` when every step is complete. If you see `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code.
# Do not change this cell. It runs check.py, beside this notebook.
```

### Optional. Compare with scikit-learn, then the baseline's recall

Run cell 8. You should see scikit-learn's own precision and recall for each candidate. Compare them with cells 4 and 5.

Then work out the baseline's recall by hand: the baseline selects no return, and 40 returns have the label `yes`. In cell 8, replace `None` with your answer, a number from 0 to 1. Run cell 8 again. Its last line prints scikit-learn's number next to yours. The check does not read this cell.

Notebook cell 8:

```python
# 8. Optional. scikit-learn's precision and recall, then the baseline's recall.
from sklearn.metrics import precision_score, recall_score
for name, column in (("Logistic regression", "logistic_score"), ("Decision tree", "tree_score")):
    selected = (judged[column] >= threshold).astype(int)
    print(f"{name}: precision {precision_score(actual, selected):.3f}, recall {recall_score(actual, selected):.3f}")
baseline_recall = None    # your answer, by hand
nothing_selected = actual * 0    # the baseline selects no return
if baseline_recall is not None:
    print(f"Baseline's recall: {recall_score(actual, nothing_selected):g} - yours: {baseline_recall}")
```

### Afterwards, together

1. One candidate selects more returns than the other. Why does a longer list not always find more non-compliant returns?
2. The baseline has an accuracy of 0.800. Why can nobody compute its precision?
3. Both measures are at 0.5. Which one do you expect to fall when the threshold goes up, and why?

The answer, after the talk together: `week-04/day-03/answers/exercise-02-precision-and-recall/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-03/answers/exercise-02-precision-and-recall)).

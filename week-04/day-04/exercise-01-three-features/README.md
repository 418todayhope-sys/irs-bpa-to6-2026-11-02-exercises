# Exercise 1: Name the three features your model leans on most (we do)

**Goal:** After this exercise, you can name the three features a model leans on most, and say why each could raise a return's score.

**Scenario:** Wednesday chose the logistic regression. An examination group asks which lines of a return move its scores most. You rank its twelve features. Then you write one sentence on each of the top three.

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-04/exercise-01-three-features/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 3.`, `# 4.` and `# 6.`. Cell 7 checks what you typed.

**Done when:** cell 7 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Compare the top three features of the two candidates, in cell 8.

**What you need to know first:** A push is the amount by which one feature moved one return's score, up or down. A model leans most on the features with the largest pushes.

**What you have:**

- `course.returns.model_train` and `course.returns.model_valid` in Unity Catalog. The course made up every row.
- Cell 1, which fits Tuesday's two candidates again, so you can go on even if you missed a day.
- `check.py`, given code that cell 7 runs.
- The trainer's example: the decision tree's ranked list.

**Start from:** this notebook as the course gives it, attached to the compute the trainer names. Run the notebook's first code cell, `%pip install shap`, before cell 1, each time you attach: Databricks has no SHAP library, and installing it restarts Python, so it never goes after your work. Its output may end with a note that you may need to restart Python: you do not, the cells after it run as they are. To start again, copy each cell that you changed from its code block in this exercise's `README.md`.

### Step 1. Fit the two candidates

Why: a score comes from a fitted model. To fit a model is to train it.

First run the notebook's first code cell, `%pip install shap`, the one above cell 1. It installs SHAP, which step 2 uses, and restarts Python, so run it before cell 1 each time you attach. Its last line, in red, says that you may need to restart: you do not. Then run cell 1. It takes some seconds.

You should see `Fitted 2 candidates on 400 training returns. Scored 250 validation returns.`

Notebook cell 1:

```python
# 1. Read the two sets and fit Tuesday's two candidates again. You do not need to read or change this cell.
# Its code is in the notebook.
```

### Step 2. Compute every return's pushes

Why: your model's list is read from its pushes.

Run cell 2. It uses SHAP, the library that computes each feature's push for each return. It takes some seconds. It may also print a line that starts `Background dataset has 400 samples but max_samples=100. Subsampling to 100`: that is normal. If it stops with `ModuleNotFoundError: No module named 'shap'`, run the notebook's first code cell, `%pip install shap`, then cells 1 and 2 again.

You should see `Pushes computed for 250 returns and 12 features.`

Notebook cell 2:

```python
# 2. Compute every return's pushes, and define the ranking. You do not need to read or change this cell.
# Its code is in the notebook.
```

### Step 3. Rank your model's features

Why: "A fitted model can lean hard on two or three features and hardly touch the rest." Cell 3 ranks the twelve features by the average size of their pushes, so you see which few the model uses most.

Cell 3 holds `model = "tree"`, the trainer's example. For the tree, each number is a feature importance, the share of the tree's sorting that the feature did. Change `tree` to `logistic`, the model that Wednesday chose. Run cell 3. Now each number is the average size of the feature's push over the 250 validation returns, in the model's own units. The cell also draws the list as a bar chart.

You should see a heading, then twelve lines, largest first, then the chart. The top three lines are `other_income_amt` 1.53, `wages_amt` 1.16 and `tax_to_agi` 1.14. The second decimal place can differ with the library versions of your compute; the three names stay the same.

Notebook cell 3:

```python
# 3. Rank the features that a model leans on. Change only the name: "tree" or "logistic".
model = "tree"
ranking = ranked(model)
print(f"What the {model} model leans on, largest first:")
print(ranking.round(3 if model == "tree" else 2).to_string())
_ = ranking.sort_values().plot.barh(title=f"What the {model} leans on")
```

### Step 4. Name the top three

Why: three features are few enough to explain to an examiner, one at a time.

In cell 4, type the top three names of cell 3's list between the three pairs of quotes, largest first: `other_income_amt`, `wages_amt`, `tax_to_agi`. Run cell 4.

You should see `Top three: other_income_amt, wages_amt, tax_to_agi`.

Notebook cell 4:

```python
# 4. The three features at the top of your model's list, largest first.
top_three = ["", "", ""]
print("Top three:", ", ".join(top_three))
```

### Step 5. Read which way each feature moves the score

Why: "The ranked chart has no direction." Cell 5 reads the sign of each feature's weight: whether a high or a low value raises the score.

Run cell 5. For each of your three features, it prints what the feature holds. It also prints the sign of the feature's weight, the number by which the model multiplies the feature.

You should see three lines. The first is `other_income_amt: additional income, such as business income. Its weight has a plus sign: a higher value raises the score.` The lines of `wages_amt` and `tax_to_agi` say a minus sign: a lower value raises the score.

Notebook cell 5:

```python
# 5. What each of your three features holds, and the sign of its weight. You do not need to read or change this cell.
# Its code is in the notebook.
```

### Step 6. Write one sentence for each feature

Why: "A feature name is not a reason." Each sentence says, in an examiner's words, what the feature holds and which way it moves the score.

In cell 6, write one sentence for each feature between its quotes, in the order of cell 4, six words or more each. Each sentence says two things, from cell 5's lines:

- what the feature measures on the return, in an examiner's words: "wages", not `wages_amt`;
- if a high value or a low value raises the score.

The trainer's example, for another feature: "The model raises a return's score when its deduction is large beside its income".

Stuck? One way to say it: "The model raises a return's score when its other income, such as business income, is high. The model raises a return's score when its wages are low."

Run cell 6.

You should see your three sentences printed.

Notebook cell 6:

```python
# 6. One sentence for each feature, in the order of cell 4.
sentence_1 = ""
sentence_2 = ""
sentence_3 = ""
for sentence in (sentence_1, sentence_2, sentence_3):
    print(sentence)
```

### Step 7. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 7. If it prints `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code. It may first print the line that starts `Background dataset has 400 samples`, as in step 2: that is normal.

You should see `Done:` when every step is complete.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code.
# Its code is in the notebook.
```

### Optional. Compare the two candidates

Run cell 8. It prints the top three features of each candidate. Which names are in both?

You should see one line for each candidate, then a line that starts with `In both lists:`.

Notebook cell 8:

```python
# 8. Optional. The top three features of each candidate.
for name in ("tree", "logistic"):
    print(f"{name}: " + ", ".join(ranked(name).index[:3]))
print("In both lists:", ", ".join(f for f in ranked("tree").index[:3] if f in list(ranked("logistic").index[:3])))
```

### Afterwards, together

1. The decision tree and the logistic regression read the same twelve features. Why can their top three differ?
2. `withholding_amt` is last in your list. What would you check before you took it out of the features?
3. On Monday you defended each feature. Which of your top three was the hardest to defend, and what would you tell an examiner about it?

The answer, after the talk together: `week-04/day-04/answers/exercise-01-three-features/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-04/answers/exercise-01-three-features)).

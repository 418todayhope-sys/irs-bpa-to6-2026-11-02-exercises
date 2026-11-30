# Exercise 2: Explain case #123's score from its two largest pushes (we do)

**Goal:** After this exercise, you can explain one return's score from its two largest pushes, in two sentences an examiner could read.

**Scenario:** Case 123 has a score of 0.96, and Wednesday's threshold selects it. The examiner who opens it asks one question first: why this return? You read its chart of pushes and write the answer.

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-04/exercise-02-explain-case-123/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 3.`, `# 4.` and `# 5.`. Cell 6 checks what you typed.

**Done when:** cell 6 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Read the pushes of a return that the model did not select, in cell 7.

**What you need to know first:** A push is the amount by which one feature moved this return's score, up or down. The chart is in log-odds, the model's own number before it becomes a score from 0 to 1. In log-odds, -5.31 is a score of 0.005 and 0 is a score of 0.5.

**What you have:**

- `course.returns.model_train` and `course.returns.model_valid` in Unity Catalog. The course made up every row.
- Cell 1, which fits Tuesday's two candidates again, so you can go on even if you missed a day.
- `check.py`, given code that cell 6 runs.
- The trainer's example: the chart of case 463.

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

Why: a chart of pushes is drawn from numbers that a library computes.

Run cell 2. It uses SHAP, the library that computes each feature's push for each return. It takes some seconds. It may also print a line that starts `Background dataset has 400 samples but max_samples=100. Subsampling to 100`: that is normal. If it stops with `ModuleNotFoundError: No module named 'shap'`, run the notebook's first code cell, `%pip install shap`, then cells 1 and 2 again.

You should see `Pushes computed for 250 returns and 12 features.`

Notebook cell 2:

```python
# 2. Compute every return's pushes, and define the chart. You do not need to read or change this cell.
# Its code is in the notebook.
```

### Step 3. Draw case 123's chart

Why: "An examiner opens one return." Its chart shows which lines of this one return moved its score, and by how much.

Cell 3 holds `case_id = 463`, the trainer's example. Change `463` to `123`. Run cell 3. It prints the return's id and label, the start, the four largest pushes, one line for the other eight features, and the end. On each push line, the number after `=` is the return's own amount. Then it draws the chart: a red bar pushes the score up, and a blue bar pushes it down. The pushes add up to 8.59, the distance from the start to the end.

You should see `Start: -5.31, the average score in log-odds.`, then four push lines, then `End: 3.28 in log-odds, a score of 0.96.` The second decimal place of a push can differ with the library versions of your compute; the order of the pushes stays the same.

Notebook cell 3:

```python
# 3. One return's pushes, and its chart. Change only the case number.
case_id = 463
show_case(case_id)
```

### Step 4. Name the two largest pushes

Why: the longest bars moved the score most.

The first two push lines of cell 3 are the largest. Other income of 28,500 pushes up by 3.73. The deduction of 42,000 pushes up by 2.65. In cell 4, type `other_income_amt` between the quotes after `largest`. Type `deduction_amt` between the quotes after `second`. Run cell 4.

You should see `The two largest pushes: other_income_amt then deduction_amt`.

Notebook cell 4:

```python
# 4. The two features with the largest pushes on your case, largest first.
largest = ""
second = ""
print("The two largest pushes:", largest, "then", second)
```

### Step 5. Write the two sentences

Why: an examiner reads lines of a return, not column names.

In cell 5, write one sentence between each pair of quotes, eight words or more each. Together they say three things:

- the two lines of the return with the largest pushes, in an examiner's words, without the column names;
- the direction: each push moved the score up;
- what the model did, and not that the return is wrong. "A clear explanation is not evidence that the model was correct."

If you can, give each line's amount, the number after `=` in cell 3.

Stuck? One way to say it: "The model scored case 123 at 0.96 mainly because of its other income of 28,500, which moved the score up more than any other line. Its deduction of 42,000 moved the score up next, so an examiner would look first at these two lines."

Run cell 5.

You should see your two sentences printed.

Notebook cell 5:

```python
# 5. Two sentences that an examiner could read.
sentence_1 = ""
sentence_2 = ""
print(sentence_1)
print(sentence_2)
```

### Step 6. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 6. If it prints `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code. It may first print the line that starts `Background dataset has 400 samples`, as in step 2: that is normal.

You should see `Done:` when every step is complete.

Notebook cell 6:

```python
# 6. Check. You do not need to read this code.
# Its code is in the notebook.
```

### Optional. Read a return that the model did not select

Run cell 7. Case 471 has the label `yes`, and its score is 0.18, below the threshold. Which line of the return holds its score down most?

You should see `End: -1.53 in log-odds, a score of 0.18.`, and `down` on one of the four push lines.

Notebook cell 7:

```python
# 7. Optional. A return that the model did not select. Case 471 has the label yes.
other_case = 471
show_case(other_case)
```

### Afterwards, together

1. Case 463 has the same longest bar as case 123, and its label is `no`. What can a chart of pushes not tell an examiner?
2. Wages rank second in the model's ranked list of features, the average size of each feature's push over all the validation returns, yet their bar is short on case 123's chart. Why can that happen?
3. Who at work would read your two sentences, and what would they ask?

The answer, after the talk together: `week-04/day-04/answers/exercise-02-explain-case-123/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-04/answers/exercise-02-explain-case-123)).

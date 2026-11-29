# Exercise 1: Sort ten scored returns into the four cells at 0.5 (we do)

**Goal:** After this exercise, you can sort scored returns into the four cells of the confusion matrix at one threshold, and say what each cell means for an examiner.

**Scenario:** The logistic regression gave each validation return a score. An examination group asks what kinds of mistake it makes. You sort ten examined returns, case 123 among them.

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-03/exercise-01-sort-ten-returns/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 3.`, `# 4.` and `# 6.`. Cell 7 checks what you typed.

**Done when:** cell 7 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Count the ten returns again at a threshold of 0.7, in cell 8.

**What you need to know first:** A threshold is one number: "a return whose score is at or above it is selected, and a return whose score is below it is not selected." The four cells and their names are in the day's reading, "Sort ten returns into the confusion matrix".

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

### Step 2. Read the ten returns

Why: two facts sort a return, its label and its score.

Run cell 2. You should see ten rows, case 4 to case 905, each with its label and its score to two places. The label `yes` means that an examination changed the tax.

Notebook cell 2:

```python
# 2. The ten returns, with the logistic regression's scores. You do not need to change this cell.
# Its code is in the notebook.
```

### Step 3. Predict where case 123 goes

Why: a guess that you write first shows what you expected.

In cell 3, type your guess for case 123 between the quotes: `TP`, `FP`, `FN` or `TN`. The check accepts each of the four. Run cell 3. You should see your guess printed.

Notebook cell 3:

```python
# 3. Your guess for case 123, before you sort: "TP", "FP", "FN" or "TN".
prediction = ""
print("Your prediction for case 123:", prediction)
```

### Step 4. Sort the ten returns at 0.5

Why: the two kinds of mistake must be counted apart.

Ask two questions for each return: "First: is the score at or above 0.5? That gives the word positive or negative. Second: does the decision match the label? That gives the word true or false."

| The score is | The label is | The cell | Type the case number in |
|---|---|---|---|
| at or above 0.5 | `yes` | true positive | `true_positive` |
| at or above 0.5 | `no` | false positive | `false_positive` |
| below 0.5 | `yes` | false negative | `false_negative` |
| below 0.5 | `no` | true negative | `true_negative` |

Case 4 is in its list already. Its score 0.06 is below 0.5: a negative. Its label is `no`, so the decision matches: a true negative.

In cell 4, type the other nine case numbers, each in one list, with a comma between two numbers, such as `[1, 2]`. Run cell 4. You should see four counts and `10 of 10 returns sorted`.

Notebook cell 4:

```python
# 4. Sort the ten returns: type each case number in one list.
true_positive = []     # selected, and the label is yes
false_positive = []    # selected, and the label is no
false_negative = []    # not selected, and the label is yes
true_negative = [4]    # not selected, and the label is no
sorted_returns = len(true_positive) + len(false_positive) + len(false_negative) + len(true_negative)
print(f"TP {len(true_positive)}, FP {len(false_positive)}, FN {len(false_negative)}, TN {len(true_negative)}: {sorted_returns} of 10 returns sorted")
```

### Step 5. Count the same ten returns with scikit-learn

Why: a tool counts 200 returns as fast as ten. First see that it agrees with you on ten.

Run cell 5. Its first line is label `no`: true negatives, then false positives. Its second line is label `yes`: false negatives, then true positives. Cell 4's line has another order.

You should see `[[3 2]` and `[2 3]]`. If cell 4 printed other counts, ask the two questions again. Then run cell 4 again.

Notebook cell 5:

```python
# 5. The same count by scikit-learn. You do not need to change this cell.
# Its code is in the notebook.
```

### Step 6. Say what each cell means for an examiner

Why: an examination group acts on returns and hours, not on cell names.

Cell 6 holds four sentences, A to D. For each of the four names, `TP`, `FP`, `FN` and `TN`, type the letter of its sentence between the quotes. Two facts decide each letter. An examiner spends hours on a selected return. A return with the label `yes` is non-compliant.

`TN` has its letter already: not selected, label `no`, so sentence A.

Run cell 6. You should see four lines, each name with its sentence.

Notebook cell 6:

```python
# 6. What each cell means for an examiner: type one letter, A to D, for each cell.
sentences = {"A": "a compliant return left alone",
             "B": "hours spent on a return that needed them",
             "C": "a non-compliant return nobody opened",
             "D": "hours spent on a compliant return"}
meaning = {"TP": "", "FP": "", "FN": "", "TN": "A"}
for cell, letter in meaning.items():
    print(cell, "means:", sentences.get(letter.strip().upper(), "(no letter yet)"))
```

### Step 7. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 7. You should see `Done:` when every step is complete. If you see `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code.
# Do not change this cell. It runs check.py, beside this notebook.
```

### Optional. The same ten returns at 0.7

In cell 8, change `0.5` to `0.7`. Run cell 8. You should see a matrix in which one count has left the selected column. Find the return that moved in cell 2's rows.

Notebook cell 8:

```python
# 8. Optional. The ten returns at another threshold: change 0.5 to 0.7.
other_threshold = 0.5
print(confusion_matrix(actual, (ten["logistic_score"] >= other_threshold).astype(int), labels=[0, 1]))
```

### Afterwards, together

1. Your four counts add up to ten. What would a total of nine tell you?
2. Think of a threshold of 0.45, with no cell to run. Why does only one of the ten returns change?
3. Which of the two kinds of mistake would your own group notice first, and why?

The answer, after the talk together: `week-04/day-03/answers/exercise-01-sort-ten-returns/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-03/answers/exercise-01-sort-ten-returns)).

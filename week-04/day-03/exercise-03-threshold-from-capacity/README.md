# Exercise 3: Say which error costs more, then set the threshold for the examiners' capacity (we do)

**Goal:** After this exercise, you can set a threshold from the number of cases the examiners can take, and say which error that threshold trades.

**Scenario:** At 0.5 the logistic regression selects 42 of the 250 validation returns. In this scenario the examiners can take 25, the course's own number, not an IRS figure. You say which error costs more. Then you find the threshold that selects 25 returns.

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-03/exercise-03-threshold-from-capacity/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 2.`, `# 3.`, `# 4.` and `# 6.`. Cell 7 checks what you typed.

**Done when:** cell 7 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Find, in cell 8, how many of the top 25 returns have the label `yes`.

**What you need to know first:** "Capacity is the number of cases the examiners can take in the period you are selecting for." The reading writes it as k.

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

### Step 2. Say which error costs more

Why: "The costs tell you which way to lean." Your answer here is what step 6 compares the threshold's trade with.

The check accepts each of the two answers. In cell 2, type `false positive` or `false negative` between the quotes after `costs_more`. Between the quotes after `reason`, write one sentence of your own, five words or more, on what the error costs in your own experience of the work. A false positive costs "an examiner's hours spent on a return where the tax does not change". A false negative costs "the tax that an examination would have added and now will not".

Stuck? One way to say it: "A false negative costs more here, because the tax is never added and nobody sees the miss."

Run cell 2. You should see your answer and your sentence printed.

Notebook cell 2:

```python
# 2. Which error costs more in this scenario: "false positive" or "false negative"? Then your reason.
costs_more = ""
reason = ""
print("Costs more:", costs_more)
print("Because:", reason)
```

### Step 3. Sort by score and take the top k

Why: the examiners open the k returns with the highest scores.

Cell 3 sorts all 250 validation returns by score, highest first, and prints the rows on each side of the capacity line. It holds `k = 40`, the trainer's example. In cell 3, change `40` to `25`. Run cell 3.

You should see rank 23 to rank 27, with a line after rank 25. Rank 25 has the score 0.844. Rank 26 has the score 0.818.

Notebook cell 3:

```python
# 3. Sort all 250 returns by score, highest first, and take the top k. Change only the number k.
k = 40
ranked = valid.sort_values("logistic_score", ascending=False).reset_index(drop=True)
ranked["rank"] = ranked.index + 1
ranked["score"] = ranked["logistic_score"].round(3)
print(f"The examiners take the top {k} of {len(ranked)} returns.")
for row in ranked.iloc[max(k - 3, 0):k + 2].itertuples():
    if row.rank == k + 1:
        print("---- the capacity ends here ----")
    print(f"rank {row.rank:>3}  case {row.case_id:>3}  score {row.score:.3f}")
```

### Step 4. Read the threshold

Why: "Read the score of the k-th return, the last one taken. That score is the threshold."

In cell 4, replace `0.0` with `0.844`, the score of rank 25. A return is selected when its score is at or above the threshold, so exactly the first 25 returns are selected.

Run cell 4. You should see `Returns with a score at or above 0.844: 25. The examiners can take 25.`

Notebook cell 4:

```python
# 4. The threshold: type the score of the last return that the examiners take.
threshold = 0.0
at_or_above = int((ranked["score"] >= threshold).sum())
print(f"Returns with a score at or above {threshold}: {at_or_above}. The examiners can take {k}.")
```

### Step 5. See what the threshold trades

Why: a threshold from capacity has its own false positives and false negatives.

Run cell 5. It counts the 200 examined returns at 0.5 and at your threshold. A return that was never examined is left out, so these counts are lower than 42 and 25. You should see two lines:

- `At 0.5: false positives 3, false negatives 6; precision 34 of 37, recall 34 of 40`
- `At 0.844: false positives 1, false negatives 20; precision 20 of 21, recall 20 of 40`

Notebook cell 5:

```python
# 5. The 200 examined returns at 0.5 and at your threshold. You do not need to change this cell.
# Its code is in the notebook.
```

### Step 6. Write which error the threshold trades

Why: the people who set the capacity must see what it costs.

In cell 6, type `recall` between the quotes after `gives_up`. Recall fell from 34 of 40 to 20 of 40, because the false negatives rose from 6 to 20. Precision rose: "So when capacity is small, the threshold is high, and the model trades recall for precision."

Between the quotes after `sentence`, write one sentence of your own, five words or more, with the threshold and the count of non-compliant returns that stay unopened. Compare the trade with your answer in cell 2.

Stuck? One way to say it: "At 0.844 the false negatives rise from 6 to 20, so 20 of the 40 non-compliant returns stay unopened."

Run cell 6. You should see your two answers printed.

Notebook cell 6:

```python
# 6. The measure that your threshold gives up: "precision" or "recall". Then one sentence with the counts.
gives_up = ""
sentence = ""
print("The threshold gives up:", gives_up)
print(sentence)
```

### Step 7. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 7. You should see `Done:` when every step is complete. If you see `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code.

Notebook cell 7:

```python
# 7. Check. You do not need to read this code.
# Do not change this cell. It runs check.py, beside this notebook.
```

### Optional. How many of the top k are right, and where is case 123

Run cell 8. You should see the labels of the top 25 returns counted, then the rank of case 123. Nobody can count a return that was never examined as right or as wrong. The last line gives the rank of case 123. Is it on the examiners' list?

Notebook cell 8:

```python
# 8. Optional. The labels of the top k returns, and the rank of case 123.
top = ranked.head(k)
print(top["exam_changed_tax"].fillna("never examined").value_counts().to_string())
print("Case 123 is at rank", int(ranked.loc[ranked["case_id"] == 123, "rank"].iloc[0]), "of", len(ranked))
```

### Afterwards, together

1. The examiners get five more people, and k goes up. Which way does the threshold move, and which error becomes less frequent?
2. Think of two returns with the same score at rank 25 and rank 26. Why would the threshold then select more than 25?
3. Who in your own group would set k, and what would you show them from today?

The answer, after the talk together: `week-04/day-03/answers/exercise-03-threshold-from-capacity/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-03/answers/exercise-03-threshold-from-capacity)).

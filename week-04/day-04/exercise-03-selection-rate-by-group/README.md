# Exercise 3: Compare the selection rate of each group at Wednesday's threshold (we do)

**Goal:** After this exercise, you can count the selection rate of each group at a named threshold, and state the gap in one sentence.

**Scenario:** The model never reads `made_up_channel`, a filing channel that the course invented, A or B. It describes no real person or group. A reviewer asks if the model selects the two channels' returns at the same rate. You count at Wednesday's threshold.

**AI tool:** none.

**Time:** 25 minutes.

**Where you work:** the notebook `week-04/day-04/exercise-03-selection-rate-by-group/exercise.ipynb` in your Git folder of the course, in Databricks. Databricks may show tips under a cell, ask which environment version to use when you attach the notebook, or offer Genie Code to fix an error. Close them all. The tips and the version question change nothing; Genie Code's fix would rewrite your cell, and what you type in a cell is yours to write. You type in the code cells marked `# 2.`, `# 3.`, `# 4.` and `# 5.`. Cell 6 checks what you typed.

**Done when:** cell 6 prints `Done:`.

**Cells:** a cell's number is the `# N.` comment on its first line, such as `# 1.`; text cells have no number. The gray number Databricks shows above a cell counts text cells too, so go by the `# N.`.

**Optional part:** Finished early? Count the two rates again at a threshold of 0.5, in cell 7.

**What you need to know first:** "The selection rate of a group is the share of that group's returns that the model selects." The gap is the highest group's rate less the lowest.

**What you have:**

- `course.returns.model_train` and `course.returns.model_valid` in Unity Catalog. The course made up every row.
- Cell 1, which fits Tuesday's two candidates again, so you can go on even if you missed a day.
- `check.py`, given code that cell 6 runs.
- The trainer's example: the two rates at a threshold of 0.5.

**Start from:** this notebook as the course gives it, attached to the compute the trainer names. To start again, copy each cell that you changed from its code block in this exercise's `README.md`.

### Step 1. Fit the two candidates

Why: a score comes from a fitted model. To fit a model is to train it.

Run cell 1. It takes some seconds.

You should see `Fitted 2 candidates on 400 training returns. Scored 250 validation returns.`

Notebook cell 1:

```python
# 1. Read the two sets and fit Tuesday's two candidates again. You do not need to read or change this cell.
# Its code is in the notebook.
```

### Step 2. Select at Wednesday's threshold

Why: "a selection rate is always stated with its threshold." Cell 2 selects the returns at Wednesday's threshold, so every rate after it belongs to that threshold.

Cell 2 holds `threshold = 0.5`, the trainer's example. Change `0.5` to `0.844`, the threshold that Wednesday set from the examiners' capacity. Run cell 2. It counts every scored return, examined or not.

You should see `At a threshold of 0.844: 25 of 250 returns selected.`

Notebook cell 2:

```python
# 2. Select the returns at or above the threshold. Change only the number.
threshold = 0.5
valid["score"] = valid["logistic_score"].round(3)
valid["selected"] = (valid["score"] >= threshold).astype(int)    # 1 for a selected return, 0 for the others
print(f"At a threshold of {threshold}: {valid['selected'].sum()} of {len(valid)} returns selected.")
```

### Step 3. Split the count by channel

Why: "The group column is used only to split the count. The model does not read it." Cell 3 counts the selected returns in each channel, which gives each channel's selection rate.

Cell 3 holds `group_column = "tax_year"`. Every validation return is of tax year 2022, so that column makes one group. Change `tax_year` to `made_up_channel`. Run cell 3.

You should see a heading, then `A: 15 of 162 selected, 9.3%` and `B: 10 of 88 selected, 11.4%`.

Notebook cell 3:

```python
# 3. The selection rate of each group. Change only the column name.
group_column = "tax_year"
counts = valid.groupby(group_column)["selected"].agg(["sum", "count"])
print(f"At a threshold of {threshold}, by {group_column}:")
for group, (chosen, total) in counts.iterrows():
    print(f"  {group}: {chosen} of {total} selected, {100 * chosen / total:.1f}%")
```

### Step 4. Work out the gap

Why: the gap puts the comparison into one number.

In cell 4, type `B` between the quotes after `selected_more`: 11.4% is higher than 9.3%. Then replace `0.0` with the gap. Subtract the lower rate from the higher: 11.4 less 9.3 is 2.1 points. A point is a percentage point, one hundredth of the whole. Run cell 4.

You should see `Channel B is selected more often. The gap is 2.1 points.`

Notebook cell 4:

```python
# 4. The channel that is selected more often, "A" or "B", and the gap in percentage points.
selected_more = ""
gap_points = 0.0
print(f"Channel {selected_more} is selected more often. The gap is {gap_points} points.")
```

### Step 5. State the gap in one sentence

Why: "A gap is a question, not a verdict." Your sentence gives the gap with its threshold and counts, and says that its reason is not yet known.

In cell 5, write one sentence between the quotes after `sentence`, 12 words or more, with these parts:

- the threshold, 0.844;
- each channel's rate with its counts, from cell 3;
- the gap, 2.1 points;
- the channel that is selected more often;
- that the reason is not known.

Do not write that the model is biased or that it is fair. The check reads only the numbers of your sentence.

Stuck? One way to say it: "At a threshold of 0.844 the model selects 15 of channel A's 162 returns (9.3%) and 10 of channel B's 88 (11.4%), a gap of 2.1 points; channel B's returns are selected more often, and the reason is not yet known."

Run cell 5.

You should see your sentence printed.

Notebook cell 5:

```python
# 5. One sentence: the threshold, each rate with its counts, the gap, and that the reason is not known.
sentence = ""
print(sentence)
```

### Step 6. Check

Why: the check counts again from the tables and reads what you typed.

Run cell 6. If it prints `Not yet:`, it says how many things are left, with one line for each. You do not need to read its code.

You should see `Done:` when every step is complete.

Notebook cell 6:

```python
# 6. Check. You do not need to read this code.
# Its code is in the notebook.
```

### Optional. Count again at a threshold of 0.5

Run cell 7. It counts the two rates at 0.5, where the model selects 42 returns. Compare its gap with your gap of 2.1 points. Is it the same?

You should see `A: 22 of 162 selected, 13.6%`, `B: 20 of 88 selected, 22.7%` and `The gap at 0.5 is 9.1 points.`

Notebook cell 7:

```python
# 7. Optional. The same count at a threshold of 0.5, the trainer's example.
at_half = valid.assign(selected=(valid["score"] >= 0.5).astype(int)).groupby("made_up_channel")["selected"].agg(["sum", "count"])
for group, (chosen, total) in at_half.iterrows():
    print(f"  {group}: {chosen} of {total} selected, {100 * chosen / total:.1f}%")
rates = 100 * at_half["sum"] / at_half["count"]
print(f"The gap at 0.5 is {rates.max() - rates.min():.1f} points.")
```

### Afterwards, together

1. Why must a selection rate be stated with its threshold?
2. Channel B has 88 returns. How far does one more selected return move its rate?
3. Two channels with the same rate: what else would you count before you said the model treats them alike?

The answer, after the talk together: `week-04/day-04/answers/exercise-03-selection-rate-by-group/` in your Git folder of the course ([link](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-04/day-04/answers/exercise-03-selection-rate-by-group)).

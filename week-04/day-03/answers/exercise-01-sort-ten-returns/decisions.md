# Exercise 1: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 3 | `prediction = "TP"` (any of `TP`, `FP`, `FN`, `TN`) | The prediction is the learner's own guess for case 123. Its score 0.96 is at or above 0.5 and its label is `yes`, so the sort gives a true positive. |
| 4 | `true_positive = [123, 205, 224]` | Scores 0.96, 1.00 and 0.98, each at or above 0.5: selected. Each label is `yes`: the decision matches. |
| 4 | `false_positive = [463, 905]` | Scores 0.65 and 0.94: selected. Each label is `no`: an examiner opens the return and changes nothing. |
| 4 | `false_negative = [50, 471]` | Scores 0.07 and 0.18, below 0.5: not selected. Each label is `yes`: an examination would have changed the tax. |
| 4 | `true_negative = [4, 11, 37]` | Scores 0.06, 0.00 and 0.47: not selected. Each label is `no`. Case 4 is given. Case 37, at 0.47, is the closest to the threshold. |
| 5 | prints `[[3 2]` and `[2 3]]` | Label `no`: 3 true negatives, 2 false positives. Label `yes`: 2 false negatives, 3 true positives. The four add up to ten. |
| 6 | `meaning = {"TP": "B", "FP": "D", "FN": "C", "TN": "A"}` | A selected return takes an examiner's hours (B, D). A return with the label `yes` needed an examination (B, C). `TN` is given. |
| 8 (optional) | `other_threshold = 0.7` prints `[[4 1]` and `[2 3]]` | Case 463 scored 0.65, which is below 0.7. It leaves the selected column and becomes a true negative. |

What else the check accepts: a prediction typed as `tp` or `true positive`; a case number typed as `"123"`; a letter in lower case. A case in two lists, in no list or in the wrong list each prints its own line.

The step's guide gives the rule for each pair of answers and one worked return, not the nine placements: sorting is the move the exercise practises. Cell 5 then shows the four counts, so each learner can compare before the check.

## Debrief

1. A total of nine means that one return is in no cell, or that one was counted in no list: the sum is the first check of a matrix.
2. Only case 37 (0.47) has a score from 0.45 up to 0.5. It becomes a false positive. No other return crosses the line.
3. The learner's own answer. A false positive comes back as a no-change examination. Nobody opens a false negative.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-03/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "a return whose score is at or above it is selected, and a return whose score is below it is not selected." | line 62, § Judge a model on returns it never learned from, What a threshold is |
| "First: is the score at or above 0.5? ... That gives the word true or false." | line 134, same section, Five returns sorted, one at a time |
| the four sentences A to D of cell 6 | lines 90 to 93, the table of The four cells, its last column |

The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Not run in Databricks: a trainer gap. Only that run shows what `spark.table(...).toPandas()` returns in the class workspace, that the class's compute has scikit-learn, and that its version gives the same ten scores.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, DuckDB 1.4.3 as the stand-in for Spark): the start prints `Not yet: 13 left.` The answer prints `Done: at 0.5 the ten returns sort into TP 3, FP 2, FN 2 and TN 3, and each cell has its meaning for an examiner. Case 123 is a true positive. Your prediction was TP.`
- The ten scores and the four counts are the ones `week-04/setup/day-03-model-check.py` prints (its lines W1).

## Pages behind the steps

- `confusion_matrix(actual, selected, labels=[0, 1])`: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
- `predict_proba`, the score of each return: https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

Google Machine Learning Crash Course, "Classification: Accuracy, recall, precision, and related metrics", https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall, which the day plan names. It says: "True and false positives and negatives are used to calculate several useful metrics for evaluating models." Its "Exercise: Check your understanding" asks the learner to judge a model from the four counts and shows each answer with its reason. The course page says "Since 2018, millions of people worldwide have relied on Machine Learning Crash Course" (https://developers.google.com/machine-learning/crash-course). Shape taken: sort given cases by a stated rule, then confirm with a count.

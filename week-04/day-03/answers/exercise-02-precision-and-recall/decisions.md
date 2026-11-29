# Exercise 2: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 2 | `prediction = 38` (any whole number from 0 to 40) | The prediction is the learner's own guess. 38 is the guess of a learner who reads an accuracy of 0.955 as "it finds nearly all of them": the debrief starts from the gap to 34. |
| 3 | prints both matrices | Logistic regression: label `no` 157 and 3, label `yes` 6 and 34. Decision tree: label `no` 148 and 12, label `yes` 9 and 31. |
| 4 | `lr_tp = 34`, `lr_fp = 3`, `lr_fn = 6` | Precision 34 of 37 = 0.919: the selected column. Recall 34 of 40 = 0.850: the row of label `yes`. |
| 5 | `tree_tp = 31`, `tree_fp = 12`, `tree_fn = 9` | Precision 31 of 43 = 0.721. Recall 31 of 40 = 0.775. |
| 6 | `chosen = "logistic regression"` | It is higher on precision and on recall at 0.5. |
| 8 (optional) | `baseline_recall = 0` | The baseline selects no return, so it selects 0 of the 40 non-compliant returns. scikit-learn prints the same four measures as cells 4 and 5. |

What else the check accepts: a count typed as `34.0` or `"34"`; the candidate's name in any capitals. If no candidate were higher on both measures, the check would accept each name. The check does not read cell 8.

## Debrief

1. The tree selects 43 returns and finds 31; the logistic regression selects 37 and finds 34. A longer list holds more compliant returns when the scores do not put the non-compliant returns first.
2. The baseline selects no return, so precision would divide 0 by 0. Its recall is 0 of 40.
3. Recall. A higher threshold selects fewer returns, so more of the 40 fall below it. Precision tends to rise. Exercise 3 shows both.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-03/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "of the returns the model selected, what share are non-compliant?" | line 183, § Count precision and recall from the matrix, Precision |
| "of the returns that are non-compliant, what share did the model select?" | line 195, same section, Recall |
| "precision = TP divided by (TP + FP)" | line 187, Precision |
| "recall = TP divided by (TP + FN)" | line 199, Recall |

Debrief 2 rests on lines 238 and 239 (the baseline's precision is 0 divided by 0). The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Not run in Databricks: a trainer gap. Only that run shows what `spark.table(...).toPandas()` returns in the class workspace, that the class's compute has scikit-learn, and that its version gives the same two matrices.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, DuckDB 1.4.3 as the stand-in for Spark): the start prints `Not yet: 8 left.` The answer prints `Done: at 0.5 on the 200 examined returns, the logistic regression has precision 34 of 37 (0.919) and recall 34 of 40 (0.850); the decision tree has precision 31 of 43 (0.721) and recall 31 of 40 (0.775). You chose the logistic regression. Your prediction was 38 of 40; the logistic regression selects 34 of them.`
- Both matrices are the ones `week-04/setup/day-03-model-check.py` prints (its lines W2).

## Pages behind the steps

- `confusion_matrix`: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
- `precision_score` and `recall_score` (cell 8): https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_score.html and https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

Google Machine Learning Crash Course, "Classification: Accuracy, recall, precision, and related metrics", https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall, which the day plan names. It says: "Precision improves as false positives decrease, while recall improves when false negatives decrease." Its "Exercise: Check your understanding" gives the four counts of a model and asks for its precision and recall, each answer shown with its reason. The course page says "Since 2018, millions of people worldwide have relied on Machine Learning Crash Course" (https://developers.google.com/machine-learning/crash-course). Shape taken: predict, read the counts, then compute by hand.

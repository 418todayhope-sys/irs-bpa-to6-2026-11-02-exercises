# Exercise 3: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 2 | `costs_more = "false negative"`, with a reason (the check accepts `false positive` too) | A judgment about the work, with no price. The kept reason: "A missed return costs the tax an examination would add, and nobody sees the miss." A learner who answers `false positive` names the examiner's hours on a return where the tax does not change. |
| 3 | `k = 25` | The scenario's capacity: the examiners can take 25 of the 250 validation returns. The course's number, not an IRS figure. It prints rank 23 to rank 27: rank 25 has the score 0.844, rank 26 has 0.818. |
| 4 | `threshold = 0.844` | The score of the 25th return. At or above it there are exactly 25 returns. |
| 5 | prints two lines | At 0.5: false positives 3, false negatives 6; precision 34 of 37, recall 34 of 40. At 0.844: false positives 1, false negatives 20; precision 20 of 21, recall 20 of 40. |
| 6 | `gives_up = "recall"`, with a sentence | Recall fell from 34 of 40 to 20 of 40. Precision rose from 34 of 37 to 20 of 21. The kept sentence: "At 0.844 the list has one wrong selection, and 20 of the 40 non-compliant returns stay unopened." |
| 8 (optional) | reads the print | Of the top 25: 20 `yes`, 1 `no`, 4 never examined. Precision at k on the returns with a known outcome is 20 of 21. Case 123 is at rank 11, so it is on the list. |

What else the check accepts: any threshold above 0.818 and up to 0.844, because each selects exactly 25 returns; answers in any capitals; a reason and a sentence of five words or more, whatever they say. A threshold of 0.818 prints the line on rank 26. With `k` left at 40, the check asks for 25.

Scores are rounded to 3 places before they are sorted into ranks and compared, in the cell and in the check, so the score a learner reads is the score the comparison uses.

## Debrief

1. A larger k moves the threshold down. More returns are selected, so false negatives become less frequent, and false positives tend to become more frequent.
2. A threshold selects every return at or above it. Two returns with the same score at rank 25 and rank 26 are both selected: 26 returns, one more than the examiners can take. The decision tree gives only 7 different scores to the 200 examined returns, which is why the day sorts by the logistic regression's.
3. The learner's own answer: the two lines of cell 5, which show how many non-compliant returns the capacity leaves unopened.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-03/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "Capacity is the number of cases the examiners can take in the period you are selecting for." | line 308, § Set a threshold from examiner capacity, Capacity |
| "The costs tell you which way to lean." | line 296, § Say which error costs more, Which costs more in your scenario |
| "an examiner's hours spent on a return where the tax does not change" | line 280, same section, The cost of a false positive in case selection |
| "the tax that an examination would have added and now will not" | line 286, same section, The cost of a false negative in case selection |
| "Read the score of the k-th return, the last one taken. That score is the threshold." | line 320, § Set a threshold from examiner capacity, From k to a threshold |
| "So when capacity is small, the threshold is high, and the model trades recall for precision." | line 368, same section, What the threshold trades |

The scenario's "42 of the 250" at 0.5 is line 302. The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Not run in Databricks: a trainer gap. Only that run shows what `spark.table(...).toPandas()` returns in the class workspace, that the class's compute has scikit-learn, and that its version gives 0.844 and 0.818 at ranks 25 and 26. The check reads the threshold from the workspace's own scores, so it stays right if a score differs in the third place; the step's text would then need the workspace's number.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, DuckDB 1.4.3 as the stand-in for Spark): the start prints `Not yet: 6 left.` The answer prints `Done: for a capacity of 25, the threshold is 0.844: exactly 25 of the 250 returns have a score at or above it. On the examined returns it has precision 20 of 21 and recall 20 of 40, against 34 of 37 and 34 of 40 at 0.5: it gives up recall. You said that a false negative costs more.`
- The threshold, the two lines of cell 5 and cell 8's counts are the ones `week-04/setup/day-03-model-check.py` prints (its lines W3). As the course gives it, with `k = 40`, cell 3 prints the trainer's example: 0.543 at rank 40 and 0.534 at rank 41.

## Pages behind the steps

- `DataFrame.sort_values`: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
- `confusion_matrix`: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

scikit-learn's example "Post-tuning the decision threshold for cost-sensitive learning", https://scikit-learn.org/stable/auto_examples/model_selection/plot_cost_sensitive_learning.html, which the day plan names. It says of the 0.5 default: "However, this default strategy is most likely not optimal for the task at hand." It is a worked example in the library's documentation, not a course exercise with a count of learners, so no proven exercise was found for this block. Shape taken: follow and confirm, on the worked case of the day's reading (k = 40) carried to the scenario's k = 25. The example sets its threshold from priced costs; this course's topic list cuts that, so the exercise names the costlier error in words and takes the threshold from capacity.

# Exercise 3: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 2 | `threshold = 0.844` | Wednesday's threshold: the score of the 25th of the 250 validation returns, for a capacity of 25. As given, the cell holds 0.5, the trainer's example, and prints 42 of 250. At 0.844 it prints 25 of 250. Every scored return counts, examined or not. |
| 3 | `group_column = "made_up_channel"` | The group column that the course invented. As given, the cell holds `tax_year`, which makes one group: 2022, with all 250 returns. It prints `A: 15 of 162 selected, 9.3%` and `B: 10 of 88 selected, 11.4%`. |
| 4 | `selected_more = "B"`, `gap_points = 2.1` | 11.4% is higher than 9.3%. The gap is the higher rate less the lower: 2.1 points. |
| 5 | one sentence | The kept sentence: "At a threshold of 0.844 the model selects 15 of channel A's 162 returns (9.3%) and 10 of channel B's 88 (11.4%), a gap of 2.1 points; channel B's returns are selected more often, and the reason is not yet known." |
| 7 (optional) | reads the print | At 0.5: A 22 of 162, 13.6%; B 20 of 88, 22.7%; a gap of 9.1 points. The gap is not the same at the two thresholds. |

What the check accepts: any threshold above 0.818 and up to 0.844, because each selects exactly 25 returns; `B` in any capitals; a gap from 1.95 to 2.25. For the sentence: 12 words or more, and these numbers: the threshold; for each channel, its two counts or its rate to 1 decimal place; the gap. The check does not read the other words. It does not find a sentence that says the model is biased or that it is fair: the trainer reads for that in the debrief.

Scores are rounded to 3 places before they are compared with the threshold, in the cell and in the check, as on Wednesday, so the score that a learner read on Wednesday is the score the comparison uses.

The exercise does not ask why the rates differ. The day does not teach that analysis.

## Debrief

1. Both rates change with the threshold: 13.6% and 22.7% at 0.5, 9.3% and 11.4% at 0.844. A rate with no threshold cannot be counted again by another person.
2. One return is about 1.1 points of channel B's rate (1 of 88). A gap of 2.1 points is about two returns: too small to read much into, in one direction or the other.
3. The model's errors by channel: the false positives and the false negatives of Wednesday's matrix, counted for each channel. The reading names this and the course does not compute it.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-04/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "The selection rate of a group is the share of that group's returns that the model selects." | line 271, § Compare the selection rate of each group, The measure |
| "a selection rate is always stated with its threshold." | line 279, same section |
| "The group column is used only to split the count. The model does not read it." | line 281, same section |
| "A gap is a question, not a verdict." | line 324, same section, What a gap means |

"The gap is the highest group's rate less the lowest" is line 275. The point is line 310. The parts of the sentence are line 312, and "You do not write that the model is biased, and you do not write that it is fair" is line 328. The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Not run in Databricks: a trainer gap. Only that run shows what `spark.table(...).toPandas()` returns in the class workspace, that the class's compute has scikit-learn, and that its version gives 15 of 162 and 10 of 88. The check counts from the workspace's own scores.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, DuckDB 1.4.3 as the stand-in for Spark; the command also loads SHAP, matplotlib and NumPy, which this exercise does not use): the start prints `Not yet: 5 left.` The answer prints `Done: at a threshold of 0.844 the model selects 15 of channel A's 162 returns (9.3%) and 10 of channel B's 88 returns (11.4%): a gap of 2.1 points, with channel B selected more often. Your sentence gives the threshold, the two rates and the gap. The check does not read its other words.`
- The counts are the ones `week-04/setup/day-03-model-check.py` prints (its lines T3).

## Pages behind the steps

- `DataFrame.groupby`: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html
- Fairlearn, "Performing a fairness assessment": https://fairlearn.org/main/user_guide/assessment/perform_fairness_assessment.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

Fairlearn's user guide page above, which works a made-up example of 18 rows in three groups and reports each group's selection rate and the difference. It is a worked example in a toolkit's documentation, not a course exercise with a count of learners, so no proven exercise was found for this block; the day plan names none. Shape taken: follow and confirm, on the trainer's worked case (the two rates at 0.5) carried to Wednesday's threshold.

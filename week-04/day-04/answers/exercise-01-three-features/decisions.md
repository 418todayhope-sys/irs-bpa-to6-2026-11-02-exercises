# Exercise 1: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 2 | prints `Pushes computed for 250 returns and 12 features.` | SHAP's `LinearExplainer` computes, for each validation return, the amount by which each feature moved its score. The amounts are in log-odds. |
| 3 | `model = "logistic"` | Wednesday chose the logistic regression. As given, the cell holds `tree`, the trainer's example, and prints the tree's feature importance: `tax_to_agi` 0.629, `deduction_to_agi` 0.192, `other_income_amt` 0.134. With `logistic` it prints the average size of each feature's push over the 250 returns: `other_income_amt` 1.53, `wages_amt` 1.16, `tax_to_agi` 1.14, `deduction_to_agi` 0.95, `deduction_amt` 0.93, `total_tax_amt` 0.57, `deduction_missing` 0.51, the other five 0.25 or less. |
| 4 | `top_three = ["other_income_amt", "wages_amt", "tax_to_agi"]` | The three largest numbers in cell 3's list. |
| 5 | prints three lines | The sign of each weight on the scaled features: `other_income_amt` plus (+2.14), `wages_amt` minus (-1.35), `tax_to_agi` minus (-1.56). A plus sign: a higher value raises the score. A minus sign: a lower value raises the score. |
| 6 | three sentences | Each says what the feature measures and which way it moves the score. The kept sentences: "The model raises a return's score when its other income, such as business income, is high." "The model raises a return's score when its wages are low, so that most of its income is from another line." "The model raises a return's score when its total tax is low beside its adjusted gross income." |
| 8 (optional) | reads the print | The tree: `tax_to_agi`, `deduction_to_agi`, `other_income_amt`. The logistic regression: `other_income_amt`, `wages_amt`, `tax_to_agi`. In both: `tax_to_agi` and `other_income_amt`. |

What the check accepts: the three names in any order and in any capitals. For each sentence: six words or more; no column name such as `wages_amt`; one word for what its feature measures ("other income", "additional income" or "business income"; "wage" or "salar"; "tax"); one word of size ("high", "low", "large", "small", "more", "less", "big", "little", "above", "below", "great", "much"). The check does not read a sentence for its sense: a sentence that says a high wage raises the score passes. The trainer reads the direction in the debrief.

The sentences give the direction, not a cause. The exercise does not ask why low wages go with a changed tax: the model's weights do not say.

## Debrief

1. The two models are of different types. The tree asks at most seven yes-or-no questions and used five features. The logistic regression gives each of the twelve a weight. The two lists are also read from different numbers: a share of the tree's sorting, and an average push.
2. A small average push says that this model moves scores little with that feature. Before the feature goes, fit the model without it and compare the validation results. Check also that the feature is not there for a reason of its own, such as a rule of the group.
3. The learner's own answer, from Monday's feature record.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-04/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "A fitted model can lean hard on two or three features and hardly touch the rest." | line 84, § Name the features the model leans on most, Why this matters to you |
| "The ranked chart has no direction." | line 143, same section |
| "A feature name is not a reason." | line 145, same section, From the list to a sentence an examiner could read |
| "The model raises a return's score when its deduction is large beside its income" | line 145, the first part of the example sentence |

The push, the feature importance and the weight are explained in the exercise in its own words, from lines 49, 97 to 103, 88 and 135. The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Run in Databricks, 2026-11-29 UTC, in the notebook on serverless compute, environment version 6, the default a learner gets (Python 3.12, scikit-learn 1.7.2, pandas 2.3.3, NumPy 2.3.4, and SHAP 0.54.1 from the notebook's first cell): the answer prints `Done:` with 1.53, 1.16 and 1.14, the README's numbers. The same day, a one-time job on serverless compute ran in an older environment (Python 3.10, scikit-learn 1.1.1, SHAP 0.49.1) and printed 1.54, 1.17 and 1.14: the second decimal place follows the library versions. `wages_amt` and `tax_to_agi` are 0.02 apart: another version can change their order, and the check accepts the three names in any order. The check reads the list from the workspace's own numbers.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, SHAP 0.46.0, matplotlib 3.9.2, NumPy 2.1.3, DuckDB 1.4.3 as the stand-in for Spark): the start prints `Not yet: 5 left.` The answer prints `Done: the logistic regression leans most on other_income_amt (1.53; a high value raises the score), wages_amt (1.16; a low value raises the score) and tax_to_agi (1.14; a low value raises the score), by the average size of each feature's push over the validation returns. Each of your 3 sentences says what its feature measures and which way it moves the score.`
- SHAP 0.46.0 with matplotlib does not import on the newest NumPy (its colour code stops with a `TypeError`), so `commands.sh` names NumPy 2.1.3. The trainer's check of SHAP on the compute is `import shap` in a notebook cell.
- The numbers are the ones `week-04/setup/day-03-model-check.py` prints (its lines T1).

## Pages behind the steps

- SHAP, "An introduction to explainable AI with Shapley values": https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

The SHAP documentation's worked example above, which ranks a linear model's features by "the mean absolute value of each feature over all the instances (rows) of the dataset". It is a worked example in a library's documentation, not a course exercise with a count of learners, so no proven exercise was found for this block. The day plan's reference is roadmap.sh's MLOps roadmap, its SHAP node, https://roadmap.sh/mlops, which describes SHAP values and holds no task. Shape taken: follow and confirm, on the trainer's worked case (the decision tree's list) carried to the chosen model.

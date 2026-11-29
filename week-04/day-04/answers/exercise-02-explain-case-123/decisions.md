# Exercise 2: decisions

The answer is `exercise.ipynb` beside this file.

## Each answer, and why

| Cell | Answer | Why |
|---|---|---|
| 2 | prints `Pushes computed for 250 returns and 12 features.` | SHAP's `LinearExplainer` computes each feature's push for each validation return, in log-odds. The cell gives the chart each return's own amounts, so that the gray text beside a bar is a dollar amount or a ratio from the return. |
| 3 | `case_id = 123` | The scenario's return, `F-40409-2022`, label `yes`. As given, the cell holds 463, the trainer's example. For case 123 it prints the start, -5.31; `other_income_amt = 28,500` up by 3.73; `deduction_amt = 42,000` up by 2.65; `tax_to_agi = 0.0633` up by 1.46; `deduction_to_agi = 0.5133` up by 1.15; the other eight features together, -0.40; the end, 3.28, a score of 0.96. |
| 4 | `largest = "other_income_amt"`, `second = "deduction_amt"` | The first two push lines: 3.73 and 2.65. |
| 5 | two sentences | The kept sentences: "The model scored case 123 at 0.96 mainly because of its other income of 28,500, which moved the score up more than any other line." "Its deduction of 42,000 moved the score up next, so an examiner would look first at these two lines and at what supports them." They name lines of the return, give the direction, and say what the model did. |
| 7 (optional) | reads the print | Case 471, `F-40234-2022`, label `yes`, score 0.18: `tax_to_agi` up by 1.73, `other_income_amt = 0` down by 1.47, `deduction_to_agi` up by 1.34, `deduction_amt` up by 0.76; the end, -1.53. Its other income of 0 holds the score down: the model misses a return of this kind. |

What the check accepts: names in any capitals. For the two sentences together: eight words or more each; no column name; "other income", "additional income" or "business income"; "deduction"; one word of direction ("up", "rais", "rise", "increas", "higher", "lift"). The check does not read the sentences for their sense, and it does not find a sentence that says the return is wrong. The trainer reads for that in the debrief.

The sum: from -5.31 to 3.28 is 8.59. The four largest pushes add up to 8.99, and the other eight to -0.40.

## Debrief

1. The chart says what the model did with the return's amounts. It does not say that the return is wrong: case 463 has clear reasons and an examination did not change its tax.
2. A push is for one return. It is large when the model gives the feature a large weight and this return's value is far from the average return's. Case 123's wages are near the average, so they push by only 0.33, which the chart shows and cell 3's four lines do not.
3. The learner's own answer.

## Where each rule comes from (for the trainer, never in a learner cell)

All in `days/day-04/curated.md` of the course's internal material. The italic and bold marks of the reading are left out of each quote.

| Quote in the exercise | From |
|---|---|
| "An examiner opens one return." | line 151, § Explain one case from its pushes, Why this matters to you |
| "A clear explanation is not evidence that the model was correct." | line 211, same section, A worked reading: case 463 |

The push, log-odds and its two landmarks (-5.31 is 0.005; 0 is 0.5) are from lines 162 and 177 to 183, in the exercise's own words. "The pushes add up to 8.59" is line 193. Red up and blue down are line 162. The deck is not built yet. The deck's owner adds the slide numbers.

## Where it ran

- Run in Databricks, 2026-11-29 UTC, in the notebook on serverless compute, environment version 6, the default a learner gets (Python 3.12, scikit-learn 1.7.2, pandas 2.3.3, NumPy 2.3.4, and SHAP 0.54.1 from the notebook's first cell): the answer prints `Done:` with 3.73 and 2.65 (case 471 ends at -1.53), the README's numbers. The same day, a one-time job on serverless compute ran in an older environment (Python 3.10, scikit-learn 1.1.1, SHAP 0.49.1) and printed 2.64 and -1.52: the second decimal place follows the library versions. The waterfall chart was drawn and not looked at. The check reads the two largest pushes from the workspace's own numbers.
- Run on a laptop, 2026-11-20 UTC, by `commands.sh` (Python 3.12, scikit-learn 1.5.2, pandas 3.1.1, SHAP 0.46.0, matplotlib 3.9.2, NumPy 2.1.3, DuckDB 1.4.3 as the stand-in for Spark): the start prints `Not yet: 5 left.` The answer prints `Done: case 123 starts at -5.31 and ends at 3.28, a score of 0.96. Its two largest pushes are other_income_amt (up by 3.73) and deduction_amt (up by 2.65). Your two sentences name the two lines in an examiner's words and give the direction.` The chart was drawn to memory and not looked at.
- SHAP 0.46.0 with matplotlib does not import on the newest NumPy, so `commands.sh` names NumPy 2.1.3.
- The numbers are the ones `week-04/setup/day-03-model-check.py` prints (its lines T2).

## Pages behind the steps

- SHAP, "waterfall plot": https://shap.readthedocs.io/en/latest/example_notebooks/api_examples/plots/waterfall.html
- SHAP, "An introduction to explainable AI with Shapley values": https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html
- scikit-learn on Databricks compute: https://docs.databricks.com/aws/en/machine-learning/train-model/scikit-learn

## Modelled on

The SHAP documentation's "waterfall plot" example above, which reads one row's chart: "The bottom of a waterfall plot starts as the expected value of the model output". It is a worked example in a library's documentation, not a course exercise with a count of learners, so no proven exercise was found for this block. The day plan's reference is roadmap.sh's MLOps roadmap, its SHAP node, https://roadmap.sh/mlops, which holds no task. Shape taken: follow and confirm, on the trainer's worked case (case 463) carried to case 123.

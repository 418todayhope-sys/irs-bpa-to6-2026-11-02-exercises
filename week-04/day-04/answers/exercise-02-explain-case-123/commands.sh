#!/bin/sh
# Exercise 2's answer, checked with no Databricks and no model call:
#   sh week-04/day-04/answers/exercise-02-explain-case-123/commands.sh
# Run it from the course folder. It loads the week's five tables into DuckDB, a stand-in for Spark
# (week-04/day-04/answers/stand_in.py), and runs every code cell of the exercise's starting
# notebook (its check prints Not yet), then of exercise.ipynb beside this file (it prints Done:).
# scikit-learn fits the two candidates as in Databricks, and SHAP computes the pushes; each chart is drawn to memory and not shown. In Databricks, the notebook's check cell
# runs the same check.py against the live tables.
set -e
uv run --no-project --python 3.12 --with duckdb==1.4.3 --with pandas==3.1.1 --with scikit-learn==1.5.2 --with shap==0.46.0 --with matplotlib==3.9.2 --with numpy==2.1.3 python week-04/day-04/answers/stand_in.py exercise-02-explain-case-123

#!/bin/sh
# Exercise 2's answer, checked with no Databricks and no endpoint call:
#   sh week-05/day-01/answers/exercise-02-read-the-class-endpoint/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (nothing typed: it prints Not yet), then on the kept answer, values.json beside this file (it prints
# Done:). The endpoint's facts in both are the class endpoint as the trainer made it on 2026-12-04
# (decisions.md, Where it ran). In Databricks, the notebook's cell 5 reads the live endpoint.
set -e
python3 week-05/day-01/exercise-02-read-the-class-endpoint/check.py --start
python3 week-05/day-01/exercise-02-read-the-class-endpoint/check.py week-05/day-01/answers/exercise-02-read-the-class-endpoint/values.json

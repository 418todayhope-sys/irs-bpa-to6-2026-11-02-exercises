#!/bin/sh
# Exercise 3's answer, checked with no Databricks and no endpoint call:
#   sh week-05/day-01/answers/exercise-03-send-one-return/commands.sh
# Run it from the course folder. It runs the exercise's check on the notebook's starting values
# (nothing typed: it prints Not yet), then on the kept answer, values.json beside this file (it prints
# Done:). The scores and the message in values.json are the ones Databricks Model Serving gave on
# 2026-12-03 for the course's model logged with a signature, as a local stand-in of 2026-12-02 did
# (decisions.md, Where it ran). In Databricks, the notebook's cell 3 asks the endpoint itself.
set -e
python3 week-05/day-01/exercise-03-send-one-return/check.py --start
python3 week-05/day-01/exercise-03-send-one-return/check.py week-05/day-01/answers/exercise-03-send-one-return/values.json

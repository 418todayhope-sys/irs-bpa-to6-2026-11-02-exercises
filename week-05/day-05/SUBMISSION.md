# How to hand in the week 5 Challenge

Your fork is your hand-in. The grader reads only the files in it, at the commit you turn in.

## 1. Sync your fork (before you start)

Why: the course added this folder after you made your fork. Only a sync brings it into your copy.

1. Open your fork on GitHub (`github.com/<your account>/irs-bpa-to6-2026-11-02-exercises`).
2. Click **Sync fork**, then **Update branch**.
3. In Databricks, in your Git folder of the course, click the branch name, then **Pull**.

You should see `week-05/day-05/` with `challenge.ipynb` in it. If not, ask the trainer.

## 1b. Turn on session capture (if you use Codex)

Why: the course records your AI coding sessions with your code. The record isn't graded in this Challenge, but without this step nothing is recorded.

If you use Codex on the Workstation for any part, do this once, in your clone of your fork on the Workstation, before you start:

1. Run `entire version`. It prints a version. If it doesn't, ask the trainer to install Entire (the session-capture tool).
2. Run `entire enable --agent codex`. Then `entire status` says Entire is enabled.
3. Commit what it adds, then push from the Workstation, so your sessions travel with your code:

   ```bash
   git add .entire .codex
   git commit -m "Turn on session capture"
   git push
   ```

Work you do in Databricks itself isn't recorded this way. Before pushing from one place, pull the commits you pushed from the other (Databricks Git folder: branch name, then **Pull**; Workstation: `git pull`).

## 2. Push your work

1. In your Git folder, click the branch name.
2. Tick only the files you changed or made in `week-05/day-05/`; leave changes from other days unticked: `scoring.py`, `test_scoring.py`, `contract.md`, `health.md`, `calls.json`, `comparison.csv`, `drift.json`, `readback.json`, `challenge.ipynb`.
3. Write a short message, such as "Week 5 Challenge", then **Commit & Push**.

Check on GitHub that your fork shows the new commit.

## 3. Turn it in on Classroom

1. On your fork's GitHub page, copy its address (`https://github.com/<your account>/irs-bpa-to6-2026-11-02-exercises`). Use the base address: no `/tree/...` or `/blob/...` after it.
2. Click the commit count or the latest commit, and copy the commit's full ID (40 characters).
3. In the Classroom assignment, paste both in a private comment or the answer box, then click **Turn in**.

If you push again after turning in, unsubmit, paste the new commit ID, and turn in again.

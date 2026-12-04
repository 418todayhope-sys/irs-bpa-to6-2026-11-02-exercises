# Exercise 3: Send one return to the class's endpoint, change one value, then leave a field out (we do)

**Goal:** After this exercise, you can send one return to an endpoint and read its answer: a score, or a message for a missing field.

**Scenario:** Tuesday's code will send this request. You send it by hand first, then see what one changed value does to the score, and what happens when a field is missing.

**(we do):** you do the steps that the trainer just showed, on your own screen.

**AI tool:** none.

**Where you work:** **Query endpoint**, on the endpoint's page under **Serving**, sends each request by hand, with no code. You type in cell 2 of this notebook, `week-05/day-01/exercise-03-send-one-return/exercise.ipynb`, in your Git folder of the course. Close each tip or Genie Code offer. If a cell shows Genie Code's **Quick Fix** with **Accept & Run**, click **Reject**. It can rewrite what you typed in cell 2.

**Done when:** cell 3 prints `Done:`: your first score is the endpoint's, the fields you name are the request's, and cell 2 holds `i_expect` and the message.

**Cells:** a cell's number is the `# N.` comment on its first line, not Databricks' gray number.

**Optional part:** Finished early? Cell 4 asks one more question.

**What you need to know first:**

- An endpoint is a model that Databricks keeps running at a web address. A request goes to it; a response comes back.
- A request body is the data a request carries, here in JSON: names and values in braces `{ }`, lists in brackets `[ ]`.
- A field is one named value of a return, such as `wages_amt`: one of the model's twelve features from week 4.
- The signature, saved with the model, lists the fields it takes. The day's reading (today's text on the week page): "Think of it as a contract that specifies exactly what data your model expects and what it will return."

**What you have:**

- `request.json`, beside this notebook: the body for one return that the course made up. Cell 1 prints it.
- `check.py`, beside this notebook, which cell 3 runs.
- The class's endpoint, `trainer-case-selection`, which the trainer runs. It serves the course's model. Cell 1 prints its name.

**Start from:** this notebook, pulled today, as the course gives it: in your Git folder of the course, open `week-05/day-01/exercise-03-send-one-return/exercise.ipynb`. Attach the compute (the machine that runs cells) that the trainer names. To start again, copy cell 2 from this README and run cell 1.

### Before step 1. Pull today's files

Why: the course changes its exercises between days, and only a pull brings the current version into your copy.

1. In your Git folder of the course, click the branch name beside the notebook's name.
2. Click **Pull**. Then close the dialog.

You should see the folder `exercise-03-send-one-return` under `week-05/day-01`, and this notebook, `exercise.ipynb`, in it. If the folder has another name, your copy is out of date: pull again, or ask the trainer.

### Step 1. Send the given return

Why: cell 3 compares your first score with the endpoint's answer for this request, which Tuesday's code will send.

Where: cell 1 prints the body, Query endpoint sends it, and cell 2 keeps the answer for cell 3.

1. Run cell 1. It prints the class's endpoint's name, `trainer-case-selection`, then the request body: `columns` holds the twelve field names, `data` one return, each number at its name's place.
2. Copy the whole body, from the first `{` to the last `}`.
3. In the workspace's left sidebar, click **Serving**.
4. Click `trainer-case-selection`, the class's endpoint. You should see its state: **Ready**. If not, see "If the endpoint does not answer".
5. Click **Query endpoint**, at the top right of the endpoint's page.
6. Click the **Browser** tab.
7. Replace the text in the request box with the body.
8. Click **Send Request**.
9. Read the response, under the request: `predictions` and a list with one value, the score. For this model the score is `yes` or `no`, not a number from 0 to 1: its prediction of week 4's label `exam_changed_tax`.
10. In cell 2, type the value as `first_score`. Brackets and quotes around it do not matter.

You should see `yes` or `no` in cell 2. Do not run cell 2 yet.

Notebook cell 1:

```python
# 1. The class's endpoint, and the request body for one made-up return. You do not need to change this cell.
ENDPOINT = "trainer-case-selection"  # the one endpoint the class calls; the trainer runs it
import json, os, sys
folder = os.getcwd()  # this notebook's folder; the answer's copy uses the exercise's folder
if not os.path.exists(os.path.join(folder, "request.json")):
    folder = os.path.join(folder, "..", "..", "exercise-03-send-one-return")
sys.path.insert(0, folder)  # for cell 3

body = json.loads(open(os.path.join(folder, "request.json"), encoding="utf-8").read())
print("The class's endpoint:", ENDPOINT)
print(json.dumps(body))
```

### Step 2. Change one value and send again

Why: one changed value shows whether one field moves the model's answer: a push, as week 4 called it.

Where: Query endpoint, which still holds the body, then cell 2.

1. Under `data`, change one number, keeping its place and the commas. If unsure, change `other_income_amt`, the fourth number, from `22860` to `0`: no other income.
2. Leave the other numbers as they are, `total_income` too.
3. Click **Send Request**.
4. In cell 2, type the field that you changed as `changed_field`.
5. Type the new value under `predictions` as `second_score`.

You should see one value under `predictions`: the same word, or the other.

### Step 3. Predict: a score, or a message?

Why: a prediction made before you send tests what you understood of the signature.

Where: cell 2, which cell 3 reads.

1. Type what a body with one field left out will get back, as `i_expect`: `a score` or `a message`.

You should see your prediction after `i_expect`.

### Step 4. Leave a field out

Why: this shows the endpoint's answer to a request that breaks the signature, which Tuesday's code must handle.

Where: as in step 1: cell 1, Query endpoint, then cell 2.

1. Run cell 1 again for the given return.
2. Copy the body.
3. Replace the text in the request box with the body.
4. In `columns`, delete the last name, `"deduction_to_agi"`, and the comma before it.
5. In the row, delete the last number, `0.459`, and the comma before it.
6. Click **Send Request**.
7. Read the response. It has no `predictions`, but `"error_code": "BAD_REQUEST"` and a long `message`: it starts `Failed to enforce schema of data`, shows your row and the twelve required fields, and ends by naming the missing field: `Model is missing inputs [...]`.
8. In cell 2, type the field that you deleted as `removed_field`.
9. Copy the message's last sentence into cell 2 as `message`.
10. Run cell 2.

You should see your two scores, then the deleted field, your prediction and the message.

Notebook cell 2:

```python
# 2. Your results. Type each one between the quotes. Run this cell in step 4.
first_score = ""       # step 1: the value under predictions
changed_field = ""     # step 2: the field you changed
second_score = ""      # step 2: the value after the change
i_expect = ""          # step 3: a score, or a message
removed_field = ""     # step 4: the field you deleted
message = ""           # step 4: the message's last sentence

print(f"Score: {first_score}. After {changed_field} changed: {second_score}.")
print(f"Without {removed_field}, you expected {i_expect}, and the endpoint said: {message}")
```

### Step 5. Check

Why: cell 3 asks the endpoint itself, to check that your first score is its answer.

Where: cell 3.

1. Run cell 3. It sends the given body to the class's endpoint again and compares the score with yours.
2. If it prints `Not yet:`, each line under it ends with the step to do again. Do it.
3. Run cell 2, then cell 3 again.

You should see `Done:`, the endpoint's name, your two scores and the deleted field.

Notebook cell 3:

```python
# 3. Check. You do not need to read this code. It runs check.py, beside this notebook.
import check

print(check.in_notebook(globals()))
```

### If the endpoint does not answer

Do this if one of these is true:

- The endpoint's state is not **Ready**.
- **Send Request** waits for more than a minute.
- The response to the given body is an error.

1. Look at the endpoint's state on the **Serving** page. An endpoint with scale to zero on stops while no request comes, and the next request waits while it starts again.
2. If it is still not ready after a few minutes, tell the trainer: only the trainer can start it again.
3. If the response to the given body is an error, copy the body from cell 1 again: a deleted character changes the JSON.

### Finished early?

Optional: cell 3 does not check it.

1. Send the given body with one other change at a time.
2. In cell 4, write one field whose change left the score as it was, and one field whose change moved it.
3. Run cell 4.

Notebook cell 4:

```python
# 4. Optional: one field that left the score as it was, one that moved it.
same_score = ""
moved_score = ""

print("Same:", same_score or "(empty)", "| Moved:", moved_score or "(empty)")
```

### Afterwards, together

1. A push is how far one feature moves one return's score up or down (week 4). Why did one changed value move the score as it did?
2. Why does the endpoint refuse a missing field, not guess it?
3. A token is a secret string that proves who is calling. What will Tuesday's code need that Query endpoint did not ask for?

The answer, after you try: [`answers/exercise-03-send-one-return`](https://github.com/GitRollTraining/irs-bpa-to6-2026-11-02-exercises/tree/main/week-05/day-01/answers/exercise-03-send-one-return).

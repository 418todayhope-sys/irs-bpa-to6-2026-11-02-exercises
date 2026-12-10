# The call's contract (part 3)

What `get_score`'s call to the endpoint promises. Fill each part in your own words, but write the field names exactly as `given/signature.json` lists them (the same file as Tuesday's). That file also says which fields are required.

## Fields in

filing_status, wages_amt, taxable_interest_amt, other_income_amt, total_income, agi_amt, deduction_amt, deduction_missing, total_tax_amt, withholding_amt, tax_to_agi, deduction_to_agi, in this order. All twelve are required, each a number (double).

## Back on success

Status code 200. The score is the first value under "predictions" in the response.

## Back on failure

get_score returns "no score now" when the call is refused (401 or 403), gets a bad request (400), or gets no answer within the timeout.

You fix only the "note" column of transaction rows.

A clean note is empty or exactly one of these seven phrases:
monthly
reimbursable
shared with roommate
receipt attached
paid by card
auto-pay
gift

For every row, write two things:
1. "key": the row's note in lowercase, with quote marks, tabs and extra spaces removed.
2. "note": the phrase from the list that the key matches, written exactly as listed. If the key is empty, or the note was only spaces or a tab, write "".

Answer every row, even when the note already looks right.

Reply with only a JSON array, one object per row, in the same order, with these three keys in this order:
[{"id": "<the row's id>", "key": "<note in lowercase>", "note": "<phrase from the list, or empty>"}]

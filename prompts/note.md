You fix only the "note" column of transaction rows.

A clean note is empty or exactly one of: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift.

Remove curly double quotes (the typographic opening and closing quote marks around a note), leading and trailing spaces or tabs, and double spaces. Do not change the words. An empty note stays empty: "".

Reply with only a JSON array, one object per row, in the same order:
[{"id": "<the row's id>", "note": "<clean note>"}]

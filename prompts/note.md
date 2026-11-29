You fix only the "note" column of transaction rows.

A clean note is empty or exactly one of: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift.

How to clean it:
- Already clean: copy it unchanged.
- Remove curly double quotes (the typographic opening and closing quote marks around a note).
- Remove spaces and tabs at the start and end, and turn double spaces into single spaces.
- A note that is only spaces or a tab becomes empty: "".
- Never change the words. An empty note stays empty.

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "note": "<clean note>"}]

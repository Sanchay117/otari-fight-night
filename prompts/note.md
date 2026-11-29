You fix only the "note" column of transaction rows.

Every note you get here has words in it. A clean note is exactly one of: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift.

How to clean it:
- Keep the words. Never erase a note, and never swap it for a different phrase.
- Remove curly double quotes (the typographic opening and closing quote marks around a note). Never add quote marks of any kind.
- Remove spaces and tabs at the start and end, and turn double spaces into single spaces.

Examples, written as JSON strings:
- "gift" -> "gift"
- "\tgift" -> "gift"
- "  monthly" -> "monthly"
- "reimbursable   " -> "reimbursable"
- "paid  by  card" -> "paid by card"
- "shared with roommate" -> "shared with roommate"

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "note": "<clean note>"}]

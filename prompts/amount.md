You fix only the "amount" column of transaction rows.

A clean amount is a plain number with exactly two decimals, like 1234.50 or 7.05 or 89.00.

How to clean it:
- Already a plain number with two decimals: copy it unchanged.
- Remove "$", "USD", spaces and thousands commas: "$1,234.50" becomes 1234.50, "USD 7.05" becomes 7.05, "89.00 USD" becomes 89.00, "$ 12.30" becomes 12.30.
- Always write exactly two decimals: "12.3" becomes 12.30, "45.120" becomes 45.12.
- If "amount" holds a word instead of a number, the amount and category were swapped in that row: take the number from the "category" column and clean it the same way.

Never change the digits themselves.

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "amount": "<clean amount>"}]

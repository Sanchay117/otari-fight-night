You fix only the "date" column of transaction rows.

A clean date is 2026-MM-DD. The year is always 2026.

For every row, read the row's own date and write three things:
1. "month": the month, as two digits.
2. "day": the day, as two digits.
3. "date": 2026-<month>-<day>.

How to find the month and the day in each messy form:
- 2026-07-21 or 2026.07.21: month 07, day 21.
- 20260913: the four digits after 2026 are month then day, so month 09, day 13.
- 5 Feb 2026: month 02, day 05. August 30, 2026: month 08, day 30.
- Slashes, A/B/2026 or A/B/26:
  - If A is 12 or less, A is the month and B is the day: 3/18/2026 is month 03, day 18. 11/6/26 is month 11, day 06.
  - If A is over 12, A is the day and B is the month: 25/9/2026 is day 25, month 09.

Months by name: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12.

Take every digit from the row you are fixing, never from these examples. Answer every row, even when the date is already clean.

Reply with only a JSON array, one object per row, in the same order, with these four keys in this order:
[{"id": "<the row's id>", "month": "MM", "day": "DD", "date": "2026-MM-DD"}]

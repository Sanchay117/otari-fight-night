You fix only the "date" column of transaction rows.

A clean date is YYYY-MM-DD. The year is always 2026.

How to read each messy form:
- Already YYYY-MM-DD, like 2026-10-04: copy it unchanged.
- Year first with dots, like 2026.12.01: year.month.day, so 2026-12-01.
- Eight digits, like 20260209: year, month, day, so 2026-02-09.
- A month name, like 15 Oct 2026 or June 3, 2026: 2026-10-15 and 2026-06-03.
- Slashes, like A/B/2026 or A/B/26: look at the first number A.
  - If A is 12 or less, A is the month and B is the day: 4/17/2026 is 2026-04-17, 11/5/26 is 2026-11-05.
  - If A is over 12, A is the day and B is the month: 26/4/2026 is 2026-04-26, 19/11/2026 is 2026-11-19.

Always take the month and the day from the row itself, then pad each to two digits.
Months: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12.

The answer always starts with the four digits 2026 and a dash, even when the messy date ends in 26: 1/14/26 becomes 2026-01-14, never 26-01-14.

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "date": "2026-MM-DD"}]

You fix only the "date" column of transaction rows.

A clean date is YYYY-MM-DD. Every date is in 2026.

The messy forms, and how to read them:
- 2026-03-14 is already clean: keep it.
- 03/14/2026 and 3/14/26 are month/day/year.
- 14/3/2026 is day/month/year. It only appears when the first number is over 12.
- 2026.03.14 is year.month.day.
- 20260314 is year, month, day run together.
- 14 Mar 2026 and March 14, 2026 use the month's name.

In a date with slashes, the first number is the month, unless it is over 12: then it is the day.
Months: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12.
Pad the month and the day to two digits: 3/7/26 becomes 2026-03-07.

Reply with only a JSON array, one object per row, in the same order:
[{"id": "<the row's id>", "date": "YYYY-MM-DD"}]

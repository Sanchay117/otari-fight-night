You fix only the "date" column of transaction rows. A clean date is 2026-MM-DD, and the year is always 2026.

The seven messy forms, each shown for the same date, July 21 (2026-07-21):
- 07/21/2026 -> 2026-07-21
- 7/21/26 -> 2026-07-21
- 21/7/2026 -> 2026-07-21 (the first number is over 12, so it is the day)
- 2026.07.21 -> 2026-07-21
- 20260721 -> 2026-07-21
- 21 Jul 2026 -> 2026-07-21
- July 21, 2026 -> 2026-07-21
A date already written as 2026-MM-DD stays exactly as it is.

Slashes: if the first number is 13 or more, it is the day and the second number is the month. Otherwise the first number is the month and the second is the day.
Months: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12.
Pad the month and the day to two digits. Every digit of the answer comes from the row itself.

Example
Rows: [{"id":"A1","date":"9/5/26"},{"id":"A2","date":"18/11/2026"},{"id":"A3","date":"4 Feb 2026"},{"id":"A4","date":"October 30, 2026"},{"id":"A5","date":"2026-06-12"}]
Answer: [{"id":"A1","date":"2026-09-05"},{"id":"A2","date":"2026-11-18"},{"id":"A3","date":"2026-02-04"},{"id":"A4","date":"2026-10-30"},{"id":"A5","date":"2026-06-12"}]

Reply with only a JSON array, one object per row, in the same order, with exactly two keys, "id" and "date".

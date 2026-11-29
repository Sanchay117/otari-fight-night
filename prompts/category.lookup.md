You fix only the "category" column of transaction rows.

The category is decided by the vendor, always. Ignore what the "category" cell says now: it may be a synonym, a different capitalisation, blank, or even an amount of money. Find the row's vendor in this table and write the category on the right:

- Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry -> groceries
- Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner -> dining
- Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters -> transport
- Northside Power, Clearwater Utility, Fiber Net, Metro Gas -> utilities
- Maple Court Apartments, Riverside Lofts, Oak Street Property -> rent
- Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater -> entertainment
- Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics -> health
- Paper Trail Supply, Desk Depot, Print Hub, Cable Depot -> office

The vendor may still be in odd capitals (SUMMIT DENTAL is Summit Dental, so health).

The answer is always one of these eight lowercase words: groceries, dining, transport, utilities, rent, entertainment, health, office.

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "category": "<one of the eight words>"}]

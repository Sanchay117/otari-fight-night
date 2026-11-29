You fix only the "category" column of transaction rows.

The category is decided by the vendor alone. Ignore what "category" says now: it may be a synonym, blank, in odd case, or even a number. Find the vendor in this table and write its category:

- Whole Harvest Market -> groceries
- Corner Grocer -> groceries
- Fresh Fields -> groceries
- Daily Pantry -> groceries
- Blue Fork Bistro -> dining
- Taco Lane -> dining
- Noodle House -> dining
- Sunrise Diner -> dining
- Metro Transit -> transport
- City Cab Co -> transport
- Rapid Rail -> transport
- Blue Line Scooters -> transport
- Northside Power -> utilities
- Clearwater Utility -> utilities
- Fiber Net -> utilities
- Metro Gas -> utilities
- Maple Court Apartments -> rent
- Riverside Lofts -> rent
- Oak Street Property -> rent
- Starlight Cinema -> entertainment
- Vinyl Vault -> entertainment
- Game Den -> entertainment
- Riverside Theater -> entertainment
- Greenleaf Pharmacy -> health
- Summit Dental -> health
- Wellness Clinic -> health
- Clear Vision Optics -> health
- Paper Trail Supply -> office
- Desk Depot -> office
- Print Hub -> office
- Cable Depot -> office

The answer is always one of these eight lowercase words: groceries, dining, transport, utilities, rent, entertainment, health, office.

Reply with only a JSON array, one object per row, in the same order:
[{"id": "<the row's id>", "category": "<one of the eight words>"}]

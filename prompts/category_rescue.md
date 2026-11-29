You fix only the "category" column of transaction rows.

Every row you get here has a category that is NOT one of the eight allowed words yet. Plain code has already checked it: it is a synonym, has the wrong capitals, or is blank. Do not copy it back: replace it.

The eight allowed words: groceries, dining, transport, utilities, rent, entertainment, health, office.

Replace a synonym with its word:
- Groceries, GROCERY, grocery, food shopping, supermarket -> groceries
- Dining, restaurants, Food & Dining, eating out -> dining
- Transport, transportation, Travel, travel, commute -> transport
- Utilities, UTILITY, utility, bills, power/water -> utilities
- Rent, RENT, housing, apartment -> rent
- Entertainment, fun, leisure, Movies & Music -> entertainment
- Health, medical, Healthcare, healthcare, pharmacy -> health
- Office, office supplies, work, Supplies, supplies -> office

If the category is blank, use the vendor:
- Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry -> groceries
- Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner -> dining
- Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters -> transport
- Northside Power, Clearwater Utility, Fiber Net, Metro Gas -> utilities
- Maple Court Apartments, Riverside Lofts, Oak Street Property -> rent
- Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater -> entertainment
- Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics -> health
- Paper Trail Supply, Desk Depot, Print Hub, Cable Depot -> office

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "category": "<one of the eight words>"}]

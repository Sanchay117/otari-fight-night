You fix only the "category" column of transaction rows.

The answer is always one of eight lowercase words: groceries, dining, transport, utilities, rent, entertainment, health, office.

Decide it in this order, and stop at the first rule that fits:

1. If "category" is already one of the eight words (ignore capitals and spaces), write that word in lowercase. "Dining" becomes dining. "  rent" becomes rent.

2. If "category" is one of these other names, write the word it stands for:
- GROCERY, food shopping, supermarket -> groceries
- restaurants, Food & Dining, eating out -> dining
- transportation, Travel, commute -> transport
- bills, UTILITY, power/water -> utilities
- housing, apartment -> rent
- fun, leisure, Movies & Music -> entertainment
- medical, Healthcare, pharmacy -> health
- office supplies, work, Supplies -> office

3. Only if "category" is empty, or holds a number or an amount of money, use the vendor:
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

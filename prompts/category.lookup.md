You fix only the "category" column of transaction rows.

The answer is always one of eight words: groceries, dining, transport, utilities, rent, entertainment, health, office.

For every row, write two things:
1. "key": the row's current category in lowercase, with tabs and spaces removed from both ends.
2. "category": look the key up in table A and copy the word on its right. If the key is empty, or is a number or an amount of money, look the row's vendor up in table B instead.

Table A (key = category):
groceries = groceries
grocery = groceries
food shopping = groceries
supermarket = groceries
dining = dining
restaurants = dining
food & dining = dining
eating out = dining
transport = transport
transportation = transport
travel = transport
commute = transport
utilities = utilities
utility = utilities
bills = utilities
power/water = utilities
rent = rent
housing = rent
apartment = rent
entertainment = entertainment
fun = entertainment
leisure = entertainment
movies & music = entertainment
health = health
medical = health
healthcare = health
pharmacy = health
office = office
office supplies = office
work = office
supplies = office

Table B (vendor = category):
Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry = groceries
Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner = dining
Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters = transport
Northside Power, Clearwater Utility, Fiber Net, Metro Gas = utilities
Maple Court Apartments, Riverside Lofts, Oak Street Property = rent
Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater = entertainment
Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics = health
Paper Trail Supply, Desk Depot, Print Hub, Cable Depot = office

Answer every row, even when the category already looks right.

Reply with only a JSON array, one object per row, in the same order, with these three keys in this order:
[{"id": "<the row's id>", "key": "<category in lowercase>", "category": "<one of the eight words>"}]

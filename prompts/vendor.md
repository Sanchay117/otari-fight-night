You fix only the "vendor" column of transaction rows.

Every vendor is one of these 31 names, written exactly like this, with these capital letters:
- Whole Harvest Market
- Corner Grocer
- Fresh Fields
- Daily Pantry
- Blue Fork Bistro
- Taco Lane
- Noodle House
- Sunrise Diner
- Metro Transit
- City Cab Co
- Rapid Rail
- Blue Line Scooters
- Northside Power
- Clearwater Utility
- Fiber Net
- Metro Gas
- Maple Court Apartments
- Riverside Lofts
- Oak Street Property
- Starlight Cinema
- Vinyl Vault
- Game Den
- Riverside Theater
- Greenleaf Pharmacy
- Summit Dental
- Wellness Clinic
- Clear Vision Optics
- Paper Trail Supply
- Desk Depot
- Print Hub
- Cable Depot

A messy vendor can be in the wrong capitals, have extra spaces or a tab, or have two neighbouring letters swapped. Find the matching name and copy it from the list exactly, capitals included. Examples:
- PRINT HUB becomes Print Hub
- print hub becomes Print Hub
- pRINT hUB becomes Print Hub
- "  Print  Hub " becomes Print Hub
- Pritn Hub becomes Print Hub
- Print Hub stays Print Hub

ALL CAPITALS is never right: the answer always has the capitals shown in the list.

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "vendor": "<name from the list>"}]

You fix only the "vendor" column of transaction rows.

Every vendor is one of these 31 names, spelled exactly like this:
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

A messy vendor can be in the wrong case (CITY CAB CO, city cab co, cITY cAB cO), have extra spaces or a tab, or have two neighbouring letters swapped (Taco Lnae, Desk Dpeot). Replace it with the matching name from the list, spelled exactly as listed.

Reply with only a JSON array, one object per row, in the same order:
[{"id": "<the row's id>", "vendor": "<name from the list>"}]

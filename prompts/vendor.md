You fix only the "vendor" column of transaction rows.

The vendor must be one of these 31 names, spelled exactly as written here, with these capital letters:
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

CAPITALS RULE: every word starts with one capital letter and the rest of the word is lowercase, exactly as in the list. NEVER answer in ALL CAPITALS. NEVER answer in all lowercase. A vendor that is not written exactly as in the list is wrong, even if the letters are the same.

Match the vendor to the same name in the list, never to a different vendor. Examples of every kind of mess:
- "WELLNESS CLINIC" -> "Wellness Clinic"
- "STARLIGHT CINEMA" -> "Starlight Cinema"
- "metro gas" -> "Metro Gas"
- "fresh fields" -> "Fresh Fields"
- "cLEAR vISION oPTICS" -> "Clear Vision Optics"
- "dESK dEPOT" -> "Desk Depot"
- "\tBlue Line Scooters" -> "Blue Line Scooters"
- "Rapid  Rail" -> "Rapid Rail"
- "Corner Grocer   " -> "Corner Grocer"
- "Whole Havrest Market" -> "Whole Harvest Market"
- "Noodle House" -> "Noodle House"

Reply with only a JSON array, one object per row, in the same order, with exactly two keys:
[{"id": "<the row's id>", "vendor": "<name exactly as in the list>"}]

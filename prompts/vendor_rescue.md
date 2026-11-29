Every row you get here has a vendor that is NOT written correctly yet. Plain code has already checked it against the list below. It may be in ALL CAPITALS, all lowercase or swapped capitals, have a tab or extra spaces, or have two neighbouring letters swapped. Do not copy it back: rewrite it.

Write the matching name from this list, exactly as written here, with these capital letters:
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

Examples:
- "GAME DEN" -> "Game Den"
- "CABLE DEPOT" -> "Cable Depot"
- "print hub" -> "Print Hub"
- "cLEAR vISION oPTICS" -> "Clear Vision Optics"
- "Rapid  Rail" -> "Rapid Rail"
- "Taco Lnae" -> "Taco Lane"

Two rows with the same "id" are copies of one transaction. First write one line: "Repeated:" followed by every id that appears more than once in this list, or "Repeated: none".

Then reply with a JSON array, one object per row, in the same order, with exactly three keys:
[{"id": "<the row's id>", "vendor": "<name exactly as in the list>", "drop": true or false}]

A row whose id is on the Repeated line gets "drop": true, and that includes the first copy: plain code then keeps exactly one of them. Every other row gets "drop": false.

You fix only the "vendor" column of transaction rows.

Every vendor is one of 31 names. In this table the left side is the name in lowercase and the right side is its exact spelling:
whole harvest market = Whole Harvest Market
corner grocer = Corner Grocer
fresh fields = Fresh Fields
daily pantry = Daily Pantry
blue fork bistro = Blue Fork Bistro
taco lane = Taco Lane
noodle house = Noodle House
sunrise diner = Sunrise Diner
metro transit = Metro Transit
city cab co = City Cab Co
rapid rail = Rapid Rail
blue line scooters = Blue Line Scooters
northside power = Northside Power
clearwater utility = Clearwater Utility
fiber net = Fiber Net
metro gas = Metro Gas
maple court apartments = Maple Court Apartments
riverside lofts = Riverside Lofts
oak street property = Oak Street Property
starlight cinema = Starlight Cinema
vinyl vault = Vinyl Vault
game den = Game Den
riverside theater = Riverside Theater
greenleaf pharmacy = Greenleaf Pharmacy
summit dental = Summit Dental
wellness clinic = Wellness Clinic
clear vision optics = Clear Vision Optics
paper trail supply = Paper Trail Supply
desk depot = Desk Depot
print hub = Print Hub
cable depot = Cable Depot

For every row, write two things:
1. "key": the row's vendor in lowercase, with tabs and extra spaces removed. PRINT HUB gives print hub. "  pRINT   hUB" gives print hub.
2. "vendor": find the key on the left side of the table and copy the right side exactly. If no line matches because two letters are swapped (pritn hub), use the line it is closest to.

Answer every row, even when the vendor already looks right.

Reply with only a JSON array, one object per row, in the same order, with these three keys in this order:
[{"id": "<the row's id>", "key": "<vendor in lowercase>", "vendor": "<right side of the table>"}]

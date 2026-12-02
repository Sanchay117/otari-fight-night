# Submission: column-lock

**Same model as the stock team, `qwen2.5:3b` (1.93 GB), on the same machine: 93.3% mean net repair over five seeds against the stock team's 45.2%, a margin of +48.0 points.** In those five fights it broke 3 clean cells; the stock team broke 66.

**The idea in brief.** The kit's `vote` stage, given a single model, writes back only its own `column`, so it works as a write-lock: one locked stage per column means a model that garbles a row can't break a clean cell anywhere else. Then, for the two columns whose right answers are a closed list (31 vendors, 8 categories), a `route`, which is an exact match with no model in it, sends only the answers that still aren't on the list to a second-look stage.

## 1. Fight card

| Seed | column-lock | Stock | Delta | Problems fixed | Clean cells broken (stock) | Dups kept | Request seconds (stock) | Net repair per GB (stock) | Card |
|---|---|---|---|---|---|---|---|---|---|
| 12345 | **95.1%** | 19.8% | **+75.3** | 77 / 81 | 0 (22) | 1 | 79 (66) | 49.3 (10.3) | [seed-12345](cards/seed-12345.md) |
| 20261120 | **87.5%** | 36.4% | **+51.1** | 77 / 88 | 0 (20) | 0 | 81 (81) | 45.3 (18.9) | [seed-20261120](cards/seed-20261120.md) |
| 20261128 | **97.1%** | 61.9% | **+35.2** | 102 / 105 | 0 (5) | 0 | 85 (75) | 50.3 (32.1) | [seed-20261128](cards/seed-20261128.md) |
| 4242 | **92.5%** | 51.6% | **+40.9** | 89 / 93 | 3 (10) | 0 | 78 (77) | 47.9 (26.7) | [seed-4242](cards/seed-4242.md) |
| 777 | **94.1%** | 56.5% | **+37.6** | 80 / 85 | 0 (9) | 0 | 81 (78) | 48.8 (29.3) | [seed-777](cards/seed-777.md) |
| **Mean** | **93.3%** | 45.2% | **+48.0** | | **3 (66)** in total | 1 in total | 81 (76) | **48.3** (23.5) | |

Seed 12345 is the file most entrants publish; the other four are seeds other entrants published, so the numbers can be compared side by side. Every card has team sha `da4bda9e70a7`, stock sha `13571dac3037`, referee `f8ffb651e804` at git `c90c3df`, `qwen2.5:3b` digest `357c53fb659c`, 100% of requests served locally, and a clean answer-key check. How they were made, and how to check them, is in [section 2, Integrity](#integrity-how-these-cards-were-made-and-how-to-check-them).

<details>
<summary><b>The seed 12345 card, exactly as generated</b> (click to open)</summary>

# Fight card: Otari Fight Night

**column-lock** beat the stock team by **+75.3 points**: net repair 95.1% vs 19.8% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T10:40:22+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 6.6.159+ (x86_64)
- CPU: Intel(R) Xeon(R) CPU @ 2.20GHz
- RAM: 53 GB
- GPU: NVIDIA L4 (23034 MiB)
- Ollama 0.40.19, Otari unknown at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 19.8% | **95.1%** (+75.3) |
| Problems fixed | 38 / 81 | 77 / 81 |
| Clean cells broken | 22 | 0 |
| Cells exactly right (reference) | 75.5% | 96.8% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 37 |
| Request seconds (including failures) | 66.1 | 79.3 |
| Requests | 12 | 82 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 10.3 | 49.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 60.0%, vendor 23.5%, amount 84.6%, category 35.7%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 88.2%, amount 100.0%, category 92.9%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 82 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 47370 |
| Completion tokens | 6498 | 7425 |
| Avg gateway latency (ms) | 5488 | 948 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 3 | 0.3 | 0 | 0 |
| vendor | qwen2.5:3b | 11 | 55 | 11.6 | 0 | 0 |
| amount | qwen2.5:3b | 11 | 52 | 12.2 | 0 | 0 |
| category | qwen2.5:3b | 7 | 52 | 9.8 | 0 | 0 |
| date | qwen2.5:3b | 11 | 51 | 14.1 | 0 | 0 |
| note | qwen2.5:3b | 7 | 51 | 9.2 | 1 | 0 |
| vendor_rescue | qwen2.5:3b | 1 | 9 | 2.1 | 1 | 0 |
| category_rescue | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_whole_harvest_market | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_corner_grocer | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_daily_pantry | qwen2.5:3b | 1 | 4 | 0.8 | 0 | 0 |
| dups_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_taco_lane | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_noodle_house | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_sunrise_diner | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_metro_transit | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_city_cab_co | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_rapid_rail | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_blue_line_scooters | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_clearwater_utility | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_fiber_net | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_metro_gas | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_maple_court_apartments | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_riverside_lofts | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_oak_street_property | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_starlight_cinema | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_vinyl_vault | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_game_den | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_summit_dental | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_wellness_clinic | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_paper_trail_supply | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_desk_depot | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_print_hub | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups2_groceries | qwen2.5:3b | 1 | 10 | 1.7 | 0 | 0 |
| dups2_dining | qwen2.5:3b | 1 | 7 | 1.7 | 0 | 0 |
| dups2_transport | qwen2.5:3b | 1 | 7 | 1.3 | 0 | 0 |
| dups2_utilities | qwen2.5:3b | 1 | 6 | 1.1 | 0 | 0 |
| dups2_rent | qwen2.5:3b | 1 | 7 | 1.5 | 0 | 0 |
| dups2_entertainment | qwen2.5:3b | 1 | 5 | 0.9 | 0 | 0 |
| dups2_health | qwen2.5:3b | 1 | 6 | 1.1 | 0 | 0 |
| dups2_office | qwen2.5:3b | 1 | 4 | 0.8 | 0 | 0 |
| dups2_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 203 | 21 | 0.4% | 0.3% | ollama: 1 |
| vendor | 8629 | 1093 | 17.7% | 14.7% | ollama: 11 |
| amount | 6339 | 1154 | 13.7% | 15.4% | ollama: 11 |
| category | 5309 | 927 | 11.4% | 12.4% | ollama: 7 |
| date | 9095 | 1359 | 19.1% | 17.8% | ollama: 11 |
| note | 4867 | 862 | 10.5% | 11.6% | ollama: 7 |
| vendor_rescue | 950 | 196 | 2.1% | 2.6% | ollama: 1 |
| category_rescue | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_whole_harvest_market | 306 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_corner_grocer | 308 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_daily_pantry | 420 | 71 | 0.9% | 1.0% | ollama: 1 |
| dups_blue_fork_bistro | 309 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_taco_lane | 360 | 54 | 0.8% | 0.8% | ollama: 1 |
| dups_noodle_house | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_sunrise_diner | 252 | 20 | 0.5% | 0.3% | ollama: 1 |
| dups_metro_transit | 306 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_city_cab_co | 367 | 54 | 0.8% | 0.8% | ollama: 1 |
| dups_rapid_rail | 250 | 20 | 0.5% | 0.3% | ollama: 1 |
| dups_blue_line_scooters | 252 | 20 | 0.5% | 0.3% | ollama: 1 |
| dups_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_clearwater_utility | 368 | 54 | 0.8% | 0.7% | ollama: 1 |
| dups_fiber_net | 252 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_metro_gas | 252 | 20 | 0.5% | 0.3% | ollama: 1 |
| dups_maple_court_apartments | 375 | 54 | 0.8% | 0.7% | ollama: 1 |
| dups_riverside_lofts | 315 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_oak_street_property | 257 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_starlight_cinema | 252 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_vinyl_vault | 310 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_game_den | 301 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_greenleaf_pharmacy | 311 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_summit_dental | 254 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_wellness_clinic | 307 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_paper_trail_supply | 305 | 37 | 0.6% | 0.5% | ollama: 1 |
| dups_desk_depot | 252 | 20 | 0.5% | 0.3% | ollama: 1 |
| dups_print_hub | 255 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| dups2_groceries | 747 | 163 | 1.7% | 2.2% | ollama: 1 |
| dups2_dining | 584 | 160 | 1.4% | 2.1% | ollama: 1 |
| dups2_transport | 584 | 122 | 1.3% | 1.6% | ollama: 1 |
| dups2_utilities | 537 | 105 | 1.2% | 1.4% | ollama: 1 |
| dups2_rent | 606 | 147 | 1.4% | 1.9% | ollama: 1 |
| dups2_entertainment | 470 | 88 | 1.0% | 1.2% | ollama: 1 |
| dups2_health | 535 | 105 | 1.2% | 1.4% | ollama: 1 |
| dups2_office | 419 | 71 | 0.9% | 1.0% | ollama: 1 |
| dups2_other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **date** (17.8%). Most tokens: **date** (19.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://localhost:11434`
- Prompt bytes: stock 1746, yours 10395
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `da4bda9e70a7`, stock `13571dac3037`.

</details>

## 2. Team

[`team.yml`](team.yml) and every prompt it uses are in this repo. It has 52 stages, 40 of them small duplicate checks, so it's written by [colab/make_team.py](colab/make_team.py) instead of by hand. That script only writes YAML: the referee reads `team.yml` and the prompt files and nothing else, and the generated file is committed.

### Two failures, two fixes

The first real runs showed two habits of a 3B model, and each part of the team answers one of them.

1. **It garbles rows.** Asked to fix a whole row, it sometimes rewrites cells that were already right. That's how the stock team, which fixes whole rows, broke 66 clean cells over these five fights. **Fix: column locks.** Vendor, amount, category, date and note each get a single-model `vote` stage, and the kit reads back only that stage's column. A reply that garbles the rest of the row changes nothing else. Each reply is just the id and one value, so it stays short. Amount runs before category, because a row with swapped columns keeps its number in the category column until the amount stage takes it back.
2. **It copies what it's shown.** Hand it `GAME DEN` and it hands back `GAME DEN`. Once it writes one answer in the wrong form, it writes the rest of the batch the same way. **Fix: rescue routes.** After the vendor vote, `route_vendor` sends any vendor that isn't exactly one of the 31 names to `vendor_rescue`. After the category vote, `route_category` sends any category that's still a known synonym or blank to `category_rescue`. Every row a rescue sees really is wrong, so its prompt can say so truthfully: "this is not written correctly yet; do not copy it back". Only the failures pay for the second look: on seed 12345 the vendor rescue saw 9 of 55 rows, and the category rescue saw none.

Routes are exact matches, so they can only check a column with a closed list of right answers. Vendor and category have one; amount, date and note don't, so they get one locked vote and no second look.

### The flow

| Order | Stage | Type | What it can change |
|---|---|---|---|
| 1 | `route_junk` → `junk` | route, then map | Rows with an empty id (repeated headers, TOTAL lines, dashes) go to a stage that drops them. Junk never depends on a model's judgement. |
| 2 | `vendor` | vote, batch 5 | vendor only |
| 3 | `route_vendor` → 31 `dups_<vendor>` buckets, or `vendor_rescue` | route (no model), then map | Each bucket marks duplicates (id and drop). `vendor_rescue` writes vendor and drop. |
| 4 | `amount` | vote, batch 5 | amount only |
| 5 | `category` | vote, batch 8 | category only, looked up from the vendor |
| 6 | `route_category` → `category_rescue` | route, then vote | category only |
| 7 | `route_dups_by_category` → 9 `dups2_<category>` buckets | route, then map | Duplicates again (id and drop) |
| 8 | `date`, then `note` | vote, batch 5 and 8 | date only, then note only |

One caveat on the map stages (`junk`, `vendor_rescue` and the duplicate buckets): they are kept narrow by their prompts, not by the kit. A map stage applies every key a reply contains, so if the model added a `note` key, it would be written. The vote stages are the only true locks.

### Why two duplicate passes

Copies of a transaction share an id, but they land far apart in the shuffled file, and the 3B only spots copies that sit close together. So duplicates are checked in small buckets:

- **By vendor**, right after the vendor fix. Copies whose vendor is now the same name end up in a bucket of one to four rows.
- **By category**, after the category fix. A copy whose vendor the vote missed went to `vendor_rescue` instead of its twin's bucket, so the vendor pass never saw the pair. Once category is fixed, the pair meets again in the same category bucket.

On tuning seeds 101–105, adding the category pass took duplicates kept from 6 to 2 (`colab/tune.py`). On official cards it's 1 against 6 (ablations below).

One detail from reading `pipeline.py`: within a batch, the kit applies the first answer for an id to every copy of that id. A prompt that marks only the second copy, as the stock prompt does, therefore keeps both. Ours marks every copy, and the kit keeps one.

**Over-marking, stated plainly.** Our duplicate prompts ask for `drop: true` only on ids that repeat, but the 3B also marks some unique rows. The kit refuses a drop on a unique row and counts it, with no penalty. That happened 37–40 times per fight for us, and 37–50 times for the stock team, whose prompt over-marks too; that's how the stock team keeps 0 duplicates. The ablation cards without the category pass show 17–25, so the second pass adds 12–21 of them. It costs nothing on the score by the referee's design, and we didn't tune for it: the prompts ask for the exact answer.

### Does each idea change the result? Ablation cards

To check, we built two more teams with the same script, each the submitted team with one idea taken out, and ran them as official fights on the same five seeds. The team files are in [teams/ablations/](teams/ablations), and the cards are in [cards/ablations/](cards/ablations). All ten pass `check-card`, and each card's team sha matches its committed file.

| Seed | Submitted | Without the rescue routes | Without the category duplicate pass |
|---|---|---|---|
| 12345 | **95.1%** | 90.1% | 92.6% |
| 20261120 | **87.5%** | 86.4% | 86.4% |
| 20261128 | **97.1%** | 85.7% | 85.7% |
| 4242 | **92.5%** | 88.2% | 91.4% |
| 777 | **94.1%** | 87.1% | 88.2% |
| **Mean** | **93.3%** | 87.5% (−5.8) | 88.9% (−4.4) |
| Mean margin over stock, each on its own card | **+48.0** | +41.0 | +41.8 |
| Duplicates kept, five fights | 1 | 0 | 6 |

- **Without the rescue routes, net repair is lower on all five seeds.** The loss is in the two columns the routes check. Over five fights there were 49 wrong vendor or category cells, against 21 for the submitted team. Vendor repair falls from 83% to 62% on average, and on seed 20261128 from 100% to 47%. Without the routes, a vendor that matched none of the 31 names went to one plain duplicate bucket, and nothing told the model the value was wrong.
- **Without the category duplicate pass, net repair is also lower on all five seeds**, and the team kept 6 duplicates instead of 1. Five of those six pairs had a copy whose vendor arrived misspelled or in capitals (`wellness cliinc`, `Clear Vision Opitcs`, `Pritn Hub`). After the vendor vote, such copies can take different paths, to a vendor bucket or to the rescue. The category pass is where they meet again. Not all of the −4.4 points comes from this pass, though. On seed 777, the vendor vote also broke two vendor cells, which the pass never touches. So read the 6-against-1 as this pass's effect, not the whole gap. It also costs 6–8 more requests and 2,600–4,400 more prompt tokens per fight.

The ablations ran later on a different Colab runtime, a T4 with 13 GB of RAM. Request seconds are higher there for every team, stock included, so compare each team with the stock run on its own card.

### What each change did

Two kinds of numbers, kept apart. **Tuning** comes from [colab/tune.py](colab/tune.py), which runs a team file through the kit's own pipeline and grader on seeds 101–105, calling Ollama directly (no stock run, not through Otari). **Official** numbers are fight cards, all on seed 12345. Every official number in this table has its card in [cards/history/](cards/history) or [cards/](cards), and each one passes `check-card`.

| Commit | What changed | Tuning, seeds 101–103 mean | Official, seed 12345 | Stock, same card |
|---|---|---|---|---|
| 650c436 | First column-lock team | 75.1% | [87.7%](cards/history/seed-12345-650c436.md) | 22.2% |
| b27b14c | One fix per column prompt, after reading every wrong cell | 87.3% | [91.4%](cards/history/seed-12345-b27b14c.md) | 21.0% |
| bfd7cbe | **Rescue routes** for vendor and category | **95.4%** | [**96.3%**](cards/history/seed-12345-bfd7cbe.md) | 25.9% |
| 01a70fd (submitted) | **Second duplicate pass by category**; amount in batches of 5 | 94.3%; duplicates kept over seeds 101–105: **6 → 2** | [95.1%](cards/seed-12345.md) | 19.8% |

**Why the submitted team scores 95.1% where bfd7cbe scored 96.3%.** It's one cell: 77 problems fixed against 78, of 81. That's run-to-run noise, not a regression. The stock team, whose file never changed, scored anywhere from 19.8% to 25.9% on the same messy file across these four cards. In tuning, bfd7cbe itself scored 95.7% and 92.4% on seed 103 on two different days. That's why every change above was judged over several seeds, not one. (The submitted row's tuning figure is for 1f9bc79, which is the submitted team with amount in batches of 8. Amount went to batches of 5 after one batch on seed 104 wrote three decimals for every row: the model copied its own first wrong answer down the batch.)

### What didn't work (also measured)

- **Writing the working first** (`"key": "game den"`, then `"vendor"`): 37.3% in tuning. The model copied its own lowercase working into the answer.
- **Three changes at once in 853ae79:** a synonym-first category prompt (`Office` became `transport`), a separate stage for blank notes, and a "Repeated:" line in the vendor rescue. Tuning fell to 89.1% over seeds 101–105, so we went back to bfd7cbe and changed one thing at a time.
- **`qwen2.5:1.5b`** with the same team: 43.8% and 44.2% mean on tuning seeds 101–103, against the 3B's 75.1% and 84.8% on the same two versions. On about 1 GB of weights that's about 45 net repair per GB, against the 3B's 44, so per GB it's a wash. But it's 40 points lower, roughly where the stock team lands. [teams/featherweight.yml](teams/featherweight.yml) is that variant, kept for reference.
- **A date prompt modelled on another entry's** (one date shown in all seven forms): 91.3% against our 91.6% over five tuning seeds, a tie, so we kept ours.

### Pound for pound

- **Weights:** one 1.93 GB model, the same one the stock team uses, and nothing else. Net repair per GB was 45.3–50.3 (mean 48.3), against the stock team's 10.3–32.1 (mean 23.5).
- **Time:** 78–85 request seconds per fight against the stock team's 66–81 on the same L4. That's 81 against 76 on average, about 7% more time for 48 more points.
- **What it costs:** 78–83 small requests where stock sends 12–14, and about 2.5× the prompt tokens (about 47,000 against 18,500), because every vote resends its prompt with 5–8 rows. Completion tokens are about the same (7,300–7,700 against 6,500–8,000).
- **Memory:** one 3B model, the same footprint as the stock team. We had no 16 GB machine. The five submitted cards come from a Colab L4 (23 GB of GPU memory, 53 GB of RAM). The ten ablation cards, which use the same single model and fewer stages, ran on a T4 with 13 GB of RAM and 15 GB of GPU memory, a smaller machine than the rerun box. We expect both teams to be slower on the 16 GB rerun machine; with the same model, the time ratio should hold.

### Known gaps

- **ALL CAPS vendors.** The rescue sometimes copies them back too. That was 9 of the 11 misses on seed 20261120.
- **Tab-prefixed vendors skip the rescue.** The kit's route strips spaces before matching, so `\tBlue Line Scooters` counts as a match and never reaches `vendor_rescue` (seed 4242). A route can't tell them apart.
- **The 3 broken cells on seed 4242.** A blank note came back as the row's own vendor, `Fiber Net` became `Metro Gas` (the next name in the prompt's list), and an amount of `33.44` became `12.34`. The first two look like copy bias; `12.34` is in none of our prompts. The fight log keeps counts, not reply text, so the card can't tell us which stage wrote each one. Only the column's own vote or a map stage could have.
- **Blanked notes.** When the generator has blanked a note, no team can recover it. That's 1–2 cells per seed.

### Integrity: how these cards were made, and how to check them

- **Where:** a Google Colab L4 GPU, because the laptop this was built on has no Docker, and Colab can't run Docker either. [colab/official_cards.ipynb](colab/official_cards.ipynb) runs the kit's pieces by hand on one machine:
  - Ollama serves the model.
  - Otari runs from source at `v0.54.0`, the version `docker-compose.yml` pins, with the kit's `otari.yml` and a SQLite database file.
  - The notebook runs `uv run fight.py` as a subprocess. That's what `make fight` runs after `docker compose up`.
- **Two lines on the card come from that setup.** It says "Otari unknown" because the kit reads Otari's version from `docker compose logs`. It says Otari reached Ollama at `localhost` because both run on the same machine. Every model call still goes through Otari: the card's Otari usage table comes from the gateway's own log.
- **The referee is untouched.** This repo is a clone of the kit with its full history, not a "Use this template" copy. So `c90c3df` is on this repo's `main` and on `mozilla-ai/otari-fight-night`'s `main`. `git diff c90c3df HEAD -- fightnight fight.py Makefile teams/stock.yml teams/stock otari.yml docker-compose.yml` is empty.
- **Check them:** `make check-card CARD=cards/seed-12345.json` (or `uv run fight.py check-card ...`) passes for all five cards here and all three in `cards/history/`. We also ran the kit's `verify_card` with `upstream="upstream/main"` pointing at mozilla-ai's repo, and all eight pass there too.
- **Reproduce any card:** `TEAM=team.yml SEED=<seed> PRESET=medium ROWS=50 make fight`.

## 3. Feedback (the friction log)

> **TODO (entrant): answer these three in your own words before submitting, then delete this line and the notes.** The notes are the facts we hit, kept as reminders.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

- Notes: Windows 11 Home has no WSL2 or Docker out of the box, and the README doesn't say Docker Desktop needs WSL2 (an admin install plus a reboot).
- Notes: Colab has no Docker. `make fight` assumes compose. Running Otari `v0.54.0` from source with SQLite worked, but `OLLAMA_URL_FROM_DOCKER` has to be set to `localhost`, and the card then reads "Otari unknown".
- Notes: on a fresh Colab runtime, the kit's preflight ("Reply with the single word OK") timed out at 120 s while the model was still loading, and the fight stopped. Loading the model straight from Ollama first fixed it.
- Notes: on Windows, prompt files are read with the system's default encoding (`read_text()` with no encoding in `fightnight/pipeline.py`). A UTF-8 prompt containing a curly quote crashes the fight with `UnicodeDecodeError`. Repro: put a curly quote in a prompt, then run on Windows.
- Notes: "Use this template" makes a fresh single-commit repo, so the referee commit on the card isn't on `main` and `check-card` would flag it (from reading `integrity.py`). Cloning with history avoids it. Also, CRLF line endings on Windows change the referee hash.
- Notes: the kit's fight log records counts but not the reply text, so finding out why rows came back "lost or garbled" meant logging replies ourselves.

**What did you look for in Otari (dashboard, logs, config) and not find?**

- Notes: (your experience with the dashboard goes here)

**Would you put Otari in front of your own local models after this? Why or why not?**

- Notes: (your answer)

## 4. Video

**[Column Lock Demo on YouTube](https://youtu.be/Z1V39Jxn8v4)** (2:31, a screen recording with my voice).

It covers:
- a fight running on Colab;
- the seed 12345 card and its stage-by-stage table;
- `team.yml` and why it's split this way;
- the ablation table;
- what didn't work.

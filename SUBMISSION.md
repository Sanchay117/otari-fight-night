# Submission: column-lock

**One 1.93 GB local model, `qwen2.5:3b`, the same one the stock team uses. Each column gets its own stage, plain code checks every answer, and only the wrong ones go back for a second look.**

Over five seeds, with the same team file on the same machine, it scored a **93.3% mean net repair** against the stock team's 45.2%. It broke zero clean cells on four of the five seeds, and kept zero junk rows on all five. All five cards pass `check-card` against this repo's upstream `main`.

## 1. Fight card

| Seed | column-lock | Stock | Delta | Problems fixed | Clean cells broken | Dups kept | Request seconds (stock) | Net repair per GB | Card |
|---|---|---|---|---|---|---|---|---|---|
| 12345 | **95.1%** | 19.8% | **+75.3** | 77 / 81 | 0 | 1 | 79 (66) | 49.3 | [cards/seed-12345.md](cards/seed-12345.md) |
| 20261120 | **87.5%** | 36.4% | **+51.1** | 77 / 88 | 0 | 0 | 81 (81) | 45.3 | [cards/seed-20261120.md](cards/seed-20261120.md) |
| 20261128 | **97.1%** | 61.9% | **+35.2** | 102 / 105 | 0 | 0 | 85 (75) | 50.3 | [cards/seed-20261128.md](cards/seed-20261128.md) |
| 4242 | **92.5%** | 51.6% | **+40.9** | 89 / 93 | 3 | 0 | 78 (77) | 47.9 | [cards/seed-4242.md](cards/seed-4242.md) |
| 777 | **94.1%** | 56.5% | **+37.6** | 80 / 85 | 0 | 0 | 81 (78) | 48.8 | [cards/seed-777.md](cards/seed-777.md) |
| **Mean** | **93.3%** | 45.2% | **+48.0** | | 3 in total | 1 in total | | 48.3 | |

Seed 12345 is the file most entrants publish. The other four are seeds other entrants published, so the numbers can be compared side by side. Every card uses team sha `da4bda9e70a7`, stock sha `13571dac3037`, referee `f8ffb651e804` at `c90c3df`, `qwen2.5:3b` digest `357c53fb659c`, 100% served locally, and a clean answer-key check.

**How these cards were made.** They were made on a Google Colab L4 GPU, because the laptop this was built on has no Docker. Colab can't run Docker either, so [colab/official_cards.ipynb](colab/official_cards.ipynb) runs the kit's pieces by hand on one machine:
- Ollama serves the model.
- Otari runs from source at `v0.54.0` (the version `docker-compose.yml` pins), using the kit's `otari.yml` with a SQLite database.
- The referee is the kit's own `fight.py`, untouched.

Every model call still goes through Otari. That setup explains two lines on the cards. They say "Otari unknown", because the kit reads Otari's version from `docker compose logs`. They also say Otari reached Ollama at `localhost`, because both run on the same machine.

The seed 12345 card, exactly as generated:

<details open>
<summary><b>cards/seed-12345.md</b></summary>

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

`team.yml` and every prompt it uses are in this repo. It has 52 stages, most of them small duplicate checks, so it's written by [colab/make_team.py](colab/make_team.py) rather than by hand.

### Why this split

The first real runs showed one habit behind most misses: **a 3B model copies what it is shown.** It handed `GAME DEN` back as `GAME DEN` and left `housing` as `housing`. Once it wrote one answer in the wrong form, it wrote the rest of the batch the same way. So the team is built so that copying can't break anything, and so that plain code catches it when it happens.

1. **One column per stage, and the stage can't touch any other.** Vendor, amount, category, date and note each get a single-model `vote` stage. A vote writes back only its own column. A model that garbles the rest of a row can't break a clean cell. Each reply carries just two keys, the id and that column, so replies stay short. Over these five fights the stock team broke 66 clean cells; this team broke 3. Amount runs before category, because a swapped row keeps its number in the category column until the amount stage takes it back.
2. **Plain code checks, and only wrong answers get a second look.** A `route` is an exact match with no model in it. After the vendor vote, a vendor that is exactly one of the 31 names moves on. Anything else goes to `vendor_rescue`, whose prompt can truthfully say "this vendor is wrong, do not copy it back". After the category vote, a category that is still a known synonym or blank goes to `category_rescue` the same way. Only the failures pay for the second pass. On seed 12345 the vendor rescue saw 9 of 55 rows, and the category rescue had nothing to do.
3. **Duplicates go where the model can see them.** Copies of a transaction share an id but land far apart in the shuffled file. Routing by the fixed vendor puts the copies into buckets of one to four rows. A second pass by category catches copies that a vendor bucket missed or split. Both passes return only id and drop, so they can't touch a cell. One detail from reading `pipeline.py`: within a batch, the kit applies the first answer for an id to every copy of that id. A model that marks only the second copy, as the stock prompt asks, therefore keeps both. Our prompt marks every copy, and plain code keeps one.
4. **Junk never depends on a model's judgement.** A route on the empty id sends repeated headers, TOTAL lines and dashes to a stage that drops them. It kept 0 junk rows in all five fights; the stock team kept 3, 4 and 1 on three of them.

### Which stages made the difference

Measured along the way. "Tuning" numbers come from [colab/tune.py](colab/tune.py), which runs a team file through the kit's own pipeline and grader on seeds 101–105, calling Ollama directly (no stock run, not through Otari). "Official" numbers are fight cards.

| Version | What changed | Tuning, seeds 101–103 | Official, seed 12345 |
|---|---|---|---|
| 650c436 | First column-lock team | 75.1% | 87.7% |
| b27b14c | One fix per column prompt, after reading every wrong cell | 87.3% | 91.4% |
| bfd7cbe | **Rescue routes** for vendor and category | **95.4%** | **96.3%** |
| 01a70fd (submitted) | **Second duplicate pass by category**; amount batches of 5 | duplicates kept over seeds 101–105: **6 → 2** | 95.1% |

The same team on the same seed moves by a few points between runs. For example, bfd7cbe scored 95.7% and 92.4% on seed 103 on two different days. That's why every decision above was checked on several seeds, not one.

### What didn't work (also measured)

- **Writing the working first** (`"key": "game den"`, then `"vendor"`): 37.3%. The model copied its own lowercase working into the answer.
- **A synonym-first category prompt** wrote wrong words (`Office` became `transport`). A category looked up from the vendor stayed better.
- **A separate stage for blank notes** broke even, so we left it out.
- **`qwen2.5:1.5b` with the same team file:** 43.1–58.6% on the same seeds. 3B is the smallest model here that holds.
- **A date prompt modelled on another entry's** (one date shown in all seven forms): 91.3% against 91.6% over five seeds, a tie, so we kept ours.

### Pound for pound

It uses the same 1.93 GB model as stock and no other. Each fight took 78–85 request seconds, against the stock team's 66–81 on the same L4: about 5 more seconds on average for about 48 more points. It sends 78–83 small requests where stock sends 12–14. Net repair per GB was 45.3–50.3, against the stock team's 10.3–32.1.

### Known gaps

- **ALL CAPS vendors.** The rescue sometimes copies them back too. That was 9 of the 11 misses on seed 20261120.
- **Blanked notes.** When the generator has blanked a note, no team can recover it. That's 1–2 cells per seed.

Reproduce any card: `TEAM=team.yml SEED=<seed> PRESET=medium ROWS=50 make fight`.

## 3. Feedback (the friction log)

> **TODO (entrant): answer these three in your own words before submitting, then delete this line and the notes.** The notes are the facts we hit, kept as reminders.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

- Notes: Windows 11 Home has no WSL2 or Docker out of the box, and the README doesn't say Docker Desktop needs WSL2 (an admin install plus a reboot).
- Notes: Colab has no Docker. `make fight` assumes compose. Running Otari `v0.54.0` from source with SQLite worked, but `OLLAMA_URL_FROM_DOCKER` has to be set to `localhost`, and the card then reads "Otari unknown".
- Notes: on Windows, prompt files are read with the system's default encoding (`read_text()` with no encoding in `fightnight/pipeline.py`). A UTF-8 prompt containing a curly quote crashes the fight with `UnicodeDecodeError`. Repro: put “ in a prompt, then run on Windows.
- Notes: "Use this template" makes a fresh single-commit repo, so the referee commit on the card isn't on `main` and `check-card` would flag it (from reading `integrity.py`). Cloning with history avoids it. Also, CRLF line endings on Windows change the referee hash.
- Notes: the kit's fight log records counts but not the reply text, so finding out why rows came back "lost or garbled" meant logging replies ourselves.

**What did you look for in Otari (dashboard, logs, config) and not find?**

- Notes: (your experience with the dashboard goes here)

**Would you put Otari in front of your own local models after this? Why or why not?**

- Notes: (your answer)

## 4. Video

> **TODO (entrant): link to the screen recording (up to 3 minutes, your own voice).**

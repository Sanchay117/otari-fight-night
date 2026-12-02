# Fight card: Otari Fight Night

**column-lock-no-category-dups** beat the stock team by **+37.6 points**: net repair 88.2% vs 50.6% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-12-02T13:08:04+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 6.6.159+ (x86_64)
- CPU: Intel(R) Xeon(R) CPU @ 2.00GHz
- RAM: 13 GB
- GPU: Tesla T4 (15360 MiB)
- Ollama 0.40.19, Otari unknown at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `teams/ablations/no-category-dups.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 50.6% | **88.2%** (+37.6) |
| Problems fixed | 54 / 85 | 77 / 85 |
| Clean cells broken | 11 | 2 |
| Cells exactly right (reference) | 82.0% | 93.6% |
| Duplicates kept | 1 | 2 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 29 | 25 |
| Request seconds (including failures) | 107.6 | 114.7 |
| Requests | 12 | 77 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 26.2 | 45.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 36.8%, amount 92.3%, category 41.7%, note 75.0%

Repair rate per column, yours: date 96.0%, vendor 89.5%, amount 100.0%, category 83.3%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 77 |
| Errors | 0 | 0 |
| Prompt tokens | 17589 | 44360 |
| Completion tokens | 6818 | 6763 |
| Avg gateway latency (ms) | 8944 | 1467 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.7 | 0 | 0 |
| vendor | qwen2.5:3b | 12 | 57 | 20.9 | 0 | 0 |
| amount | qwen2.5:3b | 11 | 52 | 19.1 | 0 | 0 |
| category | qwen2.5:3b | 7 | 52 | 15.8 | 1 | 0 |
| date | qwen2.5:3b | 11 | 52 | 23.0 | 0 | 0 |
| note | qwen2.5:3b | 7 | 52 | 16.0 | 0 | 0 |
| vendor_rescue | qwen2.5:3b | 1 | 8 | 3.3 | 0 | 0 |
| category_rescue | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_whole_harvest_market | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_corner_grocer | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_fresh_fields | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_daily_pantry | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_taco_lane | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_noodle_house | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_sunrise_diner | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_metro_transit | qwen2.5:3b | 1 | 3 | 0.9 | 0 | 0 |
| dups_city_cab_co | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_rapid_rail | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_blue_line_scooters | qwen2.5:3b | 1 | 3 | 0.7 | 0 | 0 |
| dups_northside_power | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_clearwater_utility | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_fiber_net | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_metro_gas | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_maple_court_apartments | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_riverside_lofts | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_oak_street_property | qwen2.5:3b | 1 | 4 | 1.2 | 0 | 0 |
| dups_starlight_cinema | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_vinyl_vault | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_game_den | qwen2.5:3b | 1 | 4 | 1.2 | 0 | 0 |
| dups_riverside_theater | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_summit_dental | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_wellness_clinic | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |
| dups_clear_vision_optics | qwen2.5:3b | 1 | 3 | 0.7 | 0 | 0 |
| dups_paper_trail_supply | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_desk_depot | qwen2.5:3b | 1 | 1 | 0.4 | 0 | 0 |
| dups_print_hub | qwen2.5:3b | 1 | 4 | 1.1 | 0 | 0 |
| dups_cable_depot | qwen2.5:3b | 1 | 2 | 0.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 148 | 41 | 0.4% | 0.6% | ollama: 1 |
| vendor | 9224 | 1247 | 20.5% | 18.2% | ollama: 12 |
| amount | 6345 | 1146 | 14.7% | 16.6% | ollama: 11 |
| category | 5309 | 927 | 12.2% | 13.7% | ollama: 7 |
| date | 9145 | 1385 | 20.6% | 20.0% | ollama: 11 |
| note | 4937 | 936 | 11.5% | 14.0% | ollama: 7 |
| vendor_rescue | 904 | 197 | 2.2% | 2.8% | ollama: 1 |
| category_rescue | 491 | 19 | 1.0% | 0.3% | ollama: 1 |
| dups_whole_harvest_market | 253 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_corner_grocer | 255 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_fresh_fields | 305 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_daily_pantry | 314 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_blue_fork_bistro | 314 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_taco_lane | 253 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_noodle_house | 309 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_sunrise_diner | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_metro_transit | 357 | 54 | 0.8% | 0.8% | ollama: 1 |
| dups_city_cab_co | 252 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_rapid_rail | 251 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_blue_line_scooters | 367 | 37 | 0.8% | 0.6% | ollama: 1 |
| dups_northside_power | 249 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_clearwater_utility | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_fiber_net | 255 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_metro_gas | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_maple_court_apartments | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_riverside_lofts | 254 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_oak_street_property | 428 | 71 | 1.0% | 1.1% | ollama: 1 |
| dups_starlight_cinema | 306 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_vinyl_vault | 251 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_game_den | 412 | 71 | 0.9% | 1.0% | ollama: 1 |
| dups_riverside_theater | 257 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_greenleaf_pharmacy | 308 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_wellness_clinic | 309 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_clear_vision_optics | 366 | 37 | 0.8% | 0.6% | ollama: 1 |
| dups_paper_trail_supply | 248 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_desk_depot | 250 | 19 | 0.5% | 0.3% | ollama: 1 |
| dups_print_hub | 426 | 71 | 1.0% | 1.0% | ollama: 1 |
| dups_cable_depot | 308 | 37 | 0.7% | 0.6% | ollama: 1 |

Most request time: **date** (20.0%). Most tokens: **date** (20.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://localhost:11434`
- Prompt bytes: stock 1746, yours 9802
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablations/no-category-dups.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `658d1824c444`, stock `13571dac3037`.

# Fight card: Otari Fight Night

**column-lock** beat the stock team by **+70.4 points**: net repair 96.3% vs 25.9% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-29T14:05:23+00:00.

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
| Net repair | 25.9% | **96.3%** (+70.4) |
| Problems fixed | 46 / 81 | 78 / 81 |
| Clean cells broken | 25 | 0 |
| Cells exactly right (reference) | 77.4% | 97.2% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 23 |
| Request seconds (including failures) | 66.4 | 69.5 |
| Requests | 12 | 71 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 13.4 | 49.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 35.3%, amount 84.6%, category 53.6%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 94.1%, amount 100.0%, category 92.9%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 71 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 42076 |
| Completion tokens | 6508 | 6460 |
| Avg gateway latency (ms) | 5511 | 959 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 3 | 0.3 | 0 | 0 |
| vendor | qwen2.5:3b | 11 | 55 | 11.9 | 0 | 0 |
| amount | qwen2.5:3b | 7 | 51 | 11.8 | 0 | 0 |
| category | qwen2.5:3b | 7 | 51 | 9.7 | 0 | 0 |
| date | qwen2.5:3b | 11 | 51 | 14.2 | 0 | 0 |
| note | qwen2.5:3b | 7 | 51 | 9.3 | 1 | 0 |
| vendor_rescue | qwen2.5:3b | 1 | 6 | 1.6 | 0 | 0 |
| category_rescue | qwen2.5:3b | 1 | 2 | 0.5 | 0 | 0 |
| dups_whole_harvest_market | qwen2.5:3b | 1 | 4 | 0.6 | 0 | 0 |
| dups_corner_grocer | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_daily_pantry | qwen2.5:3b | 1 | 4 | 0.7 | 0 | 0 |
| dups_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_taco_lane | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_noodle_house | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_sunrise_diner | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_metro_transit | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_city_cab_co | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_rapid_rail | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_blue_line_scooters | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| dups_clearwater_utility | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_fiber_net | qwen2.5:3b | 1 | 1 | 0.2 | 0 | 0 |
| dups_metro_gas | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_maple_court_apartments | qwen2.5:3b | 1 | 3 | 0.6 | 0 | 0 |
| dups_riverside_lofts | qwen2.5:3b | 1 | 2 | 0.4 | 0 | 0 |
| dups_oak_street_property | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
| dups_starlight_cinema | qwen2.5:3b | 1 | 1 | 0.3 | 0 | 0 |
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

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 203 | 21 | 0.5% | 0.4% | ollama: 1 |
| vendor | 8629 | 1118 | 20.1% | 17.1% | ollama: 11 |
| amount | 5043 | 1121 | 12.7% | 17.0% | ollama: 7 |
| category | 5253 | 905 | 12.7% | 14.0% | ollama: 7 |
| date | 9093 | 1359 | 21.5% | 20.5% | ollama: 11 |
| note | 4865 | 864 | 11.8% | 13.4% | ollama: 7 |
| vendor_rescue | 785 | 150 | 1.9% | 2.3% | ollama: 1 |
| category_rescue | 544 | 39 | 1.2% | 0.7% | ollama: 1 |
| dups_whole_harvest_market | 416 | 54 | 1.0% | 0.9% | ollama: 1 |
| dups_corner_grocer | 363 | 54 | 0.9% | 0.9% | ollama: 1 |
| dups_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_daily_pantry | 420 | 71 | 1.0% | 1.1% | ollama: 1 |
| dups_blue_fork_bistro | 309 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_taco_lane | 360 | 54 | 0.9% | 0.9% | ollama: 1 |
| dups_noodle_house | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_sunrise_diner | 252 | 19 | 0.6% | 0.3% | ollama: 1 |
| dups_metro_transit | 306 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_city_cab_co | 367 | 54 | 0.9% | 0.9% | ollama: 1 |
| dups_rapid_rail | 250 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_blue_line_scooters | 252 | 20 | 0.6% | 0.4% | ollama: 1 |
| dups_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_clearwater_utility | 368 | 54 | 0.9% | 0.9% | ollama: 1 |
| dups_fiber_net | 252 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_metro_gas | 252 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_maple_court_apartments | 375 | 54 | 0.9% | 0.9% | ollama: 1 |
| dups_riverside_lofts | 315 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_oak_street_property | 257 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_starlight_cinema | 252 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_vinyl_vault | 310 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_game_den | 301 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_greenleaf_pharmacy | 311 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_summit_dental | 254 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_wellness_clinic | 307 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| dups_paper_trail_supply | 305 | 37 | 0.7% | 0.6% | ollama: 1 |
| dups_desk_depot | 252 | 20 | 0.6% | 0.4% | ollama: 1 |
| dups_print_hub | 255 | 19 | 0.6% | 0.4% | ollama: 1 |
| dups_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **date** (20.5%). Most tokens: **date** (21.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://localhost:11434`
- Prompt bytes: stock 1746, yours 9802
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `e5431ea77cf7`, stock `13571dac3037`.

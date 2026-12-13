# python-practice

Python practice problems in the style of data engineering interviews: grouping events by user, building sessions and streaks, sliding windows, deduping, and top-N per group. The problems use plain Python with no libraries, so the focus stays on picking the right dict, set or sort.

## How each problem works

Every file in `problems/` starts with a short spec in comments: the input shape, the exact output, edge cases, and an example. Below the spec is a requirements checklist to fill in **before** writing any code:

1. The input, in your own words
2. The exact output shape
3. One tiny example per rule
4. What the spec doesn't promise (sorting, duplicates, case, empty values)

Then, before running: for every `if` in the code, name the spec line it comes from.

The habit this builds is reading the spec closely, since most interview bugs are a rule you missed, not bad syntax.

## Problems

### Easy

| Problem | What it practices |
|---|---|
| [`dedupe_events`](problems/dedupe_events.py) | Keep the first row per id, preserve order |
| [`first_purchase`](problems/first_purchase.py) | Earliest date per user, skipping missing values |
| [`net_spend`](problems/net_spend.py) | Summing per user with refunds and rounding |
| [`server_errors`](problems/server_errors.py) | Parsing log lines, counting 5xx per path |
| [`max_window_sum`](problems/max_window_sum.py) | Sliding window sum |
| [`first_repeat`](problems/first_repeat.py) | First id seen twice, using a set |
| [`active_days`](problems/active_days.py) | Distinct days per user with a threshold ([optimal version](problems/active_days_optimal.py)) |
| [`customer_spend`](problems/customer_spend.py) | Totals from nested dicts and lists |
| [`down_devices`](problems/down_devices.py) | Latest status per device, with tie-breaking |
| [`top_customer_per_region`](problems/top_customer_per_region.py) | Top customer per group, with alphabetical ties |

### Medium

| Problem | What it practices |
|---|---|
| [`longest_streak`](problems/longest_streak.py) | Longest run of consecutive days per user |
| [`count_sessions`](problems/count_sessions.py) | Splitting clicks into sessions by timeout |
| [`covered_minutes`](problems/covered_minutes.py) | Merging overlapping intervals per user ([optimized version](problems/covered_minutes_optimized.py)) |

## Try one yourself

Copy a problem file, delete everything below the spec, and solve it from scratch. Clone the repo with:

```bash
git clone https://github.com/imihran/python-practice.git
```

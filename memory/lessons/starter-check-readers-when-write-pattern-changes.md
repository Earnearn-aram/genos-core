# When a write pattern changes, check every time-based reader before merge
- Status: starter
- When it applies: a change makes a job write more often, re-write existing rows, or touch different timestamp columns (upserts, re-fetch windows, backfills).
- What to do: list every reader that filters on those columns (as-of rules, freshness checks, "latest row" queries, retention) and walk one concrete timeline through each before merging. Ask the reviewer to check the same thing, and watch the first downstream run after deploy instead of assuming it will heal.
- Why: a correct fix upstream can silently starve a reader downstream that filters on the timestamp it now refreshes.

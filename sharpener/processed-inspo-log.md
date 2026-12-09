# Sharpener processed inspo log

Dedup ledger for the Rolling Knife Sharpener routine. **Every inspo ad used for
a sharpener brief gets one row here.** Check it before picking: an ad listed
here is spent for the sharpener.

The knife routine keeps its own ledger, `daily-ad-rewrites/processed-inspo-log.md`.
An ad in the knife ledger is **not** blocked for the sharpener (NK1145 reused
NK913-915's source), but its knife briefs' lines are then off limits to the
sharpener script, and the notes column must say which knife briefs share it.

## How to use it

1. Before picking: match each candidate against this table by **TrendTrack
   source id** (`facebook_…`), by **share URL**, and by **advertiser + the
   first ~100 characters of the ad copy** (Meta rotates ad ids under one
   creative). Any match is spent.
2. After the briefs are created and re-fetched: append one row per ad, then
   commit and push.

## Format

| Date used | Source id / share URL | Advertiser | Brief created | Notes |
|---|---|---|---|---|

- **Date used** — `YYYY-MM-DD`, the run date.
- **Source id / share URL** — the TrendTrack `facebook_…` id and the public
  `/share/ad/` link that went in the AD INSPO block.
- **Advertiser** — the brand the inspo came from, and which board it was
  picked from.
- **Brief created** — `NK####` and the concept name.
- **Notes** — the mechanic taken, what was refused, offer position (%),
  runtime, avatar, and any knife briefs sharing the source.

## Ledger

| Date used | Source id / share URL | Advertiser | Brief created | Notes |
|---|---|---|---|---|
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/lS2SwNuUatSMwRuH_t6UsKvR0yB7ov4OfEVakmu6PL4 | HexClad (pan-set family testimonial); strategist hand-off, not from a board | NK1145 *Family Kitchen - Sharpener* | Written in the knife routine's session before this routine existed; logged here so it is never reused. Mechanic: a parent's testimonial + "it's called that because…" (Rolling Sharpener → you roll it). DANA, female AI VO, ~70s, offer ~77% (`Off-Late`). Refused: health/testing claims, oven/dishwasher, cleanup in seconds, time back with the family, the 12-piece set. **Shares its source with NK913-915** (knife cuts). |

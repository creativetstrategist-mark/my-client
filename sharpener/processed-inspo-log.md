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
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/3Hvjvz_X3h9CeYzxUKTWh0og6waj_X0Wq8GjZUSIyeg | HexClad (cookware review, "100% worth the investment"); strategist hand-off in the knife routine's session | NK1146 *Paper Test Review - Sharpener* | Written and logged by the knife routine (`daily-ad-rewrites/processed-inspo-log.md`, 2026-12-09); listed here so it is never reused. DANA, male AI VO, Hammad, ~70s, offer ~70%. |
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/4Z3uXjyUKpmB5byV0FDcPvN0TK5Eus_ecI89ha1tfcs (facebook_777264171996211 / collation 1461255274983076) | Parisa Wang (handbag, founder voice: Gabrielle 35 leather launch); strategist hand-off, not from a board | NK1147 *3 Months In - Sharpener* | Editor: Hammad. Mechanic: "this took months, here's why" → the launch → 2 finishes, both with the shape you loved → "I've been using it for 3 months" → pocket by pocket → "if you buy one this year, it's this". The founder became a DANA buyer; 2 finishes → the block's 15°/20° sides; pocket by pocket → knife by knife; "one handbag this year" → H3 + close. DANA, female AI VO, ~80s, offer ~70% (`Off-Late`), 3 beats after. Refused: 7 prototypes / 6 months, months of testing, sold out, "you asked, we heard you", LWG certification, full-grain leather, luxury, "here's how it's holding up". Source had no offer. Gate: disc line rewritten (9 words shared with NK1056). Not in the knife ledger. |

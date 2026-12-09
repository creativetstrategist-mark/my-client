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
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/4Z3uXjyUKpmB5byV0FDcPvN0TK5Eus_ecI89ha1tfcs (facebook_777264171996211 / collation 1461255274983076) | Parisa Wang (handbag, founder voice: Gabrielle 35 leather launch); strategist hand-off, not from a board | NK1147 *3 Months In - Sharpener* | Editor: Hammad. Mechanic: "this took months, here's why" → the launch → 2 finishes, both with the shape you loved → "I've been using it for 3 months" → pocket by pocket → "if you buy one this year, it's this". The founder became a DANA buyer; 2 finishes → the block's 15°/20° sides; pocket by pocket → knife by knife; "one handbag this year" → H3 + close. DANA, female AI VO, ~80s, offer ~70% (`Off-Late`), 3 beats after. Refused: 7 prototypes / 6 months, months of testing, sold out, "you asked, we heard you", LWG certification, full-grain leather, luxury, "here's how it's holding up". Source had no offer. Gate: disc line rewritten (9 words shared with NK1056). **Shares its source with knife brief NK1152** *6 Weeks In - Feather* (knife ledger, written after this one): its lines are off limits here. |
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/W_FKqhE3vsqrYG78BWnJPM3pSTv2d9gKRZLPNw1BLQA (founder video; not matched to a source id: its campaign siblings facebook_977344418785455 and facebook_2354488618686397 carry the same caption) | Pairs Scotland (socks, pairs-socks.com; founder Alice's origin story); strategist hand-off, not from a board | NK1155 *Saved For Best - Sharpener* | Editor: Waheed. Mechanic: "my drawer was full of worn-out basics and one good pair kept for best that never came" → "so I set out to close the gap" → the range → "what a really good one does to your day" (caption: made to be worn, not saved). The founder became a DANA buyer; sock drawer → knife drawer with 1 good knife kept boxed; the fibre range → the disc steps 400 → 1000 → ceramic → jade; the close = "use it, sharpen it, use it again". DANA, female AI VO, ~76s, offer ~64% (`Off-Mid`), 4 beats after. Refused: the founder story (6 years ago), merino/bamboo/alpaca, "what our customers would say"; Pairs' phrase "between basic and best" not used. Source had no offer. Gate: clean except the exempt product name, offer and proof stack. Demo: red pepper. Created as NK1155 after the knife routine took NK1153-1154 minutes earlier. Not in the knife ledger. |
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/-XAuywj0i7Zfo81MrFvfipP24iRAjjld8zrr-kgwuMw (not matched to a source id: TrendTrack search found no copy of this transcript) | Hollow Socks (alpaca compression socks, hollowsocks.com; woman's UGC story: doctor, failed drugstore socks, neighbor Sarah at the mailbox); strategist hand-off, not from a board | NK1160 *Blamed The Knives - Sharpener* | Editor: Hasnain. **Same source as knife NK1159 "Didn't Want To Say Anything - Feather"** (knife ledger, same day); gated against its lines, none shared. The script was first pasted with the Pairs Scotland link (`4IyTCCs8…`, knife NK1156-1158) and re-sent with this one. Mechanic: "don't make my mistake" → the problem she misread → fixes she gave up on → hiding it → a neighbor who solved it → her simple explanation → she goes in and comes back with the product → demo → "must be expensive" → offer → someone at home notices. Stains → dull knives she blamed for being cheap; drugstore socks → a pull-through gadget and a whetstone; jeans → handing the knife to someone else when friends come over; Sarah at the mailbox → Linda over the fence, knife older than hers; the doctor's one-way doors → "knives don't go bad, edges do" and the blunt pencil; husband sees the stains fade → husband asks when they bought new knives. Demo: tomato. DANA, female AI VO, ~78s, offer at ~70% (`Off-Mid`), 4 beats after, product named at ~46% (`Rev-Mid`). Hooks Warning / Story / Secret; Angle Objection; `Src-Other-HollowSocks`. Refused: all medical content (stains, circulation, valves, rust, ulcers), the doctor and PT as authorities, the 11% study, hollow-fibre temperature claims, 15-20 mmHg graduated, "one pull", the spare-pair giveaway, B2G2, the $60 comparison, Black Friday, "sells out", 99 days, "official site, not an Amazon knockoff". |
| 2026-12-09 | https://app.trendtrack.io/en/share/ad/Dw5ov6TG9mASFDym8w-IV6xd2AgS_xKM5B6S7v8rE6E (not matched to a source id) | Hollow Socks (Hollow Snow Socks, alpaca ski socks; split-screen ad: brothers Graham and Theo through 1 ski day, wool on the left, alpaca on the right; third-person narrator); strategist hand-off, not from a board | NK1163 *Right Side Of The Board - Sharpener* | Editor: Naveed. A third Hollow ad, not the NK1159-1162 source (`-XAuy…`) nor NK528-530 (`mEa8pQ…`). Not in the knife ledger at logging. Mechanic: "ever felt X?" → 2 of the same thing, 1 difference → named people, 1 shared day → the same moments, left half then right half → the left one gives up before the right → "give your X the right side of the screen" → offer. Wool vs alpaca → the same plain kitchen knife, 1 straight from the drawer and 1 given a few minutes on the sharpener; Graham/Theo → sisters Jo/Kate; the ski day → 1 Sunday dinner (onion, tomato, peppers, dessert for parking lot, first run, lift, lunch); foot against the cocoa → Jo slides her board over and asks Kate to finish; "right side of the screen" → "right side of the board". The source's material lesson at every step → the block and the 2 grits stated once. Split cutting board, hands only. DANA, male AI VO third person, ~71s, offer at ~75% (`Off-Late`), 3 beats after, product named in body line 2 (`Rev-Mid`). Hooks Question / Number / Callout; Angle Product Proof; `Str-Comparison`, `Tone-Funny`, `Prf-Demo`, `Src-Other-HollowSocks`. The left knife is only unsharpened: no competitor, no damage claim. Refused: "three times warmer than wool", the hollow-fibre trapped-air explanation, sweat-wicking, Black Friday, "4 pairs for the price of 2", 99 days. Gate: clean except the exempt offer read. Created as NK1163 after the knife routine took NK1161-1162. |

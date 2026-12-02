# NorthernKnife — Daily Ad-Rewriting Routine

This repo powers a daily automated job: pull winning ad inspiration from
TrendTrack, rewrite it for NorthernKnife's three current focus products, and
publish the results as production-ready briefs in Notion.

Brand: NorthernKnife (https://northernknife.com/) — hand-forged,
Viking-inspired knives.

## Read this first

`brand-pack/START-HERE.md` is the entry point to the full creative reference
library (brand voice, personas, approved copy, real winning briefs, and
the exact Notion brief process). Read it before writing any ad copy — most
of the hard rules below are pulled from there but the source docs have more
depth and more examples.

**The single most important file is `brand-pack/05-process/creative-brief-process.md`.**
Section D/D0 defines the *exact* live Notion video-brief template (block by
block, including the HOOK/BODY table columns) — this is authoritative for
how a page in the Video Brief Database must be structured. Section C is the
copy-voice rulebook (banned spec-sheet jargon, hook patterns, offer rules,
originality gate). Read the current example page in the actual Notion
database too, since Andy edits the live template faster than this doc gets
updated — the doc itself has a documented history of drifting from Notion
(see its Section C.7).

## The 3 focus products for this routine

Only these three — do not substitute other catalog items unless the user
explicitly asks:

| Product | Hard rules (never violate) |
|---|---|
| **Feather Knife** | $99.90 (reference only, never in a script). Rosewood handle. Blade pattern is **laser-applied** — never say hand-etched, hand-finished, or engraved. ~500-unit limited drops, ~3-month restock. Persona fit: **JOHN** (collector). |
| **BJORN Series Santoku** | Norse engravings on blade, dragon-sculpted **brass** bolster, hand-carved wooden handle. **Never reference Japanese origins or use the word "Japanese"** — santoku is a Japanese-origin knife shape but the brand never says so. Persona fit: **JOHN**. |
| **LOKI Blackout Edition** | $79.90 (reference only, never in a script). High-carbon steel, ebony handle, bottle opener built into the **handle** (not the blade/spine). Ships in a black branded box with magnetic closure. All-black remake of the #1-selling LOKI Viking Knife. Persona fit: **MIKE** (BBQ/grill self-buyer), **SARAH** (gift framing), general/deal-led for **VANCE**. |

Full detail: `brand-pack/01-brand/product-catalog.md`. Persona docs:
`brand-pack/02-personas/`.

## Universal copy rules (apply to every rewrite, every product)

- **No spec-sheet jargon, ever**: no alloy codes, HRC/Rockwell numbers,
  "edge retention," "blade geometry," mm/gram specs. Say the plain material
  + the consequence ("hand-forged high-carbon steel… holds that edge").
  Full banned list and substitution table: process doc Section C.1.
- **Never a price in a script** (Mark, 2026-12-02: "never mention price on
  script since we market global and prices varies"). No amount in any
  currency, in figures or in words, and no saving in money, in VO, Super,
  caption or on screen. Say the offer itself (B2G2, the % off, what's free),
  never what it costs.
- **The mechanic transfers, the words never do.** Take the inspo ad's
  structure (hook type, pacing, beat order) — every sentence gets rewritten
  fresh. No verbatim source language, not even for an identical beat.
  Run the originality-gate logic described in process doc Section F
  mentally if no script is available to run it against.
- **The offer resolves the subject, never replaces it.** Whatever the hook
  raises, the body must pay off *before* any offer appears. Offer lands
  ~60–80% through, never first/last, followed by 2–4 more beats. Only real
  offers exist: B2G2, B1G1, the % tiers — never invent one.
- **Never reuse the identical offer paragraph across product versions** in
  the same batch.

## Where things live

- `brand-pack/` — the full reference library (read-only source material,
  mirrors the brand pack the user supplied). Trimmed to what's relevant to
  the 3 focus products above — the source pack the user uploaded also
  covers the rolling sharpener line and 4 other knife personas/products
  which are out of scope for this routine.
- `daily-ad-rewrites/processed-inspo-log.md` — dedup ledger. Every TrendTrack
  ad used by the daily routine gets logged here (ad id/URL, date used, which
  products it was adapted for). **Check this before picking new inspo ads**
  so the routine doesn't reuse the same source twice in a row.

## The daily routine

A scheduled Routine fires daily (see the trigger created for this repo) and:
1. Searches the TrendTrack "inspo" favorites folder for ad inspiration.
2. Picks 5 ads not already in `daily-ad-rewrites/processed-inspo-log.md`.
3. Rewrites each of the 5 for **all 3 focus products** (15 briefs/day),
   following the exact Notion video-brief template in the process doc,
   **without the CTA label**: the page ends with the BODY table, even where
   the live template has a bold CTA line after it (Mark, 2026-12-02: "Remove
   CTA on daily routine too"). The spoken close stays as the BODY's last row.
4. Creates one new page per brief directly in the Notion "Video Brief
   Database" (Andy also calls it the "Evergreen Video" database), matching
   the existing page structure/properties exactly.
5. Appends the day's ad ids to the dedup log and commits/pushes that log
   update to this repo.

If the Notion connector isn't available in a given run, the routine should
say so explicitly rather than silently skipping delivery.

## Sharpener iterations (on demand, on Mark's command)

A separate play takes one of **our own winning knife ads** and writes its
**Rolling Knife Sharpener** version: the same messaging, with the product
swapped. **It runs on demand, not as an automation.** Mark names the winner
(`Sharpener NK284 Waheed`, `Sharpener NK284, NK222`) or pastes a script. The play never picks a
winner; with no ID or script, ask. **With no editor named, ask: there is no
default editor.** A winner that already has a sharpener version is skipped.

This is the explicit request that takes the sharpener out of the "3 focus
products only" rule above, for this play only.

Each winner gets **one** brief, created in Evergreen Video with every Visual
cell filled from **Knife Sharpener B-roll** in Mark Broll Selection, Status
`Ready for visuals`, Strategist `Mark`.

Full spec: `sharpener-iterations/sharpener-process.md`. Read it before running
or changing this play. Paste-in version for other sessions:
`sharpener-iterations/run-instruction.md`. Dedup ledger:
`sharpener-iterations/sharpener-log.md`. Mechanical gate:
`python3 -I sharpener-iterations/sharpener_gate.py RUN.json`.

Things that are easy to get wrong:

- **Keep the winner's words where they are still true;** change only what the
  product forces. The hooks keep their mechanic and usually their words, with
  the product swapped.
- **Sharpener facts come only from spec §4.2.** The main offer, on every
  brief, is 40% off + 2 discs free (the ceramic and jade polishing discs). It
  is never B2G2, and nothing else is offered.
- **No CTA label on the brief** (Mark, 2026-12-02: "No need to include CTA on
  the brief"). Leave the template's bold CTA line out; the close is the
  BODY's last row. The offer Super reads `40% OFF + 2 DISCS FREE`.
- **Evergreen only** (Mark, 2026-12-02: no more Black Friday). No event
  versions, no event words, no deadlines. A winner that won as an event ad
  becomes an evergreen brief; if a command names an event, ask.
- **The sharpener line never names or shows our knives.** The demo is on a
  plain kitchen knife. There are no forging, steel, Viking or bottle-opener
  claims, and no grilling or BBQ.
- **Andy's angle line is correct here:** "fifteen degrees for Japanese knives,
  twenty for Western". The customer count is **100,000** on the sharpener.
- **Persona:** mostly DANA; SARAH only for a winner that is a gift story start
  to finish.
- **Visual cells** are written as `Broll clip of <Proper Name>`, 1–2 per row,
  with no links and no repeats. The sharpener is on screen in each hook's first
  frame. Never use a clip that names one of our knives.

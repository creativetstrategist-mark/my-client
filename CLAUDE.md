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
| **Feather Knife** | $99.90. Rosewood handle. Blade pattern is **laser-applied** — never say hand-etched, hand-finished, or engraved. ~500-unit limited drops, ~3-month restock. Persona fit: **JOHN** (collector). |
| **BJORN Series Santoku** | Norse engravings on blade, dragon-sculpted **brass** bolster, hand-carved wooden handle. **Never reference Japanese origins or use the word "Japanese"** — santoku is a Japanese-origin knife shape but the brand never says so. Persona fit: **JOHN**. |
| **LOKI Blackout Edition** | $79.90. High-carbon steel, ebony handle, bottle opener built into the **tip of the handle** (the butt end, never the blade or spine). Ships in a black branded box with magnetic closure. All-black remake of the #1-selling LOKI Viking Knife. Persona fit: **MIKE** (BBQ/grill self-buyer), **SARAH** (gift framing), general/deal-led for **VANCE**. |

Full detail: `brand-pack/01-brand/product-catalog.md`. Persona docs:
`brand-pack/02-personas/`.

**No Rolling Sharpener scripts in this workflow** (strategist, 2026-12-09: *"No
more sharpener script here"*). NK1145 and NK1146 were the last. If a sharpener
script comes in, check with the strategist before writing it.

## Universal copy rules (apply to every rewrite, every product)

- **Current season: Evergreen** (since 2026-12-09, when the strategist retired
  "Biggest Sale of the Year"; Holiday Sale and Black Friday are over too). New
  briefs carry no sale theme: never "sale" or "discount" in the copy
  (approved-copy), no seasonal supers, and the concept name carries no season
  tag. Specialty `Generalist` on knife and Rolling Sharpener briefs alike
  (the sharpener always takes the knives' Specialty), naming event
  `Evergreen`. Offers are unchanged: B2G2 on the knives, 40% OFF + 2 FREE
  DISCS on the sharpener. The 🎄 CHRISTMAS SUBTITLES callout went with the
  season. Briefs already written keep their season. History: process doc
  §C.8 to §C.8.3.

- **No spec-sheet jargon, ever**: no alloy codes, HRC/Rockwell numbers,
  "edge retention," "blade geometry," mm/gram specs. Say the plain material
  + the consequence ("hand-forged high-carbon steel… holds that edge").
  Full banned list and substitution table: process doc Section C.1.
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
- **Ask the strategist who edits a brief before drafting it** (strategist,
  2026-12-09: *"You haven't ask me first who's the editor"*). At the start of
  every new script, and before each sibling batch, the editor question comes
  first, not after the page is built.
- **Every inspo link on a brief must be publicly viewable from Notion**
  (strategist, 2026-12-09): no login needed to watch it. TrendTrack
  `/share/ad/` links are the default; a Frame.io project/view link needs a
  public share link instead. Process doc §D0, AD INSPO step.

## Winning formula: the unicorn ad structure

`unicorn-ad-structure/UNICORN-AD-STRUCTURE.md` is the structure of
NorthernKnife's long-running winners. A unicorn holds the weekly target
(First Click ROAS of 2.0 or more on 1,000+ local spend, per market) for many
weeks. It was built on 2026-12-14 from the 31 winning concepts the strategist
supplied, their Notion briefs, their Frame.io feedback and Triple Whale data.
**Read its "The winning formula" section before drafting any script.**

How it works with the daily routine:

- The inspo still gives the mechanic, and every word is still new. Use the
  formula to check the draft: **one hero knife**; the hook opens a tension the
  body has to pay off; B2G2 arrives **as the answer** to that tension, never as
  the opener; proof follows it; the close calls back to the hook, then
  "Link's below."
- Pick the version by persona and market: **Return Story** (MIKE or JOHN,
  US/AU, long), **What if Manifesto** (JOHN, US, about 106 s), **Deal-answer**
  (VANCE, AU/UK, 39-61 s). Its §9 accuracy guards and §10 anti-patterns apply to
  every draft.
- To see where the offer lands, put the draft one beat per line (hook first)
  and run `python3 unicorn-ad-structure/tools/beat_timing.py draft.txt --offer N`,
  where N is the offer's beat number as the tool prints it (B1 is the line
  after the hook).

Where the structure doc differs from the rules on this branch, **this
branch's rules win** until the strategist rules otherwise:

- **Season.** The doc quotes Black Friday copy from the winners ("we launched
  our Black Friday sale"). We are Evergreen: name the mechanic (Buy 2 Get 2
  Free), never "sale" (§C.8.3).
- **Visual column.** Follow §D.1.5 (Mark Broll Selection naming). The doc's
  visual notes say what a shot must show, not what goes in the cell.
- **Proof stack.** The doc says no "free returns" (NK759 and NK624 banned it);
  §C.4 still lists "Free returns. Free shipping." Follow §C.4 until the
  strategist settles it.
- **Sharpener.** Engine 6D (NK532) is a sharpener ad, out of scope here.

From 2027 the strategist sends a new set of winners each month. Add each batch
as `unicorn-ad-structure/MONTHLY-UPDATE-PROCESS.md` describes and track every
concept in `unicorn-ad-structure/winners-ledger.md`. Never guess the
structure: analyse only the winners supplied. The folder was built on branch
`claude/youthful-hamilton-pbi38j` and copied here; keep both copies the same
when a batch is added.

## Where things live

- `brand-pack/` — the full reference library (read-only source material,
  mirrors the brand pack the user supplied). Trimmed to what's relevant to
  the 3 focus products above — the source pack the user uploaded also
  covers the rolling sharpener line and 4 other knife personas/products
  which are out of scope for this routine.
- `.claude/skills/nk-ad-naming/` — **the ad naming convention** (`SKILL.md` +
  `vocab-video.json` + `vocab-static.json`, and `GUIDE.md` for installing it
  elsewhere). Every batch name, file name and folder name is built from these,
  and every value comes from the vocabulary — never invent one. This supersedes
  the naming spec in §D.3 of the process doc, which is kept only for reading
  pages older than NK557.
- **Notion "Mark Broll Selection"**: the B-roll library, one database per
  product (Feather, Santoku and Blackout are all filled in now). **Every Visual cell
  names a shot from it as `Broll clip of <shot name>` — no link** — and the editor
  is free to swap; footage from outside the library is `Clip of <what>`. New footage
  only when the beat is super specific. **Two fixed visuals skip the library:**
  a "Hand-Forged" line is always `Hand forging clip`, and a social-proof line
  ("147,000 customers…") is always `12 tiles collage of men holding their
  knives from NK`. A supporting knife (not the hero) gets its fixed
  montage line, e.g. `Montage clip tiger cleaver`, plus `broll clip of cutting
  using [knife]` when its line cuts. Rules: process doc §D.1.5.
- `unicorn-ad-structure/` — the winning formula and the structure of the
  long-running winners, with per-concept evidence (see the section above).
- `daily-ad-rewrites/processed-inspo-log.md` — dedup ledger. Every TrendTrack
  ad used by the daily routine gets logged here (ad id/URL, date used, which
  products it was adapted for). **Check this before picking new inspo ads**
  so the routine doesn't reuse the same source twice in a row.

## The daily routine

A scheduled Routine fires daily (see the trigger created for this repo) and:
1. Searches the TrendTrack "inspo" favorites folder for ad inspiration.
2. Picks 5 ads not already in `daily-ad-rewrites/processed-inspo-log.md`.
3. Rewrites each of the 5 for **all 3 focus products** (15 briefs/day),
   following the exact Notion video-brief template in the process doc.
4. Creates one new page per brief directly in the Notion "Video Brief
   Database" (Andy also calls it the "Evergreen Video" database), matching
   the existing page structure/properties exactly.
5. Appends the day's ad ids to the dedup log and commits/pushes that log
   update to this repo.

If the Notion connector isn't available in a given run, the routine should
say so explicitly rather than silently skipping delivery.

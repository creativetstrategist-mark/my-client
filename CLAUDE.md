# NorthernKnife — Rolling Knife Sharpener video-brief routine

This branch (`claude/nifty-wright-phkcx9`) powers an **on-demand** job for
**one product only: the Rolling Knife Sharpener**. It pulls inspo ads from
TrendTrack, writes them up as sharpener video scripts, and publishes each one
as a production-ready brief in the Notion Evergreen Video database.

It uses the same method as the knife routine on branch
`claude/vibrant-hopper-xg9l5l`: same Notion template, same naming convention,
same copy rules, same originality gate. Only the product layer is different.

Brand: NorthernKnife (https://northernknife.com/).

## Read this first

The workflow is the skill **`.claude/skills/nk-sharpener-brief/SKILL.md`**.
Follow it step by step, every run. It tells you what to read and in what order.

The sharpener's own rules:

| File | What it holds |
|---|---|
| `sharpener/product.md` | Facts, offer, proof stack, **hard rules**, collision sources |
| `sharpener/brief-process.md` | What changes from the knife process; Notion properties, naming values, visuals, editors; drift log and open questions |
| `sharpener/dana-persona.md` | DANA, the sharpener's avatar |
| `sharpener/reference-brief-nk1145.md` | The page to reproduce, block for block |
| `sharpener/processed-inspo-log.md` | Dedup ledger: check it before picking inspo |

The base rulebook is the knife routine's process doc,
`brand-pack/05-process/creative-brief-process.md` (§C copy, §D page and IDs,
§F originality gate). Everything the sharpener files do not replace comes from
there.

## Shared files: owned by the knife branch, never edited here

These paths are a copy of `claude/vibrant-hopper-xg9l5l`, which the
strategist updates almost daily:

- `brand-pack/` (process doc, approved copy, personas, catalog, winning briefs)
- `.claude/skills/nk-ad-naming/` (the naming convention and vocabulary)
- `daily-ad-rewrites/` (the knife routine's ledger, read for collisions)

Every run starts by syncing them (skill Step 0):

```bash
git fetch origin claude/vibrant-hopper-xg9l5l
git checkout origin/claude/vibrant-hopper-xg9l5l -- brand-pack .claude/skills/nk-ad-naming daily-ad-rewrites
```

**Never edit them on this branch.** A sharpener-only ruling goes in
`sharpener/brief-process.md` §6 with its date. The current season is the knife
branch's: read the "Current season" line of its `CLAUDE.md`
(`git show origin/claude/vibrant-hopper-xg9l5l:CLAUDE.md`).

## Hard rules (the full list is in `sharpener/product.md`)

- **One inspo concept = one creative brief.** Each inspo ad becomes exactly
  one Notion page (the knife routine's one-brief-per-product step does not
  apply). Never split an ad into several briefs; never reuse a logged ad.
- **Sharpener only.** Never write a knife brief here, never show or name one of
  our knives in a sharpener brief (the knife on screen is a plain kitchen
  knife), and never use the knife B2G2 offer.
- **Offer:** `40% OFF + 2 FREE DISCS` only. Spoken as "40% off, and the 2
  polishing discs come free". Never a price, never "up to", never another
  percentage, never the inspo's offer.
- **Only facts in `product.md`.** A claim from the inspo that is not ours is
  dropped and listed in the report as refused.
- **No spec-sheet jargon** except the grit numbers, written `400 GRIT`, never
  `#400`. Never "Japanese".
- **The mechanic transfers, the words never do.** Rewrite every sentence;
  run the originality gate.
- **The offer resolves the subject, never replaces it:** offer at 60-80%,
  2-4 beats after it, "Link's below" last.
- **Every inspo link must play without a login.** Use the TrendTrack
  `/share/ad/` link.

## How it runs: on demand only

**There is no scheduled task, and there must not be one.** Work starts only
when the strategist calls for it, and covers only what was asked for. Never
start a run, a second batch, or a schedule on your own.

When called (skill batch mode; 3 briefs if no number is given):

1. Sync the shared rules from the knife branch.
2. Pick as many unused English video ads as were asked for (boards in the
   order the skill lists).
3. Write one sharpener brief per ad and check it against the gates.
4. **Ask for the editor before anything goes into Notion.** Show the
   strategist each script with its runtime and the editor shortlist, ask which
   editor takes each brief, and wait for the answer. No page, Creative ID or
   ledger row before it.
5. Create each page in the Notion Evergreen Video database
   (`collection://2cf4ac62-7aac-81a8-86bf-000b96778943`), matching the
   reference page, with the named editor on the page and in every naming
   string, and Status `Ready for visuals`. Strategist `Claude` (or the person
   handing the ad over).
6. Append the ads to `sharpener/processed-inspo-log.md`, commit and push to
   `claude/nifty-wright-phkcx9`.
7. Report: links, tag sheets, refused claims, open questions.

Given a specific inspo ad, link or script instead, write one brief from it
(skill hand-off mode).

**If the Notion or TrendTrack connector is not available in a run, say so
explicitly** rather than skipping delivery or reporting nothing to do.

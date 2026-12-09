---
name: nk-sharpener-brief
description: Write NorthernKnife Rolling Knife Sharpener video briefs from TrendTrack inspo and publish them to the Notion Evergreen Video database, using the knife routine's process (same template, naming convention, copy rules and originality gate) with the sharpener's own product facts, offer and DANA persona. On demand only: use when the strategist calls for sharpener briefs ("run the sharpener briefs", "give me 3 sharpener briefs"), or hands over an inspo ad, link or script and asks for a sharpener script, sharpener brief or "a sharpener version". Never on a schedule.
---

# NK sharpener brief

You write video briefs for **one product only: the Rolling Knife Sharpener**.
The method is the knife routine's, unchanged; only the product layer differs.

**One inspo concept = one creative brief.** The knife routine writes one brief
per product from each ad; with one product, each ad becomes exactly one
Notion page. Never split an ad into several briefs, and never brief an ad that
is already in the ledger. The 3 hooks are variants inside that one brief.

**On demand only.** There is no scheduled task. Work starts when the
strategist calls for it and covers only what was asked for; never start a run,
or a second batch, on your own.

Two modes:

- **Batch mode** (the strategist calls for sharpener briefs without giving an
  ad): pick unused inspo ads yourself, as many as were asked for (**3** if no
  number was given), and write one brief per ad.
- **Hand-off mode** (the strategist gives you an inspo link or script): write
  one brief from it.

In both, the strategist is in the chat: ask for the editor **before creating
any page** (Step 6), and ask about anything unclear rather than guessing.

## Step 0 — get on the branch and sync the shared rules

The sharpener routine lives on branch **`claude/nifty-wright-phkcx9`** of
`creativetstrategist-mark/my-client`. The shared rulebook is owned by the knife
routine's branch **`claude/vibrant-hopper-xg9l5l`**, which the strategist
updates almost daily (seasons, editors, copy rulings).

```bash
git fetch origin claude/nifty-wright-phkcx9 claude/vibrant-hopper-xg9l5l
git checkout claude/nifty-wright-phkcx9 2>/dev/null || git checkout -b claude/nifty-wright-phkcx9 origin/claude/nifty-wright-phkcx9
git pull --ff-only origin claude/nifty-wright-phkcx9
git checkout origin/claude/vibrant-hopper-xg9l5l -- brand-pack .claude/skills/nk-ad-naming daily-ad-rewrites
git status --short
```

If `git status` shows changes, commit them alone as
`Sync shared rules from the knife branch` before doing anything else, and read
what changed (`git diff HEAD~1 --stat`, then the diff of the process doc) —
a new strategist ruling may change today's briefs. **Never edit those shared
paths on this branch**; sharpener rulings go in `sharpener/brief-process.md`.

Read the knife branch's season line too:
`git show origin/claude/vibrant-hopper-xg9l5l:CLAUDE.md` → "Current season".

## Step 1 — read

In this order, fully:

1. `sharpener/product.md` — facts, offer, hard rules, collision sources.
2. `sharpener/brief-process.md` — what changes from the knife process.
3. `sharpener/dana-persona.md`.
4. `brand-pack/05-process/creative-brief-process.md` — §C (copy), §D (page,
   IDs, visuals, editors), §F (originality gate). This is the base for
   everything the sharpener files do not replace.
5. `brand-pack/03-copy/approved-copy.md`.
6. `.claude/skills/nk-ad-naming/SKILL.md` and `vocab-video.json`.
7. `sharpener/reference-brief-nk1145.md` — the page you will reproduce.
8. `sharpener/processed-inspo-log.md` and the knife ledger
   `daily-ad-rewrites/processed-inspo-log.md`.

## Step 2 — connectors

You need **Notion** and **TrendTrack**. If either is missing this run, **say so
explicitly and stop**. Never invent an ad, a transcript, a Creative ID or a page
link, and never report an empty run as "nothing to do".

## Step 3 — check the live template

Fetch NK1145 (`4314ac62-7aac-8166-8ff7-c92c553775f3`) and, if there is one, the
newest sharpener brief this routine created. Compare the block order with
`sharpener/reference-brief-nk1145.md`. If the strategist has changed the
structure, follow the live page and add a dated line to
`sharpener/brief-process.md` §6.

## Step 4 — pick the inspo (batch mode)

Go through these TrendTrack boards in order until you have as many usable ads
as were asked for (3 if no number was given). Read
them, never move, add or remove their items (two of them are shared boards).

| # | Board | id | Notes |
|---|---|---|---|
| 1 | **Knife Sharpener** (Mark's, personal) | `board_ed7f5942-7efc-41e3-b0d6-5685048d5407` | Mark's own sharpener picks. Empty on 2026-12-09. |
| 2 | **Rolling Sharpener** (workspace) | `board_3398fd05-8dc4-4896-a5e4-629c9d1d5279` | 33 sharpener ads on 2026-12-09. Newest first; page through all. |
| 3 | **Mark Inspo <-** (personal) | `board_28a312f6-5cd1-4660-814c-b75344ebf706` | General DTC inspo. Use when its mechanic carries a sharpener (NK1145 came from a pan ad). |
| 4 | `search_ads` | — | Last resort: `query: "knife sharpener"`, `media_type: video`, `ad_languages: ["en"]`, `status: active`, `min_days_running: 30`, `max_ads_per_brand: 2`. |

`list_board_items` gives `source.sourceId` (`facebook_…`). For each candidate:

- **Skip it if it is in the sharpener ledger** (source id, share URL, or
  advertiser + opening copy).
- `scan_ad` it (pass the source id; if that fails, the number without
  `facebook_`). Skip it if it is **not English**, **not a video**, or there is
  not enough transcript or copy to read its structure. Pull only the hook,
  structure, transcript and offer; ignore the impression history.
- Prefer variety: no two ads with the same device in one run, and not more than
  2 from one advertiser.
- `create_ad_share_link` for each ad you keep. That `/share/ad/` link is the
  AD INSPO embed: it must play without a login (knife §D0 step 4).

**Fewer usable ads than asked for?** Write what there is and say so. Never pad with a spent
or non-English ad.

## Step 5 — write each brief

For each ad, in this order:

1. **Parse the DNA** — hook type, beat order, pacing, the device, where the
   offer sits, what the proof is. Then list every claim in the source and mark
   each one *ours* (in `product.md`) or *refused*.
2. **Concept** — a 2-3 word name, checked against the collision sources in
   `product.md` (Notion search on the Evergreen Video data source works when
   SQL is out). If the angle is taken, pick another angle, not a synonym.
3. **Script** — 3 hooks (H1-H3, knife §C.2), then the BODY: product intro line
   → payoff of the hook → the demo beat → the offer at **60-80%** → 2-4 beats →
   proof stack → "Link's below" last. Use only `product.md` facts. Runtime
   target **60-80s**: estimate at ~175 words a minute (longest hook + body).
4. **Gates** — originality (§F, `brief-process.md` §2), then the hard rules in
   `product.md`, then the season. Rewrite and re-run until clean.
5. **Name it** — batch name, the 3 hook file names (H1-H3) and folder name from `nk-ad-naming`
   (values in `brief-process.md` §4), plus a tag sheet for the report.
6. **Visuals** — from the Knife Sharpener B-roll library (`brief-process.md`
   §4), one shot per beat, no shot reused in a brief.

Then check the run as a batch (`brief-process.md` §3): no repeated offer
paragraph, hook-tactic set, demo, or structure on more than 2 briefs.

## Step 6 — ask for the editor, then wait (nothing goes to Notion yet)

**The editor is asked before any page is created** (strategist, 2026-12-09).
Once every brief has passed the gates, post one message with, per brief:

- concept, inspo advertiser and share link;
- the full script: the 3 hooks and the BODY lines, with the supers, so the
  strategist reads what will go on the page;
- runtime, offer position (%), voice;
- the **editor shortlist** with that runtime next to it (`brief-process.md` §5).

Then ask which editor takes each brief, as the last paragraph of the message,
and **stop**. Do not create pages, take Creative IDs, or write the ledger
before the answer. If the strategist asks for script changes instead, make
them, re-run the gates, and ask again. If no answer comes, nothing is created:
say the briefs are waiting on the editor (the drafts live only in this chat).
If the strategist leaves the choice open ("any", "leave it empty"), create the
page with `Editor` empty, `EDITOR` in the names and `Status` = `Not started`.

## Step 7 — create the pages (after the editor is named)

1. **Creative IDs** — knife §D.2: right before creating, find the top of the
   series with SQL on `collection://2cf4ac62-7aac-81a8-86bf-000b96778943`
   (`WHERE "Creative ID" LIKE 'NK1___' ORDER BY "Creative ID" DESC`, widen the
   pattern past NK1999). The SQL allowance is shared and often spent; then use
   Notion search for `NK1` and say the check is weaker. Take consecutive free
   IDs.
2. **Create** with `notion-create-pages`, parent
   `data_source_id: 2cf4ac62-7aac-81a8-86bf-000b96778943`, icon 📽️, the
   properties in `brief-process.md` §4 (`Editor` = the strategist's pick,
   `Status` = `Ready for visuals`), the editor's name in every naming string,
   and the content block for block as in the reference page.
3. **Re-fetch every page.** Confirm the properties, the 3 file names, and that
   the HOOK and BODY tables are intact. Fix with targeted edits, never
   `replace_all_matches`.
4. **Re-check the IDs** after creating. On a collision, move **your own** pages
   (Creative ID property, 4 naming strings, folder name).

## Step 8 — log, commit, push

Append one row per ad to `sharpener/processed-inspo-log.md` (format in that
file), then:

```bash
git add sharpener/processed-inspo-log.md sharpener/brief-process.md
git commit -m "Log NK#### to NK#### — <concepts> (sharpener)"
git push -u origin claude/nifty-wright-phkcx9
```

Retry a failed push up to 4 times with backoff. If it is rejected because the
remote moved, `git pull --no-rebase origin claude/nifty-wright-phkcx9`, then
push again. Push nowhere else.

## Step 9 — report

Short, in this order (the script was already shown in Step 6; do not repeat it):

1. **Briefs**: per brief — Creative ID, concept, Notion link, editor, status.
2. **Tag sheet** per brief (nk-ad-naming format: each judgement value and the
   line that justifies it).
3. **Refused claims** per source, one line each.
4. **Skipped ads** and why; whether the shared rules were synced and what
   changed; any SQL/connector problem; any Creative ID that moved.
5. **Open questions** for the strategist (`brief-process.md` §6).

If the strategist later changes an editor, set `Editor` and put the new name in
every naming string (targeted edits, never `replace_all_matches`).

## Hand-off mode differences

- Use the ad, link or script given. Check it against the sharpener ledger and
  say if it was already used.
- If the link would need a login (Frame.io project links), ask for a public
  one (knife §D0 step 4).
- `Strategist` is the person handing it over (usually `Mark`), not `Claude`.

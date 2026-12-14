# Monthly update: adding a new set of winners

Starting in 2027, the strategist supplies a new set of winning concepts each month. This is the exact method that built the December 2026 version, so each month's batch is analysed the same way and the structure grows from evidence instead of being rebuilt.

**The rule from the original request still holds.** Never guess the structure. Analyse only the winners supplied, using their Notion brief, their Frame.io feedback and their First Click performance.

## Inputs (from the strategist)

For each concept, the list gives:
- the NK code;
- the concept name;
- the editor;
- lifetime FC ROAS, spend and revenue (optional, used for ranking).

## Step 1: Log the batch

Add each new code to `winners-ledger.md`. Use the batch label `YYYY-MM`, and leave the Tier columns empty for now.

Skip codes that are already in the ledger. Their analysis only needs a tier re-check (Step 3).

## Step 2: Pull the brief and the feedback (read-only)

Group the codes by script family, about five or six per group, and run one retrieval subagent per group in parallel. Give each one the brief below, with the codes filled in.

It writes `evidence/<CODE>.md` in the 10-section format, which is the same format as the existing evidence files.

**Strictly read-only.** Never create, edit or comment on anything in Notion or Frame.io.

<details>
<summary>Retrieval brief for each subagent (copy, then fill in YOUR CONCEPTS and the output path)</summary>

```
You are collecting source evidence for a creative-strategy analysis of NorthernKnife's
long-running winning video ads. Your job is retrieval and faithful transcription, not
strategy. Accuracy and verbatim copy matter more than your opinions.

YOUR CONCEPTS (code — name — editor):
- <CODE> — <name> — <editor>

STRICTLY READ-ONLY. Never create, edit, comment on, or change anything in Notion or Frame.io.

## Step 1 — Notion brief (for each code)
Load tools: ToolSearch "select:mcp__Notion__notion-search,mcp__Notion__notion-fetch,mcp__Notion__notion-get-comments".
- Briefs live in the "Evergreen Video" database, data source
  collection://2cf4ac62-7aac-81a8-86bf-000b96778943. Prefer notion-search with data_source_url
  set to that collection and query = the code (also try the concept name). Many iteration pages
  merely mention the code: fetch candidates and keep ONLY the page whose `Creative ID` equals the
  code exactly. If two match, use the earliest-created one with filled HOOK and BODY tables and
  note the duplicate.
- Seasonal codes (NKEOFY###, NKFD###, holiday series) may live in the Holiday Brief Database:
  search the whole workspace by code if needed.
- If no brief exists, say so. Never reconstruct a script from the ad name or memory.
- Fetch with include_discussions=true; read any discussions with notion-get-comments.
- Record: URL, title, every property, the AD INSPO link, persona callout (short), the full
  Creative Brief Instruction verbatim, and the HOOK and BODY tables. Copy the
  `Copy/ Text Overlay` column VERBATIM for every row; summarise Visual in ≤20 words; copy Note
  verbatim if short. Keep row order and Variant/Block labels.
- Also search for LATER briefs that cite this code (iterations, "10 hooks", seasonal versions):
  quote any performance commentary or accuracy guards they state about it.

## Step 2 — Frame.io review feedback (for each code)
Load tools: ToolSearch "select:mcp__Frame_io__mandatory_init,mcp__Frame_io__search_assets,
mcp__Frame_io__read_assets,mcp__Frame_io__read_comments". Call mandatory_init once with
include_accounts=false.
- Account b0bc19f9-4a80-4ae4-9768-4b151edb5a40, project b37ff928-5b11-4860-8204-f102af43f3ec.
- Check the brief's Delivery Link first. Then search_assets (engine lexical, query = the code,
  scoped with project_id, page through all results). Keep ONLY assets whose name's first
  `_`-delimited segment equals the code (a folder named exactly the code, or "NK 168" style,
  counts).
- For each version stack, list all versions; include loose files. Comments live on FILES: read
  comments for every version file, with replies. Record every comment VERBATIM with author
  (name only, never an email address), hook file, version, timecode, replies. Note praise
  explicitly. Note any "Performance" metadata tag (e.g. Winner) on files.
- Optional: if a success transcript exists on the newest hook-1 version, note material
  differences from the brief's BODY copy.

## Step 3 — Write one file per concept: <OUTPUT_DIR>/<CODE>.md
Sections: 1 Identity · 2 Inspo + Creative Brief Instruction (verbatim) + persona ·
3 HOOK (verbatim) · 4 BODY (verbatim, numbered beats) · 5 Notion comments · 6 Frame.io assets
and comments · 7 Transcript differences · 8 Structural read (≤12 lines: hook type per hook;
beat sequence as functional labels; beat count; word count; where the offer first appears as
beat n of N and % of words; VO voice/style; narrator POV; format/look; CTA wording) ·
9 Feedback themes (≤8 bullets) · 10 Gaps.

Final message: ≤250 words per concept: path written, whether the brief and Frame.io folder were
found, sections 8 and 9, and gaps. Do not paste the full files.
```
</details>

## Step 3: Measure performance (Triple Whale, read-only)

Run the weekly target check once per shop. Never blend shops:
- US: `northernknife.myshopify.com`
- UK: `northernknifeuk.myshopify.com`
- AU: `6yei85-8h.myshopify.com`

Put **both** the new codes **and** the ledger's re-check codes in the `IN (...)` list. Set the end date to the last complete Saturday.

```sql
WITH w AS (
  SELECT splitByChar('_', ad_name)[1] AS nk_code, toStartOfWeek(event_date, 0) AS wk,
         SUM(spend) AS sp, SUM(order_revenue) AS rev
  FROM pixel_joined_tvf()
  WHERE event_date >= '2025-06-01' AND event_date <= '<LAST SATURDAY>'
    AND model = 'First Click' AND lower(ad_type) = 'video'
    AND splitByChar('_', ad_name)[1] IN (<CODES>)
  GROUP BY nk_code, wk)
SELECT nk_code,
       countIf(sp >= 1000) AS scaled_wks,
       countIf(sp >= 1000 AND rev >= 2 * sp) AS target_wks,
       round(sumIf(sp, sp >= 1000)) AS scaled_spend,
       round(sumIf(rev, sp >= 1000) / nullIf(sumIf(sp, sp >= 1000), 0), 2) AS scaled_roas,
       minIf(wk, sp >= 1000) AS first_scaled, maxIf(wk, sp >= 1000) AS last_scaled,
       arrayStringConcat(arrayMap(t -> toString(t.2),
         arraySort(t -> t.1, groupArrayIf((wk, toUInt8(rev >= 2 * sp)), sp >= 1000))), '') AS pattern
FROM w GROUP BY nk_code ORDER BY scaled_spend DESC
```

`pattern` is one digit per scaled week, in order: 1 for on target, 0 for not. Its longest run of 1s is the "straight" run.

**Retention** (hook rate and hold) comes from `ads_table`, US+UK+AU combined, over the concept's live period. Call `get-table-schemas` first, because these column names are not obvious.
- Hook = `SUM(three_second_video_view) / SUM(impressions)`.
- Hold = `SUM(thruplays) / SUM(three_second_video_view)`.
- Length = `max(video_duration)`.

Never alias an aggregate to its own column name (a ClickHouse error).

## Step 4: Assign tiers and measure beat timing

**Tiers** (the same rules as `winners-ledger.md`):
- **1:** 6 or more on-target weeks in one market.
- **2:** 4–5, or still running.
- **3:** 1–3.
- **4:** 0.

Fill in the new rows. Update the tier of every re-checked code, and log any change in `Tier history` (e.g. `2026-12: 2 → 2027-01: 1`).

**Beat timing.** For each new Tier 1 or 2 concept, paste the hook and the BODY copy (one beat per line) into a text file and run:

```bash
python3 unicorn-ad-structure/tools/beat_timing.py script.txt --offer <beat where the offer is pitched to the viewer>
```

Compare the output with the timing maps in §5–6 of the structure document.

## Step 5: Update the structure, using evidence only

Change `UNICORN-AD-STRUCTURE.md` only where the new batch gives evidence. Then add a line to its version history.

| What the new batch shows | What to do |
|---|---|
| A new Tier 1 or 2 concept fits an existing engine | Add it to the evidence table (§3) and to that engine's sources. Widen the timing ranges if it sits outside them. |
| A new Tier 1 concept follows a structure no engine covers | Add a new engine under §6, but only once **two** concepts in that family are Tier 1 or 2. Until then, list it as a one-off (as with NK532 in §6D). |
| A rule is broken by a new Tier 1 concept | Don't delete the rule. Narrow it ("holds for US MIKE/JOHN, not for X") and cite the concept. |
| A new accuracy guard appears in a later brief | Add it to §9, with the error it fixes. |
| A concept moves tier | Update its tier in §2 and §3 and recompute the tier averages in F5. |
| A paired comparison appears (same script, one variable changed, different result) | Add it to §4. These are the strongest evidence the structure has. |

## Step 6: Deliver

Commit to the working branch with the message `Unicorn structure: <YYYY-MM> batch (<n> concepts)`. Then send the strategist:
- the link;
- which concepts moved tier;
- which rules changed and why;
- any brief metadata conflicts found.

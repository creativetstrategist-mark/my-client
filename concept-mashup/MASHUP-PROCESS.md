# Concept Mashup — On-Demand Process

Run this whenever the user sends **2 winning NorthernKnife concepts (with
scripts)** and asks for a mashup. Output is **one new concept** that fuses
the messaging of both. This is separate from the daily TrendTrack routine in
`CLAUDE.md`. That routine's hard product rules and universal copy rules still
apply here.

## Settled decisions (from the user, 2026-12-07)

| Question | Answer |
|---|---|
| Source of the 2 concepts | **NK's own winners.** Proven NK lines and hooks may be kept word for word when they serve the new concept. |
| Target product | **User names it each time.** If they don't, ask before writing. Don't guess. |
| Volume | **1 fused concept per request**: 3 hooks (H1–H3) + body, with the CTA as the body's last row. |
| Delivery | **Notion + chat**: a new page in the Evergreen Video database, plus the same brief in chat for review. |

## Step 1 — Intake

The user sends **2 Creative IDs** (e.g. `NK133`, `NK284`) and the target
product. Persona, offer, or why each one won are optional extras.

**Always ask before writing: is this concept Evergreen or for a seasonal
promotion?** (e.g. Christmas, Black Friday, Father's Day). Don't assume, even
if the user only sends IDs. The answer changes the offer, the copy's
framing and the campaign slot in the file names (`Evergreen` vs. the
season, as NK1115 used `Christmas`).

**Always ask which editor will take the task.** Put their name in the
Editor property and in the editor slot of the batch and file names.

**Offer: Buy 2 Get 2 Free (B2G2) by default.** Use another offer only if the
user names one for a seasonal promotion.

Look each ID up in Evergreen Video
(`collection://2cf4ac62-7aac-81a8-86bf-000b96778943`): query in rows mode
with `Creative ID` `string_is` the ID, then fetch the page. The script is in
the page's **HOOK** table (one row per hook variation) and **BODY** table
(Visual / Copy-Text Overlay / Note). Also note Product, Avatar, Offer,
Landing Page and Test Results from the properties.

Edge cases:
- **More than one page with the same ID** (e.g. NK284 has a "(1)" copy): use
  the one with a filled script. If both are filled and differ, ask which one.
- **No match in Evergreen Video**: search Notion for the ID (it may sit in
  German Creatives or elsewhere). If still nothing, ask the user.
- **HOOK/BODY tables empty** (common on Genjutsu/visual iterations where the
  script lives in the video): say so and ask the user to paste the script.
  Don't invent one from the concept name.

## Step 2 — Extract the messaging (show this in chat)

Do the same breakdown for A and B, side by side:

| Field | Concept A | Concept B |
|---|---|---|
| Core message (one sentence: what the viewer should believe) | | |
| Angle (gifting, identity, comparison, problem/solution, scarcity, value…) | | |
| Persona + awareness level | | |
| Hook type (question, call-out, bold claim, pattern interrupt, story open…) | | |
| Body beat order (numbered) | | |
| Proof device (demo, social proof, craft story, scarcity, before/after…) | | |
| Emotional turn (the moment the viewer's feeling shifts) | | |
| Offer + where it lands (% through) | | |
| Strongest lines (candidates to keep word for word) | | |

## Step 3 — Fusion plan (state it before writing)

- **Frame**: the concept whose angle/story/world carries the ad.
- **Engine**: the concept whose proof, mechanism or emotional turn drives the body.
- **New core message**: one sentence that only makes sense with both ideas in it.
  If it could be said by A or B alone, the mashup isn't a fusion yet. Rework it.
- **Kept lines**: list any proven lines carried over and why they still fit the
  new product and persona.
- **Persona**: default to the product's persona fit in `CLAUDE.md` unless the
  user names one.

## Step 4 — Write the concept

- **3 hooks.** Each should come at the new core message from a different side
  (e.g. one A-led, one B-led, one that collides both).
- **Body**: rows of Visual / Copy-Text Overlay / Note, as in the Notion template.
  The body must pay off the hook **before** any offer appears.
- **Offer** at ~60–80% through, followed by 2–4 more beats. Only real offers:
  B2G2, B1G1, B2G1, the % tiers in the database's Offer list. Never invent one.
- **CTA: always the last row of the BODY table**, never a separate CTA
  section (even though the default template has one). Short, matches the
  offer and landing page.
- Visual codes from the template glossary: "Broll Clip…" (in creative bank),
  "Clip of…" (source on Envato/YT), "Generate on Higgsfield" (check the
  Frame.io clip folder first). Change visuals every 3–4 seconds.
- **Visuals come from Mark Broll Selection first** (Notion page
  `41b4ac627aac80009438cdfebfccf002`). Query the target product's b-roll
  database for Proper Name, Frame.io link, Person and Seasonality. Use
  Evergreen clips for an Evergreen brief and the season's clips for a promo.
  Put the clip name and its Frame.io link in the Visual cell.

  | Product | B-roll data source |
  |---|---|
  | Feather | `collection://41b4ac62-7aac-8157-84ed-000b6c3702b2` |
  | LOKI Blackout | `collection://41b4ac62-7aac-81fd-93fd-000bfcecf716` |
  | BJORN Santoku | `collection://41b4ac62-7aac-8158-a3b5-000b741fdfc4` |

  - Write "Broll Clip" only for a clip found there or linked on a source page.
    Never label an invented shot "Broll Clip".
  - A shot the bank doesn't have is "Clip of…" (Envato/YT, only for cutaways
    without the knife). Otherwise pick the nearest real clip and list the
    missing shot under "Not in the bank" in the Creative Brief Instruction.
  - Check the clip name shows the right product: the databases hold some
    strays (the Blackout one has Feather clips).
  - The banks have no 4-knife offer layout. Only the Blackout bank has B2G2
    sticky-note box clips. For the Blackout, use one of those with the
    "BUY 2 GET 2 FREE" super. For the Feather or Santoku, use a box shot of
    that product with the super. Say so in the brief either way.
  - Before publishing, check every Frame.io link's ID against the bank's
    record for that clip name. Similar-looking IDs are easy to garble.

## Step 5 — Self-check before delivering

- [ ] Product hard rules from `CLAUDE.md` (Feather: laser-applied pattern,
      never hand-etched or engraved; BJORN Santoku: never "Japanese"; LOKI
      Blackout: bottle opener in the **handle**, $79.90, black magnetic box).
- [ ] Kept lines from a source about a *different* product still make true
      claims about the target product.
- [ ] Kept lines from older winners still pass **today's** product rules.
      Older pages can break them (e.g. NK222 says the LOKI Blackout's bottle
      opener is "notched into the blade", but it's built into the handle).
      Fix the line, don't copy the slip.
- [ ] Product-specific facts stay with their product. The ~500-unit drops and
      ~3-month restock in `CLAUDE.md` are Feather facts: don't carry a
      "3 months to make" or "sold out in weeks" beat onto another product.
- [ ] No spec-sheet jargon (alloy codes, HRC, "edge retention", "blade
      geometry", mm or gram specs).
- [ ] Hook is paid off before the offer. Offer lands at 60–80%, with 2–4 beats after.
- [ ] The concept reads as one idea, not A's first half stapled to B's second half.
- [ ] The **accuracy guards** in the newest Evergreen Video briefs. Read the
      "Accuracy guards" callout on the 2–3 most recent pages each run, since
      the team updates them. As of 2026-12-03 they say: every cutting shot is
      steak; never say "etched" or "Japanese"; LOKI Blackout has no sold-out
      line and never a bottle opener in the blade (that's the LOKI Reaper);
      no review counts, no "free returns", no countdown timer; offer visual is
      4 knives with "BUY 2 GET 2 FREE", never Buy 1 Get 1 footage; no new AI
      footage without asking Mark or Andy.
- [ ] Each hook's first frame has the knife on screen.

## Step 6 — Deliver

1. **Chat**: Step 2 table, Step 3 fusion plan, then the brief (hooks, then body with the CTA
   as its last row) as markdown tables.
2. **Notion**: create one page in Evergreen Video
   (`collection://2cf4ac62-7aac-81a8-86bf-000b96778943`). At run time, fetch the
   database's default page template
   (`https://app.notion.com/p/2d64ac627aac808e8149d1026291f47c`) and one recent
   filled page, and mirror that structure exactly: batch/folder name tables,
   persona callout, General Instruction, Glossary, Creative Brief Instruction,
   HOOK table, BODY table (CTA as its last row; drop the template's separate
   CTA label). The live template beats this doc if they differ, except for
   the CTA rule, which comes from the user.
   - In **AD INSPO**, link both source pages instead of a video.
   - In **Creative Brief Instruction**, say it is a mashup of A + B, with links
     or Creative IDs for both sources, and add the accuracy guards.
3. Reply with the Notion link.

If the Notion connector isn't available, say so plainly and deliver in chat only.

Never invoke any skill during this process unless the user says so.

## Notion fields (how the team fills them, from NK1115–NK1138)

| Field | Value |
|---|---|
| Creative ID | Next number after the highest `NK` ID in Evergreen Video. Query it (`ORDER BY CAST(SUBSTR("Creative ID", 3) AS INTEGER) DESC`), then search Notion for the new ID to make sure it's unused. |
| Concept Name | `<Concept> (<source IDs>) - <Product>`, e.g. `Cookout Return Lunatic (NK133 + NK222) - Blackout`. Short product names: Feather, Santoku, Blackout. |
| Strategist | **Always `Mark`.** |
| Category / Iteration checkbox | `Net New` / unchecked for a mashup. |
| Specialty | `Generalist` |
| Content | `AI VO` (or `AI VO Whisper`, `AI VO Texan`, `Text Over` as the brief needs) |
| Status | **Always `Ready for visuals`** on every page Claude creates. Never move back a page the team has already advanced (e.g. "Assigned to Editor", "Ready to edit"). |
| Editor | **Ask the user every time.** Set the property and use the name in the naming slot. |
| Date | Today. |
| Landing Page | From the source pages; Blackout and Feather use `6 Reasons - General`, Santoku uses `6 Reasons - Santoku` (naming slot `6r-Santoku`). |
| Offer | `B2G2` unless the user names a seasonal offer. |

**Batch name / file names** (one file-name row per hook, then the line
"Use these file names exactly."):

`<ID>_VID_AI-VO_<Concept>_H<n>_A_<Product>_<PERSONA>_<Offer>_<New|Ite>_Mark_<Editor|TBD>_6r-General_<MM.DD.YY>_Mkt-US_<Evergreen|Season>_Fun-TOF_Src-None_Ite-None_Cre-None_<Angle>_<HookType>_Str-Story_Tone-<Tone>_Prf-<Proof>_Off-<Early|Mid|Late>_Rev-<Early|Mid|Late>_Voice-AI-M_Face-<None|Hands>_Len-TBD`

- Product is the full Product property (`LOKI Blackout`); persona is the first
  word of the Avatar (`MIKE`).
- Angle values seen: `Brand Story`, `Gifting`. Hook types seen: `Story`,
  `Question`, `Secret`, `Confession`. Tones seen: `Funny`, `Blunt`.
- `Off-` is where the offer lands (60–80% = `Late`); `Rev-` is when the
  product is first named.
- Folder name: `<ID>_<Concept>_AI-VO_<Product>`.

## Known gap

`brand-pack/` (brand voice, approved copy, personas, process doc) is referenced
in `CLAUDE.md` but is **not in this repo yet**. Until it's added, work from
`CLAUDE.md` rules, the live Notion template, and existing Evergreen Video pages.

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
| Volume | **1 fused concept per request**: 3 hooks (H1–H3) + body + CTA. |
| Delivery | **Notion + chat**: a new page in the Evergreen Video database, plus the same brief in chat for review. |

## Step 1 — Intake

The user sends **2 Creative IDs** (e.g. `NK133`, `NK284`) and the target
product. Persona, offer, or why each one won are optional extras.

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
- **CTA**: short, matches the offer and landing page.
- Visual codes from the template glossary: "Broll Clip…" (in creative bank),
  "Clip of…" (source on Envato/YT), "Generate on Higgsfield" (check the
  Frame.io clip folder first). Change visuals every 3–4 seconds.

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

## Step 6 — Deliver

1. **Chat**: Step 2 table, Step 3 fusion plan, then the brief (hooks, body, CTA)
   as markdown tables.
2. **Notion**: create one page in Evergreen Video
   (`collection://2cf4ac62-7aac-81a8-86bf-000b96778943`). At run time, fetch the
   database's default page template
   (`https://app.notion.com/p/2d64ac627aac808e8149d1026291f47c`) and one recent
   filled page, and mirror that structure exactly: batch/folder name tables,
   persona callout, General Instruction, Glossary, Creative Brief Instruction,
   HOOK table, BODY table, CTA. The live template beats this doc if they differ.
   - In **Creative Brief Instruction**, say it is a mashup of A + B, with links
     or Creative IDs for both sources.
   - Properties: Concept Name, Product, Avatar, Offer, Format `VID`,
     Category `Net New` (until the user says otherwise), Strategist `Claude`,
     Status `Not started`, Date = today, Content and Landing Page copied from
     the source pages when they agree. Leave Creative ID, Editor and Delivery
     Link empty; the team assigns those. Leave the Batch / Folder / File naming
     cells as `TBD`: the naming string needs the Creative ID and editor, and a
     guessed one is worse than none.
   - In **AD INSPO**, link both source pages instead of a video.

Never invoke any skill during this process unless the user says so.
3. Reply with the Notion link.

If the Notion connector isn't available, say so plainly and deliver in chat only.

## Known gap

`brand-pack/` (brand voice, approved copy, personas, process doc) is referenced
in `CLAUDE.md` but is **not in this repo yet**. Until it's added, work from
`CLAUDE.md` rules, the live Notion template, and existing Evergreen Video pages.

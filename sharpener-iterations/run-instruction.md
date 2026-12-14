# Sharpener iterations: the run instruction

**On demand only.** Mark gives a winning knife ad; the play writes its
Rolling Knife Sharpener version and creates it in Notion.

- **In a session on branch `claude/sharp-dijkstra-40yww9`:** say
  `Sharpener NK284` (or `Sharpener NK284, NK222`). The root `CLAUDE.md` routes
  it to the spec.
- **In any other session:** paste everything below the line, then the IDs.

The session needs the Notion connector. Frame.io is optional; without it, the AD INSPO
block links the source page instead of the source cut.

---

Run the NorthernKnife sharpener-iteration play, on demand. The IDs after this instruction are winning **knife** ads Mark chose; they are the whole scope. For each one, write **one** brief for the **Rolling Knife Sharpener** that keeps the winner's messaging (angle, hook mechanics, beats in order, story, register, voice treatment, offer placement) and swaps the product. Optional in the command: a winning hook (`H3`). **Every brief is Evergreen** (Mark, 2026-12-02): there are no event versions, so if the command names an event (`Black Friday`, `Christmas`), ask Mark before writing. A winner that won as an event ad still works as a source: keep its messaging and take the event out (spec §4.6). **Every brief needs an editor Mark names: if the command names none, ask him before anything goes to Notion. There is no default editor.** **If no ID or script is given, stop and ask. Never choose a winner yourself.**

## Read first

GitHub repo `creativetstrategist-mark/my-client`, read with the `ref` shown or a local checkout:

1. Branch `claude/sharp-dijkstra-40yww9`: `sharpener-iterations/sharpener-process.md`. **This is the AUTHORITATIVE spec. Follow it.** Also `sharpener-iterations/sharpener-log.md` (dedup) and `sharpener-iterations/sharpener_gate.py` (the gate).
2. Branch `claude/eloquent-keller-2plrdx`: `.claude/skills/clip-match/SKILL.md` (how Visual cells are written).
3. Branch `claude/vibrant-hopper-xg9l5l`: `.claude/skills/nk-ad-naming/SKILL.md` and `vocab-video.json`; `brand-pack/05-process/creative-brief-process.md` §C and §D.

## The job

1. **Source:** Evergreen Video `collection://2cf4ac62-7aac-81a8-86bf-000b96778943`, `WHERE "Creative ID" = ?`. If Notion refuses SQL (shared quota), `notion-search` the ID within that data source and check `Creative ID` exactly. Nothing → stop for that ID and ask. **The source page is read-only.** A sharpener winner is not a source for this play.
2. **Dedup:** the ID already has a sharpener version (ledger, or a Notion Concept Name with `(<ID>) - Sharpener` / `| Sharpener (<ID>)`) → skip and tell Mark with the link. There is no override.
3. **Write** per spec §4: keep the winner's words wherever still true; product facts only from spec §4.2 (Sapele roller, lab-grown diamond #400 and #1000, free #6000 ceramic and #10000 jade polishing discs, magnetic angle block at 15 or 20 degrees, lifetime warranty, thirty days risk free, over 100,000 customers; the angle line is Andy's "fifteen degrees for Japanese knives, twenty for Western"); offer = **40% off + 2 discs free** (the ceramic and jade polishing discs), the main offer on every brief; nothing else is offered. Persona: mostly DANA; SARAH only for a winner that is a gift story start to finish.
4. **Visuals** per spec §5: load **Knife Sharpener B-roll** live (`view://41b4ac62-7aac-818b-984d-000cfd29a696`, view mode, follow `next_cursor`), fill **every** Visual cell with 1–2 `Broll clip of <Proper Name>` entries, no links, no repeats, the sharpener in each hook's first frame, never a clip that names one of our knives.
5. **Gate:** `python3 -I sharpener-iterations/sharpener_gate.py RUN.json` must exit 0, plus the judgement checks in spec §8.
6. **Create** in Evergreen Video per spec §7: next free `NK###` (re-check after creating), Concept Name `<Short concept> (<ID>) - Sharpener`, `Product` Rolling Knife Sharpener, `Offer` 40% + Free Gifts, `Landing Page` 6 Reasons - Sharpener, `Category` Iteration, `Iteration` ✔, `Status` Ready for visuals, `Strategist` Mark, `Editor` as Mark named, icon 📽️, body in the live template's structure (fetch template `2d64ac62-7aac-808e-8149-d1026291f47c` first), without the template's CTA label (Mark, 2026-12-02: no CTA on the brief). Fetch the page back and confirm it landed.
7. **Ledger:** one row in `sharpener-iterations/sharpener-log.md`; commit and push to `claude/sharp-dijkstra-40yww9`.

## Never

Pick a winner. Write to the source page. Name or show a NorthernKnife knife. Use a knife claim (hand-forged, full tang, steel, Viking, bottle opener), a knife offer (B2G2, four knives), grilling or BBQ, a price (any currency, in figures or words: we market globally and prices vary), "Free returns", or the knife count, 150,000 or 147,000 customers (the sharpener says 100,000). Write an event version, or put an event word (Black Friday, Christmas, "biggest sale"), a deadline or a countdown in a brief. Default an editor. Invent a fact, an offer, scarcity, a clip name or a link. Generate on Higgsfield. Move Status past `Ready for visuals`. Message an editor.

## Report

Per ID: source page and cut used; the brief (ID, Concept Name, persona, editor, Notion link); the gate result; every line whose meaning the product forced to change, old → new; flags for Mark (150,000 or 147,000 → 100,000, an event winner made evergreen, a scarcity beat kept, offer outside 60–80%, hook count changed, a creator source turned into AI VO, anything unverifiable); anything skipped and why. If the Notion connector is unavailable, say so explicitly.

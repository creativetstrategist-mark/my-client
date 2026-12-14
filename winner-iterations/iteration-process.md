# Winner iterations: Iteration 1 and Iteration 2

Authoritative spec for turning one of our own winning ads into new briefs in the
Notion **Evergreen Video** database. Read it before running or changing this
play.

**This is on demand, not an automation.** There is no Routine, no schedule and
no automatic winner selection. Mark names the creative IDs in a session; the run
pulls each one's brief from Notion and its delivered cut from Frame.io, then
writes **both iteration types for every ID**. Nothing is picked from
`Test Results`, Triple Whale or anywhere else.

---

## 0. The two types

| | **Iteration 1** | **Iteration 2** |
|---|---|---|
| **Locked** | The footage: every clip, in its slot, in order | The script: every hook and body word, and the VO audio itself |
| **New** | The script: every hook line and every body line | The visuals: every shot, and none of them similar to the source |
| **VO** | New ElevenLabs read, same voice settings as the source | **Reuse the source's VO track.** No new recording, except lines changed by the fix list (§4.3) |
| **Music** | Reuse the source's track | Reuse the source's track |
| **What the test isolates** | The words | The look |
| Naming `iteration` field | `Ite-Script` (new value, see §6) | `Ite-Reskin` |
| `Concept Name` | `<Short concept> Iteration 1 (<ID>) - <Product>` | `<Short concept> Iteration 2 (<ID>) - <Product>` |
| Editor | **The source cut's editor** (§5) | **The source cut's editor** (§5) |

**Every winner Mark names gets both types, every time: one Iteration 1 and
one Iteration 2.** The pair is the unit; never write one without the other.
The one exception is a product version (§8.4), which Mark asks for by naming
products.

Both types stay on the source's **product** and **persona**. Changing either is a
different iteration (`Ite-Product`, `Ite-Persona`) and is not this play.

Examples: NK284's pair is `Big Brain Return Iteration 1 (NK284) - Santoku` and
`Big Brain Return Iteration 2 (NK284) - Santoku`. This matches the live
convention Andy uses for iterations: `What if 10 Hooks (NK184) - Feather`.

**Names and pages always say `Iteration 1` and `Iteration 2`**, never "Rewrite"
or "Reskin" (Mark, 2026-11-11). **The strategist on every iteration is `Mark`**,
in the `Strategist` property and in the name's strategist field (Mark,
2026-11-11). This overrides the process doc's `Claude` for briefs this play
writes.

---

## 1. The command

| Mark says | Run does |
|---|---|
| `Iterate NK284` | Iteration 1 + Iteration 2 for NK284 (2 briefs) |
| `Iterate NK284, NK222` | Iteration 1 + Iteration 2 for each (4 briefs) |
| `Iterate NK184 H3` | Both, and treat hook row 3 as the winning hook: Iteration 2 gives it the strongest new opening |
| `Iterate NK222 Black Friday` | Both, written for that event (§8.3) |
| `Iterate NKEOFY005` + products and editors (\"Feather, Blackout, Santoku; Hammad, Naveed, Hasnain\") | One product version per product, nothing else (§8.4) |
| `… again` / `round 2` | Allowed to repeat a winner already in the ledger (§7) |

- **No creative ID in the command → stop and ask.** Never choose a winner.
- **A winner tag is not required.** Mark's command is the authority. A creative
  with no `Test Results` tag, or one whose page is outside Evergreen Video (NKEOFY005's is in the Holiday
  Brief Database), is still in scope if he names it.
- **Any product is in scope here**, not only the 3 focus products, because naming
  the ID is the explicit request the root `CLAUDE.md` asks for. The product facts
  in §4.3 still apply to whatever the product is.

---

## 2. Pull the source

### 2.1 The brief, from Notion

1. Query Evergreen Video, `collection://2cf4ac62-7aac-81a8-86bf-000b96778943`:
   `WHERE "Creative ID" = ?` with the ID as the bound value.
2. **More than one page** (NK284 has a second page titled `… Santoku (1)`): use
   the earliest `createdTime` that has a filled HOOK and BODY table, and name the
   duplicate in the report.
3. **No page in Evergreen Video:** run `notion-search` for the ID across the
   workspace. Seasonal series live elsewhere; NKFD071's script is the page
   `R12B6 Adaptation`, not an Evergreen row. NKEOFY005 is `Worth it ? (NKFD046)` in the Holiday Brief
   Database's `EOFY` data source; search by the ID, which is in its batch name.
4. **Still nothing:** stop for that ID and ask Mark for the brief or the script.
   **Never rebuild a script from memory or from the ad name.**

Read and keep: `Product`, `Avatar`, `Offer`, `Landing Page`, `Content`, `Editor`,
`Strategist`, `Test Results`, `Delivery Link`; the persona callout; the Creative
Brief Instruction; and the full HOOK and BODY tables, Visual, Copy and Note
columns.

**The source page is read-only.** Never write to it: no property, no comment, no
body edit. This applies to every strategist's page, Callum's included. Reading a
page Mark named is fine; touching it is not.

### 2.2 The cut, from Frame.io

Account `b0bc19f9-4a80-4ae4-9768-4b151edb5a40`, project
`b37ff928-5b11-4860-8204-f102af43f3ec`. In order:

1. **`Delivery Link`** on the source page, when it is filled in (NK284 and NK272
   have one; NK184, NK222 and NK133 do not).
2. **`search_assets`**, engine `lexical`, query = the ID, scoped to the project.
   **Keep only results whose name's first `_` segment equals the ID exactly, as a
   whole segment.** The search also returns other creatives that only mention
   it: `NK485_VID_Why NK184_…` and `NK405_VID_What if  CTA  Feather NK184_…` are
   NK485 and NK405, not NK184. Prefer a **folder named exactly the ID** (NK184
   has one); inside it, one version stack per hook. Take each stack's newest
   version. **The stacks' own names are the key, not the folder's name:**
   NK222's stacks sit in Hammad's folder `NK 222` (with a space), while a
   separate folder named `NK222` is not readable from this account. Use the
   folder that holds the matching stacks.
3. **The clip links in the source brief's Visual column.** These are the footage
   library Iteration 1 is built from.

Record the folder URL and one view URL per hook.

**No cut found → stop both types for that ID and report it.** Iteration 1 needs
the footage, and Iteration 2 needs the VO track and needs to know what it must
not look like.

### 2.3 Which words are "the script"

The source brief's HOOK and BODY copy. Delivered cuts can drift from the brief
(editors trim lines). If this session can reach the media host and transcribe
the cut (the QA play's `creative-qa/setup-qa-tools.sh`, branch
`claude/bold-carson-13rfs2`, installs `faster-whisper`; exit `3` means the host is
blocked), compare and use the delivered wording where it differs, because
Iteration 2 reuses that exact audio. If it cannot, use the brief's copy and say
in the report that the script was not checked against the cut. Either way, this
does not block the run.

**Always look at the scrub sheet.** `get_version_stack` returns a
`scrub_sheet_url` for the head version: 100 frames on a 10×10 WebP from the media
host. Download it, crop it into halves and look. It does two jobs no other source
does:

- **A partial script check.** Source cuts carry burned-in captions, so the frames
  can be read against the brief line by line, even when audio transcription is
  blocked (on 2026-11-11 the model hosts were).
- **The source's real look**, which the Iteration 2 gate (§4.2) and Iteration 1's
  "line fits the clip" rule (§3.3) both depend on. NK222's Visual column says
  "Montage clip of loki"; its scrub sheet shows a bearded creator in a kitchen,
  a blue sky and an onion. It also showed the Blackout clip already had the
  opener in the handle, so only the words were wrong.

---

## 3. Iteration 1 (same footage, new script)

1. **The footage is locked.** Copy every Visual cell from the source, hook rows
   included, verbatim: same rows, same order, same Frame.io links. The editor
   rebuilds from the **source project and raw clips, not the exported cut**,
   because source exports carry the old script burned in as captions (NK284's
   own hook note says "cover the existing text from visual").
   **If the source brief's Visual column is empty** (NK326's is), write each
   row as its span in the winning export plus a one-line list of the clips in
   it, read off the scrub sheet (100 frames, so one frame is the duration / 100),
   and send the editor to their own project for the clips themselves.
2. **Footage swaps are allowed only for these,** each named in that row's Note
   as `Changed: <what> → <replacement>`:
   - a clip with old copy, an old offer or a price burned into the picture that
     cannot be covered;
   - a clip that breaks a standing visual rule: a price visible on a PDP, a
     second NorthernKnife knife before the offer beat, bread.

   Replace it with the nearest equivalent from the creative bank. Nothing else
   moves.
3. **Every line fits its clip.** What a row says must be true of what is on
   screen in that row. A phone-call clip carries a phone-call line, not a forge
   line. Write the line for the clip, never the clip for the line.
4. **Length budget.** Each row's new copy stays within **±20% of the source row's
   word count**, and the whole script within **±10%** of the source. The footage
   is fixed, so a longer script needs clips that do not exist.
5. **Every word is new.** Run the originality gate (process doc §F) against the
   source script, hooks included: **6 or more consecutive shared words fails.**
   This is the gate's commonest failure mode, reusing our own copy. House
   language is exempt: the proof stack, `Buy 2, get 2 free`,
   `4 knives for the price of 2`, `Link's below`, and full product names.
6. **Hooks:** the same number of rows as the source, each written over its own
   source hook clip. The second sentence turns against the first (§C.2).
7. **The angle may change** when the footage supports it. Record the new angle in
   the name (§6). Product and persona do not change.
8. **All copy rules apply in full,** because this is new copy: process doc §C,
   §E and §F, plus the 2026-11 updates in §4.3. The offer line sits on the
   source's offer clip, which places it where the winner had it, said as
   `BUY 2 GET 2 FREE`. **If that is outside the 60–80% window, leave it there**
   (the footage is locked, and the placement is part of what won) and say so in
   the report. NK222 resolves its offer at about 53%; NK306 does at 58%.

---

## 4. Iteration 2 (same script, new visuals)

### 4.1 The script is locked

- Every hook row and every body row is copied **word for word** from the source
  (§2.3), in the same order. Keep all of the source's hook rows.
- **Reuse the source's VO track and music bed.** The editor pulls the VO from the
  source project or the ElevenLabs history. If neither has it, regenerate with
  the same voice and settings, and say so in the report: a different read
  changes the test.
- The only words that may change are the fix list in §4.3. Register, offer
  phrasing, numerals versus words, line length and hook mechanics **stay exactly
  as the winner had them.** The script is the control; tidying it ruins the
  test.

### 4.2 The visual difference gate

The point of Iteration 2 is a cut that a viewer, and Meta, sees as a different ad.
Meta groups ads that look alike and lets them compete for the same delivery, so
an Iteration 2 that resembles its source tests nothing. Every row and the whole cut
must pass this gate.

**Per row.** Compare the new visual against the source row (its Visual cell, and
the delivered cut):

1. **No source clip, in any form.** No Frame.io link from the source's Visual
   column or from the source cut. A mirrored, re-graded, re-cropped or
   speed-changed source clip **is** the source clip.
2. **Different on at least 3 of these 4:**

   | Axis | Means |
   |---|---|
   | Setting | Where it is: kitchen, grill, forge, workbench, outdoors, studio, dark backdrop |
   | Subject | Who or what is on screen besides the knife: talent, hands, objects, food |
   | Framing | Shot type and camera: macro, wide, top-down, handheld POV, locked-off, split-screen |
   | Action | What happens: cutting, unboxing, unsheathing, handing over, a reaction, a reveal |

   The product being the same knife is not similarity. It has to be.

**Whole cut.**

3. **The format device changes.** Name the source's dominant look in one phrase
   (`UGC phone-call b-roll with reverse clips`, `cinematic slow-motion product`,
   `split-screen dialogue`, `green screen`) and choose a different one. Write both
   into the red callout: `Source look: … This cut: …`.
4. **Hook first frames.** Every hook row opens on a frame unlike every source
   hook frame, different in both setting and framing, and no two hook rows
   share a visual (§C.2). When Mark names the winning hook (`H3`), that row gets
   the strongest, most different opening.
5. **Change the treatment as well:** lighting and grade. A cut with all-new clips
   in the same grade still reads as the same ad.

**Standing visual rules still hold:** hero knife alone until the offer beat
(§C.5.1); no bread; no named cut of meat; no price on a PDP in frame; product
shown correctly (the Blackout opener is in the handle); an AI VO cut has nobody
speaking to camera (`Face-Talking` is never valid).

**A ready-made different look:** the creative bank's `KF - <product> - Slow 50`
folders (Feather, Viking Knife, Blackout Edition, Reaper, Berserker, BJORN
Utility) are locked-off 4K slow-motion product films in forest and dusk light,
with no hands and no faces. Most winners are handheld daylight UGC, so these
pass the gate easily. Still check them against the source's settings: one KF
Feather set plants the knife in a tree stump, and NK222 already has a stump.

**Same script, another cut.** Some winners share a script with another winner:
NK326 is Naveed's editor-trial cut of NK184's script, word for word. Their
Iteration 2s then carry the same locked words, so each instruction block names the
other (NK848 ↔ NK861) and tells the editor to use different clips from that cut too.

**Where the new footage comes from: real footage only. Never instruct generating on
Higgsfield** (Mark, 2026-11-12: far too expensive). `Broll Clip…` from the creative
bank (the `0- UGC 2026` folder,
`https://next.frame.io/project/b37ff928-5b11-4860-8204-f102af43f3ec/f3bad957-341b-42a0-bb18-1c2423325fce`)
or `Clip of…` from Envato or YouTube.

**Iteration 2 pages carry no shot list.** The Visual column stays empty. The
instruction block tells the editor to cut the same script over different footage,
with no clip from the source in any form; names the source look so they can pick
something unlike it; and says `Never generate on Higgsfield` in the Do-not line.
The per-row gate above is the editor's yardstick, not a table this play fills in.
NK848 and NK861 were rewritten this way on 2026-11-12, and NK844's three
Higgsfield rows became `Clip of` / `Broll Clip`.

### 4.3 The fix list: the only edits allowed to a locked line

Winning scripts predate some current rules, and Iteration 2 must not re-ship a
known factual error. **Change only these, and only the offending words.** Mark
each in that row's Note as
`Changed: "<old>" → "<new>". Re-record this line only, same voice.`

| Locked line contains | Becomes | Source of the rule |
|---|---|---|
| Feather pattern described by technique: "etched", "hand-etched", "engraved", "hand-finished" | Name the pattern, not how it got there ("the feather running tip to handle") | Product catalog; Andy's rule block |
| "Japanese" or "Japan", in any use | Cut the reference | Product catalog; Andy's rule block |
| Santoku bolster as anything but brass ("copper") | "brass" | Product catalog |
| Santoku handle named as a wood species ("rosewood", "ebony") | "hand-carved wooden handle", no species | Catalog; editor-assignment log 2026-11-10 |
| Blackout bottle opener "in the blade" or "spine" | "in the handle" | Product catalog §E. **NK284's lineup has this error.** |
| Tiger Cleaver called full tang, or given a dragon | Cut the claim | Product catalog; Andy's rule block |
| Tiger Cleaver described as "tiger-striped" or "stripes" | The blade carries a tiger image: "a tiger across the face" | NK827 accuracy guard ("No dragon, no stripes") |
| A price figure in any currency | "for what it costs" form | Process doc §C.3.2 |
| "Free returns" | Cut it from the proof stack | Andy's rule block, 2026-11-09 |
| "100,000 customers" or "147,000 customers" | "150,000 customers" | Strategist, 2026-12-14: *"150,000 is current"* (147,000 was settled 2026-11-09, editor-assignment log) |
| On a Rolling Sharpener iteration: "147,000" or "150,000 customers" | "over 100,000 customers" | Strategist, 2026-12-14: *"keep the 100,000 for sharpener"* (first ruled 2026-12-02) |
| Profanity with no bleep instruction | Keep the word, add `Bleep it, censor it on screen` in the Note | Editor-assignment log, NK779 and NK810 |

**Flag, do not change:** an offer other than B2G2 in the locked copy (in an
event version the deal line is re-recorded anyway, so §8.3 applies), any claim you
cannot verify, and anything else that reads wrong. These go in the report for
Mark to decide.

The same list applies to Iteration 1, where it is simply part of writing new
copy.

---

## 5. Editor: the source's editor, for both

**Both iterations go to the editor who cut the source** (Mark, 2026-11-11). They
hold the project, the raw clips and the VO stems, and they know the cut. This
deliberately overrides the "one concept, one editor" spread in process doc
§D.1.1, which is for net-new trios, not iterations.

Where the editor comes from, in order:

1. The source page's `Editor` property (NK184 → Hammad, NK284 → Hasnain).
2. If that is blank, the editor segment of the delivered file names on Frame.io:
   the field right after the strategist
   (`…_B2G2_Iteration_Andy_Hammad_PDP_072026` → Hammad).
3. **No clear single name, the name is `Huzaifa`, or the editor is not on the
   active roster → stop for that ID and ask Mark.** Never substitute someone.

Active roster as of 2026-11-11: Umar, Hammad, Onyeka, Hasnain, Anas, Naveed,
Renniel, Waheed, Fahad. Never Huzaifa. Runtime caps (Hammad 90 seconds, Onyeka
72 seconds) do not come into it: both cuts track the source's length, which that
editor already cut.

Then `Status` = `Ready for visuals`. That status is the human gate: nothing
reaches an editor until Mark or Andy moves the page to `Ready to edit` and the
editor-assignment play posts it. **This play never messages an editor.**

---

## 6. Naming

Build every name with the `nk-ad-naming` skill: `SKILL.md` and `vocab-video.json`
under `.claude/skills/nk-ad-naming/` on branch `claude/vibrant-hopper-xg9l5l`.
Every field it lists, in its order, from its vocabulary. For an iteration:

| Field | Value |
|---|---|
| `category` | `Ite` |
| `strategist` | `Mark`, always |
| `source` | `Src-None` (iterations never carry the source ID in the name) |
| `iteration` | `Ite-Script` for Iteration 1, `Ite-Reskin` for Iteration 2. These are vocabulary values and stay as they are; the concept is where `Iteration 1` and `Iteration 2` appear |
| `concept` | A short form of the Concept Name ending in `Iteration 1` or `Iteration 2`, at most 30 characters, **and short enough that every file name plus `.mp4` is at most 255 characters** (Frame.io's cap, which the QA play hit on NK604 and NK580). Andy shortens the same way (`Better Call` for "Better Call Black Friday (NKFD071)"). NK843 is `Lunatic Iteration 1`. |
| `type`, `product`, `avatar`, `offer`, `lp` | The source's values, in vocabulary spelling |
| `market` | The market it won (`US Winner` → `Mkt-US`); more than one, or none → `Mkt-All`. Mark can override |
| `event` | `Evergreen` unless Mark names one; then its vocabulary value (`Black Friday`) and §8.3 |
| `hook`, `body` | `H1` to `Hn`, one per hook row; body `A` |
| `date` | Today, `MM.DD.YY` |
| `length` | `Len-TBD` |
| Judgement fields | **Iteration 1:** judge them from the new script; they may change. **Iteration 2:** take them from the source's name (the script has not changed), except `face`, which follows the new visuals. A source older than NK557 has no judgement fields; judge those from its script. |

**`Ite-Script` is a new vocabulary value.** The convention had no value for "same
footage, new script": `Ite-Hook` keeps the body, `Ite-Body` keeps the hook, and
`Ite-Voice` keeps the words. It still has to be added to the `iteration` values
in `vocab-video.json` on `claude/vibrant-hopper-xg9l5l`, with the rule
`Script = same footage, new script`. Until then, a naming check against that
file reports `Ite-Script` as unknown. That report is expected.

---

## 7. Dedup

`winner-iterations/iteration-log.md` holds one row per brief this play creates.

Before writing, check both:

1. **The ledger.** Has this play already iterated this source ID? If so, and the
   command did not say `again` or `round 2`, **skip the ID and tell Mark**, with
   links to the existing pair.
2. **Notion.** Query Concept Names containing `(<ID>)` and note any iterations
   other people have made of it. These **do not block** the run, because Mark
   chose the winner knowing his pipeline. List them in the report so he sees
   them.

---

## 8. The page

### 8.1 Properties

| Property | Value |
|---|---|
| `Concept Name` | Per §0 |
| `Creative ID` | The next free `NK###`. Take the highest numeric `NK` code, ignoring `NKFD`, `NKMD` and `NKEOFY`, and **re-query right before each page**, because others add rows during the day. **Query once more after creating:** a page made by someone else in the same minute can take the same number (NK1084, 2026-12-02: theirs landed 37 s before ours). When two pages share an ID, the later one moves to the next free ID, with every name on it rebuilt |
| `Format` | `VID` |
| `Product`, `Avatar`, `Landing Page`, `Content` | The source's values |
| `Offer` | The offer the new script states. Usually the source's value; Iteration 1 uses `B2G2` |
| `Category` | `Iteration` |
| `Iteration` | ✔ checked |
| `Status` | `Ready for visuals` |
| `Strategist` | **`Mark`, always** (Mark, 2026-11-11) |
| `Specialty` | `Generalist` |
| `Date` | Today |
| `Editor` | Per §5 |
| `Test Results`, `Claude WR`, `Delivery Link` | Empty |

Icon 📽️.

### 8.2 Body: follow the live brief template

**Mark, 2026-11-11: every iteration follows the database's default page template**
(`2d64ac62-7aac-808e-8149-d1026291f47c`) block for block. Fetch it before each run,
because it is edited in place. As of 2026-11-11 the order is:

1. **Batch name / Folder name**: a plain two-column table (no header row, column
   widths 121 and 588), then an empty line.
2. `File naming`, then a plain one-column table (width 708) with **one row per
   hook row**, then an empty line. Not fewer rows than hooks: NK702 and NK703
   shipped four hooks with three file rows.
3. `### AD INSPO`, then a **video block** whose source is the winning cut's H1
   view URL on Frame.io, captioned `<ID> <source concept> (<winner tags>), H1 cut`.
   No callout here.
4. **💡 Gray persona callout: the template's whole callout, word for word**, every
   persona in it (SARAH, MIKE, DON - OPPORTUNIST, DON | The Hunter, COLE), as
   Andy's own template pages keep it (NK855). Never trim it to one persona. If the
   persona in play is not in it (JOHN), add its block at the end of the callout
   in the same style (`### JOHN - KNIFE COLLECTOR` in blue and its bullet).
5. `### GENERAL INSTRUCTION`: the template's two bullets.
6. `### GLOSSARY:` exactly as the template words it, including the "Code of
   visual" lines and the Higgsfield folder link.
7. `---`, then `## Creative Brief Instruction`: plain bullets, no callouts. The
   first bullet is the iteration line in bold
   (`ITERATION 1: NEW SCRIPT. THE FOOTAGE IS LOCKED.` or
   `ITERATION 2: SAME SCRIPT. NEW VISUALS.`). Then the winning-cut links (one per
   hook, the folder, a mention of the source page), what is locked and what is
   new, the voice and music, the on-screen text rules, the event rules (§8.3),
   the "Do not" list and the deliverables. Bans as flat lines, no reasoning
   (process doc §D.3.2).
8. The template's 💡 VO callout with the Loom link.
9. **`HOOK`**: three columns, `Visual` | `Copy/ Text Overlay` | `Note`, green
   header. The hook code (`H1`, `H2`…) goes in `Note`.
10. **`BODY`**: **three columns**, `Visual` | `Copy/ Text Overlay` | `Note`, orange
    header. **No `Block` column.** Every beat, the close included: the closing
    row (CTA → proof stack → jab → `Link's below`) is the last BODY row.
11. **`CTA`**: the template's bold label after BODY, **not a table**, filled with
    the end-card offer (`CTA: BLACK FRIDAY · BUY 2 GET 2 FREE`). Then an empty line.
    Nothing else follows. (Mark, 2026-11-12: "always follow how the brief template
    looks". NK843, NK844, NK847, NK848, NK860, NK861 and NK862 to NK864 were
    brought in line that day.)

The red 🚨 banner and the 🎬 reference callout that Andy's own iteration pages
use are **not** in the template, so this play does not add them. Their content
lives in the Creative Brief Instruction bullets.

**Supers** go in the `Copy/ Text Overlay` cell, written
`SUPER: <text><br /><br />VO: <line>`, as Andy does on NK840. The gate checks the
VO part only.

Note-column markers: the first body row carries
`Footage LOCKED from <ID>, clip for clip` (Iteration 1) or
`Script LOCKED from <ID>, word for word. Reuse the VO` (Iteration 2). Every
deviation carries `Changed: …` with the reason in brackets.

### 8.3 Event versions (Black Friday and the rest)

When Mark's command names an event (`Iterate NK222 Black Friday`), both briefs
are written for it:

- **Naming:** the `event` field takes the vocabulary value (`Black Friday`), and
  the Concept Name carries the event:
  `<Short concept> Iteration 1 Black Friday (<ID>) - <Product>`. Andy and Callum
  name theirs the same way (`Better Call Black Friday (NKFD071) - Feather`).
- **Iteration 1** writes the event into the new script: the hooks, the beat
  where the deal lands, and the close. It is new copy, so every gate applies.
- **Iteration 2** keeps the script locked and adds the event **only where the
  script names the deal**: the deal-launch line and the close. Each of those is
  marked `Changed:` and re-recorded. The hooks keep their VO and get an event
  Super (`SUPER: BLACK FRIDAY`) instead.
- **The offer stays B2G2.** Black Friday Super on every offer line:
  `BLACK FRIDAY · BUY 2 GET 2 FREE` (the house form on NK827). No end date, no
  countdown, no extra % off and no "up to 67%" (the figure Andy's batch took from
  a meme; see the editor-assignment log). Real scarcity, such as a few hundred
  per run on the Feather, is fine.
- **Originality:** also run Iteration 1 against any existing event version of
  the same winner (NK827 is Callum's Black Friday NK222).
- **An old offer on the deal line becomes B2G2.** Iteration 2 re-records that
  line for the event anyway, so a locked `Buy 2, Get 1 Free` (NKEOFY005) is said
  as `Buy 2, Get 2 Free` and marked `Changed:`. Mark made the same change to this
  script on NKFD104 and NK121. Burned-in offer text in a locked Iteration 1 clip
  is rebuilt the same way (§3.2).
- **Holiday Sale** (Mark, 2026-11-25) has no value in the naming vocabulary: the
  `event` field takes `Christmas`, and the screen says `HOLIDAY SALE · BUY 2 GET 2 FREE`.
- **A source with no deal line** (offer `NA`, e.g. NK146; Mark, 2026-12-02). Iteration 2 has
  nowhere else to put the event, so the event and B2G2 open the close, ahead of its own
  beats (`It's our Biggest Sale of the Year: buy two, get two free. Full tang. Hand-forged.
  …`). That line is marked `Changed:`, and the offer Super runs from it to the end.
  Iteration 1 lands the deal on the row nearest 60–80%, after the hook's subject is paid off.
- **No old event end cards.** A seasonal CTA card says its season (every card
  in the `EOFY CTA` folder reads End of Financial Year). End on the event Super
  instead.

### 8.4 Product versions (on Mark's command)

Mark, 2026-11-12, on NKEOFY005: when the command names products (and editors),
write **one brief per product and nothing else**: no Iteration 1/2 pair.

- **The script is the winner's, word for word, except** the lines that state a
  product fact (the product's name, steel, handle, signature feature, box) and
  the event lines (§8.3). Each changed line carries `Changed: "<old>" → "<new>"
  (<why>)`. Facts come from the product catalog only: the LOKI's finger loop
  became the Feather's rosewood handle and the Santoku's brass dragon bolster,
  and the Blackout kept its loop and gained the opener in the handle.
- **No visuals.** The Visual column stays empty; the winning cut is the editor's
  guide. The instruction block says so and lists the product-accuracy checks.
- **The VO is generated fresh** with the winner's voice, since product lines
  change.
- **Editors: the ones Mark names, paired in the order given** (Feather → Hammad,
  Blackout → Naveed, Santoku → Hasnain). This overrides §5.
- **Naming:** `iteration` = `Ite-Product`; the concept is the source's short
  concept (`Worth it`); `product` and, where one exists, `lp` follow the new
  product (`6r-Santoku`). Concept Name: `<Short concept> <Event> (<ID>) - <Product>`.
- Persona stays the source's, because the script does.
- The ledger `Type` is `Product`.

---

### 8.5 Creator talking-head winners (Mark, 2026-12-02)

When the winner is a creator speaking to camera (`Voice-Creator-*`, `Face-Talking`, e.g. NK532 Dustin):

- **No Iteration 1.** A new script cannot go over the creator's mouth, and the play does not book reshoots. Write
  Iteration 2 only, and log the skip in the run history.
- **Iteration 2 reuses the creator's own audio, untouched, over all-new real footage with nobody on camera** (no talking
  head, split screen or green screen). Usually hands using the product: `face` = `Face-Hands`; `voice` and `creator` stay
  the source's (`Voice-Creator-M`, `Cre-Dustin`).
- **Nothing is re-recorded**, so an event lives in Supers only; fix-list wording that the creator says goes in the report
  as a flag instead of a `Changed:` line.
- The Copy column follows the delivered captions, and the page says the audio wins where they differ.
- Persona: the template callout plus a block for the source's persona when it is not in the template (DANA).
- An offer stays the source's real offer (NK532: 40% off + 2 free discs, Notion `40% + Free Gifts`).

**Green-screen presenter winners** (NK272; Mark, 2026-12-02: "Iteration 2 only, new presenter"). In these winners, an
AI VO is read by a presenter keyed in over b-roll.
- **Iteration 2 only.** The source's VO track stays, with fix-list and event lines re-recorded as usual.
- **A different presenter**, real footage of a real person, keyed where the source had one and synced to the VO.
- **The green-screen device stays**, because Mark asked for a presenter. The new presenter, the b-roll, the setting and
  the grade carry the difference instead.
- **Naming:** `face` = `Face-Talking`; `creator` = `Cre-Other`.
- **The presenter clip:** the page tells the editor to ask Mark for one if none comes with the brief. Never Higgsfield.

**"Biggest Sale of the Year"** (Mark, 2026-12-02) has no naming-vocabulary value either: the `event` field takes
`Evergreen`, and the Supers say `BIGGEST SALE OF THE YEAR`.

## 9. The run

1. **Parse the command** into IDs, plus an optional winning hook and `again`. No
   ID → ask.
2. **Read:** this file; on `claude/vibrant-hopper-xg9l5l`,
   `brand-pack/05-process/creative-brief-process.md` (§C, §D, §E, §F),
   `brand-pack/01-brand/product-catalog.md`, the persona file for the source's
   avatar, and `.claude/skills/nk-ad-naming/`.
3. **Per ID:** pull the brief (§2.1) and the cut (§2.2). A failure stops that ID
   only. Report it and go to the next.
4. **Dedup** (§7).
5. **Write** both types (§3, §4).
6. **Gates.** All of them pass before a page is created. The mechanical ones
   (Iteration 1 length and originality, Iteration 2 lock) are scripted: put the three
   scripts in a JSON file and run
   `python3 -I winner-iterations/gate_check.py RUN.json` with the brand pack's
   winning briefs and approved-copy file as extra arguments. Exit 0 = pass. The
   rest are judgement and stay manual:
   - Iteration 1: originality (§3.5), length budget (§3.4), every line fits its clip
     (§3.3).
   - Iteration 2: an empty Visual column; an instruction block that bans every
     source clip and Higgsfield and names the source look (§4.2); and no word
     changed outside the fix list (§4.3).
   - Both: product accuracy and the fix list (§4.3), the standing visual rules,
     and the naming self-check from `SKILL.md`.
7. **Creative IDs and editor** (§8.1, §5). The pair takes two consecutive
   numbers, Iteration 1 first.
8. **Create the page** with `notion-create-pages`, parent
   `data_source_id: 2cf4ac62-7aac-81a8-86bf-000b96778943`. **Fetch it back** and
   confirm the properties landed and the HOOK and BODY tables have the right row
   counts. A create that did not land is not a brief.
9. **Ledger:** one row per brief in `winner-iterations/iteration-log.md`. Commit
   and push to `claude/epic-knuth-yzvigf`. If local `git commit` is blocked, write
   through `mcp__github__get_file_contents` (for the sha) and then
   `mcp__github__create_or_update_file`.
10. **Report** (§10).

### Never

- Pick a winner yourself, or run without an ID from Mark.
- Write only one of the two types for a winner.
- Give either iteration to anyone but the source's editor.
- Write to the source page.
- Change the product or the persona.
- Use a source clip in Iteration 2, in any form.
- Change a locked word in Iteration 2 outside the fix list.
- Name a type "Rewrite" or "Reskin", or put any strategist but `Mark` on an iteration.
- Move `Status` past `Ready for visuals`, or message an editor on Slack.
- Invent a script, a Frame.io link, or a page link that a tool did not return.

---

## 10. Report

Per ID:

- **Source:** the Notion page and the Frame.io folder used, any duplicate page,
  and whether the script was checked against the cut (§2.3).
- **Briefs created:** Creative ID, Concept Name, type, editor, Notion link.
- **Fix-list changes**, quoted old → new, and every **flag** for Mark (an offer
  other than B2G2, an unverifiable claim, a VO track that could not be found).
- **Skipped**, and why: already iterated (with a link), no page, no cut, no
  usable editor.
- **Other people's iterations** of the same source found in Notion (§7.2).

If the Notion or Frame.io connector is unavailable, **say so explicitly**. Never
report an empty run as "nothing to do".

---

## Run history

| Date | Command | Briefs | Notes |
|---|---|---|---|
| 2026-11-11 | `Iterate NK222` | NK843 Iteration 1, NK844 Iteration 2, both Hammad | First run. Cut found in Hammad's `NK 222` folder (158 s, Frame.io-tagged Winner). Script checked against the cut's burned-in captions on the scrub sheet; no audio transcript (speech-model hosts blocked). Iteration 1: NK222's story retold by the customer in first person, angle Return → Regret; offer resolves at ~53%, same as NK222. Iteration 2: after-dark KF look; fix list changed B11 (dragon on the Tiger Cleaver), B12 (opener "in the blade") and cut "Free returns" from B13. Shortened the naming concept to fit Frame.io's 255-character cap. Same day, on Mark's instruction: both pages renamed from Rewrite/Reskin to Iteration 1/2 and the strategist changed from Claude to Mark, in the properties and all names. Then, also on Mark's instruction: both rewritten as **Black Friday** versions (§8.3; Iteration 2 re-records B2, B11, B12 and the CTA) and rebuilt on the live brief template's structure (§8.2: video block, 3-column tables, CTA section, template persona and glossary). Callum's NK827 surfaced a second Tiger Cleaver error, "tiger-striped", now on the fix list. |
| 2026-11-11 | `Iterate NK184` + "tailored to Black Friday" | NK847 Iteration 1, NK848 Iteration 2, both Hammad | Cut in the `NK184` folder: three 107 s stacks, the 3D one tagged `Performance: Winner` on Frame.io, so H3 was treated as the winning hook. Brief has the VO MP3 attached; Iteration 2 points Hammad at it. Iteration 1 drops the "What if" device for flat statements; gate pass vs NK184, Callum's NK837 (its Black Friday version) and Andy's NK808 hooks. **KF sets were not usable for the Iteration 2 look**: NK184 already uses forest and stump product shots, so the reskin goes night and indoors with Higgsfield product shots checked against the real knife. NK184 closes on "Full tang", so the Iteration 2 lineup leaves out the RAGNAR Tiger Cleaver. Names hit Frame.io's 255 cap with the long tags (Craftsmanship, Str-Comparison, Black Friday), so the file-name concept is just `Iteration 1` / `Iteration 2`. Gate script bug fixed: its numeral map lacked 12. Flags left for Mark: "no two hands hammer the same way", "most viral knife of 2026", "biggest deal of the year", and the close not ending on "Link's below". |
| 2026-11-12 | `Iterate NK326` + "tailored for Black Friday" | NK860 Iteration 1, NK861 Iteration 2, both Naveed | NK326 is Naveed's editor-trial cut of the NK184 script (Andy, no `Test Results` tag; its 2D file is tagged `Performance: Winner` on Frame.io, so H2 is the winning hook). Cut in the `NK326` folder: three 107 s files, 1D/2D/3D; `NK326-DE` is the German version and was left out. The brief's Visual column is empty, so Iteration 1 lists each row's span in the 2D export from the scrub sheet (spec §3.1 now says so). Captions match the brief except "And hardened to steel", "Same stamp steel" and no "Click the link" caption; the brief's wording was kept. Iteration 1 gated against NK326, my NK847, Callum's NK837, Andy's NK808 and NK809 hooks, the approved copy and winning briefs; the gate now exempts the whole proof stack as one run, which NK847 tripped. "Bold Claim" pushed the H1 file name to 257 characters, so H1 became a Warning hook. Iteration 2 has the same locked words and changes as NK848, so its look is a white studio, unlike both NK326 and NK848 (spec §4.2 now covers shared scripts). Same flags as NK184 for the locked lines. |
| 2026-11-12 | `Iterate NKEOFY005` + "tailor it to Black Friday Sale" | NK862 Iteration 1, NK863 Iteration 2, both Hammad | Not in Evergreen Video: the brief is `Worth it ? (NKFD046)` in the Holiday Brief Database (EOFY), found by workspace search; the spec said it had no page, now corrected. Cut in the `NKEOFY005` folder: three files of about 40 s, the 3D one tagged `Performance: Winner`, so H3 is the winning hook; won in AU, so `Mkt-AU`. Persona: the page says SARAH and the old file names say VANCE; the script is a wife buying for him, so SARAH. Captions show the delivered hooks differ from the brief ("knife" not "blade" in H2, no "that" in H3); Iteration 2 locks the delivered wording. Voice is female (median pitch about 240 Hz, measured from the cut). The script's offer is Buy 2, Get 1 Free: Iteration 2 re-records it as Buy 2, Get 2 Free for Black Friday (spec §8.3 now says so, after Mark's NKFD104 and NK121), and Iteration 1's burned-in offer text on the last clip is rebuilt. The EOFY end cards all say End of Financial Year, so neither brief uses one. Offer lands at about 87%, outside 60-80%, as in the winner. Flags: "five times sharper than average knives", "pro chefs and pitmasters use these knives", and "stays that way, thanks to a full tang" (the tang does not keep an edge) stay in the locked script. |
| 2026-11-12 | NKEOFY005 again: "make it for Feather, Blackout and Santoku, no more LOKI", editors Hammad, Naveed, Hasnain; "only 1 iteration": the same script tweaked for the product, tailored for Black Friday, no visuals | NK862 Feather (Hammad), NK863 Blackout (Naveed), NK864 Santoku (Hasnain) | Replaces the LOKI pair: NK862 and NK863 were rewritten in place, not deleted, and NK864 is new. Spec §8.4 written from this. Changed lines per product: B1 (names it), B2 (blade), B3 (handle or loop), the Blackout's B5 (magnetic lid), plus H1 and B6 for Black Friday and H2's "last" → "lasts". Santoku moves to `6 Reasons - Santoku`. Notion's query allowance ran out mid-run; NK864 was checked free by workspace search. Then, on Mark's word, B3's "your favorite lipstick" became "your Apple Watch" on all three, with a note to swap the inspo's lipstick shot. |
| 2026-11-12 | "On NK848 and NK861 never ever instruct to generate visual on Higgsfield" | NK848, NK861, NK844 edited | Higgsfield costs too much. NK848 and NK861: every Visual cell emptied; the instruction block now says to cut the same script over different real footage (creative bank or Envato), no inspo clip in any form, names the source look for reference and the other same-script Iteration 2 to avoid, and the Do-not line says "Never generate on Higgsfield". NK844 (not named, same rule): its three Higgsfield rows became `Clip of` / `Broll Clip` and its Do-not line gained the same ban. Spec §4.2 and §9 updated. The template glossary's Higgsfield line stays: it is the template's own text. |
| 2026-11-25 | `Iterate NK729` + "theme it for Holiday Sale", then "Skip that, recreate the NK759" (Holiday Sale, on Mark's answer); IDs NK1016 and NK1017 on Mark's word | NK1016 Iteration 1, NK1017 Iteration 2, both Umar | NK729 was dropped before any page was created. While it ran, someone else's page "Worst Black Friday Decision - Wife (NK729)" appeared as NK1017 and then left the database. NK759 is Callum's female-whisper version of the NK222/NK407 Return Lunatic story, with no test result. Cut in the `NK759` folder: three files of about 150 s, none tagged Winner, so H1 is the reference. The brief's Visual column says "As NK407", so Iteration 1 keeps each cell and adds its span in the H1 export, read off the scrub sheet. Iteration 1 was gated against NK759, NK222, NK407, NK754, NK578, NK827 to NK829, NK843, NK978, NK1015 and the brand pack; the gate caught two lines echoing NK843. Concept `Lunatic Iteration 1/2` to fit the 255 cap. The naming vocabulary has no Holiday Sale, so the event is `Christmas` (§8.3 now says so). Iteration 2 changes only B2 and B13; NK754 has the same script, so its instruction names it. Flags: "Three months to make, one blacksmith per blade", "Last time, it sold out in two weeks", the Tiger Cleaver's "rosewood handle" (not in the catalog), "a bottle opener built into the knife" (it is in the handle). Callum's NK978 is already a Holiday Sale version of NK759, and NK1015 an "ends at midnight" one. |
| 2026-11-25 | "Next in line for iteration: NK651, NK401, NK578", all Holiday Sale (Mark's answer) | NK651: NK1020 Iteration 1, NK1021 Iteration 2, both Umar | NK651 is Andy's Return Feather Dummy (NK222 story, dry male narrator, five hooks with stacked openings on H1, H3 and H5), no test result, five ~167 s files with none tagged Winner. Body Visual cells were empty, so Iteration 1 gives each row's span in the H1 export. NK1019 was taken by someone else's page mid-run, so the pair moved to NK1020/NK1021. Iteration 1 was gated against the NK222 family, Andy's NK959/NK970/NK971 Santa versions, NK1014, NK1016 and the brand pack; NK970 and NK971 caught four near-copies. Iteration 2 fix list: B11 "tiger-striped" → "a tiger across the face", B14 "a hundred thousand customers" → 147,000, "Free returns" cut; Holiday Sale on B2 and B14. Flags: "Over five thousand five-star reviews", "the last batch was gone in two weeks", the Tiger Cleaver's "rosewood and copper handle", "not drop-shipped from a warehouse". Pages created and verified by a sub-agent from the built files. |
| 2026-11-25 | Same queue: NK578, Holiday Sale | NK1024 Iteration 1, NK1025 Iteration 2, both Naveed | NK578 is Callum's male-whisper cut of the NK222 script, nearly word for word; three ~166 s files, H1 tagged Winner on Frame.io. The brief's Visual column links the NK222 clips; Iteration 1 keeps each cell and adds its span in the H1 export. Iteration 1 is the fourth retelling of this story today, gated against the NK222 family, NK978/NK979, NK1016 and my NK651 and NK401 scripts; a short B13 was lengthened to fit the ±20% budget. Iteration 2 changes only B2 and B13 (Holiday Sale); its instruction names NK222, NK407 and NK844, which carry nearly the same words. Flags: "Three months in the workshop, one blacksmith per blade", "sold out inside two weeks last drop", the Tiger Cleaver's "rosewood handle", "a bottle opener built into the knife", and "Link's below" not being the last line. Notion's query allowance ran out mid-run; the creating sub-agent confirmed the IDs free from the database's All Concept view, sorted by Creative ID. |
| 2026-11-25 | Same queue: NK401, Holiday Sale | NK1022 Iteration 1, NK1023 Iteration 2, both Anas | NK401 "Your Lucky Day" is a pre-NK557 brief (old naming, strategist Claude, VANCE, offer-led): three ~61 s cuts, one per market (1D AU, 2D US, 3D UK), and 1D is tagged Winner on Frame.io. Judgement fields were judged from the script: Value Offer, Doubt, Str-Offer-First, Off-First, Face-Broll. The template callout has no VANCE, so a VANCE block is appended, as JOHN is (§8.2). Hooks are two voices; the page writes them as CUSTOMER VOICE / VO. File names hit 264 characters with the concept `Lucky Day Iteration 1`, so the concept is just `Iteration 1/2`. Iteration 2 needed no fix-list changes; Holiday Sale goes on the deal-launch line (B1) and the close (B10). Flags: the source brief's B7 visual says "RAGNAR Butcher" while the VO names the Tiger Cleaver (the cut shows the Tiger Cleaver), and "hand-forged from high-carbon steel" is said of all four knives. Notion auto-links the plain word "Frame.io" in the instruction bullets (NK1022 to NK1025); harmless, and it re-links if removed by the API. |
| 2026-12-01 | "Next in line for iteration NK168 and NK284", Holiday Sale (Mark's answer) | NK168: NK1079 Iteration 1, NK1080 Iteration 2, both Hammad | Frame.io had to be re-authorised first; the briefs were pulled while it was down. NK168 "Return Box" (Andy, LOKI Blackout, MIKE, pre-NK557 naming, no Delivery Link): the cut was found by Frame.io search, three ~113 s version stacks, 2D tagged Winner, so the video block and spans use 2D. Judgement fields judged from the script (Return, Story/Contrarian/Joke, Off-First, Face-Broll). Iteration 1 gated against the NK168 family (NK299, NK313, NK778 to NK780, NK810, NK272) and every Return-story iteration from 2026-11-25; "the RAGNAR Tiger Cleaver, ten inches" recurs across the family and had to go. Iteration 2 fix list: B9 "100,000 customers" → 147,000 and "Free returns" cut; Holiday Sale on B2 and B8. Flags: the Feather "sculpted … went viral this year", the Blackout's "matte black finish that doesn't reflect light". Concept `Iteration 1/2` to fit the 255 cap. |
| 2026-12-01 | Same command: NK284, Holiday Sale | NK1081 Iteration 1, NK1082 Iteration 2, both Hasnain | NK284 "Big Brain Return His Knife - Santoku" (Andy, JOHN, UK + AU Winner, pre-NK557 naming). A second page carries the same ID ("… Santoku (1)", a copy); the original was used and neither was touched. Cut in its Delivery Link folder: five ~181 s files 1B to 5B, 3B tagged Winner, so the video block and spans use 3B and H3 is the winning hook. Persona callout: template plus the JOHN block. Iteration 1 drops the source's insult hooks (big brain, muppet, drongo) for a calmer collector story and keeps the Santoku facts to the catalog (Norse engravings, brass dragon bolster, hand-carved handle). Iteration 1's B11 note tells Hasnain to swap the Blackout clip if it shows the opener in the blade (the NK284 caption said so). Iteration 2 fix list: B11 "a bottle opener notched right into the blade" → "built right into the handle" (the error §4.3 names), "Free returns" cut; Holiday Sale on B4 and B13. Flags: "the BJORN sold out in three days last time we restocked", the Tiger Cleaver's "textured brass bolster" and "brass pommel", the Feather "holds its edge for months", "before the deal runs out". Others' iterations: NK391 (Mark, Pending, a different Santoku showpiece script) and NK896 (Sharpener). All four pages first went out with the old hard-coded Date 2026-11-25; corrected to 2026-12-01 in Notion, and the builder now takes the Date from the run date. |
| 2026-12-02 | "Next in line for iteration: NK532", "Biggest Sale Of the Year"; then, on Mark's answers: skip Iteration 1, Dustin's audio over new b-roll, event field Evergreen, offer 40% off + 2 free discs | NK1084 Iteration 2 only, Hammad | NK532 is Mark's Rolling Knife Sharpener UGC with Dustin talking to camera (DANA, 40% + Free Gifts, no test result). Three ~82 s cuts in the Delivery Link folder, none tagged Winner. Andy's NK807 already carries the same words as an AI-VO mashup; the instruction names it as a cut to avoid. The Copy column follows the delivered captions, which differ slightly from the brief ("to a razor sharp", "And I bought it", "But let's see", "She didn't ask me to either"); the brief's "Ran the same knife through all four… Watch." and "I checked." are not in the captions, and the offer caption reads "it's not even easier", most likely a typo for "now even easier". Nothing is re-recorded, so the event is Supers only and spec 8.5 now covers creator talking-head winners. The H1 file name hit 256 characters with `Cre-Dustin`, so the concept is written `Iteration2`. Persona callout: template plus Andy's DANA block from NK807. Flags: "lab-grown diamonds… bonded to the surface", "under five minutes" and the disc grit numbers are unverified (no sharpener catalog in the brand pack). Notion's query allowance ran out again; the creating sub-agent confirmed NK1084 free by search and the Ready for visuals view. |
| 2026-12-02 | "Next in line for iteration: NK146,NK272,NK"; on Mark's answers: just NK146 and NK272, Biggest Sale of the Year, NK272 "Iteration 2 only, new presenter" | NK146: NK1092 Iteration 1, NK1093 Iteration 2, both Hammad | NK146 "What if \| feather Knife" (Andy, Feather, JOHN, offer NA, July 2026, no test result, no Delivery Link). Cut found by Frame.io search in its folder: three 61 s cuts 1D/2D/3D, one hook line over three hook clips, none tagged Winner, so the video block and spans use 1D. Body read off the 1D captions; it matches the brief. Iteration 1 drops the "What if" frame; gated against NK184's source, NK847, NK860, NK837 and NK809 hooks, the Return-story refs and the brand pack. The Notion search showed a large What if family (NK184, NK326, NK404, NK405, NK411, NK431, NK432, NK494, NK502, NK517, NK654, NK782, NK808, NK809, NK837 to NK839, NK907 to NK909 and more); the page names the cuts of this script as clips to avoid. Iteration 2: no deal line, so the event and B2G2 open the close (now in §8.3). Flags in the locked script: "the most viral knife of 2026", "holds an edge through months of real use", "no two are ever exactly the same" (the pattern is laser-applied). |
| 2026-12-02 | Same command: NK272, Iteration 2 only, new presenter | NK1094 Iteration 2 only, Hammad | NK272 "NK168 - Green Screen" (Andy, LOKI Blackout, MIKE, AU Winner): NK168's script read by a green-screen presenter over b-roll. Eight ~86 s cuts 1B to 8B in the Delivery Link folder, 3B tagged Winner. The brief lists the NK168 H1 line on every hook, but the cuts run H1 on 1B and 4B to 8B, H2 on 2B and H3 on 3B; the page keeps the three distinct lines, H3 the winner. New spec block on green-screen presenter winners (§8.5). Concept `Iteration 2` fits at exactly 255 characters with type `AI-VO` (the source's Content); `Green-Screen` would not. NK1080 (same body) was not given the cross-reference: it is already Assigned to Editor. Same run: the NK532 page (NK1084) shared its ID with another strategist's Santoku page created 37 s earlier, so it moved to NK1095, names rebuilt; its Status was already In progress, so whoever has it needs the new ID. |

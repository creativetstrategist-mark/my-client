# Sharpener iterations: a knife winner's messaging, on the Rolling Knife Sharpener

Authoritative spec for turning one of our **winning knife ads** into a brief for
the **Rolling Knife Sharpener**: same messaging, product swapped. Each brief is
created in the Notion **Evergreen Video** database with its Visual column filled
from Mark's sharpener b-roll library. Read this before running or changing the play.

**This play runs on demand, not as an automation.** There is no Routine and no schedule. Mark names
the winner in a session. The play never picks a winner itself.

This is the play Andy has been running by hand since October (NK689 to NK1057:
`What if | Sharpener (NK184)`, `Big Brain Return | Sharpener (NK284)`,
`One Gift Every Man Wants (NK736) - Sharpener`, and about 20 more). The
conventions below are taken from those pages, with Mark's rules from the winner-iterations play
(`winner-iterations/iteration-process.md`, branch `claude/epic-knuth-yzvigf`)
where the two differ.

---

## 0. What one run makes

| | |
|---|---|
| **In** | A winning knife ad Mark names (`Sharpener NK284`) |
| **Out** | **One** brief per winner, in Evergreen Video, for the Rolling Knife Sharpener |
| **Stays the winner's** | The messaging: the angle, the hook mechanics, the beats and their order, the story, the register and the voice treatment, and where the offer lands |
| **Changes** | Every product fact (now true of the sharpener), the offer (the sharpener's own), the persona (§4.4), every visual (sharpener library clips) |
| **Offer** | **40% off + 2 polishing discs free** (the #6000 ceramic and #10000 jade), the main offer on every brief (Mark, 2026-12-02). Nothing else is offered |
| **Season** | **Evergreen, always.** No event versions: no Black Friday, Christmas or any other sale event (Mark, 2026-12-02: "No more black friday so we'll focus on evergreen ad") |
| **Words** | Keep the winner's own words wherever they are still true of the sharpener. Change only what the product forces |
| **Visual column** | Filled, row by row, from **Knife Sharpener B-roll** in Mark Broll Selection (§5) |
| **Status** | `Ready for visuals`. Mark or Andy moves it on; this play never messages an editor |

This is not Iteration 1 or Iteration 2. Those keep the product and lock the
footage or the script. Here the product changes, so neither the footage nor the
script can stay locked. The test isolates whether **the winning message** sells
a second product.

---

## 1. The command

| Mark says | Run does |
|---|---|
| `Sharpener NK284` | One sharpener brief from NK284 |
| `Sharpener NK284, NK222` | One per ID |
| `Sharpener NK284 Waheed` | Same, with that editor. An editor name after an ID applies to that ID. **Every brief needs an editor from Mark** (§7.1) |
| `Sharpener NK284 H3` | Treat hook 3 as the winning hook: it becomes H1 and gets the strongest opening clip |
| A pasted script + "make a sharpener version" | Use the pasted script as the source (§2.3) |

- **No ID and no script → stop and ask.** Never choose a winner.
- **No editor named → ask Mark before writing anything to Notion** (Mark,
  2026-12-02: "Always ask"). Ask once per run, covering every ID that lacks
  one. Never default to anyone.
- **Evergreen only.** A command that names an event (`Black Friday`,
  `Christmas`…) contradicts the standing ruling: ask Mark before writing. There
  are no event versions. A winner that won as an event ad is still a valid
  source: it becomes an evergreen brief (§4.6).
- **Any knife product is a valid source**, any persona, any strategist's page.
  A sharpener winner (NK532, NK531…) is not: that is an ordinary iteration, so
  point Mark to the winner-iterations play.

---

## 2. Pull the source

### 2.1 The brief, from Notion

1. Evergreen Video, `collection://2cf4ac62-7aac-81a8-86bf-000b96778943`:
   SQL `WHERE "Creative ID" = ?` with the ID bound.
2. **If Notion refuses SQL** (the workspace's shared query allowance runs out:
   it did on 2026-12-02), `notion-search` the ID with
   `data_source_url` set to that data source, fetch the candidates and keep the
   one whose `Creative ID` equals the ID exactly. The search is fuzzy, so never trust its top hit. Last resort: page
   the **All Concept** view `view://2cf4ac62-7aac-8153-a087-000cebf17200`
   (`mode: "view"`, `page_size: 100`, follow `next_cursor`).
3. Not in Evergreen Video → `notion-search` the whole workspace (seasonal pages
   live in other databases). Still nothing → stop that ID and ask Mark. **Never
   rebuild a script from memory or from the ad name.**
4. More than one page with the ID → the earliest with filled HOOK and BODY
   tables; name the duplicate in the report.

Keep: `Concept Name`, `Product`, `Avatar`, `Offer`, `Content`, `Editor`,
`Test Results`, `Delivery Link`, the persona callout, the Creative Brief
Instruction (voice, music, Supers, two-voice or voice-note devices), and the full
HOOK and BODY tables.

**The source page is read-only.** No property, comment or body edit, ever, on
anyone's page. Callum's pages may be read when Mark names them; nothing is
written to them.

### 2.2 The cut, from Frame.io

Used for **AD INSPO and pace only**; none of its footage goes into the new cut.
Take the H1 view URL the same way as winner-iterations §2.2: the page's
`Delivery Link`, else `search_assets` in project
`b37ff928-5b11-4860-8204-f102af43f3ec` keeping only names whose first `_`
segment equals the ID. Look at the scrub sheet when you can: it shows the
on-screen devices (Supers, voice notes, split screens, text effects) the editor
must reproduce.

**No cut found does not stop this play** (the knife footage is not reused). Link
the source page under AD INSPO instead of a video block and say so in the report.

### 2.3 A pasted script

If Mark pastes a script instead of an ID, use it as the source exactly as
pasted. Ask for the source's Creative ID only if he has not given it (it goes in
the Concept Name). The AD INSPO links whatever he gave.

### 2.4 Which words are the script

The source brief's HOOK and BODY copy. If the delivered cut visibly differs
(captions on the scrub sheet), follow the cut, because that is what won, and
say so in the report.

---

## 3. Dedup

Before writing, check both:

1. **`sharpener-iterations/sharpener-log.md`.** It lists every sharpener version
   this play made, plus the ones Andy made by hand before it existed.
2. **Notion.** Rolling Knife Sharpener pages whose Concept Name contains the
   source ID: `(<ID>) - Sharpener` or `| Sharpener (<ID>)`.
3. **The source's family.** Look up the source's iterations, its parent, and
   its siblings: the same concept made for other products, with the same
   Concept Name, date and strategist (NK401 Feather, NK402 Santoku and NK403
   Blackout are one "Your Lucky Day"). Search Concept Names containing `(<ID>)`
   and the source's own Concept Name, and check the ID the source's own name
   carries. Also look for a sharpener page that tells the same story without an
   ID in its name (NK264). Winners Mark skipped are listed in the ledger.

**A used concept is skipped without asking** (Mark, 2026-12-02: "Skip it once
already applied"; 2026-12-09: "skip if those concepts are already used"). It is
used when the winner, its parent, its child, a sibling or the same story
already has a sharpener version (NK168 → NK651's NK1096, NK719 → NK300's
NK690, NKFD046 → NKEOFY005's NK1097, NK401 → NK402's NK691). Tell Mark, with
the link to the existing version. Ask Mark only when the overlap is borderline:
a shared label or premise over a different story (NK174 against NK284, which
Mark had written). There is no override keyword: two sharpener versions of one
concept would compete for the same test.

**Mark's tracker.** Mark keeps the winners lined up for this play in
`Knife to Rolling Knife Sharpener iterations`
(`collection://42a4ac62-7aac-81af-b131-000b2207832b`, under Mark Iteration
Log). Its `Iteration status` options are `Not started`, `In progress`,
`Iterated` (a brief was made: `New creative code` is the new NK ID),
`Already Used` (skipped because its story is already on the sharpener:
`New creative code` is the existing version, as NK719 → NK690) and
`Not Applicable` (Mark ruled it out). Update a row only when Mark says so.

---

## 4. Writing the sharpener version

### 4.1 What stays the winner's

- **The beats, in order.** Each source row maps to a sharpener row. A source
  beat can split into two rows or two can merge, but no beat is dropped and
  none is added, except where §4.3 forces a swap.
- **The hooks.** The same number of hook rows as the source (at most 5), each on
  its own source hook's mechanic: a roast stays a roast, a question stays a
  question, and a "this dummy tried to return it" stays exactly that, with the
  sharpener in it. **Keep the hook's own words** and swap only the product
  (NK896's hooks are NK284's word for word, product swapped). A hook whose whole
  premise is a knife-only fact is rewritten on the same mechanic.
- **The story logic.** If the winner is a story (a return, a phone call, a
  customer message), the sharpener story has to work on its own terms. NK896
  rebuilt NK284's "he paid full price, then saw the deal" around the sharpener's
  free discs: he thinks we kept two of his discs, but his box was complete
  because the discs come free only with the deal. Find the sharpener fact that
  makes the same turn happen. Never make up a fact to force one.
- **The register and the voice.** Blunt stays blunt, warm stays warm, insults
  stay pointed at the guy in the story, never the viewer. The same VO setup:
  male or female, rep or customer, two voices, a voice note, a whisper.
- **Where the offer lands.** The deal line sits on the beat where the winner had
  its deal. If that is outside 60 to 80%, leave it there (it is part of what
  won) and say so in the report.

### 4.2 The sharpener facts (the only ones there are)

From the product page, Andy's live sharpener briefs and the creator programme
(`Rolling Knife Sharpener — Creator Programme`, Notion
`4004ac627aac81df90e1fb33860a55b6`). Product page:
`https://northernknife.com/products/rolling-knife-sharpener`.

| Fact | Say it as |
|---|---|
| Name | "the rolling knife sharpener" / "the Rolling Knife Sharpener from Northern Knife" |
| How it works | A wooden roller with sharpening discs, and a **magnetic angle block** that holds your knife at the right angle. Snap the knife on, roll. No technique, no way to get the angle wrong |
| The roller | Solid **Sapele hardwood**, real **lab-grown diamond** on both sides |
| The two diamond sides | **#400** brings a wrecked or dull edge back · **#1000** sharpens it (already razor sharp here) |
| The two free polishing discs | **#6000 ceramic** refines the edge · **#10000 jade** polishes it to a mirror. Separate discs, free in the box with the deal. Other sharpeners stop at 1000 |
| The angle | **"Fifteen degrees for Japanese knives, twenty for Western"**: Andy's line, confirmed correct by Mark on 2026-12-02 (§4.5) |
| Time | About a minute for a touch-up, a few minutes for a full session |
| The method | Roll one side, flip the knife, roll the other; move through the discs; wipe the blade between discs |
| Proof | Lifetime warranty · 30-day money back ("thirty days to try it risk free") · **over 100,000 customers** |
| Offer | **40% off + 2 discs free**: the #6000 ceramic and #10000 jade polishing discs, free in the box. The main offer on every brief (Mark, 2026-12-02: "40% discount + 2 disc free as main offer"). No other offer, no extra % for an occasion, no end date. Notion `40% + Free Gifts` |

Grit numbers and the 15 and 20 degree angles are the **only** numbers the
sharpener copy may use: Andy's live briefs use them throughout, and they are how
the product is sold. Every other spec-sheet rule still holds: no hardness, no
millimetres, no microns, no "edge retention", no "blade geometry".

### 4.3 Translating a knife beat

| The winner says (knife) | The sharpener version says |
|---|---|
| The product's name | "the rolling knife sharpener" |
| Hand-forged, blacksmith, craft, made by hand | How it works: snap on, roll, done. No skill needed, nothing to get wrong |
| Razor sharp, holds its edge | The result on **your own knives**: dull to sharp in minutes, the paper or tomato test, "already razor sharp at the 1000" |
| Steel, handle wood, bolster, design | Sapele roller, lab-grown diamond on both sides |
| The signature feature (bottle opener, feather pattern, dragon bolster) | The two free polishing discs, 6000 ceramic and 10000 jade: the mirror edge other sharpeners never reach |
| A lineup of four knives | The four discs, one beat each: 400 restores, 1000 sharpens, 6000 refines, 10000 polishes |
| Buy 2 Get 2 Free, four for the price of two | 40% off, and the 2 polishing discs (ceramic and jade) free in the box |
| Event framing (Black Friday, Christmas, "biggest sale", a sale deadline) | Dropped (§4.6). The same beat carries the evergreen offer: 40% off, 2 discs free. No date, no countdown, no "this weekend" |
| Gift for him (SARAH) | The one gift he actually uses: every knife in the house sharp (NK1057) |
| Grilling, BBQ, steak by the fire (MIKE) | The kitchen: tomatoes, onions, the paper test. Never grilling or BBQ |
| Collector, heirloom, display (JOHN) | Looking after the knives you already love: they stay sharp for good |
| Scarcity (drops, sold out, restock) | Only the "back in stock" form Andy has shipped (NK268, NK763, NK896), and **flag it** in the report. Never a unit count or a restock cadence |
| Proof stack | Lifetime warranty, thirty days to try it risk free, over 100,000 customers |
| Close: CTA, proof, jab, `Link's below` | The same close, with the sharpener's proof and offer, ending `Link's below` |

### 4.4 Persona

**Mostly DANA** (Mark, 2026-12-02: "SARAH or DANA but mostly DANA").

| Winner's persona | Sharpener persona |
|---|---|
| SARAH, and the winner is a gift story from start to finish | **SARAH - THE WIFE** (NK1055, NK1057) |
| Everything else, and any doubt (MIKE, JOHN, VANCE, STEVE, a SARAH winner that is not a gift story) | **DANA - KNIFE SHARPENER** |

DANA buys for herself to fix a problem, not as a gift and not for the look. She
arrives thinking this is a gimmick, and the ad earns her with the demo, not with
hype. A deal-led VANCE winner keeps its deal-first register for DANA.

### 4.5 Hard rules for every sharpener brief

- **Never name or show a NorthernKnife knife.** The sharpener line never
  references our knives (product catalog). The customer's own knives are the
  subject; the demo knife is a plain kitchen knife (NK1057).
- **No knife-line claims:** hand-forged, forging, blacksmith, full tang,
  high-carbon, Damascus, Viking, Norse, dragon, bolster, rosewood, ebony,
  bottle opener.
- **Never grilling or BBQ.**
- **Never a knife offer:** no B2G2, no "four knives", no "price of two".
  Only the main offer: 40% off + 2 discs free. Never invent another offer.
- **Never a price** (Mark, 2026-12-02: "never mention price on script since we
  market global and prices varies"): no amount in any currency, in figures or
  in words, and no saving in money ("save £37"), in VO, Super, caption or on
  screen. The offer is said as the offer: 40% off, 2 discs free.
- **No promo code, no review count or star rating**, in copy
  or on screen. No "Free returns" (cut from the proof stack, 2026-11-09).
- **"Japanese" only in Andy's angle line.** "Fifteen degrees for Japanese
  knives, twenty for Western" is correct on the sharpener (Mark, 2026-12-02):
  it describes the customer's knives. Never call the sharpener, or anything of
  ours, Japanese. The Santoku ban still holds on knife briefs.
- **Customer count is 100,000** ("over 100,000 customers"; Mark, 2026-12-02,
  confirmed 2026-12-14 when the knives moved to 150,000),
  as on Andy's NK1057 and the creator programme. A source line with the knife
  count (150,000 from 2026-12-14; 147,000 in older winners) says 100,000 on the
  sharpener.
- **Never personalise** (no engraved names or initials).
- **No event words, ever** (Black Friday, Cyber Monday, Christmas, Holiday Sale,
  "biggest sale of the year"…), and no deadline or countdown: every brief is
  Evergreen (Mark, 2026-12-02). NK896 carries "Black Friday" three times; this
  play would not.

### 4.6 Evergreen only: an event winner becomes evergreen

There are no event versions (Mark, 2026-12-02: "No more black friday so we'll
focus on evergreen ad"). A knife winner that won as a Black Friday or holiday ad
is still a valid source. Keep its angle, hook mechanics and beats; take the
event out:

- **An event hook** keeps its mechanic and lands on the evergreen offer instead.
  A deal-announcement hook announces 40% off and the 2 free discs; a "you missed
  it" hook is about the deal, not the date.
- **An event-only line** (the sale is ending, "this weekend", "biggest sale of
  the year") is cut, or becomes the offer beat with no date. Never replace it
  with an invented deadline, countdown or scarcity.
- **The offer Super** is the evergreen one: `40% + FREE DISCS`.
- **Vocabulary** `event` = `Evergreen`; no `Christmas` clips.
- **Report** every line the event forced to change, old → new.

### 4.7 Creator talking-head winners

A creator's own words cannot be reused on a new product. The sharpener version
is AI VO over sharpener b-roll, carrying the creator's messaging (`Content` =
`AI VO`; naming `Voice-AI-M` or `-F`, `Face-Hands` or `Face-Broll`). Say so in
the report.

---

## 5. The Visual column: from Mark's Broll

**Library:** Mark Broll Selection → Roller Sharpener → **Knife Sharpener
B-roll**, data source `collection://41b4ac62-7aac-8174-bb00-000b8860bb45`,
default view `view://41b4ac62-7aac-818b-984d-000cfd29a696`. Each clip has
`Proper Name` (the only description), `Frame.io link`, `Person` and
`Seasonality`. Load it **live every run** with `mode: "view"`, `page_size: 100`,
and follow `next_cursor` until `has_more` is false. It held over 100 clips on
2026-12-02, and the team adds more every few days.

The writing rules are the **clip-match** skill's
(`.claude/skills/clip-match/SKILL.md`, branch `claude/eloquent-keller-2plrdx`,
steps 5 and 6), applied with the sharpener changes below.

**Every Visual cell is filled**, hook and body, unlike clip-match, which only fills empty
cells on someone else's brief. These pages are new, so every cell is ours.

- **1 to 2 library clips per cell:** 1 for a line of up to about 20 words, 2 for
  longer. The editor fills the 3 to 4 second cuts from the same library.
- **Written** `Broll clip of <Proper Name>`, first letter lowercased unless it
  starts with a proper noun, with the framing tags removed (close-up, overhead,
  low-angle, side view, push-in…). Entries in play order, joined with
  `<br /><br />`. **No links:** the editor finds the clip by name in the library.
- **No clip twice** in one brief. `alt upload` clips count as the same clip.
- **Hook rows:** the **sharpener is on screen in the first frame** (Andy's
  upload checklist), so the first entry shows the roller, the box, the discs or
  the angle block. A dull-knife struggle can follow it.
- **First body row:** a clear hero shot of the sharpener.
- **Match the beat:**

  | Beat | Clips whose name shows |
  |---|---|
  | The problem, the "before" | a dull knife struggling: paper, tomato, onion, pepper, apple, bottle |
  | Old ways that failed | the pull-through sharpener, the failed sharpeners in a drawer, the mug bottom, the sharpener in the trash |
  | Unboxing, "this is the…" | the box opened, unboxing, drawer pulls |
  | How it works | snapping a knife onto the magnetic block, turning the block to show 15° and 20°, rolling along the knife |
  | The discs, the offer | disc close-ups, discs on and off the roller, the kit flat-lay |
  | The result | a sharpened knife slicing: paper, tomato, onion, cucumber, the arm-hair test |
  | Proof stack | the full kit on the counter or in front of a knife block. Note: `Lifetime warranty badge` |
  | Story beats with no literal clip (a phone call, an email, the warehouse) | a sharpener clip that fits the mood. **No gap notes** for abstract beats (clip-match step 5.8) |

- **Never use** a clip whose name names a NorthernKnife knife (`Valhalla`,
  `Tiger Cleaver`…): the demo is on a plain kitchen knife (Andy's rule on
  NK1057, applied by Mark on 2026-12-02). Never use a clip whose name
  states a wrong fact (`#6000 Diamond`: the 6000 is ceramic), because the name
  lands in the brief as text.
- **None of the knife-line fixed visuals** (forging clip, montages, the 12-tile
  collage of men holding our knives, `Buy 2 get 2 clip`, four knives laid out).
  If one of them would fire, the copy is wrong: fix the copy.
- **Season:** Evergreen, always: never a `Christmas` clip or any other event
  clip, even on a SARAH gift beat (Mark, 2026-12-02).
- **Person:** SARAH → gift and reaction clips where the library has them; DANA →
  hands-only demo clips and the solo "before and after" clips.

---

## 6. Naming

Build every name with the `nk-ad-naming` skill (`SKILL.md` and
`vocab-video.json` under `.claude/skills/nk-ad-naming/`, branch
`claude/vibrant-hopper-xg9l5l`), every field in its order. Fixed values:

| Field | Value |
|---|---|
| `category` | `Ite` |
| `strategist` | `Mark` |
| `source` | `Src-None` |
| `iteration` | `Ite-Product` |
| `product` | `Rolling Sharpener` |
| `avatar` | `DANA` or `SARAH` (§4.4) |
| `offer` | `40%+Gifts` |
| `lp` | `6r-Sharpener` |
| `type` | From the new `Content` (`AI-VO` almost always) |
| `concept` | The source's short concept, at most 30 characters, without "Sharpener" (the product field carries it), e.g. `One Gift Every Man Wants` |
| `market` | The market the source won (`UK Winner` → `Mkt-UK`); several or none → `Mkt-All` |
| `event` | `Evergreen`, always (Mark, 2026-12-02) |
| `hook`, `body` | `H1`… one per hook row; body `A` |
| `date` | Today, `MM.DD.YY` |
| `length` | `Len-TBD` |
| Judgement fields | Judged from the new script and visuals (`face` is usually `Face-Hands`) |

Every file name plus `.mp4` stays within 255 characters.

**Concept Name:** `<Short concept> (<ID>) - Sharpener` (Andy's current form,
NK1057). Never an event word in it, even when the source's Concept Name has one.

---

## 7. The page

### 7.1 Properties

| Property | Value |
|---|---|
| `Concept Name` | §6 |
| `Creative ID` | The next free `NK###`: the highest numeric NK code, ignoring `NKFD`, `NKMD`, `NKEOFY`. **Re-query right before creating, and once more after**: if another page took the same number in the same minute, ours moves to the next free one and every name on it is rebuilt (NK1084, 2026-12-02). Without SQL, page the All Concept view to the end |
| `Format` | `VID` |
| `Product` | `Rolling Knife Sharpener` |
| `Avatar` | `DANA - KNIFE SHARPENER` or `SARAH - THE WIFE` |
| `Offer` | `40% + Free Gifts` |
| `Landing Page` | `6 Reasons - Sharpener` |
| `Content` | The source's (`AI VO`, `AI VO Whisper`…); a creator talking-head source becomes `AI VO` (§4.7) |
| `Category` | `Iteration` |
| `Iteration` | ✔ |
| `Status` | `Ready for visuals` |
| `Strategist` | `Mark` |
| `Specialty` | `Generalist` |
| `Date` | Today |
| `Editor` | **The editor Mark names. There is no default: if the command names none, ask before creating** (Mark, 2026-12-02). Never Huzaifa; never anyone off the roster |
| `Test Results`, `Claude WR`, `Delivery Link` | Empty |

Icon 📽️.

### 7.2 Body: the live brief template

Fetch the template `2d64ac62-7aac-808e-8149-d1026291f47c` before each run (it is
edited in place) and follow it block for block, as winner-iterations §8.2 does:

1. **Batch name / Folder name** table, then an empty line.
2. `File naming`, one row per hook, then an empty line.
3. `### AD INSPO`: a video block of the source's H1 cut, captioned
   `<ID> <source concept> (<winner tags>), H1 cut. Messaging reference only: none of this footage is used.`
   No cut → a mention of the source page instead.
4. **💡 The template's persona callout, word for word**, plus the persona in
   play when it is not in it. DANA's block, in the template's style:
   `### DANA - KNIFE SHARPENER` (blue) and its bullet from §4.4.
5. `### GENERAL INSTRUCTION` and `### GLOSSARY:` exactly as the template has them.
6. `---`, `## Creative Brief Instruction`: plain bullets, bans as flat lines.
   - **`SHARPENER VERSION OF <ID>: SAME MESSAGING. NEW PRODUCT.`** (bold, first)
   - The source page (mention) and the winning cut links: reference for pace,
     structure, Supers and voice treatment, not for footage.
   - The script is locked; do not reword it.
   - VO: ElevenLabs, the same voice setup as `<ID>` (name it: male rep, female
     customer voice note, whisper…).
   - Visuals: set per row from Knife Sharpener B-roll in Mark Broll Selection.
     Change the visual every 3 to 4 seconds from the same library.
   - The sharpener is on screen in the first frame of each hook and never gone
     for more than 15 to 20 seconds.
   - The sharpening demo is on a plain kitchen knife. Never show or name one of our knives.
   - The ceramic and jade are separate discs, free in the box. Never show them as part of the roller.
   - Offer Super: `40% + FREE DISCS`. No prices, codes,
     review counts or star ratings on screen.
   - Music: the source's mood, from Artlist.
   - Do not: generate on Higgsfield; use forging, knife-lineup, B2G2 or
     grilling footage.
   - Deliverables: one export per hook, named as in File naming; the Frame.io
     **folder** URL goes in Delivery Link.
7. The template's 💡 VO callout with the Loom link.
8. **`HOOK`**: three columns, `Visual` | `Copy/ Text Overlay` | `Note`, green
   header. The hook code (`H1`…) goes in the Note.
9. **`BODY`**: three columns, orange header, no `Block` column. Every beat, the
   close as the last row. The first row's Note:
   `Messaging from <ID> (<source product>), product swapped to the Rolling Knife Sharpener`.
10. **No `CTA` label** (Mark, 2026-12-02: "No need to include CTA on the brief").
    Leave the template's bold CTA line out: the close is the BODY's last row.
    End the page with an empty line.

Supers go in the copy cell as `SUPER: <text><br /><br />VO: <line>`.

---

## 8. Gates

All of them pass before a page is created.

**Mechanical:** put the source and the sharpener script in a JSON file (shape:
`sharpener-iterations/examples/nk284-andy-nk896.json`) and run

```
python3 -I sharpener-iterations/sharpener_gate.py RUN.json
```

Exit 0 = pass. It fails on: a NorthernKnife knife name, a knife-only claim,
grilling or BBQ, a knife offer, a price, "Free returns", 150,000 or 147,000 (the
sharpener says 100,000), review counts, spec jargon, any event word or an `event` set in the run file (Evergreen only), fewer than 3
hooks, no 40% line or no free discs, the word "sharpener" nowhere, an empty
Visual cell, a repeated clip, or a clip that names our knives or states a wrong fact.
It warns on: hook count different from the source, offer placement outside
the window unless it matches the winner's, more than 2 clips in a cell, gap
notes, links in Visual cells, steel words, "Japanese" outside the angle line, a deadline ("ends tonight", "last chance"), and a length outside 70 to 140% of the
source. It reports how many of the source's 4-word runs survived.

The fixture is Andy's NK896 against NK284. It **fails** on three "Black Friday"
lines (every brief is Evergreen) and warns on four phone-call gap notes, which is the
point: it shows what the gate catches.

**Judgement (manual):**
- Every line is true of the sharpener (§4.2). Nothing is invented: no fact, no
  scarcity, no offer, no customer story the source did not have.
- The story's turn still works for the sharpener (§4.1).
- Each hook keeps its source mechanic; each body row is the source beat it maps to.
- Every Visual clip fits its line (§5), and each hook opens on the sharpener.
- Naming self-check from `nk-ad-naming/SKILL.md`.

---

## 9. The run

1. **Parse** the command: IDs, editors, winning hook. No ID and no
   script → ask. An event named → ask (Evergreen only, §4.6). Any ID without an editor → ask Mark for it now, in one
   question for all of them, before any work goes to Notion.
2. **Read:** this file; on `claude/vibrant-hopper-xg9l5l`,
   `brand-pack/05-process/creative-brief-process.md` (§C, §D, §E) and
   `.claude/skills/nk-ad-naming/`; on `claude/eloquent-keller-2plrdx`, the
   clip-match skill.
3. **Per ID:** pull the brief and the cut (§2). A failure stops that ID only.
4. **Dedup** (§3).
5. **Load the library** live (§5).
6. **Write** the script (§4), then the Visual cells (§5).
7. **Gate** (§8).
8. **Create** with `notion-create-pages`, parent
   `data_source_id: 2cf4ac62-7aac-81a8-86bf-000b96778943`, properties per §7.1.
   **Fetch it back:** properties landed, HOOK and BODY have the right row
   counts, every Visual cell is filled. Re-check the Creative ID for a clash.
   A create that did not land is not a brief.
9. **Ledger:** one row in `sharpener-iterations/sharpener-log.md`; commit and
   push.
10. **Report** (§10).

### Never

- Pick a winner yourself.
- Write to the source page.
- Name or show a NorthernKnife knife in a sharpener brief.
- Invent a sharpener fact, an offer, scarcity, or a customer story.
- Use a knife-line claim, a knife offer, grilling or BBQ.
- Write an event version, or put an event word, a deadline or a countdown in a brief.
- Offer anything but 40% off + 2 discs free.
- Instruct generating on Higgsfield, or invent a clip name or a Frame.io link.
- Move `Status` past `Ready for visuals`, or message an editor.

---

## 10. Report

Per ID:
- the source page and cut used (or "no cut found");
- the brief created: Creative ID, Concept Name, persona, editor, Notion link;
- the gate result, and how many of the source's 4-word runs survived;
- every line where the product forced a real change of meaning, old → new, in one line each;
- **flags for Mark:** a 150,000 or 147,000 → 100,000 change, a scarcity beat kept, an offer outside 60 to 80%, a hook count changed, a
  creator source turned into AI VO, an event winner made evergreen (which lines changed), and any claim you could not verify;
- anything skipped and why (dedup, no brief, not a knife winner).

If the Notion connector is unavailable, say so plainly. A silent empty run reads
like a clean one.

---

## Run history

| Date | Command | Result |
|---|---|---|
| 2026-12-02 | Play created (Mark: "I will give winning concept from knives product then you will use the same messaging and tailor it to the Rolling Knife Sharpener"; "for visual column you can pull clips from notion (Mark's Broll)") | Spec, gate and ledger. Gate tested on Andy's NK896 vs NK284 (fails as expected) and on a corrected copy (passes). No brief created yet: waiting for Mark's first winner |
| 2026-12-02 | Mark's rulings on the defaults | Editor: always ask, no default. Persona: SARAH or DANA, mostly DANA. Andy's angle line ("fifteen degrees for Japanese knives, twenty for Western") is correct on the sharpener. Customers: 100,000. A winner already applied is skipped, with no override. Andy's rule stands: no clip or line names or shows one of our knives |
| 2026-12-02 | Mark: "No more black friday so we'll focus on evergreen ad"; "40% discount + 2 disc free as main offer" | Event versions retired: every brief is Evergreen, an event winner becomes evergreen (§4.6), event words always fail the gate and deadlines warn. The main offer on every brief is 40% off + 2 discs free (ceramic and jade) |
| 2026-12-02 | `Sharpener NK651` (editor Waheed, named by Mark when asked) | NK1096 "Return Dummy (NK651) - Sharpener", DANA, created and fetched back. Gate PASS, 49% of the source's 4-word runs kept. Next-ID lookup hit Notion's shared SQL quota: the max came from the In Progress view (NK1095), Mark confirmed NK1096, and the re-check found no clash |
| 2026-12-02 | Mark pointed to northernknife.co.uk/products/rolling-knife-sharpener to settle the "refund the 40%" flag | The page and the store's refund policy have no refund-the-difference or price-adjustment promise (sale and promotional items are excluded from refunds), so NK1096 B7 no longer promises one: the rep sends the sharpener back out with the ceramic and jade discs. Gate PASS again (48% of runs kept). The page's real offer: £59.90 from £96.90, plus 2 grits free (ceramic #6000, jade #10000), a free magnetic angle guide and a free gift box |
| 2026-12-02 | Mark: "40% OFF · CERAMIC + JADE DISCS FREE -> 40% OFF + 2 DISCS FREE"; "never mention price on script since we market global and prices varies"; "No need to include CTA on the brief" | The offer Super is now `40% OFF + 2 DISCS FREE`. No price in any currency, figures or words (the gate now also catches currency words, ISO codes and bare figures like 59.90). No CTA label: the gate warns if one is set. NK1096 updated in Notion (Super and instruction reworded, CTA line removed; it had no price). Gate PASS |
| 2026-12-02 | `NK168` (read as `Sharpener NK168`) | Skipped on Mark's call, nothing created. NK168 "Return Box" passed the ID dedup, but it is the parent of NK651, so its story is already on the sharpener in NK1096 and in Andy's NK264. Dedup now also checks the source's family (§3, check 3), and the ledger lists winners Mark skipped |
| 2026-12-02 | Mark: "instead of 40% + 2 DISCS FREE make it 40% + FREE DISCS" | The offer Super is now `40% + FREE DISCS` (replaces `40% OFF + 2 DISCS FREE`). The VO still says the offer in full (40% off, the ceramic and jade discs free). NK1096 updated in Notion: the Super row and the instruction bullet |
| 2026-12-02 | `NKEOFY005` (read as `Sharpener NKEOFY005`; editor Onyeka, persona SARAH, both named by Mark when asked) | NK1097 "Worth it (NKEOFY005) - Sharpener", SARAH, created and fetched back; next-ID re-check found no clash. Gate PASS, 34% of the source's 4-word runs kept, offer at 80% (the winner's was 87%). The source's brief is in the Holiday Brief Database (EOFY); the event wording and B2G1 were dropped for Evergreen. Mark's tracker updated on his say-so: NKEOFY005 set to Iterated with code NK1097, and NK651 given code NK1096 |
| 2026-12-02 | `NK719` (read as `Sharpener NK719`) | Skipped on Mark's call ("already used"), nothing created. NK719 passed the ID dedup, but its page calls it an iteration of NK300, which Andy put on the sharpener as NK690 (same story, and NK690's H1 is NK719's H1 and H2). The family check (§3, check 3) caught it. Mark's tracker row set to Already Used with code NK690 |
| 2026-12-02 | Mark: "create new iteration status with \"Already Used\",\"Not Applicable\"" | Mark's tracker (`Knife to Rolling Knife Sharpener iterations`) gets two new `Iteration status` options: `Already Used` (blue) and `Not Applicable` (red), next to Not started, In progress and Iterated. NK719's row moved from Iterated to Already Used |
| 2026-12-02 | `NKFD046` (read as `Sharpener NKFD046`) | Skipped on Mark's call, nothing created. NKFD046 "Worth it ?" (Father's Day Sale, Holiday Brief Database) is the original of NKEOFY005, already on the sharpener as NK1097. The family check (§3, check 3) caught it through NKEOFY005's brief title, "Worth it ? (NKFD046)". Mark's tracker row set to Already Used with code NK1097 |
| 2026-12-02 | `NK174` (read as `Sharpener NK174`; editor "Faddy", which is Fahad on the Editor list, named by Mark when asked) | NK1098 "Return Hunters (NK174) - Sharpener", DANA, created and fetched back. The next-ID re-check found no clash. Gate PASS, 36% of the source's 4-word runs kept, length 104%. The offer Super row starts 59% through the body; the winner's offer line was at 54%. NK174 passed all three dedup checks. Its H1 cut's captions match the brief word for word. The next-ID lookup hit Notion's shared SQL quota again, so the max came from the In Progress view, and a search found no NK1098. Mark's tracker row set to Iterated with code NK1098 on his say-so |
| 2026-12-07 | `NK184` (read as `Sharpener NK184`) | Skipped by the ledger rule, nothing created. NK184 is already on the sharpener as Andy's NK689 "What if \| Sharpener (NK184)" (editor Umar), listed under Made by hand. NK184 has no row in Mark's tracker, so nothing there to update |
| 2026-12-09 | `NK759` (read as `Sharpener NK759`) | Skipped by the ledger rule, nothing created. NK759 is already on the sharpener as Andy's NK1054 "Return Lunatic Female Whisper (NK759) - Sharpener" (editor Umar), and its parent NK578 as NK765. NK759 has no row in Mark's tracker, so nothing there to update |
| 2026-12-09 | Mark: "I will give you least of the winning concepts we have, skip if those concepts are already used", then `NK402 NK651 NK578 NK401 NK719 NK624` | All six skipped as already used, nothing created: NK402 is NK691, NK651 is NK1096, NK578 is NK765, NK719 is NK690 (via its parent NK300), NK624 is NK764, and NK401 is the Feather version of NK402's "Your Lucky Day" concept, so it is used through NK691 (ledger row added). §3 now names siblings (the same concept for another product) as part of the family, and a used concept is skipped without asking; Mark is asked only when the overlap is borderline. Tracker untouched: the NK719 (Already Used) and NK651 (Iterated) rows were already right, and the other four have no rows |
| 2026-12-09 | Mark: "yes, add them as Already Used" | Four rows added to Mark's tracker, each Already Used with the winner's own editor: NK402 Your Lucky Day (BJORN Santoku, Naveed) → NK691; NK578 Return Feather Lunatic Whisper (Feather, Naveed) → NK765; NK401 Your Lucky Day (Feather, Anas) → NK691, through its sibling NK402; NK624 Asked For A Sale (BJORN Santoku, Hasnain) → NK764. Spend, revenue, ROAS, hook, hold, Tag and angle idea left blank: they come from the hub, which this run did not read |

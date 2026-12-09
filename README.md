# NorthernKnife — Rolling Knife Sharpener video-brief routine

On-demand job (no schedule): pull inspo ads from TrendTrack, write them up as video
scripts for the **Rolling Knife Sharpener**, and publish each one as a
production-ready brief in the Notion Evergreen Video database.

It reuses the knife routine on branch `claude/vibrant-hopper-xg9l5l` (same
template, naming convention, copy rules and originality gate) with the
sharpener's own product facts, offer and persona.

## Layout

```
.claude/skills/
  nk-sharpener-brief/SKILL.md     THE workflow: what every run does, step by step
  nk-ad-naming/                   naming convention (synced from the knife branch)
sharpener/                        owned by this branch
  product.md                      facts, offer, hard rules, collision sources
  brief-process.md                changes from the knife process, Notion page, drift log
  dana-persona.md                 the DANA avatar
  reference-brief-nk1145.md       the page to reproduce
  processed-inspo-log.md          dedup ledger
brand-pack/                       knife routine's library (synced, never edited here)
daily-ad-rewrites/                knife routine's ledger (synced, read for collisions)
CLAUDE.md                         operating instructions
```

## How it stays in step with the knife routine

`brand-pack/`, `.claude/skills/nk-ad-naming/` and `daily-ad-rewrites/` belong
to `claude/vibrant-hopper-xg9l5l`. Each run copies them fresh from that branch
before writing anything, so a new season, editor or copy ruling reaches the
sharpener briefs the same day. They are never edited on this branch.

## Running it

Nothing runs on its own. In a session on this branch:

- **"Run the sharpener briefs"** (optionally with a number, 3 by default):
  picks that many unused inspo ads and writes one brief per ad.
- **Paste an inspo link or script** and ask for a sharpener brief: writes one
  brief from it.

Either way it shows you the script and asks which editor takes it **before**
creating anything in Notion; the page is created once you name the editor.

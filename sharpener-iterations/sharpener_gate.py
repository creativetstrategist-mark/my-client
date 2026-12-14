#!/usr/bin/env python3
"""Mechanical gate for a Rolling Knife Sharpener iteration of a knife winner.

Usage:
    python3 -I sharpener-iterations/sharpener_gate.py RUN.json

RUN.json holds one brief (or a list of briefs) in this shape:

    {
      "source_id": "NK284",
      "event": null,                       # always null: Evergreen only (Mark, 2026-12-02)
      "source": {
        "hooks": ["<hook copy>", ...],
        "body":  ["<body copy>", ...]
      },
      "sharpener": {
        "hooks": [{"visual": "...", "copy": "...", "note": "..."}, ...],
        "body":  [{"visual": "...", "copy": "...", "note": "..."}, ...]
      }
    }

Exit 0 = every hard check passes (warnings may still print).
Exit 1 = at least one ERROR. Exit 2 = the input could not be read.

The judgement checks (story still makes sense for a sharpener, each line is
true of the product, the persona fits) stay manual: see
sharpener-iterations/sharpener-process.md section 8.
"""

import json
import re
import sys

# --- Words the sharpener copy must never contain -----------------------------
# Each entry: (regex, reason). Matched case-insensitively on the VO/copy text.

NK_KNIFE_NAMES = [
    "LOKI", "Blackout", "Feather Knife", "the Feather", "BJORN", "Santoku",
    "Tiger Cleaver", "RAGNAR", "RAGNAROK", "ODIN", "VALHALLA", "Gunnar",
    "Dragon Cleaver", "Reaper", "Berserker", "ONYX",
]

BANNED_COPY = [
    # Our knives: the sharpener line never names or shows one.
    (r"\b(" + "|".join(re.escape(n) for n in NK_KNIFE_NAMES) + r")\b",
     "names a NorthernKnife knife (the sharpener line never references our knives)"),
    # Knife-only product claims that do not transfer.
    (r"hand[- ]?forg\w*|\bforg(e|ed|es|ing)\b|blacksmith",
     "forging claim (knife line only)"),
    (r"full[- ]tang", "full-tang claim (knife line only)"),
    (r"high[- ]carbon|carbon steel|damascus|stainless steel",
     "WARN:steel words: fine only when they describe the customer's own knife, never ours"),
    (r"\bviking\b|\bnorse\b|\bdragon\b|\bbolster\b|rosewood|\bebony\b",
     "knife design claim (knife line only)"),
    (r"bottle opener|finger (hole|loop)", "knife feature (knife line only)"),
    # Never grilling or BBQ on the sharpener.
    (r"\bbbq\b|barbe(cue|que)|\bgrill\w*|brisket|campfire|\bsmoker\b",
     "grilling/BBQ (never on the sharpener line)"),
    # The knife offers.
    (r"buy (2|two),? get (2|two)|\bb2g2\b|\bb1g1\b|\bb2g1\b|buy (1|one),? get (1|one)"
     r"|get (2|two) (more )?free|four knives|4 knives|price of (2|two)|two more come free",
     "knife offer (the sharpener offer is 40% off + 2 free discs)"),
    # Standing copy rules.
    (r"free returns?", "'Free returns' was cut from the proof stack (2026-11-09)"),
    (r"\bjapan(ese)?\b(?!\s+(knives|knife|blades?))",
     "WARN:'Japanese' outside Andy's angle line ('fifteen degrees for Japanese knives'); "
     "never call the sharpener or anything of ours Japanese"),
    (r"\b(147|150),?000|hundred and (forty[- ]seven|fifty) thousand",
     "customer count on the sharpener is 100,000 (Mark, 2026-12-02)"),
    (r"(five|5)[- ]star|\b\d[\d,]* reviews\b|star rating",
     "review count or star rating"),
    # Never a price, in any currency, in figures or in words (Mark, 2026-12-02:
    # "never mention price on script since we market global and prices varies").
    (r"[$£€¥]|\b(dollars?|bucks|quid|euros?|cents|pence)\b|\b(usd|gbp|eur|aud|cad|nzd)\b"
     r"|\b(\d+|ten|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred)\s?pounds?\b"
     r"|\b\d{1,4}[.,]\d{2}\b|\bpriced at\b|\bprice tag\b",
     "a price (never in a script: we market globally and prices vary by market)"),
    (r"\bhrc\b|rockwell|edge retention|blade geometry|\bmm\b|millimet|\bgrams?\b|micron",
     "spec-sheet jargon (grits and the 15/20 angles are the only numbers allowed)"),
    (r"personali[sz]\w*|\bengrav(e|ed|ing)\b (your|his|her) (name|initials)",
     "personalisation (none on NorthernKnife)"),
]

# Every sharpener brief is Evergreen (Mark, 2026-12-02: "No more black friday
# so we'll focus on evergreen ad"). Event wording is always an error.
EVENT_WORDS = (r"black friday|cyber monday|\bbfcm\b|christmas|holiday sale|biggest sale"
               r"|end of (the )?financial year|\beofy\b|father'?s day|mother'?s day"
               r"|boxing day|new year sale")

# An evergreen offer has no end date. A deadline is a warning to look at:
# keep it only if the winner's line is not a date, and never invent one.
DEADLINE_WORDS = (r"ends (tonight|today|tomorrow|sunday|monday|this week(end)?|soon|at midnight)"
                  r"|today only|this weekend only|last chance|final hours?|countdown"
                  r"|before (it|the sale|the deal) ends|while the sale lasts")

# Clip names that must never land in a Visual cell of a sharpener brief.
BANNED_CLIP_NAMES = [
    (r"valhalla|tiger cleaver|\bloki\b|feather|bjorn|santoku|\bodin\b|ragnar|onyx",
     "clip names a NorthernKnife knife (the demo is on a plain kitchen knife)"),
    (r"#?6000 diamond", "clip name contradicts the facts (the 6000 disc is ceramic)"),
    (r"12 tiles collage|montage clip|hand forging clip|buy 2 get 2 clip|four knives laid out",
     "knife-line fixed visual (does not belong on a sharpener brief)"),
]

OFFER_PCT = re.compile(r"40\s?%|forty percent|40 percent", re.I)
OFFER_DISCS = re.compile(r"\bfree\b.{0,60}\bdiscs?\b|\bdiscs?\b.{0,60}\bfree\b", re.I)
PRODUCT = re.compile(r"sharpener", re.I)
SOURCE_OFFER = re.compile(r"buy (2|two),? get (2|two)|\bb2g2\b|buy (2|two),? get (1|one)|\bb2g1\b"
                          r"|buy (1|one),? get (1|one)|\bb1g1\b|\d+\s?% off|per ?cent off", re.I)


def offer_position(copies, pattern):
    """Share of the body's words that come before the first offer mention."""
    total = sum(len(words(c)) for c in copies) or 1
    running = 0
    for c in copies:
        if pattern.search(c):
            return running / total
        running += len(words(c))
    return None


def words(text):
    return re.findall(r"[A-Za-z0-9'%#]+", text or "")


def strip_markup(text):
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", text).strip()


def vo_part(copy):
    """The gate checks what is said and shown in the copy cell. A SUPER is
    shown on screen, so it is checked too."""
    return strip_markup(copy)


def clip_entries(visual):
    parts = re.split(r"<br\s*/?>\s*(?:<br\s*/?>)?|\n", visual or "")
    return [p.strip() for p in parts if p.strip()]


def ngrams(seq, n):
    return {tuple(seq[i:i + n]) for i in range(len(seq) - n + 1)}


def check(brief):
    errors, warns, info = [], [], []
    sid = brief.get("source_id", "?")
    if brief.get("event"):
        errors.append("\"event\": %r - event versions are retired; every sharpener "
                      "brief is Evergreen (Mark, 2026-12-02)" % brief.get("event"))
    src = brief.get("source", {})
    sh = brief.get("sharpener", {})
    hooks = sh.get("hooks", [])
    body = sh.get("body", [])
    cta = sh.get("cta", "")

    rows = [("H%d" % (i + 1), r) for i, r in enumerate(hooks)] + \
           [("B%d" % (i + 1), r) for i, r in enumerate(body)]

    # 1. Banned copy, row by row.
    for label, row in rows + [("CTA", {"copy": cta})]:
        text = vo_part(row.get("copy", ""))
        for pattern, reason in BANNED_COPY:
            m = re.search(pattern, text, re.I)
            if m:
                if reason.startswith("WARN:"):
                    warns.append("%s: \"%s\" - %s" % (label, m.group(0), reason[5:]))
                else:
                    errors.append("%s: \"%s\" - %s" % (label, m.group(0), reason))
        m = re.search(EVENT_WORDS, text, re.I)
        if m:
            errors.append("%s: \"%s\" - event wording; every sharpener brief is "
                          "Evergreen (Mark, 2026-12-02)" % (label, m.group(0)))
        m = re.search(DEADLINE_WORDS, text, re.I)
        if m:
            warns.append("%s: \"%s\" - a deadline; the evergreen offer has no end "
                         "date. Never invent one" % (label, m.group(0)))

    # 2. Hooks: as many as the source, never fewer than 3, sharpener on screen.
    n_src_hooks = len(src.get("hooks", []))
    if len(hooks) < 3:
        errors.append("Only %d hook rows; a brief ships at least 3." % len(hooks))
    if n_src_hooks and len(hooks) != n_src_hooks:
        warns.append("Hook rows: source has %d, sharpener has %d. Say why in the report."
                     % (n_src_hooks, len(hooks)))

    # 3. Product named early in the body.
    body_words = []
    first_product_at = None
    for row in body:
        w = words(vo_part(row.get("copy", "")))
        if first_product_at is None and PRODUCT.search(" ".join(w)):
            first_product_at = len(body_words)
        body_words.extend(w)
    total = max(len(body_words), 1)
    hooks_name_it = any(PRODUCT.search(vo_part(r.get("copy", ""))) for r in hooks)
    if first_product_at is None and not hooks_name_it:
        errors.append("The word 'sharpener' never appears in the hooks or the body.")
    elif first_product_at is not None and first_product_at / total > 0.4:
        warns.append("The body first names the sharpener %.0f%% of the way in; "
                     "name the product before the feature stack." % (100 * first_product_at / total))

    # 4. The offer: 40% off + the free discs, placed after the payoff.
    offer_at = None
    running = 0
    for row in body:
        text = vo_part(row.get("copy", ""))
        if offer_at is None and OFFER_PCT.search(text):
            offer_at = running
        running += len(words(text))
    whole_body = " ".join(vo_part(r.get("copy", "")) for r in body)
    if offer_at is None:
        errors.append("No '40%' offer line in the body.")
    else:
        pos = offer_at / total
        src_pos = offer_position([strip_markup(c) for c in src.get("body", [])], SOURCE_OFFER)
        if not OFFER_DISCS.search(whole_body):
            errors.append("The offer never says the polishing discs are free.")
        if src_pos is not None and abs(pos - src_pos) <= 0.12:
            info.append("Offer lands %.0f%% through the body, where the winner had its offer (%.0f%%)."
                        % (100 * pos, 100 * src_pos))
        elif pos < 0.5 or pos > 0.85:
            where = ("the winner had it at %.0f%%" % (100 * src_pos)) if src_pos is not None \
                else "the winner states no offer"
            warns.append("Offer lands %.0f%% through the body (%s); the house window is 60-80%%."
                         % (100 * pos, where))
        else:
            info.append("Offer lands %.0f%% through the body." % (100 * pos))
    if cta:
        warns.append("A CTA label is set. Sharpener briefs carry no CTA label (Mark, 2026-12-02: "
                     "\"No need to include CTA on the brief\"); the close is the BODY's last row.")

    # 5. Visual cells: filled, 1-2 library clips, no repeats, no banned clips.
    seen = {}
    for label, row in rows:
        entries = clip_entries(row.get("visual", ""))
        if not entries:
            errors.append("%s: empty Visual cell (fill it from the Knife Sharpener B-roll)." % label)
            continue
        library = [e for e in entries if e.lower().startswith("broll clip of")]
        if len(library) > 2:
            warns.append("%s: %d library clips; the rule is 1-2 per cell." % (label, len(library)))
        for e in entries:
            for pattern, reason in BANNED_CLIP_NAMES:
                if re.search(pattern, e, re.I):
                    errors.append("%s: \"%s\" - %s" % (label, e, reason))
            if e.startswith("⚠️") or "no library clip" in e.lower():
                warns.append("%s: gap note \"%s\" - only for a shot the brief itself demands." % (label, e))
            if "http" in e:
                warns.append("%s: link in a Visual cell; write the clip name only." % label)
        for e in library:
            key = e.lower()
            if key in seen:
                errors.append("%s: clip repeats %s: \"%s\"" % (label, seen[key], e))
            else:
                seen[key] = label

    # 6. Messaging fidelity (information for the report, never a failure).
    src_text = " ".join(src.get("hooks", []) + src.get("body", []))
    src_words = [w.lower() for w in words(strip_markup(src_text))]
    sh_words = [w.lower() for w in words(" ".join(vo_part(r.get("copy", "")) for _, r in rows))]
    if src_words and sh_words:
        src4 = ngrams(src_words, 4)
        sh4 = ngrams(sh_words, 4)
        kept = len(src4 & sh4) / max(len(src4), 1)
        ratio = len(sh_words) / len(src_words)
        info.append("Source 4-word runs kept: %.0f%%. Length vs source: %.0f%%." % (100 * kept, 100 * ratio))
        n_src_body = len(src.get("body", []))
        if n_src_body:
            info.append("Body rows: source %d, sharpener %d." % (n_src_body, len(body)))
        if ratio < 0.7 or ratio > 1.4:
            warns.append("Script is %.0f%% of the source's length; the same messaging usually "
                         "lands within 70-140%%." % (100 * ratio))

    return sid, errors, warns, info


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read %s: %s" % (argv[1], exc))
        return 2
    briefs = data if isinstance(data, list) else [data]
    failed = False
    for brief in briefs:
        sid, errors, warns, info = check(brief)
        verdict = "FAIL" if errors else "PASS"
        print("== %s sharpener version: %s" % (sid, verdict))
        for e in errors:
            print("  ERROR  " + e)
        for w in warns:
            print("  WARN   " + w)
        for i in info:
            print("  INFO   " + i)
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""lint_slop.py - Detect the tells of generated/templated web UI in HTML/CSS/JSX/TSX.

Enforcement companion to references/critique-and-deslop.md. Heuristic by design:
it flags for review, it does not prove correctness. Warnings never block; only
severe violations affect the exit code.

Usage:
  python3 lint_slop.py <file-or-directory> [...]
  python3 lint_slop.py --context app <path>    # force application context
  python3 lint_slop.py --context site <path>   # force marketing-site context
  python3 lint_slop.py --strict <path>         # warnings also affect exit code

Context (--context site|app|auto, default auto):
  Marketing sites and web applications invert several rules, so checks are
  context-gated. In auto mode each FILE is classified independently: 'app' if
  it contains a data table (<table>, role="grid", a data-table/data-grid
  class) or app-shell markers (app-shell/sidebar/topbar class names,
  role="application"); otherwise 'site'. The heuristic misfires on marketing
  pages that contain comparison tables -- pass --context site for those.

Checks by context ("both" = runs in site and app):
  both  SEVERE placeholder-content    lorem ipsum / placeholder people ("Jane Doe")
  both  SEVERE focus-suppressed       outline:none present with NO :focus-visible
                                      replacement anywhere in the file
  both  SEVERE no-focus-visible       interactive elements, no :focus-visible styling
  both  SEVERE missing-viewport       HTML document (has <head>) without
                                      <meta name="viewport"> -- broken on mobile
  both  SEVERE img-no-alt             <img> without an alt attribute
  both  SEVERE placeholder-as-label   input relies on placeholder text; no <label for>,
                                      wrapping <label>, aria-label, or aria-labelledby
  both  WARN   no-hover-states        interactive elements, no :hover anywhere
                                      (dead hover: top generated-UI tell)
  both  WARN   fixed-width-container  inline style with (min-)width > 600px:
                                      breaks responsive flow below that width
  both  WARN   gradient-accent        purple/violet gradient, the statistical
                                      center of generated UI
  both  WARN   no-reduced-motion      motion present, no prefers-reduced-motion path
  app   WARN   oversized-display-type font-size >= 40px (or >= 2.5rem) inside an
                                      application. INVERTED from site context:
                                      marketing heroes SHOULD be large; app chrome
                                      should not shout (application-craft.md)
  app   WARN   no-tabular-figures     table/grid present without tabular-nums
  site  SEVERE emoji-bullets          two or more <li> items led by emoji: the
                                      feature-list tell of generated marketing pages
  site  WARN   unverifiable-claim     "Trusted/used/loved by <number>+" with no
                                      citation or link within 300 characters

Exit codes: 0 clean (or warnings only), 1 severe violations found.
"""
import re
import sys
from pathlib import Path

EXTS = {".html", ".htm", ".css", ".jsx", ".tsx", ".vue", ".svelte"}

SEVERE = "SEVERE"
WARN = "WARN"
BOTH = frozenset({"site", "app"})
SITE = frozenset({"site"})
APP = frozenset({"app"})

CHECKS = [
    # (level, name, contexts, regex, message)
    (SEVERE, "placeholder-content", BOTH,
     re.compile(r"lorem ipsum|john doe|jane doe|\bacme corp\b", re.I),
     "Placeholder content found. Real, plausible content is required (see SKILL.md output standards)."),
    (WARN, "gradient-accent", BOTH,
     re.compile(r"linear-gradient\([^)]*(?:#?8b5cf6|#?a855f7|#?6366f1|purple|violet)", re.I),
     "Purple/violet gradient: the statistical center of generated UI. Justify from a stated principle or remove."),
    (WARN, "oversized-display-type", APP,
     re.compile(r"font-size\s*:\s*(?:(?:[4-9]\d|\d{3,})(?:\.\d+)?px|(?:2\.[5-9]\d*|[3-9](?:\.\d+)?|\d{2,}(?:\.\d+)?)rem)", re.I),
     "Display type >=40px inside an application. Hero scale belongs to marketing pages; app chrome should not shout (application-craft.md). Correct -- and unflagged -- in site context."),
]

# --- helper patterns -------------------------------------------------------
TABULAR_HINT = re.compile(r"font-variant-numeric\s*:[^;]*tabular-nums|font-feature-settings\s*:[^;]*tnum", re.I)
TABLE_HINT = re.compile(r"<table\b|role=[\"']grid[\"']|class=[\"'][^\"']*(?:data-table|data-grid)", re.I)
APP_SHELL_HINT = re.compile(r"class=[\"'][^\"']*(?:app-shell|sidebar|topbar)|role=[\"']application[\"']", re.I)
FOCUS_VISIBLE = re.compile(r":focus-visible", re.I)
OUTLINE_NONE = re.compile(r"outline\s*:\s*(?:none|0)(?![\w.])", re.I)
INTERACTIVE = re.compile(r"<button|<a\s|<input|<select|tabindex", re.I)
HOVER = re.compile(r":hover", re.I)
REDUCED_MOTION = re.compile(r"prefers-reduced-motion", re.I)
HAS_MOTION = re.compile(r"@keyframes|transition\s*:", re.I)
HTML_DOC = re.compile(r"<head\b", re.I)
VIEWPORT = re.compile(r"<meta[^>]+name\s*=\s*[\"']viewport[\"']", re.I)
IMG_NO_ALT = re.compile(r"<img\b(?![^>]*\balt\s*=)[^>]*>", re.I)
INPUT_TAG = re.compile(r"<input\b[^>]*>", re.I)
# Emoji leading a list item (allowing inline wrappers like <strong> first)
EMOJI_BULLET = re.compile(
    r"<li[^>]*>\s*(?:<[^>]+>\s*)*[☀-➿⬀-⯿\U0001F000-\U0001FAFF]")
CLAIM = re.compile(r"(?:trusted|used|loved)\s+by\s+(?:over\s+)?\d[\d,.]*\s*[kKmM]?\+", re.I)
CITATION_NEAR = re.compile(r"href\s*=|<cite\b|<sup\b", re.I)
INLINE_FIXED_WIDTH = re.compile(r"style\s*=\s*[\"'][^\"']*?(?:min-)?width\s*:\s*(\d+)px", re.I)

COMMENT = re.compile(r"/\*.*?\*/|<!--.*?-->", re.S)


def detect_context(text):
    """Auto heuristic: data table or app-shell markers => app, else site."""
    if TABLE_HINT.search(text) or APP_SHELL_HINT.search(text):
        return "app"
    return "site"


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def lint_text(text: str, path: Path, context: str):
    text = COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)  # preserve line numbers
    ctx = detect_context(text) if context == "auto" else context
    findings = []

    for level, name, contexts, rx, msg in CHECKS:
        if ctx not in contexts:
            continue
        m = rx.search(text)
        if m:  # one report per check per file keeps output readable
            findings.append((level, name, line_of(text, m.start()), msg))

    # focus-suppressed: outline:none is only a violation without a :focus-visible replacement
    m = OUTLINE_NONE.search(text)
    if m and not FOCUS_VISIBLE.search(text):
        findings.append((SEVERE, "focus-suppressed", line_of(text, m.start()),
                         "outline:none with no :focus-visible replacement anywhere in the file. Never suppress focus without replacing it (Freiberg, accessibility.md)."))

    # missing-viewport: only meaningful for full HTML documents
    if HTML_DOC.search(text) and not VIEWPORT.search(text):
        findings.append((SEVERE, "missing-viewport", 0,
                         'HTML document without <meta name="viewport">. The page is broken on every phone (ethan-marcotte, web-craft.md).'))

    # img-no-alt
    m = IMG_NO_ALT.search(text)
    if m:
        findings.append((SEVERE, "img-no-alt", line_of(text, m.start()),
                         "<img> without alt. Every image needs alt text (empty alt=\"\" for decorative) (accessibility.md, jeffrey-zeldman)."))

    # placeholder-as-label
    for m in INPUT_TAG.finditer(text):
        tag = m.group(0)
        if not re.search(r"\bplaceholder\s*=", tag, re.I):
            continue
        if re.search(r"type\s*=\s*[\"'](?:hidden|submit|button)[\"']", tag, re.I):
            continue
        if re.search(r"aria-label(?:ledby)?\s*=", tag, re.I):
            continue
        idm = re.search(r"\bid\s*=\s*[\"']([^\"']+)", tag)
        if idm and re.search(r"<label[^>]*\bfor\s*=\s*[\"']" + re.escape(idm.group(1)) + r"[\"']", text, re.I):
            continue
        before = text[:m.start()]
        if before.rfind("<label") > before.rfind("</label>"):
            continue  # wrapped in a <label>
        findings.append((SEVERE, "placeholder-as-label", line_of(text, m.start()),
                         "Input relies on placeholder text as its only label. Placeholders vanish on entry; use a real <label> or aria-label (accessibility.md, web-craft.md)."))
        break

    # interactive-element file-level checks
    if INTERACTIVE.search(text):
        if not FOCUS_VISIBLE.search(text):
            findings.append((SEVERE, "no-focus-visible", 0,
                             "Interactive elements without any :focus-visible styling. Keyboard focus must be visible (web-craft.md, Freiberg)."))
        if not HOVER.search(text):
            findings.append((WARN, "no-hover-states", 0,
                             "Interactive elements without any :hover styling. Dead hover is a top generated-UI tell."))

    # motion without a reduced-motion path
    if HAS_MOTION.search(text) and not REDUCED_MOTION.search(text):
        findings.append((WARN, "no-reduced-motion", 0,
                         "Motion present without a prefers-reduced-motion path (Kowalski, accessibility.md)."))

    # inline fixed pixel widths that break responsive flow
    for m in INLINE_FIXED_WIDTH.finditer(text):
        if int(m.group(1)) > 600:
            findings.append((WARN, "fixed-width-container", line_of(text, m.start()),
                             f"Inline style fixes width at {m.group(1)}px. Containers over 600px must be fluid (max-width) or the page breaks below that width (ethan-marcotte)."))
            break

    # context-gated file-level checks
    if ctx == "app":
        if TABLE_HINT.search(text) and not TABULAR_HINT.search(text):
            findings.append((WARN, "no-tabular-figures", 0,
                             "Table/grid present without tabular-nums. Numeric columns need aligned digits (Andersson, Carter)."))
    if ctx == "site":
        bullets = EMOJI_BULLET.findall(text)
        if len(bullets) >= 2:
            m = EMOJI_BULLET.search(text)
            findings.append((SEVERE, "emoji-bullets", line_of(text, m.start()),
                             "Emoji used as feature-list bullets: the signature tell of a generated marketing page. Use typographic or SVG markers (marketing-craft.md)."))
        m = CLAIM.search(text)
        if m and not CITATION_NEAR.search(text[max(0, m.start() - 300):m.end() + 300]):
            findings.append((WARN, "unverifiable-claim", line_of(text, m.start()),
                             "\"Trusted by N+\" style claim with no citation or link nearby. Unverifiable numbers read as invented; cite or cut (marketing-craft.md #honesty)."))
    return findings


def collect(paths):
    files = []
    for p in map(Path, paths):
        if p.is_dir():
            files += [f for f in p.rglob("*") if f.suffix.lower() in EXTS]
        elif p.suffix.lower() in EXTS:
            files.append(p)
    return files


def parse_args(argv):
    strict = False
    context = "auto"
    paths = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--strict":
            strict = True
        elif a == "--context":
            i += 1
            context = argv[i] if i < len(argv) else ""
        elif a.startswith("--context="):
            context = a.split("=", 1)[1]
        elif a.startswith("--"):
            print(f"lint_slop: unknown flag {a}")
            sys.exit(2)
        else:
            paths.append(a)
        i += 1
    if context not in ("site", "app", "auto"):
        print("lint_slop: --context must be site, app, or auto")
        sys.exit(2)
    return strict, context, paths


def main(argv):
    strict, context, paths = parse_args(argv)
    if not paths:
        print(__doc__)
        return 0
    files = collect(paths)
    if not files:
        print("lint_slop: no HTML/CSS/JSX/TSX/Vue/Svelte files found.")
        return 0
    severe_total = warn_total = 0
    for f in files:
        try:
            findings = lint_text(f.read_text(errors="ignore"), f, context)
        except OSError as e:
            print(f"  ?  {f}: unreadable ({e})")
            continue
        for level, name, line, msg in findings:
            loc = f"{f}:{line}" if line else str(f)
            print(f"  {level:6} [{name}] {loc}\n         {msg}")
            if level == SEVERE:
                severe_total += 1
            else:
                warn_total += 1
    print(f"\nlint_slop: {len(files)} file(s), {severe_total} severe, {warn_total} warnings.")
    if severe_total or (strict and warn_total):
        print("Fix severe items, or justify each in the design's point of view before delivering.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

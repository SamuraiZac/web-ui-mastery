# Web UI Mastery

The reasoning-first web design plugin for Claude Code, covering both registers of the web: sites that persuade (landing, marketing, editorial, docs) and applications that serve (SaaS, dashboards, tools).

34 masters of design decomposed into stealable principles. Four annotated exemplar anatomies that separate structure from skin. A token derivation engine instead of a palette menu. A slop linter that knows a landing page and a dashboard have different rules (`--context site|app`). Critique, deslop, advise, and envision modes. Design memory that persists per project. And a synthesis method that tests every output for originality.

Not a style database. Not a brand-token library. The popular design skills are style pickers (searchable menus of glassmorphism and claymorphism palettes) or brand cloners (pixel-accurate "build it like Stripe" tokens). This plugin takes the opposite bet: teach the model the reasoning of the best designers in history, force deliberate tension between influences, verify the output against the rules, and test it for originality. Steal like an artist, from the masters, toward the future.

Sibling project: [desktop-ui-mastery](https://github.com/SamuraiZac/desktop-ui-mastery) for native-feeling desktop apps (Electron/Tauri). The two route cleanly: browser surfaces here, desktop shells there.

## Install

### One line, any tool

```bash
curl -fsSL https://raw.githubusercontent.com/SamuraiZac/web-ui-mastery/main/install.sh | bash
```

Clones the library to `~/.web-ui-mastery` and wires it into every AI coding tool it detects (Claude Code, Codex). Re-run any time to update. Target specific tools with `--claude`, `--codex`, `--agents`, or `--all`; or set `WUIM_TOOLS=claude,codex`. Prefer not to pipe to a shell? Read [`install.sh`](install.sh) first, or follow the per-tool steps below.

### Claude Code (plugin — recommended)

Gets the skill, the `/web-critique` `/web-deslop` `/web-envision` commands, and the optional auto-lint hook, all wired:

```
/plugin marketplace add SamuraiZac/web-ui-mastery
/plugin install web-ui-mastery
```

Skill only (no commands): `bash install.sh --claude`, or clone and point `~/.claude/skills/web-ui-mastery` at the inner `skills/web-ui-mastery/` directory (that folder — the one holding `SKILL.md` — is the skill; the repo root is the plugin). For one project, drop that folder into the repo's `.claude/skills/`; it loads for every collaborator after the trust prompt.

### Codex

```bash
curl -fsSL https://raw.githubusercontent.com/SamuraiZac/web-ui-mastery/main/install.sh | bash -s -- --codex
```

Installs `/web-critique`, `/web-deslop`, `/web-envision` as Codex prompts in `~/.codex/prompts/` and adds a pointer to `~/.codex/AGENTS.md` so the skill loads for web-UI work.

### Cursor, Gemini CLI, Amp, Cline — anything that reads `AGENTS.md`

From your project root:

```bash
curl -fsSL https://raw.githubusercontent.com/SamuraiZac/web-ui-mastery/main/install.sh | bash -s -- --agents
```

Appends a block to `./AGENTS.md` telling the agent to read the skill for web-UI tasks.

### Optional auto-linting

Rename `hooks/hooks.json.example` to `hooks/hooks.json` and every HTML/CSS/JSX/TSX write is checked for generated-UI tells automatically (non-blocking; requires python3). The Claude Code plugin install picks this up when enabled.

## How to use it

No invocation syntax needed — describe the work and the skill routes itself into
one of five modes:

- **Generate** — "Design and build the landing page for a CLI tool that finds
  dead feature flags — the audience is engineers who distrust marketing." Full
  workflow: framing, lens selection, exemplar anatomy, derived tokens,
  lint-verified output.
- **Advise** — "I want design direction for our marketing site and app — don't
  build anything yet." Same framing and lenses, but the deliverable is
  principle-cited direction in prose; token/lint machinery is skipped. If you
  follow up with "now build it," the framing carries into Generate.
- **Critique** — "Review this page and tell me honestly if it looks
  AI-generated." Runs the slop linter in the right context, then a six-step
  review. Also available directly as `/web-critique <file-or-description>`.
- **Deslop** — "My landing page is centered-hero-gradient-three-cards. Strip the
  generic tells without changing what it says." Linter → targeted fixes →
  re-lint. Also `/web-deslop <file>`. Small asks stay small: a component fix
  will not summon the full design-system ceremony.
- **Envision** — "What does a news homepage look like when an AI briefing reads
  the stories first?" Weights the paradigm thinkers (Victor, Kay, Raskin, Yuan)
  and keeps a standards-shaped ladder back to something buildable. Also
  `/web-envision <topic>`.

Things worth asking for explicitly:

- **A token system**: "Give me the complete token system for a payroll product
  for restaurants: trustworthy, warm, light and dark." You get a full OKLCH
  system derived from the brief — hue, temperature, density, and register are
  argued, not picked from a menu.
- **A design POV**: after any substantial session, the decisions land in
  `DESIGN-POV.md` in your project; later sessions read it and treat past
  decisions as binding, so the site and app stay one product across weeks.
- **The linter, standalone**: `python3 skills/web-ui-mastery/scripts/lint_slop.py
  --context site <file.html>` — deterministic checks for placeholder copy,
  suppressed focus, emoji feature bullets, unverifiable social proof, missing
  viewport meta, placeholder-as-label forms, and more.

## What's inside

```
web-ui-mastery/
├── install.sh                         Universal installer (Claude Code, Codex, AGENTS.md)
├── .claude-plugin/
│   ├── plugin.json                    Plugin manifest
│   └── marketplace.json               One-line /plugin install for Claude Code
├── commands/                          /web-critique  /web-deslop  /web-envision
├── hooks/hooks.json.example           Optional PostToolUse auto-lint
├── evals/                             14 graded briefs + trigger eval harness
└── skills/web-ui-mastery/
    ├── SKILL.md                       Router: registers, modes, workflow, lens matrix
    ├── exemplars/                     Four annotated working anatomies; every
    │   ├── landing-page.html          principle-bearing line cites its source.
    │   ├── saas-app-shell.html        landing-page includes a POV switcher: three
    │   ├── editorial-longform.html    different designs from one markup, proving
    │   └── pricing-page.html          anatomy is fixed and skin is derived
    ├── scripts/
    │   ├── derive_tokens.py           Full OKLCH token system from hue, temperature,
    │   │                              density, register: light+dark ramps, semantic
    │   │                              roles, type scale, spacing, radii, motion
    │   └── lint_slop.py               Deterministic detection of generated-UI tells,
    │                                  register-aware via --context site|app
    ├── templates/DESIGN-POV.md        Per-project design memory, read at session start
    └── references/
        ├── web-craft.md               Mandatory web mechanics + the 8-point final checklist
        ├── marketing-craft.md         Site register: narrative, hero honesty, persuasion ethics
        ├── application-craft.md       App register: density, keyboard, URL-as-state
        ├── accessibility.md           The hard checklist and final pass
        ├── synthesis.md               Steal-like-an-artist method + distance checks
        ├── critique-and-deslop.md     Review procedures + the two-register slop list
        ├── designers/                 34 masters, each split into principles /
        │                              moves to steal / never copy / questions
        └── studios/                   Stripe · web natives (Linear, Vercel, Notion,
                                       Figma) · editorial web (iA, The Pudding, NYT) · Fantasy
```

The roster, in five tiers. **Form and foundations:** Rams, Rand, Vignelli, the Eameses, Hara, Fukasawa, Carter, Kare, Tufte, Ive. **Paradigm and humane computing:** Kay, Raskin, Norman, Cooper, Victor, Yuan. **Web-native:** Reichenstein, Marcotte, Zeldman, Chimero. **Interaction inventors:** Ording, Matas, Brichter, Chaudhri. **Modern craft and futures:** Saarinen, Andersson, Freiberg, Kowalski, Coursey, Castilho, Taylor, Singer, Ryo Lu, Wiggins.

## How it works

1. Names the register — site (read once by many; typography and narrative carry it) or app (used daily by few; density and keyboard flow carry it) — then frames the problem before visuals, reading the project's `DESIGN-POV.md` if one exists and treating past decisions as binding.
2. Selects 2-3 masters as lenses via a brief-type matrix, deliberately mismatched so their tension produces original ideas instead of pastiche.
3. Adopts the nearest exemplar's anatomy and behavioral contracts; derives an original skin via `derive_tokens.py` rather than picking a style.
4. Writes an explicit point of view, generates, then verifies against reality: the linter must return zero severe findings in the right context, rendered output is judged against the eight-point checklist in `web-craft.md` (keyboard-only walkthrough, 375px pass, font-blocked pass, back-button pass, and more), and three distance checks test for originality.
5. Records the decisions in `DESIGN-POV.md` so the next session stays consistent.

## Why the roster is what it is

Every name earned inclusion by two tests: shipped or paradigm-defining work, and articulable reasoning that transfers to web UI. The four web-native additions are the people whose ideas the modern web is made of: Reichenstein (web design is 95% typography), Marcotte (responsive as an ethic, not a technique), Zeldman (standards and the web's grain), Chimero (edgelessness, designing for flux). Failures are documented alongside strengths (Snow Fall's imitators, scrolljacking, Notion's flexibility burden) because taste includes knowing where the masters went wrong. Every reference file ends with an explicit "never copy" list, so influence stays at the level of reasoning.

## Evidence

`evals/` contains 14 graded briefs spanning the modes and both registers, plus `evals/trigger/` — a 20-query harness measuring whether the skill fires when it should and stays quiet when it shouldn't (near-misses include SEO copy, PRDs, native apps, and pixel-copy requests). The methodology and its limits are stated in the eval files; independent numbers come from running the set in your own Claude Code.

## Extending

Add a master by following the shared file anatomy (core principles translated to web UI, signature moves to steal, never copy, interrogation questions), then add them to the tier list and, if they fit a brief type, the lens matrix in SKILL.md. New exemplars must pass `lint_slop.py` in their register with zero severe findings and justify any warnings in comments.

MIT licensed.

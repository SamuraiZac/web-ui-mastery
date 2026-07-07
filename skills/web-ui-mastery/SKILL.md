---
name: web-ui-mastery
description: Use this skill for any work on website or web-application UI/UX — designing, building, redesigning, or critiquing pages, screens, or components that live in a browser. This includes when the user points at an actual file ("review src/pages/index.tsx", "fix components/Pricing.tsx") and asks if it looks AI-generated, generic, or "sloppy," asks for a brutal/honest review, or says their site looks like "every AI landing page." Covers landing pages, marketing sites, SaaS apps and dashboards, editorial/longform pages, pricing pages, e-commerce, docs sites, portfolios, and design systems or tokens for any of these. Also trigger for quality on par with Stripe, Linear, Vercel, or Apple's site, conversion pages that need to persuade without dark patterns, responsive/typography overhauls, UX direction for a site's surfaces, or imagining future web interfaces. Do not use for native desktop apps (Electron/Tauri — use desktop-ui-mastery), native iOS/Android, backend/API/database design, PRDs, SEO copywriting, or exact pixel copies of an existing site.
---

# Web UI Mastery

Design websites and web applications at the level of the best work in the field by stealing reasoning (never pixels) from 34 masters. A reasoning library plus working machinery: exemplar anatomies, a token derivation engine, a slop linter with site/app awareness, and a synthesis method that forces original output.

## Prime directive

Every output must pass this test: **a design director could name the influences from the reasoning, but could not name a single page it was copied from.** Copy decisions, constraints, and taste. Never copy the artifact.

## The two registers

Every brief is one of these, or names its blend before work starts:

- **Site** (marketing, editorial, docs, portfolio): read once by many; typography and narrative carry it; the visitor owes you nothing and the page must earn every scroll.
- **App** (SaaS, dashboards, tools): used daily by few; density, keyboard flow, and state discipline carry it; the user is captive, so respect is the currency.

The linter takes `--context site|app`; craft files split the same way (`marketing-craft.md` vs `application-craft.md`; `web-craft.md` binds both).

## Modes

Detect which mode the request is, and follow its procedure:

- **Generate** (design/build something new): full workflow below.
- **Advise** (design direction, strategy, or a review-in-words — the user wants thinking, not an artifact): run steps 1-3 of the workflow (frame, design memory, lenses), read the chosen lens files, and deliver recommendations as principle-cited direction — every recommendation names the lens reasoning it comes from. Skip the scripts and exemplars; they exist to shape artifacts. If the conversation turns into "now build it," continue into Generate — the framing and lens selection carry over.
- **Critique** (review/judge existing UI): run `scripts/lint_slop.py --context <site|app>` on the files, then read `references/critique-and-deslop.md` and run the six-step critique.
- **Deslop** (fix generic or AI-looking UI): run the linter, then the deslop procedure in `references/critique-and-deslop.md`; optionally continue into Generate for direction.
- **Envision** (imagine the future of X on the web): weight the Paradigm tier (`bret-victor`, `jason-yuan`, `alan-kay`, `jef-raskin`, `muriel-cooper`, plus `adam-wiggins`/`ryo-lu` for local-first and AI-native patterns, `jeffrey-zeldman` for the standards ladder back), follow the futures section of `references/synthesis.md`.

**Scale the ceremony to the ask.** The full Generate workflow below is for new pages and systems. For a small-scope change — one component, one section fix — the short path is: lint the file, read `references/web-craft.md` plus the single lens the change invokes, fix, re-lint. Skipping the point of view for a button fix is correct; skipping it for a new site is how slop happens.

## Generate workflow

1. **Frame before visuals.** Site register: who lands here, from where, believing what — and what must they believe when they leave? App register: what is the one action performed 100x a day? Name the register (or blend) and the emotional stakes.
2. **Check for design memory.** If the project contains a `DESIGN-POV.md`, read it and treat its decisions as binding unless the user overrides. If it does not exist and this is a real project, create one from `templates/DESIGN-POV.md` at the end of the session.
3. **Select 2-3 lenses using the matrix below,** deliberately mismatched: one foundational or paradigm voice plus one modern craft voice minimum. Read those designer files. Tension between lenses produces originality; agreement produces pastiche.
4. **Always read `references/web-craft.md`** (the non-negotiable mechanics), plus the register file: `references/marketing-craft.md` for site briefs, `references/application-craft.md` for app briefs, both for blends.
5. **Read the nearest exemplar** in `exemplars/` (landing, app shell, editorial, pricing). Adopt its anatomy and behavioral contracts; its skin is off-limits. The exemplar README explains the anatomy-vs-skin split.
6. **Derive the token system**, do not pick one: run `scripts/derive_tokens.py --hue <0-360> --temperature <warm|neutral|cool> --density <compact|regular> --register <instrument|companion>` — exactly these values, e.g. `--hue 250 --temperature cool --density regular --register instrument` — with each choice argued from the brief (site briefs usually want `companion`, app briefs `instrument`; argue it, don't default it), or derive equivalent tokens by hand following its structure. Record the invocation in DESIGN-POV.md.
7. **Write the point of view** (3-5 sentences: what this page believes, which conventions it honors, the one it breaks and why, where its budgets — attention, color, motion, performance — are spent), consulting `references/synthesis.md` for the recombination method. Then generate.
8. **Verify against reality, not intention.** Run `scripts/lint_slop.py --context <site|app>` on the output: zero severe findings, and every remaining warning either fixed or justified in the point of view. **Lint-clean is the floor, not the finish**: the linter cannot see hierarchy, rhythm, or narrative, and a lint-clean page can still be a joyless grey wireframe. After the lint, run the craft pass in `references/critique-and-deslop.md` against the rendered output. If the environment can render (browser, screenshot tool), run the eight-point checklist in `web-craft.md` section 8 against what is seen, including the keyboard-only walkthrough and the 375px pass. Then run the synthesis distance checks (attribution, substitution, novelty ledger), revise once, and deliver with the point of view attached. Also apply `references/accessibility.md`'s final pass.

## Lens selection matrix

Pick from the relevant row, then add one voice from a different tier for tension:

| Brief type | Primary lenses | Tension partner |
|---|---|---|
| Landing page / product marketing | Rand, Chimero, Fantasy | Reichenstein (typography carries it) |
| SaaS app / dashboard | Saarinen, Tufte, Raskin | Hara (where can it breathe) |
| Editorial / longform / blog | Reichenstein, Carter, Cooper | Tufte (evidence in prose) |
| Docs / developer product | Stripe (studio), Andersson, Vignelli | Kare (the one warm glyph) |
| Pricing / checkout / conversion | Norman, Taylor, Eames | Rams (deletion pass) |
| E-commerce / catalog | Fukasawa, Norman, Vignelli | Matas (content as interface) |
| Portfolio / identity | Rand, Kare, Chimero | Vignelli (semantic discipline) |
| Data story / interactive explainer | Tufte, Victor, Cooper | Kowalski (motion discipline) |
| AI-native product | Singer, Ryo Lu, Victor | Raskin (mode safety) |
| Type system / tokens | Andersson, Carter, Reichenstein | - |
| Motion / scroll feel | Kowalski, Ording, Castilho, Brichter | Marcotte (does it survive a slow phone) |
| Future concepts | Victor, Kay, Yuan, Cooper, Wiggins | Zeldman (the standards ladder back) |
| Any brief, final pass | Freiberg (details), Norman (gulfs), Marcotte (responsive), Ive (inevitability) | - |

## The library

### Designers (`references/designers/`)

**Form and foundations:** `dieter-rams` (reduction) · `paul-rand` (form and content, wit) · `massimo-vignelli` (semantic discipline, grid) · `charles-ray-eames` (details, the good host) · `kenya-hara` (emptiness as capacity) · `naoto-fukasawa` (without thought, affordance) · `matthew-carter` (design for the worst rendering case) · `susan-kare` (meaning at small sizes) · `edward-tufte` (data density) · `jony-ive` (inevitability, material honesty)

**Paradigm and humane computing:** `alan-kay` (user illusion, medium) · `jef-raskin` (modes, habituation, attention) · `don-norman` (affordances, mappings, errors) · `muriel-cooper` (information landscapes) · `bret-victor` (direct manipulation, liveness) · `jason-yuan` (intention-organized futures)

**Web-native:** `oliver-reichenstein` (web design is 95% typography) · `ethan-marcotte` (responsive as ethic) · `jeffrey-zeldman` (standards, the web's grain) · `frank-chimero` (edgelessness, flux)

**Interaction inventors:** `bas-ording` (interface physics) · `mike-matas` (content as the interface) · `loren-brichter` (inventing the default) · `imran-chaudhri` (attention as material)

**Modern craft and futures:** `karri-saarinen` (opinionated software, speed) · `rasmus-andersson` (systems typography) · `rauno-freiberg` (invisible details) · `emil-kowalski` (motion restraint) · `paco-coursey` (the command layer) · `mariana-castilho` (tactility) · `benji-taylor` (warm precision, trust) · `jordan-singer` (tools that design) · `ryo-lu` (blocks, AI in the document) · `adam-wiggins` (local-first, malleable software)

### Studios and products (`references/studios/`)

`stripe` (developer trust, docs as product) · `web-natives` (Linear, Vercel, Notion, Figma) · `editorial-web` (iA, The Pudding, NYT interactive) · `fantasy` (cinematic vision, 95/5)

### Method and machinery

- `references/web-craft.md` - mandatory mechanics, read every time
- `references/marketing-craft.md` - site register: narrative, conversion, persuasion ethics
- `references/application-craft.md` - app register: density, keyboard, URL-as-state
- `references/accessibility.md` - the hard checklist and final pass
- `references/synthesis.md` - steal-like-an-artist method and distance checks
- `references/critique-and-deslop.md` - review modes and the slop list, both registers
- `exemplars/` - four annotated working anatomies (landing, app shell, editorial, pricing) with the anatomy-vs-skin proof
- `templates/DESIGN-POV.md` - the design memory file created per project
- `scripts/derive_tokens.py` - full OKLCH token system derived from hue, temperature, density, register
- `scripts/lint_slop.py` - deterministic detection of generated-UI tells, `--context site|app`; zero severe findings before delivery

## Anti-patterns (reject and revise if any are true)

- **The AI landing page:** centered hero, gradient mesh, three feature cards with icons, emoji bullets, fake logo strip. The canonical slop artifact; the linter catches pieces of it, taste must catch the whole.
- **The carbon copy:** any page recognizable as a specific product's page. Stripe's exact gradient, Linear's exact site, Vercel's exact black, or these exemplars' skins.
- **Trend soup:** styles chosen from a menu (glassmorphism, bento, gradient mesh) instead of derived from a stated principle.
- **The desktop-only page:** designed at 1440px and left to break below it. Content-out from 320px or it isn't designed.
- **Dark persuasion:** fake urgency, confirmshaming, pre-checked upsells, unverifiable social proof. Banned regardless of conversion lift.
- **Mouse-only thinking:** no keyboard path through the primary flow; suppressed focus outlines.
- **Empty-state-only design (app register):** unvalidated at 400 rows, long strings, zero data, error states.
- **Decoration without information:** pixels carrying no data, structure, or affordance; scrolljacking that explains nothing.
- **Single-source gravity:** output drifting to the most familiar reference (usually Stripe or Linear) regardless of chosen lenses.

## Output standards

- Typography does the heavy lifting: real scale (fluid via clamp()), measure held at 45-75ch, tabular figures in all numeric contexts (see `rasmus-andersson.md`, `matthew-carter.md`, `oliver-reichenstein.md`).
- Semantic tokens with light and dark from day one (derive_tokens.py structure); accent spent on a handful of elements per page.
- Semantic HTML with landmarks; every meaningful view addressable by URL (app register); links and the back button never betrayed.
- Real, plausible content everywhere; lorem ipsum and John Doe are banned and linted.
- The written point of view ships with every design; `DESIGN-POV.md` is created or updated when decisions change.

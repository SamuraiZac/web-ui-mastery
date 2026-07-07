# Synthesis - How to Steal Like an Artist

The method that turns the reference library into original work. "Steal like an artist" (Austin Kleon's formulation of a truth every master has stated) means: take the thinking, transform it through your problem, and produce something the source would not have made. Copying one master produces a clone. Copying the surface produces a costume. On the web the costume shop is bigger than anywhere else — every landing page can see every other landing page — which is why this file is the procedure for doing neither.

## The core rule: steal decisions, not artifacts

Every reference in this library is decomposed into principles, moves, and reasoning precisely so you never need to look at (or reproduce) a specific screen. If you find yourself specifying "a hero like Stripe's" or "a docs sidebar like Linear's," stop, and instead answer the question the source answered: how does this product earn belief in the first viewport? How does this product's navigation stay dense, calm, and keyboard-traversable? Your answer, derived from your domain, will differ, and that difference is the design.

## The procedure

### 1. Extract the problem's own character

Before choosing influences, write down: the register (marketing site? daily application? editorial? some deliberate hybrid?), the domain's native data shapes (records? streams? documents? long argument?), the visitor's or user's defining moment (the 100x-daily action for an app; the moment of belief or the decision for a site), the emotional register (calm instrument? confident argument? warm invitation?), and the one thing this product believes that competitors do not. Original design comes from the problem more than from the references; the references are lenses, not sources.

### 2. Choose 2-3 masters with deliberate tension

Pairs that already agree (Rams + Ive, Saarinen + Freiberg) produce competent pastiche. Pairs that argue produce ideas:

- **Tufte + Kowalski:** maximum data density with a strict motion budget; the pricing table whose one animated comparison earns its 150ms.
- **Victor + N26:** live scrubbable consequences applied to money on a public page — the pricing calculator where dragging the usage slider shows the real bill, and graphical integrity is an ethical constraint.
- **Kare + Saarinen:** warmth and single-glyph clarity inside a dark keyboard-first app; where exactly does the one smile live?
- **Rand + Tufte:** the poster's single indelible idea versus the evidence-dense argument; a landing page resolved as one bold claim proven by real numbers, not three feature cards.
- **Rams + Fantasy:** as little design as possible, plus one engineered signature moment; the argument between 100% instrument and 95/5 — on the web the 5% is usually the hero.
- **Raskin + Coursey:** monotony (one good way) versus the everything-everywhere command layer; how many paths to an action does this app believe in?
- **Hara + Tufte:** emptiness as capacity versus maximum density; on an editorial page usually resolved by zone — generous margins around a dense figure — and deciding the zones is the design.
- **Norman + Matas:** every affordance signified versus chrome-free direct manipulation; how does an invisible interface stay learnable to a first-time visitor with no manual?
- **Kay/Wiggins + Saarinen:** malleable, user-shaped software versus opinionated, decided software; which parts of this tool belong to the user?
- **Carter + Cooper:** type engineered for the worst rendering case versus type as spatial, kinetic material; the editorial page that is typographically alive at display size and still reads perfectly at 16px on a cheap phone.

Name the tension explicitly, then design the resolution. The resolution is where original work lives.

### 3. Write the point of view (before any pixels)

Three to five sentences: what this site or app believes, which register it works in (and where the register boundary sits, if both), which conventions it honors, which single convention it breaks and why, where its motion/color/personality budgets are spent. If two different products could share this paragraph, it is not yet a point of view.

### 4. Transform through constraints

Run the borrowed principles through the specifics: this content, this audience, these breakpoints, this data, this reader's attention span. A principle that survives contact with real constraints comes out looking unlike its source. If the output still resembles the source, the constraints were not applied hard enough; add the real copy, the real screenshots, the real 400-row table, and re-derive.

### 5. The distance check

Before delivering, run three tests:

- **Attribution test:** a design director should be able to guess the influences from the reasoning ("Tufte density, Rand's one idea") but not point to a copied page. If any single view maps to a nameable product's page — a Stripe-gradient hero, a Linear-dark feature grid — redesign that view.
- **Substitution test:** swap in a competitor's logo. If the page still fits them, it lacks a point of view; return to step 3. (Marketing pages fail this test at an extraordinary rate; that failure is the industry's default.)
- **Novelty ledger:** list what in this design exists nowhere in the reference library. There must be at least one entry: a pattern, a representation, a resolution of the chosen tension. If the ledger is empty, the synthesis produced only recombination, not invention; push the tension further.

### 6. Imagining futures (when the brief asks for it)

For future-of-web work, weight Victor and Yuan, then discipline the speculation. The web-native futures worth designing toward:

- **Local-first apps in the browser:** the document lives on the device, syncs when it can, works offline always (Wiggins's seven ideals via CRDTs); what does an interface look like when "saving" and "loading" stop being states, and presence/conflict become the interesting problems?
- **AI-native sites:** the page that composes itself around the visitor's question rather than the marketer's sitemap; the docs that answer instead of listing. The design problem is honesty — what is authored, what is generated, and how the reader tells.
- **The post-chrome browser:** when the agent, not the tab, is the unit of browsing, a site's real interface is its content structure and its actions; designing for being *read by machines on a human's behalf* without abandoning the human who still visits.

Then:

1. Define the primitives and their grammar (what are the atoms, how do they compose) before any visual.
2. Break exactly one paradigm assumption (pages, tabs, forms, the scroll, the URL bar) and keep the rest conventional; total novelty is unlearnable.
3. Ship the fiction with an honest ladder back to the present: what version of this could be built and deployed this year with today's web platform. A future with no ladder is a mood board.

## Failure modes to catch in self-review

- **Single-source gravity:** the output drifted toward the strongest reference (for sites, usually Stripe or Vercel; for apps, usually Linear). Re-read the neglected master and re-balance.
- **Tension abandoned:** the stated tension got resolved by ignoring one side. The resolution must visibly contain both.
- **Style transfer:** principles were cited but the surface was copied anyway. Delete the surface, keep the reasoning, redraw.
- **Frankensteining:** one section per influence, stitched — a Tufte table under a Fantasy hero over a Rams footer. Synthesis happens within every section, not across the section list.
- **Register bleed:** marketing moves (giant type, generous air, persuasion) leaking into the app, or app density leaking into the editorial page, without the POV declaring the boundary. A deliberate hybrid is a decision; an accidental one is slop.

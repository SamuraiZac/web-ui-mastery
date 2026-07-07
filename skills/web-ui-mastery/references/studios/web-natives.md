# Web Natives - Linear, Vercel, Notion, Figma

The current masters of shipped web software. Four products that define what "great on the web" means right now, each for a different reason — two prove a browser tab can feel like an instrument, one proves marketing can be austere, one proves the ceiling is as high as native. Study the reasoning; the looks are all heavily imitated and therefore off-limits as surfaces.

## Linear - the opinionated instrument, in a browser

A project tracker that feels native despite being a web app, plus a marketing site that became the most-cloned template of its era. Teaches:

1. **Speed is achievable in a browser and therefore mandatory.** Sub-100ms optimistic interactions, local-first sync, no spinners on the hot path. Linear removed the excuse that "it's slow because it's web."
2. **Keyboard-first survives the browser.** Full shortcut coverage and Cmd+K as the verb surface, carefully negotiated around browser-reserved keys. A web app that ignores the keyboard is choosing to.
3. **Site and app as one voice.** The marketing site's density, type discipline, and dark tonality match the product exactly; the promise and the product are the same artifact. The meta-lesson: in a commodity category, feel is the moat, and the site is where feel is first felt.

## Vercel - black-and-white confidence

Developer-infrastructure marketing stripped to monochrome, Geist type, and live demos. Teaches:

1. **Subtraction as authority.** Near-total absence of color, illustration, and ornament signals "the work speaks." This only holds because the pages are dense with real, specific, verifiable content — austerity over thin content is just emptiness.
2. **Design engineering as a culture, not a handoff.** Vercel's designers ship production code; the polish lives in interaction details (hover physics, live deploy demos) no spec could transmit. Steal the org lesson: web craft happens in the medium, not in mockups of it.
3. **The demo is the hero.** Deployments running live on the homepage. When the product's value is speed, show the speed; never narrate what you can demonstrate.

## Notion - approachable density

An all-purpose workspace that made a block-based document editor feel friendly to non-technical users. Teaches:

1. **One primitive, infinitely composed.** Everything is a block; one manipulation grammar (drag, slash-command, transform-in-place) scales to databases, boards, and wikis without new UI concepts. The Raycast economy lesson, applied to documents.
2. **Soft surfaces can carry serious density.** Generous line-height, warm neutrals, and small illustrations make a dense tool read as calm. Approachability is a typography-and-spacing decision, not a feature-removal decision.
3. **The failure to learn from:** flexibility as user burden. Notion pushes structure decisions onto users, and many workspaces rot into unnavigable sprawl. Infinite composability needs stronger defaults than Notion ships; opinionated templates are load-bearing, not garnish.

## Figma - proof the ceiling is high

A full multiplayer creative tool — canvas rendering, vector editing, live cursors — living in a browser tab, which killed a desktop incumbent. Teaches:

1. **The browser is not the limit.** WebGL/WASM rendering with native-grade performance ended the "serious tools must be native" era. Never design down to an assumed web ceiling; the ceiling is your engineering budget.
2. **The URL is a superpower native apps lack.** Any design, any comment, any frame is a shareable link. Figma's collaboration dominance is downstream of URL-addressable state — make everything in a web app linkable (see web-craft.md §4).
3. **Multiplayer presence as ambient trust.** Live cursors and avatars make collaboration legible without ceremony. In any shared surface, show who is here and what they touch.

## Cross-cutting synthesis

All four converge on: performance treated as identity, one master interaction primitive, state addressable by URL, and craft executed in code rather than handed off. They diverge on tone — instrument (Linear), monolith (Vercel), companion (Notion), workshop (Figma). The divergence is the design space this skill should explore; the convergence is the floor it should never go below.

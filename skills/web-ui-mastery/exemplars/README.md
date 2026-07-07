# Exemplars - Anatomy, Not Looks

Four annotated, working reference implementations of the surfaces web design most often gets wrong — two in the marketing/editorial register, one application, one conversion surface. Every principle-bearing line cites its source file in the references library.

**These are anatomies to learn from, never skins to ship.** The proof is built into `landing-page.html`: a POV switcher renders three entirely different designs from the same markup by swapping tokens only. Anatomy is fixed; skin is derived. Derive yours with `scripts/derive_tokens.py` and record the choice in `DESIGN-POV.md`.

| File | Register | Teaches |
|---|---|---|
| `landing-page.html` | site | Marketing narrative anatomy: the argument structure (claim, proof, objection, ask) instead of interchangeable section bands, honest trust signals, one signature moment, and the anatomy-vs-skin proof (the POV switcher) |
| `saas-app-shell.html` | app | Web application shell: sidebar-vs-topbar decision made and justified, density band, URL-as-state, focus management, honest sync state, designed empty/loading/error/offline states |
| `editorial-longform.html` | site | Reader-first article: measure and rhythm, a real heading outline, figures placed in the argument not floated beside it, restrained motion, reading experience that survives 16px on a cheap phone |
| `pricing-page.html` | site | Conversion surface with honest persuasion: comparable plans without dark patterns, the recommended tier argued not shouted, tabular figures in the comparison, every claim sourced or absent |

All four pass `scripts/lint_slop.py` (with the matching `--context site|app` flag) with zero severe findings. The remaining warnings are deliberately left in and justified in comments, modeling the correct response to a lint warning: name it and defend it in writing, or fix it. Never silently ignore it.

How to use during generation: read the exemplar closest to the surface being designed, adopt its anatomy and behavioral contracts, then derive an original skin from the brief's point of view. If the output could be mistaken for the exemplar's skin, the derivation step was skipped.

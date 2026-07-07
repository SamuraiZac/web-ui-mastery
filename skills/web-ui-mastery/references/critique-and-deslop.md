# Critique and Deslop - Review Modes

Two review procedures. Critique judges a design against the masters' bar and says what to fix. Deslop is narrower: it hunts the specific tells of generated or templated web UI and strips them. Run deslop before critique when reviewing AI-produced surfaces. Both start by identifying the register — marketing/editorial site, working application, or a deliberate hybrid — because the slop lists differ and applying the wrong one produces false findings (whitespace is generous on a landing page and negligent in a data tool).

## The web slop list (tells of generated UI)

Generated web UI converges on a recognizable statistical center per register. Hunt these specifically.

### Site slop (marketing and editorial)

**Layout tells**
- Centered hero + gradient background + three feature cards in a row: the statistical center of every generated landing page. Its presence is not automatically fatal; its unexamined presence is.
- Identical section rhythm all the way down: full-width band, centered heading, centered subheading, grid of cards, repeat — no argument, just alternating backgrounds.
- Emoji as bullet points or section markers (🚀 ✨ 💡) standing in for real iconography or, better, no iconography.
- Every section title in the same size with the same centered treatment; no typographic argument, no hierarchy of claims.

**Trust tells (the honesty failures)**
- Fake logo strips: grayscale logos of companies with no stated relationship to the product.
- Unverifiable claims: "Trusted by 10,000+ developers", "99.9% uptime", "#1 rated" with no source, no link, no methodology.
- Testimonial carousels with stock faces and names like "Sarah J., Marketing Director."
- Lorem ipsum, [placeholder], or template copy anywhere in a shipped page.
- Dead footer links: a five-column footer of "Careers / Press / Partners" pointing at `#`.

**Behavioral tells**
- Scrolljacking: hijacked scroll speed, forced full-page snap sections, scroll-triggered animation the reader cannot opt out of.
- Cookie-consent hostility: the banner that covers content, buries "reject" three clicks deep, or reappears every visit — a dark pattern wearing compliance clothing.
- Autoplaying video or carousels with no pause; parallax ignoring prefers-reduced-motion.

### App slop (working applications)

**Layout tells**
- Marketing whitespace inside a dense tool: 96px section padding, 20px body text, and card grids where a daily user needs a table.
- Every region rendered as a card with identical radius, shadow, and 16-24px padding.
- Three-stat cards in a row at the top of every dashboard, each with icon, label, big number, delta badge.
- Sidebar with icon+label rows all at equal weight, no sections, no counts.

**Behavioral tells**
- Suppressed focus outlines (`outline: none` with no replacement) — the single most common generated-app accessibility injury.
- Mouse-only interactions: hover-only reveals with no keyboard path, drag with no alternative, right-click menus with no visible equivalent.
- Placeholder-as-label forms: the label vanishes the moment the user types, and fails contrast before that.
- Skeleton screens that lie: shimmer shapes that match no real content, or skeletons that appear for 80ms flashes.
- Infinite spinners: waits with no timeout, no error state, no cancel — the request died and the UI never noticed.
- Buttons without pressed states; inputs without error states; tables without empty, loading, and overflow states.

**Both registers**
- Default-blue or purple-gradient accent; accent spent on 15 elements per screen.
- Inter/system font at one size for everything; no tabular figures in numeric columns.
- Badge and pill overuse: statuses, counts, and labels all rendered as colored pills.
- Truncation untested: no long-string handling anywhere.
- "John Doe", "$1,234.56", "Dashboard" as the page title.

## Deslop procedure

1. Identify the register (site, app, or hybrid with a declared boundary); select the applicable slop lists.
2. Run `scripts/lint_slop.py --context site|app` on the target files and inventory its findings plus manual violations from the lists above.
3. Fix in this order: **content honesty first** (kill fake logos, unverifiable claims, lorem ipsum, dead links — for apps, content realism: real names, real magnitudes), then layout anatomy (kill the centered-hero-by-default or the card-everything), spacing hierarchy, accent discipline, type scale (registers for sites, compact sizes + tabular figures for apps), interaction states (hover, focus, pressed, empty, error, loading), consent/motion hostility removal, then decoration removal (Tufte pass).
4. Do not add style during deslop. Deslop returns the design to honest zero; direction comes after, from the chosen lenses.
5. Rerun `scripts/lint_slop.py` with the same `--context` to confirm zero severe findings.

## The craft pass (what the linter cannot see)

A design can pass every mechanical check and still be a wireframe wearing tokens. Judge the RENDERED output, never the code, against these:

1. **Type has registers, not just sizes.** Somewhere on the page there is a display moment (a claim set with conviction, a large number, a title) and somewhere there is quiet meta text, and the distance between them is unmistakable. If every piece of text is one size and one grey, the design has a scale, not a hierarchy.
2. **The signature element dominates the squint test.** Whatever the point of view named as the one expressive element must be the first thing a blurred screenshot shows.
3. **Controls are designed, not defaulted.** Browser-default selects, checkboxes, and inputs in a crafted surface read as prototype. Style them as a coherent family or use genuinely native controls deliberately, never the unstyled middle.
4. **Tables and lists have headers, alignment logic, and emphasis rules.** Numbers right and tabular, labels left, one deliberate emphasis channel, everything else recessive.
5. **Zones separate visibly.** On an app: rail, canvas, header, inspector read as distinct regions through tone steps or structure. On a site: the sections advance an argument, not a rhythm — if every band is interchangeable, the page has a template, not a narrative.
6. **Realistic load, always.** Apps judged at 400 rows; sites judged with the real copy, real product screenshots, and the real cookie banner in place — not the idealized empty frame.
7. **The substitution test on the pixels.** Cover the product name: does the rendered surface itself express the stated point of view, or does only the write-up? A point of view that lives in the comment block and not in the pixels is a wireframe with a manifesto.

If any of these fail, the design goes back for a craft revision before delivery. This pass happens by looking at a render or screenshot, never by re-reading the CSS.

## Critique procedure

Structure every critique in this order, and be willing to fail a design:

1. **Point of view.** Can the design's belief be stated in one sentence from looking at it? If two products could share the read, the design fails here regardless of polish. Name the register and whether it is held consistently.
2. **The defining action.** For an app: the 100x-daily action, its friction measured (clicks, keystrokes, latency). For a site: the moment of belief and the path to the one conversion that matters, friction measured the same way. This is the heart of the review.
3. **Mechanics** against the applicable checklist — application-craft.md §8 for apps, the accessibility pass for both — reported as pass/fail per point.
4. **Lens fidelity.** Which masters does the design implicitly invoke, and would each sign it? Cite the specific principle upheld or violated (fails Tufte: legend instead of direct labels; fails Rand: three ideas fighting where one should rule).
5. **Distance check** from `synthesis.md`: attribution, substitution, novelty ledger.
6. **Verdict and top three.** Approve, approve-with-changes, or redo, plus the three highest-leverage fixes, each tied to a principle, not a preference.

Critique tone: specific, cited, unsparing, and constructive. Never pad with praise; when something is strong, say precisely why in one sentence and move on.

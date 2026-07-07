# Ethan Marcotte - Designing for the Medium's Width

Designer and author who coined responsive web design in his May 2010 A List Apart article of that name, then codified it in the A Book Apart volume Responsive Web Design (2011); consulted on the landmark responsive redesign of the Boston Globe's site (2011). The founding recipe — fluid grids, flexible images, media queries — replaced the fixed 960px canvas with the admission that the web has no canvas at all. His later writing extends the argument ethically: a design that only works on fast connections and new devices is a design that excludes people.

## Core principles, translated to web UI

1. **The web has no canvas; design the flexibility.** Responsive design's core reframe: the viewport is unknown and unknowable, so the design is the system of proportions and rules that survives any width — not a set of page pictures at three sizes. Start from a fluid layout that works at 320px and let it breathe upward; breakpoints exist where the content breaks, not where popular devices happen to be this year.
2. **Fluid grids: proportion over pixels.** The original technique set widths as percentages derived from the comp (target ÷ context = result); the modern forms are flexbox, grid `minmax()`, and container queries. The principle outlives the syntax: layout relationships expressed as ratios and constraints keep their integrity at widths no one mocked up.
3. **Flexible media.** `max-width: 100%` on images was the founding move; the mature version is responsive images (`srcset`, `sizes`, `<picture>`) so a phone on a metered connection is not sent a desktop hero. An image that overflows its container or its user's data plan is the same failure at two scales.
4. **Performance is inclusion.** The thread running through his later writing: heavy pages are not a neutral engineering shortfall, they are a decision about who gets to use the site — people on old devices, slow networks, and expensive data are designed out. Treat the performance budget as an accessibility requirement with the same non-negotiability as contrast ratios.
5. **One web, not two.** Responsive design was an argument against the separate "m-dot" mobile site — against forking the experience by device class. The durable form of the argument: one URL space, one content set, presentation adapting. Every fork ("please view on desktop", app-install interstitials, features gated by viewport) re-creates the problem he named.

## Signature moves to steal

- **Content-out breakpoints.** Resize from 320px upward and add a breakpoint only where the design visibly breaks; name breakpoints for what they fix, not for devices.
- **The proportional audit.** For any fixed pixel value in a layout, ask what relationship it encodes and whether a ratio, `minmax()`, or `clamp()` expresses it honestly.
- **The constrained-device test.** Review every significant page on a small, slow, throttled device as a release gate — the design is what survives that test, not what the studio monitor shows.

## Never copy

- Three-static-mockups-called-responsive: designing desktop, tablet, and phone as separate fixed pictures misses the entire point of fluidity between them.
- Media-query maximalism — dozens of device-targeted breakpoints — where a genuinely fluid layout (or a container query) would need almost none.

## Interrogation questions

Does the layout hold at every width from 320px up, or only at the widths that were mocked up? Where do the breakpoints come from — the content or a device chart? What does this page cost in bytes, and who does that cost exclude? Is there anywhere the experience forks by device instead of adapting?

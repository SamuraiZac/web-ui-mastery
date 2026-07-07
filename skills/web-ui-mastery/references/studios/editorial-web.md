# Editorial Web - iA, The Pudding, NYT Interactive

The masters of reading and explaining on the web. Where product files teach interaction, this file teaches the older web craft: setting text people finish, and using the scroll to make data understood. Any longform page, blog, docs prose, or data story should pass through this lens.

## iA (Information Architects) - reader-first typography

The Zurich/Tokyo studio behind iA Writer and the most-cited essays on web typography ("Web Design is 95% Typography"). Teaches:

1. **The measure is the design.** 55-75 characters per line, non-negotiable. Most layout decisions on a text page exist to protect this number at every viewport; when a container fights the measure, the container loses.
2. **Body size set for reading distance.** Text sized so a reader at arm's length reads effortlessly — in practice 18-22px body on desktop, never the 14px UI default. Line-height ~1.5, paragraph spacing doing the rhythm work, one type family doing the identity work.
3. **Interface deference.** In iA Writer the chrome disappears while writing. Editorial translation: on an article page, nav, share buttons, and related-content modules are guests. Anything that persists on screen while reading must justify itself against the text it occludes.

## The Pudding - scrollytelling with a causal spine

The essay collective that made data journalism a web-native genre. Teaches:

1. **Scroll as an explanation device, not a decoration device.** In a Pudding piece, each scroll step changes the visualization *because the argument advanced* — the reader's scroll position corresponds to a step in the reasoning. The test to steal: if the steps were shuffled, would the piece break? If not, the scroll choreography is decoration and should be cut.
2. **One dataset, one question, one answer.** Each essay commits to a single animating question and lets the data structure the narrative. Scope discipline is what makes the interactivity feel effortless.
3. **Show your work.** Methods sections, published data, honest caveats about what the data can't say. Credibility is part of the design; an interactive that hides its methodology reads as advertising.

## NYT interactive graphics - the Snow Fall lineage

"Snow Fall" (2012) fused longform text with full-bleed video, maps, and animation, and won a Pulitzer. Teaches, including by what came after:

1. **When it worked:** the multimedia was subordinate to a strong story — each embedded graphic answered a question the prose had just raised (where is this couloir? how did the slab release?). Media as figure, prose as spine.
2. **When it became a genre cliché:** hundreds of "snowfallen" imitations applied the treatment to stories that didn't need it — parallax for parallax's sake, autoplaying video interrupting reading, effects as prestige signaling. The documented failure: within two years the NYT's own graphics desk moved back toward simpler, faster, mostly-static charts, having measured that clarity beat spectacle. The treatment is not the achievement; the fit is.
3. **The chart that needs no scroll is better than the scroll that needs a chart.** NYT's most-shared graphics are often single, dense, self-explanatory statics. Reach for scrollytelling only when the explanation is genuinely sequential.

## Signature moves to steal

- **Figures in the prose flow.** Charts and images placed at the exact sentence they support, sized to the argument (full-bleed only for genuinely spatial content), always with a real caption. Never a decorative image break.
- **The sticky-graphic / scrolling-prose pattern.** Visualization pinned, text steps scrolling past, each step mutating the graphic. The one scroll-linked pattern with a proven comprehension payoff.
- **Progress honesty.** Reading time up front; a quiet progress indicator on long pieces. Respecting the reader's time budget is an editorial feature.

## Never copy

- **Scrolljacking** — hijacking scroll speed or direction so the page scrolls "cinematically." The canonical editorial-web failure: it breaks the reader's most-practiced gesture, breaks keyboard/assistive scrolling, and every A/B-tested implementation has shed readers. Scroll-*linked* effects (position drives state) are legitimate; scroll-*replaced* is a bug.
- The Pudding's visual whimsy without their methodological rigor — hand-drawn charts over weak data read as evasion.
- Snow Fall's full-bleed multimedia treatment as a default article template. It was designed for one 17,000-word story with original video; applied to a 900-word post it is pure loading-time debt.

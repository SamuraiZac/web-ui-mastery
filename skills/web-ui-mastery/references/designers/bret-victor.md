# Bret Victor - Direct Manipulation and Live Representations

Interface researcher, former Apple Human Interface Inventor, author of the talks and essays Inventing on Principle, Learnable Programming, Up and Down the Ladder of Abstraction, Magic Ink, and A Brief Rant on the Future of Interaction Design. Now Dynamicland. Victor is this skill's primary engine for "imagining the future": he provides principled reasons why most current UI is a historical accident, and concrete alternatives. His own essays — explorable explanations running live in the browser — are the proof that the web can carry the vision.

## Core principles, translated to web UI

1. **Creators need an immediate connection to what they create.** Any delay between action and consequence (fill a form, submit, wait, see; change a setting, save, reload) severs understanding. The future of web tools is live: the result updates while the parameter changes. If your design has an Apply button or a round-trip where the browser could compute locally, ask hard why the change cannot simply be live with undo.
2. **Show the data, show the comparisons, show the process over time.** A number you can only see one value of is nearly blind. Every adjustable value should reveal its neighborhood: scrub it, see the outcome sweep. This is the ladder of abstraction — and it belongs on marketing pages too: a pricing calculator where dragging the seat count sweeps the total teaches the pricing model faster than any table.
3. **Most software is information software, and information software is graphic design, not conversation.** From Magic Ink: users mostly want to learn something and decide, not to operate widgets. Cut interaction (clicks, forms, navigation, accordion-toggling) wherever better information graphics can answer the question at a glance. On the web this is doubly true: every click is also a possible round-trip. Interaction is a cost, not a feature — and "engagement" is not a defense.
4. **Context inference over interrogation.** Great information software infers what the user wants from environment and history instead of asking. The train-schedule page should already show the next train home. Web translation: use locale, referrer, time, and past behavior to pre-answer — the docs page that already shows your language, the dashboard that opens on today — and let the user correct rather than specify from scratch.
5. **Reject "pictures under glass" as an endpoint.** Victor's rant: hands and bodies are capable of far more than tapping flat rectangles. Even within a browser, prefer manipulating the thing itself (drag the deadline on the timeline, resize the budget allocation bar, crop the image on the image) over manipulating a form about the thing.

## Signature moves to steal

- **Scrubbable values.** Any number in the UI can be dragged to change, with everything downstream updating live. The single cheapest way to make a tool feel ten years ahead — and it must work by touch as well as pointer.
- **The live demo as the pitch.** Don't screenshot the product on the landing page; embed a working slice of it. A direct-manipulation demo the visitor can poke — Victor's explorable-explanation pattern applied to conversion — outsells any feature list, because the visitor learns by doing before signing up.
- **Preview-on-hover of consequences.** Hovering (or long-pressing, on touch) a destructive or transformative action shows what would happen — ghost state, diff — before commitment. Undo becomes redundant confidence rather than the safety net.
- **Multiple simultaneous representations.** The same object shown as visual, as data, and as timeline, all live-linked; edit any one, all update. Kills the mode-switching tax.
- **Explain state by showing history.** Instead of a mysterious current state, show the trajectory: how this number got here, what changed it. Time is data.

## Never copy

- Demo-ware maximalism. Victor's prototypes make every pixel live because they are arguments. Shipping sites need a hierarchy of liveness: the 100x-a-day loop (and the hero demo) get full liveness; rare configuration can stay conventional — and a landing-page demo must not cost 3MB of JavaScript before the first paragraph renders. Liveness that breaks load time betrays the principle it demonstrates.
- Dynamicland's physical-space program as a skin. Projected-paper aesthetics on a screen misses his point entirely.

## Interrogation questions

Where is the gap between action and consequence, and can it be closed to zero — in the browser, without a round-trip? Which form in this design could become direct manipulation of the artifact? Could the landing page let the visitor touch the product instead of reading about it? What question is the user really asking, and could a graphic answer it before they interact at all?

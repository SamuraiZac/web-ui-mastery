# Rauno Freiberg - Invisible Interaction Details

Staff design engineer at Vercel, previously at The Browser Company designing and building the Arc browser; author of the essay "Invisible Details of Interaction Design", the craft catalog at rauno.me, the open Web Interface Guidelines, and the interaction manual Devouring Details. Freiberg's territory is the last 10% of feel: the hover states, focus rings, selection behaviors, and micro-timings that users never consciously notice but that entirely determine whether a site feels crafted or cheap. This file is the checklist voice of the skill — and his Web Interface Guidelines are written for exactly this medium.

## Core principles, translated to web UI

1. **Interfaces are physical systems.** Metaphors of weight, momentum, and continuity make software comprehensible: things come from somewhere and go somewhere; nothing teleports. Every appearance and disappearance should answer "from where?" and "to where?", even with a 120ms fade-and-shift — including across page navigations, where a view transition can carry the answer.
2. **The details are not polish, they are the design.** A product with correct structure but dead interactions reads as a prototype. Budget the interaction pass as a first-class phase, with its own review — on both registers: a marketing page's link underlines and form errors deserve it as much as an app's rows.
3. **Feedback within 100ms, always.** Every press, drag, and keystroke produces immediate acknowledgment: a pressed state, an optimistic update, a cursor change. On the web add the navigation case: a clicked link shows intent instantly (pending state, top progress) even when the network is slow. Silence after input is the strongest cheapness signal that exists.
4. **States are the design surface.** Default, hover, active, focus-visible, selected, disabled, loading, error, empty, overflowing — plus the web's own: visited, no-JS-yet, fonts-still-loading, offline. A component is not designed until all its states are; most cloned-looking UI copied only the default state, on desktop, with the fonts already cached.
5. **Respect the platform's reflexes.** The web's reflexes are sacred: links open in new tabs with Cmd-click, the back button always works, scroll restoration is preserved, text is selectable in content (and not on buttons), zoom is never disabled, the URL reflects where you are. Fighting these burns trust invisibly and breaks accessibility loudly.

## Signature moves to steal (the checklist)

- **Focus-visible done properly.** A high-contrast 2px ring via `:focus-visible`, offset from the element, appearing for keyboard navigation. Never `outline: none` without replacement. Tab through the entire site as a test.
- **Hover reveals, never layout shifts.** Row actions appear on hover via opacity, reserved space, or overlay; the row must not change height — and every hover-revealed action needs a touch-reachable route, because half the audience has no hover.
- **Hit targets larger than visuals.** Small icons get padded hit areas: ~24px minimum with a mouse, 44px for touch. Fitts's law is a law, and on the web both pointers arrive.
- **Interruptible, redirectable motion.** Animations driven by springs or cancellable transitions so a second click mid-animation retargets instead of queueing. Queued animation feels like lag.
- **Optical over mathematical alignment.** Nudge icons next to text baselines, compensate glyph side-bearings, center triangles by their visual mass. Trust the eye over the number.
- **Semantic HTML as the free layer of craft.** Real `<button>`, `<a href>`, `<label>`, and `<form>` elements buy keyboard handling, focus, and screen-reader behavior for nothing; div-with-onClick forfeits all of it and must rebuild it by hand.
- **Scroll position and selection persistence.** Back and forward restore exactly where the user was, at the same scroll offset. Losing scroll state tells users their attention is disposable.

## Never copy

- His published component recipes wholesale (they are widely recognized in the craft community; direct lifts are identifiable).
- Detail obsession before structure. Freiberg's layer is the final 10%; applying it to a wrong information architecture — or a page that fails its performance budget — is lacquering a bad chair.

## Interrogation questions

Tab through every page: is focus always visible and logical? Does anything appear or vanish with no spatial explanation? Does the back button restore scroll and state everywhere? What acknowledges each input within 100ms — including clicks on slow-network links? Does every hover affordance have a touch equivalent?

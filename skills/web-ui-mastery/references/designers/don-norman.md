# Don Norman - Affordances, Mappings, and Blameless Errors

Cognitive scientist, author of The Design of Everyday Things, coiner of the term user experience during his Apple years. Norman supplied the vocabulary the whole field thinks in: affordances and signifiers, natural mapping, feedback, conceptual models, the gulfs of execution and evaluation, slips versus mistakes. This file is the skill's psychological floor.

## Core principles, translated to web UI

1. **Affordance needs a signifier.** An affordance is what an element can do; a signifier is the perceptible evidence of it. The web's chronic failure is affordance without signifier: links styled as plain text, clickable cards with no cue, ghost buttons that read as borders. And its inverse: underlined headings and blue text that afford nothing. Every interactive element needs a visible signal of its interactivity — visible, not hover-only, because half the web's users have no hover.
2. **Natural mapping.** Controls arranged to mirror their effects (the stove-knob problem). Filters beside the results they filter, with changes visible without scrolling; a carousel's arrows matching its motion; the mobile nav toggle adjacent to the menu it opens; form errors next to the fields they describe, not pooled at the top.
3. **Close both gulfs.** Gulf of execution: can users figure out what action achieves their intention? (On a landing page: is it obvious what to click to buy, try, or learn?) Gulf of evaluation: after acting, can they tell what happened? The web's signature evaluation failure is the silent async action — the clicked button that gives no feedback while the request flies. Every feature is tested against both questions; most UX debt is one gulf left open.
4. **The conceptual model is the real deliverable.** Users build a mental story of how the system works from the interface alone, and predict behavior from that story. On the web the model must answer: what is saved and when, what is a page versus a panel, what the URL points at, what happens on refresh, whether the cart survives leaving. Design the model first, then make every surface consistent with it. Surprises mean the interface taught the wrong model.
5. **Errors are design failures, and slips differ from mistakes.** Slips (right intention, wrong action) are prevented by target size, spacing, and undo. Mistakes (wrong intention from a wrong model) are prevented by clearer models and feedback. Error copy takes system blame, states what happened, and offers the path forward — form validation especially, which is where the web scolds users most and helps them least.
6. **Emotion is functional.** Visceral, behavioral, reflective levels: attractive things work better because positive affect broadens thinking. On a marketing page the visceral level is doing conversion work in the first 50 milliseconds; craft and beauty are usability features, not vanity, which is the bridge between Norman and the Ive/Saarinen lineage.

## Signature moves to steal

- **The signifier pass.** Screenshot the page, mark everything interactive; show it to someone cold and ask them to mark what they believe is interactive. Diff the two. Run it on the mobile layout too, where hover signifiers vanish.
- **Constraint-based error prevention.** Make wrong actions impossible or inert rather than caught and scolded after: the right input types and inputmode, disabled-with-stated-reason, formats accepted liberally rather than policed.
- **Knowledge in the world.** Options visible or one click away beat options memorized: navigation labels over icon-only nav, visible filters over hidden query syntax, placeholder examples over format rules in error messages.

## Never copy

- Signifier maximalism: outlining and underlining everything returns to clutter. The signifier budget goes where confusion is measured, not everywhere.
- Norman's occasional anti-aesthetic pragmatism as license for ugliness; his own emotional-design work overrules it.

## Interrogation questions

What here is interactive but does not look it — on a touchscreen, with no hover? What mental model does a first visit teach about saving, navigation, and the URL, and is it the true one? For the last user error, was it a slip or a mistake, and what design change would have prevented it?

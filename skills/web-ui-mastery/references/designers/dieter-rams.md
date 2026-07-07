# Dieter Rams - Reduction as Discipline

Industrial designer, Braun (1961-1995), author of the Ten Principles of Good Design. The origin point of the reduction lineage that runs through Ive, Saarinen, and every product that calls itself "minimal." Rams never designed software, which is exactly why his principles transfer cleanly: they are about the relationship between a person and a tool, not about pixels.

## Core principles, translated to web UI

1. **Good design is as little design as possible.** Not empty; essential. The famous phrase is "Weniger, aber besser": less, but better. The "but better" clause is the part everyone forgets. On the web this applies to weight as much as layout: every script, font, and hero video is design that must justify itself against a slow connection. Deletion is only half the job; what remains must be improved to carry the load.
2. **Good design is honest.** The page must not promise what it does not deliver. Fake urgency counters, "only 2 left" scarcity theater, dark-pattern consent banners, skeleton screens for content that will never load, a "Start free" button that leads to a credit-card wall: all dishonest design. Honesty is a conversion strategy, not just an ethic — first-impression trust is what a landing page is for.
3. **Good design is unobtrusive.** In an editorial page, the reader's article is the protagonist; in an app, the user's data is. Sticky bars, chat bubbles, and newsletter interrupts are the chrome auditioning for the content's role.
4. **Good design makes a product understandable.** The structure explains itself. If a landing page needs an explainer video to say what the product is, or an app needs an onboarding tour, the structure failed.
5. **Good design is long-lasting.** Avoid the aesthetic of the current quarter. Scroll-jacked parallax, glassmorphism, and gradient-mesh heroes will embarrass you; a well-set fluid type hierarchy will not. Ask: will this survive the next redesign, or cause it?
6. **Good design is thorough down to the last detail.** Nothing is arbitrary. Every breakpoint, every radius, every microcopy string exists for a stated reason. "Care and accuracy in the design process show respect towards the user" — including the user at 320px on a train.

## Signature moves to steal

- **The single accent.** Braun products were grey, white, black, plus one functional color (the famous yellow or green power switch). Web translation: a near-monochrome page where the one saturated color is reserved exclusively for the primary CTA on a landing page, or the live/active state in an app. If color appears in twelve places, it appears nowhere.
- **Controls sized by importance, not by symmetry.** The volume knob on a Braun radio is the biggest because it is used the most. Translation: on a marketing page, one primary ask per viewport; in an app, the 100x-a-day action gets the strongest affordance and everything else recedes.
- **Alignment as explanation.** Rams used strict grids so that position alone communicated grouping and hierarchy. Before adding a divider, border, or card, try solving it with alignment and spacing only — and verify the logic survives reflow at every breakpoint.
- **The deletion pass.** After a page "works," remove elements (and requests: scripts, fonts, trackers) one at a time until something breaks, then restore only that. Run this pass explicitly.

## Never copy

- The Braun aesthetic itself (beige, chrome dials, skeuomorphic knobs). Stealing the look while ignoring the reasoning is the exact failure mode this skill exists to prevent.
- Minimalism as style. A hero with six words and no evidence, or an app hiding functionality behind unlabeled icons, violates principle 4 (understandable). Rams reduced to essentials, not below them.

## Interrogation questions

When applying Rams, ask of every element: What does this do? What happens if I delete it? Is it honest? What does it cost on a slow connection? Would it still be right in five years?

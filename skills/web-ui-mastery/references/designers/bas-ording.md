# Bas Ording - Interface Physics

Apple UI designer (1998-2013) whose prototypes defined how software feels in motion: inertial scrolling and the rubber-band bounce (the detail that reportedly convinced Jobs the iPhone was possible), the Dock's genie effect and magnification, Expose, pinch behaviors. Ording's craft is giving pixels believable physics so the interface becomes a place with laws rather than a slideshow of states.

## Core principles, translated to web UI

1. **The browser already has physics; respect them first.** Inertial scrolling, rubber-band overscroll, momentum flicks — on the web these ship with the platform. The first physical law of web UI is do not confiscate them: no scroll-jacking, no `overflow: hidden` on the body to force a fake scroller, no wheel-event hijacking that turns native momentum into slideshow steps. Breaking inherited physics reads as broken to the body before the eye can rationalize it.
2. **Boundaries push back.** Where you own the interaction — carousels, drag-to-reorder in a web app, bottom sheets, range inputs — communicate limits by resistance instead of walls or errors: overscroll hints, panels that resist past their minimum then settle, values that spring back when dragged out of range. Use `overscroll-behavior` to contain nested scrollers so the boundary belongs to the right element. Limits explained by physics need no copy.
3. **Playful prototypes find the answer.** Ording built dozens of toy-like interactive prototypes; the ones that made people smile and immediately understand shipped. On the web the prototype is a CodePen or a branch deploy, testable on a real phone in minutes — feel decisions are discovered by building, never by discussing or by watching a Figma clip.
4. **Physics must be consistent to be believed.** One gravity per product: consistent spring stiffness, consistent friction, consistent notions of mass by element size — across the marketing site and the app if they share a brand. Mixed physics reads as cheap even to users who cannot say why.
5. **Delight through comprehension.** The genie effect is charming, but its job is spatial: it shows exactly where the window went. Every physical flourish on a web page must double as an explanation — a card that springs into a detail view is teaching the route back.

## Signature moves to steal

- **Velocity-aware interactions.** Flick-to-dismiss with follow-through on sheets and galleries; a dragged item thrown toward its destination completes the trip with the gesture's energy. Touch and trackpad carry velocity; a mouse wheel does not — derive constants per input, and feature-detect rather than assume.
- **Resistance as affordance.** Increasing drag resistance near invalid territory, teaching limits through the hand — a form of validation no error message matches.
- **The smile test.** Prototype the interaction on a real device over a real network; if testers understand it instantly and smile, ship; if they only smile, cut.

## Never copy

- Bounce and elasticity pasted onto every surface. Desktop-browser mouse users and touch users have different physics expectations; and any custom physics that fights native scrolling, breaks keyboard scrolling (space, PgDn), or hijacks the pinch-zoom gesture is a regression dressed as craft.

## Interrogation questions

Does anything on this page fight the browser's own physics? How does the user learn each boundary: by wall, by error, or by resistance? Is there exactly one physics across the site and the app? Was the feel judged on a mid-range phone or only on the designer's machine?

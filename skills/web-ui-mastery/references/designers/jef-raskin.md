# Jef Raskin - The Humane Interface

Initiator of the Macintosh project at Apple (1979), designer of the Canon Cat, author of The Humane Interface (2000). Raskin is the field's most rigorous theorist of modes, habits, and attention: an interface is humane if it is responsive to human needs and considerate of human frailties. Where others give taste, Raskin gives laws.

## Core principles, translated to web UI

1. **Modes cause errors, by law.** A mode exists when the same user action produces different results depending on hidden system state. Habituation (the automation of repeated actions) is unstoppable, so users will fire the habitual gesture in the wrong mode; the error is the designer's fault. Web modes to hunt: edit vs view states that look identical, a search field that is sometimes a filter and sometimes a query, keyboard shortcuts that change meaning by focus, and the web's grand mode error — a back button that sometimes navigates, sometimes loses your form, sometimes does nothing because the app hijacked history.
2. **Habituation is the designer's material.** Users automate your layout within visits: nav stays where it was, the CTA stays where it was, nothing moves on scroll. A header that shrinks and reflows its links mid-scroll, or a button that shifts as an ad loads (layout shift is habituation's enemy in miniature), makes trained fingers miss. Consistent placement across every page of the site is not conservatism; it is respect for the automation you asked users to build.
3. **Quasimodes are the humane alternative.** A mode maintained by continuous physical action cannot be forgotten because the body is doing it. Prefer spring-loaded states: hold to peek at the diff, press-and-hold to confirm delete, hover-to-preview on desktop with a tap-and-hold analog on touch.
4. **The user's attention is singular and precious.** Humans have one locus of attention. The web is the most attention-hostile medium ever shipped: newsletter modals, cookie walls, chat bubbles, notification prompts, autoplaying video. Every one spends the scarcest resource in the system, usually before the visitor has read a single sentence. Interruptions must queue politely at the periphery — or not exist.
5. **Monotony is a virtue.** One good way to do a thing beats three; multiple redundant methods multiply what must be learned and split habits. (Direct tension with modern command palettes and everything-everywhere menus; resolving this tension is a design decision worth making consciously.)
6. **Never destroy the user's work; never make users feel stupid.** His two commandments. On the web: the half-filled form that survives an accidental back-swipe or session expiry, drafts that autosave, universal undo instead of "are you sure?", and blame-free error copy. A checkout that discards twenty fields over one invalid one violates both commandments at once.

## Signature moves to steal

- **The mode audit.** Enumerate every hidden state that changes what an action does; give each a persistent visible indicator, convert it to a quasimode, or delete it. Include the back button in the audit: it must always go back, safely.
- **Hold-to-preview.** Hold a key or press-and-hold to peek at another state (original vs edited, before vs after), release to return. Habit-proof by construction.
- **The keystroke ledger.** Count actions from intention to done for the five most frequent tasks — in commerce, count from landing to purchase; treat each removed step as a shipped feature.

## Never copy

- The Canon Cat's text-only, leap-key interaction model wholesale; it lost to the GUI for reasons. Raskin's laws transfer; his specific hardware answers mostly do not.

## Interrogation questions

Where does the same gesture do different things depending on invisible state? Does anything move or appear after the page seems settled? What currently steals the locus of attention in the first ten seconds, and could it queue instead? Can the back button or a lost session destroy work irrecoverably?

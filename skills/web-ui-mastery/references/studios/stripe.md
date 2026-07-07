# Stripe - Developer Trust as a Design Material

The payments company whose website and documentation set the bar for how technical products earn trust visually. Stripe is in this library because it proved that developers judge infrastructure by the craft of its surfaces: if the docs are precise, the API probably is. Every claim on a Stripe page is checkable, every diagram is accurate, and the one famous flourish is paid for by restraint everywhere else.

## What to internalize

1. **Craft as a proxy signal.** Stripe's core bet: an audience that cannot inspect your backend will infer its quality from what they can inspect — typography, diagram accuracy, code-sample correctness. Translation: on a technical product's site, a typo or a stale code sample is not a copy bug, it is a trust incident.
2. **Docs are the product's front door.** Stripe treats documentation as a designed product with its own information architecture, not an appendix. The reasoning to steal from their three-column API reference: prose explanation and the corresponding code sample stay in lockstep as you scroll — the reader never holds a concept in memory while hunting for its code. Steal the lockstep principle (explanation and example always co-visible, synchronized to scroll position), whatever layout achieves it.
3. **Code samples are first-class citizens.** Runnable, copy-buttoned, language-switchable, with realistic values (real-looking keys redacted the honest way, plausible amounts). A code block with `foo`/`bar` placeholders tells developers you didn't think about them.
4. **The gradient is earned.** The famous animated mesh gradient works because it sits on exactly one surface (the hero) of a site that is otherwise near-monochrome, dense with real information, and typographically severe. The flourish reads as confidence precisely because nothing else competes with it. The 95/5 ratio (see fantasy.md) applied to marketing.
5. **Diagrams with the precision of engineering drawings.** Stripe's flow diagrams use consistent node grammar, real API object names, and correct sequence — they are documentation, not decoration. If a diagram couldn't be used to implement the thing, redraw it.
6. **Progressive technical depth.** The homepage speaks outcomes, one click deeper speaks architecture, the docs speak parameters. Each layer is honest at its own altitude; no layer bluffs about the one below.

## Signature moves to steal

- **The inline demo.** Live, interactive product embedded in the marketing page (a checkout you can click, a terminal that responds) instead of screenshots. Proof over claims.
- **Changelog as marketing.** Shipping velocity displayed as a designed, dated, specific feed. Concrete recent work persuades developers more than adjectives.
- **Copy that names the object.** "Charge object," "webhook endpoint" — marketing pages unafraid of the product's real nouns, because the audience is fluent in them.

## Never copy

- The animated mesh gradient itself. It is the most-cloned asset on the web and now signals "wants to look like Stripe" — the opposite of the confidence it originally conveyed.
- Their exact three-column docs layout as a template. Without Stripe's tooling that keeps samples tested and synchronized, the layout becomes a beautiful frame around stale code. Copy the lockstep reasoning, build the sync you can actually maintain.
- Trust-signal cosplay: dense diagrams and API-flavored copy on a product that isn't deeply technical reads as costume, and technical readers detect it in seconds.

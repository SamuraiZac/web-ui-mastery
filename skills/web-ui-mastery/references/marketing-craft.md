# Marketing Craft - Landing Pages and Conversion Surfaces

Read this for any page whose job is persuasion: landing pages, pricing pages, feature pages, launch announcements. The mechanics in web-craft.md still apply in full — a marketing page is not exempt from the checklist in web-craft.md section 8. This file adds the layer above: argument structure and honesty.

## 1. The narrative arc

A landing page is an argument with a required sequence: **problem → demonstration → proof → ask.**

- **Problem:** name the visitor's situation specifically enough that they feel recognized. If the problem statement could open any product's page, it opens none.
- **Demonstration:** show the product doing the thing — real UI, real output, ideally interactive (see studios/stripe.md on inline demos). Demonstration before adjectives, always.
- **Proof:** evidence the demonstration generalizes — customers, numbers, benchmarks (rules in §3).
- **Ask:** one primary call to action, repeated at arc-complete points, not sprinkled every 200px. A page with five different CTAs has no CTA.

Storyboard the scroll before designing sections (see studios/fantasy.md): what does the visitor believe at each fold, and which section earns the next belief?

## 2. Hero honesty

- **Show the actual product.** Real screenshot or live demo above the fold. An abstract 3D blob where the product should be tells the visitor you're hiding something.
- **Name the actual value in the headline.** Subject, verb, object, for whom: "Ship API docs your users can run" beats "Unlock seamless synergy at scale." Banned headline material: *empower, unlock, supercharge, seamless, effortless, revolutionize, next-generation, AI-powered* as the noun. If the headline survives with the product name swapped for a competitor's, it isn't a headline yet.
- **The subhead does the precision work:** who it's for and what it replaces, one sentence.
- One primary CTA in the hero with a label that says what happens ("Start free — no card" beats "Get started").

## 3. Social proof without slop

- **Real logos or none.** Only customers who can be verified and would confirm the relationship; no padding with tools you merely integrate with. Four real logos beat sixteen gray mysteries.
- **Verifiable numbers or none.** "12,400 teams" with a real count beats "trusted by thousands." Never invent, round up, or count free signups as "customers." A number you'd have to defend awkwardly on a podcast doesn't go on the page.
- **Testimonials with full names, roles, companies, and faces** — with permission, saying something specific ("cut our review time from 2 days to 20 minutes"), never a generic "Great product!" attributed to a first name and a stock photo. Fabricated testimonials are fraud, not copywriting.
- No fake activity: invented "X just signed up" toasts, fake live-user counters, and review widgets you populated yourself are dark patterns (§4).

## 4. Pricing-page ethics

Pricing is where trust is won or destroyed. The following are **banned by name**, not discouraged:

- **Fake urgency:** countdown timers that reset, "offer ends tonight" that never ends, invented scarcity ("2 spots left") on digital goods.
- **Confirmshaming:** decline links written to humiliate ("No thanks, I hate saving money").
- **Hidden costs:** prices that grow fees at checkout; "from $9" where nobody pays $9; annual pricing shown as monthly without the billing period stated at equal weight.
- **Roach motels:** one-click subscribe, phone-call-to-cancel. Cancellation as easy as signup, stated on the pricing page.
- **Pre-ticked add-ons and sneak-into-basket** items.
- **Bait-and-switch trials:** "free trial" that charges silently at day 14 with no reminder email.

And the positive craft: three tiers or fewer with an honest recommended tier, a comparison table that names real limits (numbers, not checkmark soup), the free tier's actual boundaries stated, and the answer to "what happens when I exceed the limit" visible without a sales call.

## 5. When long pages beat short ones

Page length follows decision weight, not fashion. **Long pages win** when the product is expensive, novel, or replaces a workflow — the visitor has real questions, and each section retires one objection in arc order (§1); a long page is a sales conversation the visitor controls. **Short pages win** when intent is already high (a referred visitor, a well-understood product, a free tool): one screen, one demonstration, one ask. The test: list the visitor's actual objections; the page is exactly as long as the list. Length without new information is padding; brevity that leaves objections standing is a bounce.

## 6. The anti-pattern catalog

Recognize these on sight; each one is a rewrite, not a tweak.

- **The canonical AI-slop landing page:** centered hero with a vague verb-soup headline over a purple gradient mesh, three feature cards in a row with generic line icons, emoji bullets (🚀✨💡), a fake testimonial carousel, and a footer CTA that repeats the hero verbatim. This is the statistical average of every landing page — shipping it announces that nobody made a decision. If a draft matches this silhouette, start over from §1.
- **The metaphor hero:** stock rocket/handshake/mountain imagery instead of the product. See §2.
- **Checkmark-soup comparison tables:** every cell a green tick, no numbers, competitor columns strategically gray.
- **The wall of integrations:** two hundred logos proving nothing except that logos were available.
- **Award-badge clutter:** G2/Product Hunt badge strips replacing actual proof.
- **The infinite-scroll features page:** forty screenshots with no arc — features listed, nothing argued.
- **Exit-intent popups and instant newsletter modals:** interrupting a visitor who hasn't read a paragraph yet is a demand for trust before any was earned.

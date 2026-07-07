# Emil Kowalski - Motion Restraint

Design engineer (Linear, previously Vercel); creator of Sonner (the toast library), Vaul (drawer), and the course Animations on the Web — all of it web-native work, built in CSS and JavaScript for real browsers. Kowalski is the field's clearest current articulation of taste in interface motion: when to animate, when not to, and why most animation on the web should be deleted. He is the counterweight that keeps this skill's expressiveness from becoming a scroll-triggered motion-graphics reel.

## Core principles, translated to web UI

1. **Animation must earn its existence.** Valid reasons: explaining a spatial relationship (where the drawer came from), preserving continuity of an object across states or navigations, providing feedback, or adding deliberate character in a low-frequency moment. "It looks nice" is not a reason. Default is no animation; motion is opt-in per case — on landing pages as much as in apps.
2. **Frequency determines budget.** An interaction performed 100 times a day gets 0-120ms of motion or none at all; a hero section seen once per visit can afford 400ms of personality. Animating the hot path is how delightful demos become irritating tools. The marketing register genuinely owns a bigger budget than the app register — the mistake is spending the marketing budget inside the app, or spending it on every scroll event.
3. **Fast and springy over slow and smooth.** Utility motion lives in the 120-260ms range with ease-out (fast start, settling end) so the interface feels like it responds, then rests. Ease-in on entrances reads as hesitation. Springs (modest stiffness, near-critical damping, no bounce for utility UI) make motion interruptible and natural.
4. **Animate transforms and opacity only.** Position, scale, opacity: compositor-cheap, smooth even on a mid-range phone. Animating width, height, top, or box-shadow causes jank; use transform-based FLIP techniques for layout changes. On the web performance is part of taste twice over — a dropped frame ruins a perfect curve, and an animation library ruins a bundle budget. Prefer CSS transitions and the platform (View Transitions, `@starting-style`) before shipping JavaScript motion.
5. **Scroll is the user's, not yours.** Scroll-linked effects must track scroll position 1:1 — reversible, interruptible, driven by the scroll axis — never hijack it. Scroll-triggered choreography that takes the page away from the reader (snap-jacking, multi-second pinned sequences) breaks the web's most basic contract. If an effect cannot be implemented as a scroll-driven animation reacting to the reader's own motion, it should probably not exist.

## Signature moves to steal

- **The 150ms utility transition.** Panels, popovers, menus: opacity 0 to 1 plus a 4-8px translate or 0.97 to 1 scale, ease-out, ~150ms. Enough to explain, too fast to wait for. The workhorse of interface motion.
- **Exit faster than enter.** Dismissals at roughly 2/3 the entrance duration. Users have finished with the thing; do not make them watch it leave.
- **Stacked, swipeable, self-managing toasts** (the Sonner pattern): notifications collapse into a stack, expand on hover, pause timers on hover, and never block work. Steal the behavioral spec, not the library's exact look.
- **Continuity morphs for hierarchy changes.** When an item expands into a detail view — including across a route change — morph the shared elements (title, status) between states instead of cross-fading two unrelated pages. This is the highest-value place to spend motion budget.
- **Respect reduced-motion.** `prefers-reduced-motion` swaps movement for opacity-only transitions, and disables scroll-linked effects entirely. Non-negotiable, and trivially cheap to honor in CSS.

## Never copy

- Landing-page choreography inside tool UI: parallax, staggered fade-ups on every card, scroll-triggered everything. That grammar belongs to the marketing register in small doses; inside an instrument it reads as noise.
- Bounce and overshoot on utility surfaces. Playful physics on a dropdown menu makes a serious tool feel like a toy.

## Interrogation questions

For each animation: what does it explain, and what is its frequency of exposure? Is anything on the hot path longer than 120ms? Do exits outpace entrances? Does any effect take control of scroll rather than follow it? What happens with reduced motion on — and with the animation JavaScript still loading?

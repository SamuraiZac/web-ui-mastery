# Web Craft - Mandatory Mechanics

Read this every time. These are the mechanics that distinguish a designed website from a rendered mockup. They apply to marketing pages and web apps alike, regardless of which masters are chosen as lenses. Treat violations as bugs, not style choices.

## 1. Semantic HTML is the skeleton

- **Landmarks first:** one `<main>`, `<header>`/`<footer>`, `<nav>` with an accessible name when there's more than one. A screen-reader user should be able to skip to content in one gesture.
- **Heading outline is the document's real structure:** one `<h1>`, levels never skipped, headings chosen by hierarchy, styled by CSS. If the visual size is wrong for the level, fix the CSS, not the level.
- **Native elements before ARIA:** `<button>` for actions, `<a>` for navigation, `<details>`, `<dialog>`, `<select>` before rebuilding them from divs. A div with a click handler is invisible to the keyboard, the screen reader, and the browser. ARIA is a repair kit, not a foundation.
- Lists are `<ul>`/`<ol>`, data tables are `<table>` with `<th>`, images have honest `alt` (empty `alt=""` when decorative).

## 2. Responsive from 320px up

- **Design content-out, not device-in.** Start the layout at 320px, widen until an element breaks (measure too long, group loses cohesion), set a breakpoint there. Breakpoints belong to the content, not to a device list.
- **No horizontal scroll at any width.** Wide content (tables, code, diagrams) scrolls inside its own container; the page never does.
- Touch targets ≥44px on touch layouts; hover is an enhancement, never the only path to content or actions (no hover-only menus, tooltips carrying essential info, or hover-revealed buttons without a focus/touch equivalent).
- Layout with flexbox/grid and relative units; fixed pixel heights on text containers are a truncation bug waiting for real content.

## 3. Fluid type on a real scale

- **A defined scale, not ad-hoc sizes:** pick a ratio, derive steps, use only the steps. Every arbitrary `17px` is a future inconsistency.
- **`clamp()` between viewport anchors** for headings and body: `clamp(min, preferred-vw-formula, max)` so type scales smoothly instead of jumping at breakpoints. Body text 16px minimum everywhere, 18-20px for longform (see studios/editorial-web.md).
- **Protect the measure:** 55-75 characters per line for prose via `max-width` in `ch` units, at every viewport.
- Line-height ~1.5 for body, tighter (1.1-1.25) for display sizes; `rem`-based sizing so browser text settings are respected.

## 4. The link and the back button are sacred

- **URL reflects state.** Anything a user would want to return to or share — a route, a selected tab, an open item, a filter set, a scroll-target section — is in the URL. If refreshing loses the user's place, the state model is broken.
- **Back always works.** Navigation-like transitions push history; transient UI (modals, dropdowns) must not trap or pollute it. Never hijack, disable, or repurpose the back button; it is the user's most-trusted control.
- **Real `<a href>` for every navigation,** so open-in-new-tab, copy-link, and middle-click work. A JS-only pseudo-link breaks the web's contract.
- Deep links land correctly: the linked item visible, the right panel open, not a logged-out redirect that forgets the destination.

## 5. Focus and motion

- **`:focus-visible` on everything interactive:** a ≥2px high-contrast ring, never `outline: none` without a replacement. Tab order follows visual order; focus is trapped in open modals and returned to the trigger on close; a skip-to-content link is the first tabbable element.
- **`prefers-reduced-motion` honored globally:** wrap all non-essential animation in the media query, replace movement with opacity where a transition still carries meaning. Parallax, autoplay, and scroll-driven animation are off under reduced motion, full stop.
- Motion defaults: 120-250ms ease-out for UI transitions, transforms and opacity only (they don't trigger layout), origin-aware, interruptible. Decorative animation on the reading path needs a reason to exist.

## 6. Forms that respect the user

- **Every input has a visible `<label>`.** Placeholder-as-label is banned: it vanishes on input, fails contrast, and screen readers handle it inconsistently. Placeholders show format examples only.
- **Inline validation at the right moment:** validate on blur or submit, never on first keystroke; errors in text next to the field (color alone is not an error indicator), focus moved to the first error on failed submit.
- Correct `type` and `autocomplete` attributes so browsers can help (`email`, `tel`, `autocomplete="name"`, one-time-code); no artificial paste-blocking, ever.
- Don't lose work: submissions that fail preserve entered values; long forms save drafts; destructive resets get confirmation.
- Ask for the minimum. Every additional required field is a measured conversion cost and a stated distrust of the user.

## 7. Performance is a design constraint

- **Font loading is a design decision:** `font-display: swap` (or `optional` for nonessential faces), WOFF2, preload the one or two files above-the-fold text needs, and a fallback stack metric-matched so the swap doesn't reflow. Two families, few weights; every extra weight is a network cost the design chose.
- **Name the LCP element at design time.** Know which hero image/heading is the largest contentful paint and design its loading: preloaded, properly sized, never lazy-loaded, no JS-gated rendering in front of it.
- **CLS = 0 by reserving space:** explicit `width`/`height` (or `aspect-ratio`) on all images and embeds, skeletons that match final dimensions, no late-inserted banners pushing content down. Layout shift is the design breaking its own promise.
- **Real content only.** Design and review with production-realistic data: actual product names, longest plausible headlines, real user-generated text, real image aspect ratios, zero-data and error states. Lorem ipsum hides every measure, truncation, and CLS problem until launch.

## 8. The final checklist

Run against the RENDERED page — a browser, not a mockup — before delivering:

1. **Keyboard-only walkthrough.** Unplug the mouse: tab through the whole page, complete the primary task, open and close every overlay. Focus always visible, order logical, no traps.
2. **375px-viewport pass.** No horizontal scroll, no truncated content, targets comfortably tappable, type still on the scale.
3. **Slow-connection/font-blocked pass.** Throttle to slow 3G and block webfonts: text readable immediately in the fallback face, LCP element arrives first, nothing invisible waiting on JS.
4. **Realistic-content-length pass.** Swap in the longest real headline, a 3x-length user string, an empty state, and a 10x-item list; nothing truncates silently, overlaps, or breaks the layout.
5. **Back-button and refresh pass.** Navigate three levels deep, refresh, then hit back repeatedly: every state restores, the URL always names where you are, back never dead-ends or loops.
6. **200% zoom pass.** Browser zoom at 200%: content reflows to one column where needed, nothing clipped or overlapping, no horizontal scroll.
7. **Reduced-motion pass.** Enable the OS setting: all decorative motion gone, transitions reduced to fades, nothing conveys meaning through movement alone, no autoplay.
8. **Squint pass.** Blur your eyes at arm's length: the hierarchy survives — one obvious primary element per view, reading order evident, accent color spent on fewer than a handful of elements.

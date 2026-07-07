# Accessibility - The Hard Checklist

Accessibility principles appear throughout the library (Norman's signifiers, Freiberg's focus discipline, Carter's worst-case rendering, Raskin's humane laws). This file consolidates them into one enforceable pass. It is not optional polish: the web is the one platform with a legal and moral floor — **WCAG 2.2 AA** — and on the web your interface meets screen readers, keyboard users, 200% zoom, and touchscreens whether you designed for them or not. Most of these items make the product better for every user.

## Perception

- **Contrast, verified not eyeballed:** 4.5:1 minimum for text, 3:1 for large text (18px+/14px bold+) AND for non-text UI (control boundaries, focus rings, icons that carry meaning, chart elements) per WCAG 1.4.11 — in BOTH themes. Dark themes fail this more often than light ones; muted-text-on-tonal-surface and placeholder text are the usual casualties.
- **Color never carries meaning alone.** Status conveyed by color gets a second channel: icon shape, label, position, or weight. Links inside body text get more than a hue shift (underline). Test with a grayscale filter; if statuses become indistinguishable, add the channel.
- **Zoom and text scaling survive.** Layout works at 200% browser zoom and 400% per WCAG 1.4.10 (reflow, no two-dimensional scrolling for text content); text sized in rem, containers that grow, no clipped labels or overlapping controls.
- **prefers-reduced-motion honored globally:** movement replaced with opacity-only or instant transitions; parallax, scroll-triggered animation, and autoplaying video all gated behind the query. One media query in the token layer covers the product if all motion uses the tokens.
- **prefers-contrast: more** and forced-colors mode get a genuine response: stronger borders, darker muted text, no information lost when the palette is replaced.

## Operation

- **Complete keyboard path** (application-craft.md §3 is the spec): every action reachable, logical tab order, focus visible always (2px offset ring at 3:1 contrast against its background, and never `outline: none` without a visible replacement), focus trapped in dialogs and returned to the trigger on close, no keyboard traps anywhere.
- **Focus is managed across route changes:** SPAs move focus to the new view's heading on navigation; the framework will not do this for you.
- **Touch targets: 44x44px minimum** for touch-facing surfaces (marketing pages, anything used on phones); 24px absolute floor per WCAG 2.5.8 in dense app UI, with invisible padding providing the difference where the visual affordance is smaller.
- **Timing under user control:** no content that disappears on a timer without pause (toasts pause on hover/focus), no carousels that auto-advance without a pause control, no forced timeouts on reading or input.
- **Shortcuts do not trap:** single-character shortcuts only when focus is outside text inputs, all remappable or at least documented, and never overriding browser or assistive-tech shortcuts.

## Understanding

- **Every control is named:** visible label, or aria-label where the design is icon-only. **Placeholder is not a label** — it vanishes on input and fails contrast; every form field gets a real, persistent, programmatically associated `<label>`.
- **Form errors identify, explain, and point forward:** message in text adjacent to the field, associated via `aria-describedby`, flagged with `aria-invalid`, **announced via a live region or focus moved to the first error on submit** — never color alone, never a toast that a screen reader user will miss while focus sits in the form.
- **State is exposed, not just drawn:** aria-expanded on disclosures and menus, aria-current on navigation, aria-selected on tabs and rows, aria-pressed on toggles, aria-sort on table headers. If the exemplars' patterns are followed, this comes free.
- **Live regions for what changes without user action:** async results, sync status, cart counts, validation summaries (aria-live="polite"; assertive only for urgent safety).

## Structure for assistive tech

- **Semantic landmarks partition every page:** one `<main>`, `<nav>` (labeled when there are several), `<header>`, `<footer>`, `<aside>` where genuine. A `<div>` soup with no landmarks makes the page untraversable by the fastest screen-reader navigation there is.
- **Headings form a real outline:** exactly one h1 per page, no skipped levels, headings chosen for structure not font size. On marketing pages this is also the page's argument made scannable; if the heading outline reads as nonsense, the page is nonsense.
- **Native elements before ARIA imitations:** real `<button>`, `<a>` (with an href — an anchor without one is not a link), `<table>`, `<dialog>`/proper dialog pattern, `<select>` unless the custom version implements the full pattern. ARIA only to fill genuine gaps, per the ARIA Authoring Practices.
- **Custom components implement the full expected keyboard pattern for their role** (a listbox arrows and type-aheads; a menu wraps and Escapes; a tab list arrows with roving tabindex), not just click handlers with a role attribute.
- **Images carry honest alt text:** descriptive for content images, empty (`alt=""`) for decoration — and marketing pages are where decorative-image alt-spam ("hero-image-final-v2.png") breeds.

## The pass (run before delivering)

1. Unplug the mouse: complete a real task start to finish — including one form submission with an error.
2. Tab the whole surface: focus always visible, order sensible, no traps, no `outline: none` corpses.
3. Grayscale filter on: statuses and links still distinguishable.
4. Contrast-check the five most-used text/background pairs AND the focus ring, in both themes.
5. Screen-reader spot check (VoiceOver/NVDA): landmarks present, heading outline sensible, one form, one dialog, one custom widget; names, states, and errors announced.
6. Reduced-motion on: nothing still moves; nothing depends on animation to be understood.
7. 200% zoom: no clipping, no overlap, no horizontal scroll for text content.
8. Thumb test: every touch-facing target comfortably hittable at 44px.

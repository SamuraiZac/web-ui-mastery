# Mariana Castilho - Tactility on Screen

Design engineer, creator of UI Labs (uilabs.dev), an open catalog of hand-built micro-interactions studied across the industry. Castilho's contribution is a working vocabulary of screen tactility: how hover, press, drag, and settle can make flat interfaces feel touchable, and how these details are designed in code, at 1:1 fidelity, as the primary medium — which on the web means designed in the browser, against real pointer and touch events.

## Core principles, translated to web UI

1. **Micro-interactions are the texture of software.** Between the macro layout and the visual style sits a third layer: how each element responds to approach, press, and release. This layer is what hands remember; two identical-looking sites with different micro-layers feel entirely different. It is also the layer screenshots cannot capture, which is why so much cloned web UI feels dead.
2. **Design the response curve, not the state pair.** A press is not off-then-on; it is an envelope: how fast it responds, how far it travels, how it settles. Specify the curve (scale, translate, shadow over time) for the interactive primitives once — as CSS transitions or one spring config — and reuse it everywhere for a coherent tactile identity across the marketing site and the app.
3. **Build to judge.** Micro-interactions cannot be evaluated in static tools; her entire catalog exists as running code because timing lives at 60-120fps. On the web the prototype is the spec — and it must be judged on a real phone, where touch latency, `:active` quirks, and thermal throttling change the answer.
4. **Small scope, total depth.** Each UI Labs piece perfects one interaction in isolation. Method to steal: extract the product's five most-touched primitives (button, link, row, input, drag handle) and craft each as a standalone study before integrating.
5. **Delight within utility budgets.** Her work is playful but exposure-aware: strong personality on low-frequency moments, restraint on the hot path, aligning with Kowalski's frequency rule from the craft side — and with the web's performance budget: tactility built from transforms and opacity costs nothing; tactility built from a physics library costs the first paint.

## Signature moves to steal

- **The press envelope.** Interactive elements compress subtly on press (scale 0.97-0.98, 80-120ms) and release with a soft spring, giving both mouse clicks and taps a tactile read — implemented on `:active` and pointer events so it works for every input, with `touch-action` set so it never fights scrolling.
- **Hover as acknowledgment, dosed — with a touch fallback.** Elements that acknowledge cursor approach (subtle lift, icon tilt) on a few signature controls only, gated behind `@media (hover: hover)` so touch devices get the press response instead of a sticky half-state.
- **Drag with weight.** Dragged items lift (shadow, slight scale), tilt faintly with velocity, and settle with a spring on drop, making reordering legible and satisfying — with keyboard reordering shipped alongside, because a drag-only interaction excludes.

## Never copy

- Her published studies verbatim; they are widely recognized within the craft community and function as her signed work.
- Catalog-completeness in one product. A product uses a handful of tactile signatures consistently; using twenty is noise.

## Interrogation questions

What do the five most-touched primitives feel like on press — on a phone, not just under a cursor — and was that designed or defaulted? Is there one response-curve identity across the product? Which interactions were judged as running code rather than mockups? Does every hover effect have a touch-device answer?

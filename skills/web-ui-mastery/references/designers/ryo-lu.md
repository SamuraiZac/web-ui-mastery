# Ryo Lu - Tools for Thought, AI-Native

Head of design at Cursor after five years as an early designer at Notion, with Stripe and Asana before that, placing him at the design helm of two defining products of consecutive eras: the block-based tool for thought and the AI-native code editor. Lu's lens: software as a malleable medium the user shapes, and interfaces where a human and a model work in the same document without the human losing authorship.

## Core principles, translated to web UI

1. **Blocks over pages.** Notion's core bet: content decomposed into typed, composable, rearrangeable blocks turns a document tool into a construction kit — and Notion proved it inside a browser tab. Web-app translation: represent the product's substance as manipulable units with shared verbs (drag, transform, nest, reference) rather than as fixed screens with bespoke forms. Blocks also solve responsiveness honestly: units reflow from 320px up in a way fixed layouts never do.
2. **The tool is unfinished on purpose.** Notion ships primitives; users build the CRM, the wiki, the tracker. Design the kit and the defaults, then get out of the way, accepting that the best uses will be ones the designer never drew. (The Kay end-user-programming lineage, shipped at mass scale.) On the web, sharing is the multiplier: a user-built arrangement is a link, and every shared link teaches the kit.
3. **AI belongs in the document, under the cursor.** Cursor's defining pattern: the model proposes changes as inline, diffable, accept-or-reject edits inside the artifact, in flow, rather than as chat output to be transplanted. Any AI-assisted web app should adopt this grammar: proposals in place, provenance visible, authorship retained by the human.
4. **Speed of thought is the target latency.** Tools for thought die at the moment the interface interrupts cognition: a slow block insert, a laggy completion. For a web app this budget dictates architecture — local-first data, optimistic writes, no server round-trip on the typing path. The interaction budget is the user's train of thought, stricter than any millisecond spec, and no network is fast enough to be in it.
5. **Opinionated defaults inside infinite flexibility.** Both Notion and Cursor pair radical malleability with strong out-of-box paths. Flexibility without curated defaults is a blank-canvas paralysis machine.

## Signature moves to steal

- **The universal block handle.** Every content unit exposes the same grip: drag to move, slash or menu to transform, consistent selection and nesting rules product-wide — with keyboard equivalents, so the grammar is not pointer-only.
- **Inline AI diffs.** Machine suggestions rendered as in-place proposed edits with accept, reject, and refine, never as detached output.
- **Template-as-onboarding.** First-run offers living, editable examples of what the kit can build, teaching the primitives by inhabiting them.
- **Everything addressable.** Notion's quiet superpower is the web's: every page, and effectively every block, has a URL. In a block-based web app, deep links are the reference system — design them, don't emit them.

## Never copy

- Notion's specific block chrome and slash-menu anatomy, or Cursor's exact diff presentation; both are current-era signatures under heavy imitation.
- Malleability for products whose value is opinionation. A checkout flow or a compliance tool should not be a construction kit; choose the Saarinen pole deliberately instead.

## Interrogation questions

What is this product's block: the unit users move, transform, and compose — and does it reflow at 320px? Where do AI proposals land, and does the human visibly retain authorship? Is there a network request anywhere in the typing path? What curated default rescues the user from the blank canvas?

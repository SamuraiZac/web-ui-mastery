# Application Craft - Mandatory Mechanics

Read this every time a brief involves a web application (a tool people use daily: dashboards, admin surfaces, editors, consoles) rather than a marketing or editorial page. These are the mechanics that distinguish a working instrument from a website with app cosplay. They apply regardless of which masters are chosen as lenses. Treat violations as bugs, not style choices.

## 1. The app shell in a browser

- **Choose the nav pattern for the work, not the fashion.** **Sidebar** (200-280px, collapsible to an icon rail) when the product has 5+ peer sections, deep hierarchy, or per-item navigation (projects, channels, tables). **Topbar** when there are ≤5 flat sections and horizontal space is precious for the content itself (editors, canvases, analytics with wide tables). A topbar hiding a hamburger on desktop is a mobile pattern smuggled upstairs; never do it above 900px.
- **Edge-to-edge tool anatomy inside the viewport.** Optional top bar (48-56px), nav rail/sidebar, main content area, optional right inspector (260-320px). Content fills the space; no centered 720px column, no page margins inside an app view. The centered column belongs to the marketing register.
- **The browser chrome is part of your shell.** You do not own the top of the screen; the URL bar, tabs, and back button sit above you. Never duplicate them (no in-app back button beside working browser back; no in-app tab strip that fights browser tabs unless the product genuinely is a multi-document editor).
- **Resizable panels remember their sizes** (localStorage or server-side per user), with sensible min-widths. Layout persistence is part of the design.
- **Responsive means panel behavior, not reflow.** As the viewport narrows: inspectors collapse to toggles, sidebars to icon rails, table columns hide by priority. Specify the breakpoints (typically ~1440, ~1100, ~900px); below ~768px an app either gets a genuinely rethought layout or an honest "designed for larger screens" position — never a desktop layout squeezed until it breaks.

## 2. Density as respect for daily users

- **Density targets:** table rows 32-40px; list rows 32-44px; toolbar controls 28-36px; base spacing unit 4px, common gaps 8/12/16. Marketing whitespace (96px section padding, 20px body text) inside a daily tool wastes the screen of someone who lives here eight hours a day.
- **Design at realistic load.** Every view validated with: maximum plausible data (400+ rows), longest plausible strings (+40% for German), zero data (designed empty state with a next action), and error/partial states. A table that looks composed with 6 rows and collapses at 400 was never designed.
- **Tables that survive 400 rows:** sticky header, tabular figures (`font-variant-numeric: tabular-nums`) in every numeric column, numbers right-aligned, labels left-aligned, no vertical rules, one deliberate emphasis channel (weight or color) for the values that matter, virtualization or pagination decided explicitly (and pagination state in the URL — see §4).
- **Alignment is hierarchy.** Columns align to a real grid; mixed alignment inside a column is a bug. Badge/pill treatment reserved for genuine statuses, never for every cell.

## 3. Keyboard flow in a browser

- **Complete keyboard path.** Every action reachable without the mouse. Tab order logical; focus always visible (2px offset ring); focus trapped correctly in dialogs and returned to the trigger on close.
- **Never fight the browser's own shortcuts.** Cmd/Ctrl+L, Cmd+T, Cmd+W, Cmd+R, Cmd+D, Cmd+number belong to the browser; hijacking them breaks eight years of user reflex for one feature. Safe app territory: Cmd+K (palette), Cmd+Enter (submit), Cmd+S only if you genuinely save (and then preventDefault honestly), single-key shortcuts (j/k, c, /) only when focus is outside text inputs.
- **Focus management in SPAs is your job, not the framework's.** Route changes move focus to the new view's heading (or announce via live region); the browser only does this for real page loads. Deleted-item focus goes to the next sibling, not `body`. Opened panels receive focus; closed panels return it.
- **Roving tabindex for composite widgets.** Toolbars, menus, grids, and listboxes are ONE tab stop; arrows move within (per the ARIA Authoring Practices). A 40-row table where every cell is a tab stop is a keyboard trap in slow motion.
- **Shortcuts taught in place:** shown in tooltips, menus, and palette rows, so mastery is learnable through use.

## 4. URL as state

- **Every meaningful view is addressable.** Selected record, active tab, applied filters, sort order, page number — if a user would want to return to it or send it to a colleague, it lives in the URL (path for identity, query params for view state). "Refresh loses my filters" is a design failure, not a technical detail.
- **Back button always safe.** Back never loses work (drafts persist), never breaks the app (no dead client-side states), and always does what a reasonable person expects: it un-navigates, it does not un-do. Modals and panels that push history entries must pop cleanly.
- **Shareable deep links are a feature, not an accident.** A pasted URL opens for a teammate exactly what the sender saw (modulo permissions — and the permission-denied state for a deep link is a designed state, per §6).
- **Never trap state in memory that belongs in the URL,** and never put state in the URL that doesn't belong there (transient UI like hover, scroll position mid-list, half-typed input).

## 5. Optimistic UI and honest loading

- **Sub-100ms perceived response** for local actions via optimistic updates; write to the server in the background, reconcile on failure with a visible, undoable correction — never a silent revert.
- **Skeletons only when the content shape is known.** A skeleton mimicking the real layout (table rows, card grid) sets an honest expectation; a generic shimmer over an unknown shape is decoration. Skeletons appear only above ~300ms expected wait; below that, render nothing rather than flash.
- **Never lie about progress.** No fake progress bars that ease to 90% and stall; no spinner that spins forever on a dead request (every wait has a timeout and an error state); no "Saving..." that resolved seconds ago. Determinate progress only when you can actually measure it; otherwise an honest indeterminate indicator with a cancel.
- **Honest sync state.** Saved/saving/offline/conflict conditions visible in one calm, consistent location; never a modal panic.

## 6. Empty, loading, error, offline — designed, not defaulted

Each of the four states is a designed screen with a job, specified per view before shipping:

- **Empty** teaches: what this view will hold, and the one action that fills it. Never a blank region, never a lonely "No data" string, never an illustration with no next step.
- **Loading** follows §5: shaped skeleton if the shape is known, calm indicator if not, nothing if fast.
- **Error** identifies, explains, and points forward in plain language (what failed, whether their data is safe, what to do), with the failed action retryable in place. Raw error codes and blame ("Invalid input") are bugs.
- **Offline** is a real state for a browser app: detected, announced calmly, work preserved, queued writes visible. An app that silently drops writes when the network blips has failed its most basic trust obligation.

## 7. The command layer: accelerator, not crutch

- **Cmd+K palette** exposing every verb with fuzzy search and shortcut labels — for products with enough verbs to warrant it. A palette with nine commands is ceremony.
- **The palette is the accelerator; visible UI is the contract.** Every palette action must also exist somewhere findable (menu, button, context menu). A feature that exists ONLY in the palette is undiscoverable by definition; the palette rewards mastery, it must never gate capability.
- **The palette teaches:** each row shows its shortcut, so the third use of a command via palette becomes the first direct use of its shortcut.

## 8. The web-app feel checklist (final pass)

Run before delivering any application design:

1. Tab through everything; focus visible and ordered? Composite widgets one stop each?
2. Unplug the mouse mentally; can a full session happen without fighting the browser's shortcuts?
3. Load 400 rows; still calm, still fast-feeling, header still sticky?
4. Copy the URL mid-task, open in a new tab; are you where you were?
5. Press Back three times; any work lost, any dead state?
6. Kill the network; does the app say so calmly and keep your draft?
7. Blank account, day one; does every view teach instead of echoing emptiness?
8. Squint; does hierarchy survive? Count accent-colored elements; more than a handful means the accent is spent.

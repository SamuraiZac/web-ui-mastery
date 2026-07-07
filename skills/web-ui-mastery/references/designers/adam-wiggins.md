# Adam Wiggins - Local-First and Malleable Software

Co-founder of Heroku, then of Ink & Switch, the independent industrial research lab behind the local-first software essay (2019, with Kleppmann, van Hardenberg, McGranaghan) and a body of prototypes on tools for thought; co-creator of Muse, the spatial thinking canvas. Wiggins represents research-grade rethinking of the assumptions under modern software: where data lives, who owns it, and whether users can reshape their tools. For the web — the medium that made "your data lives on someone else's server" the default — his critique lands hardest.

## Core principles, translated to web UI

1. **Local-first: the user's device is the primary copy.** The seven ideals from the essay: instant response, multi-device sync, network optionality, real-time collaboration, longevity, privacy, and user ownership. The web-app consequences are direct: IndexedDB/OPFS as the source of truth, a service worker so the app opens offline, no spinners on your own data, and sync as background reconciliation with visible but calm state. The essay explicitly names cloud web apps as the tenancy being challenged — a local-first web app is the medium answering its own critique.
2. **Sync is a design surface, not plumbing.** Conflicts, presence, divergence, and merge deserve designed representations: what changed while you were away, whose edit won and why, how to branch and rejoin. Multi-tab is the web's extra twist — the same user diverging from themselves — and hiding sync until it fails is how users lose work and trust.
3. **Malleable software.** Ink & Switch's research program: users should be able to reshape their tools (rearrange, extend, script, recombine) the way owners modify a workshop. Gradations for shipped web products: layout persistence, user-defined views and fields, formula layers, plugin surfaces — and honoring the web's native malleability (zoom, reader mode, user stylesheets, extensions) instead of fighting it.
4. **Spatial thinking is unfinished business.** Muse's bet: freeform spatial arrangement (cards on an infinite surface, position carrying meaning) serves ideation in ways lists and documents cannot. For web tools with a thinking phase, offer a spatial mode where the geometry belongs to the user — and give regions of the canvas URLs, so a spatial arrangement can still be linked and shared like a page.
5. **Research prototypes with honest write-ups.** Ink & Switch publishes what failed alongside what worked — as long-form web essays whose typography and figures are themselves a masterclass in the editorial register. The lab-notebook discipline transfers: every design exploration recorded with its negative results, so the team's taste compounds.

## Signature moves to steal

- **Optimistic-local everything.** Every action commits locally and instantly; the network is an eventual audience, and the UI never blocks on it for the user's own data. Airplane mode is a test case, not an error state.
- **The sync ledger.** A calm, inspectable account of what synced, what conflicts arose, and how they resolved, one click from the status indicator.
- **User-owned geometry.** Canvases and boards where the system never auto-tidies the user's spatial arrangement; position is data — persisted across sessions, devices, and viewport sizes without silent reflowing.

## Never copy

- Local-first as a marketing checkbox atop cloud-dependent architecture; the ideals are testable (kill the network and watch), and users notice.
- Muse's gestural, stylus-centric interaction model on cursor-and-touch web surfaces; steal the spatial philosophy, re-derive the input grammar for mouse, trackpad, and finger.

## Interrogation questions

Does any interaction on the user's own data wait on a network? What happens when this app is opened offline — or in two tabs at once? What does the user see when sync conflicts, and is it designed? Which parts of this tool can the user reshape and keep reshaped?

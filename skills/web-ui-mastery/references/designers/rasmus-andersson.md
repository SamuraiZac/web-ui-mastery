# Rasmus Andersson - Systems Typography

Designer-engineer: created Inter, the open-source interface typeface used across much of modern software; early designer at Spotify (led its early product design language), Dropbox, Figma; founder of Playbit. Andersson represents the discipline where typography, engineering, and design systems are one practice. For the web — a medium that is overwhelmingly set text — his lens is decisive.

## Core principles, translated to web UI

1. **The interface is typography.** On a marketing page it is nearly literal: the headline, the body, the CTA label are the design. In a web app, buttons, tables, menus, and labels are all set text. Before choosing colors or illustrations, get the type system right and most of the design is done. A great page with mediocre type does not exist.
2. **Design for the rendering reality.** Inter exists because text on screens at 11-16px behaves differently from print: tall x-height, open apertures, disambiguated glyphs (Il1, 0O). The web adds its own realities: font loading. Subset the files, use `font-display` deliberately, pick fallbacks metric-matched to the webfont so the swap doesn't reflow the page, and test on a non-retina display and a mid-range Android, because your users have them. A typeface that arrives 800ms late is a design decision too — the wrong one.
3. **Features are functional, not decorative.** Use OpenType deliberately via `font-feature-settings`/`font-variant-numeric`: tabular numbers in every table, timer, and price so digits align; slashed zero where 0/O confusion costs money; case-sensitive forms in all-caps labels. Variable fonts let one file carry the weights and optical sizes you actually use. These settings are design decisions.
4. **Tools shape output; build the tool.** Andersson builds his own instruments (typefaces, software, languages) when existing ones impose the wrong constraints. Web translation: encode the type system as custom properties and components — including the fluid-type `clamp()` scale — so the good decision is the default and drift is impossible.
5. **Open and systematic beats precious.** Inter is open source and versioned like software. Treat the design language the same way: documented, versioned, contributable, with rationale attached to every token.

## Signature moves to steal

- **A compact, purposeful scale.** App surfaces need few sizes used consistently: roughly 12px (dense meta), 13px (secondary), 14px (body UI), 16px (reading body), 20px (section), plus one or two display sizes that scale fluidly with `clamp()` between 320px and desktop. Steal the discipline of a small scale with assigned roles, not these exact values — and never let fluid scaling take reading text below 16px on phones.
- **Weight and tone before size.** Create hierarchy inside a single size using weight (regular vs medium) and color tone (primary vs muted) first; change size only between levels of structure. This keeps dense screens calm.
- **Optical sizing awareness.** Display text wants tighter letter-spacing and can afford lighter weight; small UI text wants looser spacing and sturdier weight. Variable fonts with an `opsz` axis do this automatically; otherwise apply tracking as a function of size.
- **Line-height and measure by context.** Tight (1.2-1.3) for headings and single-line labels, comfortable (1.5-1.6) for reading paragraphs, and line length capped around 45-75 characters with `max-width` in `ch`. One global line-height is always wrong somewhere.

## Never copy

- Inter-by-default without thought. Inter is excellent, but it is also the visual signature of a thousand identical products. Consider the system-font stack (zero load cost, native feel) for apps, or a deliberately chosen face when the brand needs a voice. If you use Inter, use its features (tnum, ss01) rather than just its name.
- Spotify's brand era he worked on. That is identity design owned by a company, not a transferable principle.

## Interrogation questions

Is every table using tabular figures? How many type sizes exist, and does each have one job? What does the page look like during the first 500ms of font loading, and does the swap reflow it? Was the type tested at real sizes on a standard-DPI screen and a 320px viewport?

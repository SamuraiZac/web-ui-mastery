# Mike Matas - Content as the Interface

Designer on the original iPhone software team at Apple (camera, photos, maps, and more), then on the team that designed the Nest Learning Thermostat; co-founder of Push Pop Press (the Our Choice interactive book, acquired by Facebook), a lead designer of Facebook Paper, co-founder of Lobe (acquired by Microsoft), now a designer at LoveFrom. Matas's signature: interfaces where chrome nearly vanishes and the content itself is the manipulable, physical object.

## Core principles, translated to web UI

1. **Touch the content, not controls about the content.** In Our Choice, you pinch the photo, tilt the infographic, blow on the windmill. Web-app translation: resize the chart by dragging the chart, edit the value by clicking the value, reorder by dragging the row. Every settings panel and edit-dialog is an admission the content itself could not be made manipulable. On an editorial site: the image is the lightbox trigger, the pull quote is the share handle.
2. **Continuous, reversible transitions.** Paper's cards expanded under the finger, interruptible at any point, reversible mid-gesture. Web translation: transitions tied to input or scroll position rather than fired as canned clips — scroll-linked, never scroll-jacked — and the View Transitions API to carry an element continuously across a navigation instead of cutting between two unrelated pages. The back button must reverse the morph, not dump the user somewhere new.
3. **The chrome-free frame.** Full-bleed content with controls summoned by intent. On the web this means resisting the default stack of header, breadcrumb, sidebar, and footer-above-the-fold; an article page can be almost entirely article. Requires discipline: discoverability preserved through motion hints and first-run choreography, and the escape route (a link home) always present.
4. **One physical metaphor, fully committed.** Nest is a dial; Paper is cards; Our Choice is a book. A web product should commit to a single coherent object-metaphor — the feed, the canvas, the deck — and derive every interaction from it, instead of mixing metaphors per page. The metaphor must survive reflow from 320px to widescreen, or it is a poster, not a metaphor.
5. **Demo-quality is real quality.** Matas's work demos spectacularly because the fluidity is genuine, not staged. For the web the honest demo is a cold load on a mid-range phone over 4G: if the feel depends on a warm cache and a desktop GPU, it is not done.

## Signature moves to steal

- **Direct-value editing.** Numbers, dates, and labels editable in place with scrub, type, or step, killing the edit-dialog round trip in web apps.
- **The expand-in-place card.** Item grows into its detail view from where it was clicked (shared-element transition), context dimming but persisting behind — and the expanded state gets a real URL, so escape, back button, and click-out all collapse it home.
- **The committed metaphor test.** Name the product's single physical metaphor in one word; audit every interaction, and every breakpoint, against it.

## Never copy

- Gesture-maximalism from the touch era; the web's native riches are links, hover, the address bar, and the back button, and hidden-gesture UI that bypasses them is discoverability debt plus broken deep-linking.
- Facebook Paper's fate is the caution: beloved fluidity, unclear necessity. Feel serves purpose or it is a tech demo — and on the web, a heavy one the performance budget must veto.

## Interrogation questions

What is currently edited through a panel that could be edited by touching the thing itself? What single metaphor governs this product, and does it hold at 320px? Could this design be demoed live, unscripted, on a phone over hotel Wi-Fi, today?

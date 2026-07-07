# Jeffrey Zeldman - With the Grain of the Web

Founder of A List Apart (1998), the publication where much of modern web design was first argued into existence; author of Designing with Web Standards (2003), the book that persuaded a browser-fractured industry to build on semantic HTML and CSS; a leader of the Web Standards Project (WaSP), which pressured browser makers toward compliance; co-founder of the studio Happy Cog, the An Event Apart conference, and the A Book Apart imprint. Zeldman's legacy is a method more than a style: treat the web's own materials — markup, style, script, URLs — as the design medium, and build so the widest possible audience gets in.

## Core principles, translated to web UI

1. **Structure, presentation, behavior — in that order.** The core argument of Designing with Web Standards: semantic HTML carries the meaning, CSS carries the look, JavaScript carries the enhancement, and the layers separate cleanly. Twenty years of framework churn later this is still the durability test: a page whose meaning lives in its markup survives redesigns, new devices, screen readers, search engines, and the next framework. A div-soup page survives nothing.
2. **Progressive enhancement is the web's native strategy.** Championed in his circle (the term is Steven Champeon's): start from HTML that works — readable content, submittable forms, followable links — then layer style and script for browsers that can use them. The modern stakes are higher, not lower: JavaScript fails for someone on every page load (flaky networks, old devices, blocked scripts), and a web app whose empty `<body>` waits on a bundle has chosen fragility as an architecture.
3. **Standards are a compact with the future.** WaSP's fight was against building for one browser; today's equivalents are building for one viewport, one framework's conventions, or one engine (Chrome-only features, `-webkit-` assumptions). Building to the standard rather than the current market leader is why 1990s HTML pages still render; design decisions should expect to be read in twenty years.
4. **The web's grain: links, URLs, and the back button are the medium.** Working with the grain means real `<a href>` links that open in new tabs when asked, URLs that name every meaningful state, a back button that always works, and forms that behave like forms. Fighting these — click-handlers masquerading as links, state trapped outside the URL — is fighting the substance the medium is made of.
5. **Accessibility is not a feature tier.** The standards argument was always an access argument: semantic markup is what makes a page legible to assistive technology, keyboard users, and machines. Accessibility begins in the HTML element you choose, not in an ARIA retrofit or an overlay widget bolted on at the end.

## Signature moves to steal

- **The markup-first draft.** Write the page as plain semantic HTML — headings, lists, forms, links — before any styling or componentry; if the content and actions don't make sense naked, no CSS will fix them.
- **The no-JavaScript walkthrough.** Load key flows with scripts disabled or failing; content should read and core actions should have a path. What breaks is the fragility inventory.
- **The trisection audit.** For any component, ask what is structure, what is presentation, what is behavior — and whether each lives in its proper layer or is tangled into the others.

## Never copy

- The visual fashions of the standards-era web (the blogroll layouts, the badge rows); the movement's substance was under the skin.
- Standards purism that refuses enhancement: the doctrine was never HTML-only — it was HTML-first, with CSS and JavaScript layered confidently on top.

## Interrogation questions

Does the markup carry the meaning, or is it scaffolding for a script? What works on this page before JavaScript arrives — and what should? Does every meaningful state have a URL, and does the back button always do the expected thing? Which element choices are doing the accessibility work, and where is ARIA papering over a wrong one?

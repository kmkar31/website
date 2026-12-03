# Critique, 2026-12-03 (cycle 252)

Method: ran `python3 tools/check.py . agents/shots` (all pages, phone/tablet/desktop, light/dark, plus stub-image passes; every line OK, with only sandbox image-not-loaded notes) and `tools/focus_check.py` (OK). Viewed a selection of screenshots. Added probes: lightbox size and tap behaviour with stub images, a 32px browser default font size, no-JS, print emulation with the dark theme toggled, and tab order at 820. Web fonts and Wix images are blocked, so type is judged in fallback fonts and nothing here judges photo quality or crops. The live site was not tested: the fetch of https://kmkar31.github.io/website/ was blocked (the permission request went unanswered). Read critic.md, LOG.md (recent entries and searches) and user-critique.md (unchanged since 2026-10-22). Edited no site files.

## Sources consulted
Topics this cycle: link and underline conventions, link purpose, user font-size preference, robots.txt placement, electrodynamic tether circuit.
- NN/g, guidelines for visualizing links: https://www.nngroup.com/articles/guidelines-for-visualizing-links (carries a 2026 note calling its visual specifics a starting point)
- W3C WAI, Understanding 2.4.4 Link Purpose: https://w3c.github.io/wcag/understanding/link-purpose-in-context
- W3C QA, care with font size: https://w3.org/QA/Tips/font-size
- Google, robots.txt interpretation: https://developers.google.com/search/reference/robots_txt?nav=true (confirms the known limit already logged as an owner Search Console task; not reopened)
- Wikipedia, Electrodynamic tether (secondary source): https://en.wikipedia.org/wiki/Electrodynamic_tether

## Scores
- **AI-tell: 3/10** (unchanged). The visual system reads authored: flat paper, ink rules, hard offset shadows, no gradients, glass, photo chips, stat strip or card trio. Moved since last cycle: the tricycle and sysid prose is much plainer (better). Newly scored against it: the same "The question: How do we...?" line on eight project pages (finding 3).
- **Looks good: 7/10** (unchanged). Coherent in both themes; the tablet ledger strip and About order are improvements. Held back by thin ARGUS and snake pages, the long aerobraking page, and the double-lined highlight in the hero (finding 8).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD, sitemap, noindex 404. Held back by hotlinked media, weak alt text and thin pages. Indexing and the live site not verified.
- **UX: 7/10** (unchanged, marginal). Name, dates, resume and LinkedIn are on the first phone screen and the Projects heading shows there. Tap-to-zoom fails on phones (finding 2); some pages never say what he did.
- **Fun and personality: 7/10** (unchanged). The hold-to-run stamp, struck-through three weeks and 404 line are earned.

No axis is below 7. Findings 1 to 6 are Major on their own merits.

## Cycle 251 fixes
Seen in text or renders: the pad sentence no longer carries the 50% clause; tethered says "The design is"; tricycle and sysid are rewritten with the sysid order fixed and the signal drawing gone; About runs Experience, Education, Skills; the ledger sits under the intro at tablet and links Internships; the first phone row shares "01" and "Start here"; Hasselhoff subheads are sentence case. No overflow in the automated passes. The "Time's up" state was not re-tested. Side effect: finding 10.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met visually. The repeated question formula (finding 3) is the main remaining template pattern.

## Ranked findings

1. **Major (credibility, attribution; owner). Hasselhoff never says what Karthik did, and its code link goes to someone else's account.** hasselhoff-submarine, all viewports. The page is all passive or impersonal ("The sub is powered by...", "Processing... is done using") and ends "Source code: GitHub repo", which opens `github.com/scott-wade/hasselhoff-bot`. No team, teammate or role appears anywhere on the site for this project. A professor who clicks will wonder whose work it is. Quadrotor landing and tethered nanosatellites also never state team or role in plain terms. Fix: ask the owner for one "Team / my part" fact per project and put it in the fact strip. Do not guess. Without new facts, make the link text honest about what is visible in the URL: "Source code on GitHub (scott-wade/hasselhoff-bot)".

2. **Major (phone UX, bug). Tapping an image on a phone makes it smaller.** All project pages with figures, 390x844. Measured on aerobraking, sysid and tricycle: every inline image is 358px wide; in the lightbox it is **342px** (`.lightbox{padding:60px 24px}`). A tap on the enlarged image closes it, so the natural "tap again to zoom" gesture dismisses. These are plots, equations, CAD and FEA images whose small labels are the reason to tap. Desktop works (720 to 1318px). Pinch behaviour inside the overlay was not tested, and Back is not handled by the script. check.py only checks that the lightbox is centred. Fix, simplest: at 620px and under do not intercept the click, so the existing link opens the full file with native pinch-zoom and Back returns. Alternative: zero side padding, image at 2x width in a scrollable box, close only on the button or backdrop. Add a check that lightbox width is at least inline width.

3. **Major (AI-tell, content; owner note 2). "The question: How do we...?" is stamped on eight project pages.** snake, quadrotor landing, Raftar, Hasselhoff, aerobraking, tethered, sysid, tricycle; between the summary and the facts. It is the clearest swap-the-projects-and-it-still-reads-the-same device on the site. It usually restates the summary above it ("tricycle... one working leg" then "How do we design a tricycle that can be pedaled using a single leg...?"). Two make promises the page does not keep: Raftar asks how to build a car "one-fifth the weight of a Ferrari" with matching 0-60 and the page gives no weight, time or answer; snake asks about computationally cheap coordination and never addresses cost. LOG.md shows the line was demoted earlier, and ARGUS has already dropped it; demotion did not remove the formula. Fix: delete the line on all pages. Where it holds a constraint the page otherwise lacks (snake "computationally inexpensive", aerobraking "without human decisions"), fold that into one plain sentence in the body. Removing Raftar's also removes the unsupported Ferrari claim. This needs no new facts.

4. **Major (technical accuracy; owner must confirm). The tether circuit is described in a way a space professor is likely to question.** tethered-nanosatellite: "Earth's ionosphere has free **ions which flow into the tether**, completing a circuit and causing a current", right after saying the 1U's Spindt array emits electrons. The usual account is that one end **collects electrons** from the plasma, the emitter returns electrons at the other, and the circuit closes through the ionosphere; ion collection occurs on some bare tethers but is far less efficient ([source](https://en.wikipedia.org/wiki/Electrodynamic_tether)). The project's own design may differ, so confirm first. Likely fix: "The tether collects electrons from the ionosphere at one end and the Spindt array emits them at the other; the circuit closes through the plasma." Also "Kessler's Syndrome" is normally "Kessler syndrome", and the large "98% of space debris is shrapnel no larger than 1 cm" has no source (the figure caption's source covers the image only).

5. **Major (content; owner). Row 02, snake robots, still has no method or result.** This is the CMU research the Home paragraph leads with. On phone: question, two facts, three uncaptioned photos, one generic sentence, a schematic. Needs owner text: his part, the compliance or gait method, one observed outcome.

6. **Major (robustness, performance, accessibility; owner). Media and resume are still hotlinked from Wix.** Home loads originals for 96px thumbnails, images lack intrinsic dimensions, and alt text such as "second view", "third view", "team figure" says nothing. Needs local files and resume.pdf.

7. **Minor (accessibility). Body text ignores the reader's browser font size, while everything around it obeys.** `body{font:18px/1.6}` (17px on phone). With a 32px default, project prose stays **17px** while captions grow to 29px and the summary to 46px, inverting the hierarchy. The header also overflows: 34px of sideways scroll at 390 on all pages (44px on Projects) and the theme button leaves the screen; Home and Projects overflow 8px at 1366. W3C advises relative base sizes ([source](https://w3.org/QA/Tips/font-size)). Page zoom is a separate mechanism and was not tested here. Fix: `font-size:1.125rem` / `1.0625rem` on body, and let the header nav wrap.

8. **Minor (readability, link affordance). The hero's best fact has three decorations fighting each other.** index.html, `a.hl`: mustard fill, 2px strike through "three weeks", and an underline under the same words, in dark ink unlike every other link. At 390 the old figure sits between two rules and the whole thing reads as emphasis more than a link; where it goes is not suggested by its text (it does pass in-context link purpose, since Seagate is in the sentence, [2.4.4](https://w3c.github.io/wcag/understanding/link-purpose-in-context)). Underlines and link styling should be unambiguous ([NN/g](https://www.nngroup.com/articles/guidelines-for-visualizing-links)). Fix: keep highlight and strike as plain text, and link "intern at Seagate" in the normal link style. This makes the delight clearer.

9. **Minor (no-JS). The theme button shows without JavaScript and does nothing.** All pages. Filters are correctly hidden behind `.js`; do the same: `#theme{display:none}.js #theme{display:grid}`.

10. **Minor (focus order; cycle 251 side effect). At tablet width focus skips the ledger and returns to it after nine rows.** index.html at 820: tab goes hero links, then rows (y 748 to 1797), with the ledger's Internships link, drawn at about y 600, after them. The log accepted this as "usual sidebar order", but at 621-860 the ledger is a full-width strip above the list, not a sidebar. Fix: drop the link from the ledger and keep it text (About is already in the nav), or move the ledger before the list in source and use grid order only on phones (which has the same problem in reverse, so removing the link is cleaner).

11. **Minor (accessibility, figures; owner). The aerobraking model plot relies on red against green.** Caption: "The red lines represent the physics based model and the green lines represent the NN model." Colour is the only stated difference. Re-plot with solid and dashed lines when local figures are made. The action list also still has no units (owner).

12. **Minor (content; owner).** Current status or availability; his role in ARGUS and aerobraking; a baseline for 46 orbits; a fitted value or validation error on sysid as text; whether libration damping was simulated; the pad tolerance figure; whether the York pin-puller and the tethered project are the same work.

13. **Nit (copy).** sysid: "calculates **global** displacement in the **global** frame" (cut the first "global"). Pager teaser "To target: 46 orbits" reads as a log field; "Reaches its target in 46 orbits" matches the page.

14. **Nit (print; fits the print direction). Printing with the dark theme toggled gives washed-out text.** No `@media print`; in a Chromium PDF of About without backgrounds the body grey sampled about 3.2:1 on white, and header and footer styling carry over. A short print block (light tokens, static header, hidden toggle) would let a professor print About cleanly.

15. **Nit (fun).** The sheet has one hidden toy (the 99 s clock). If finding 3 removes the question lines, resist replacing them with another repeated device; a single specific aside per page from existing facts is enough (for example Hasselhoff's SpongeBob naming already works).

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; the "three weeks to 15 minutes" strike idea.
- No horizontal overflow from 320px up at default font size; focus_check OK; 44px targets in the automated passes.
- Plain voice on tricycle, Home, Raftar; shorter sysid with tests and results together.
- Experience first on About; tablet three-column ledger.
- "Aims to" wording on ARGUS and tethered; quadrotor condition and top speed.
- Hold-to-run stamp with hint; "Module count is illustrative"; Hasselhoff's "not yet been tested in a large body of water".
- Desktop lightbox; figure links that work without JS; Previous/Next; noindex styled 404; social card.

## Verdict
The site meets the owner's matte, print-era direction and the cycle 251 writing and ordering fixes landed. It is not finished, and several problems can be fixed now without inventing anything: the phone lightbox that shrinks what the reader asked to enlarge, the question formula repeated on eight pages, fixed-pixel body text, the over-decorated hero highlight, the dead no-JS theme button and the tablet focus jump. The credibility gaps that matter most to a professor (who did Hasselhoff, how the tether circuit works, what the snake research achieved) need the owner, as do local media and the resume.

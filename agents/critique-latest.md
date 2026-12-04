# Critique, 2026-12-04 (cycle 253)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, all 182 result lines OK, including stub and 32px-font passes) and viewed a selection of screenshots (Home, Projects, About and project pages, phone/tablet/desktop, some dark). Added probes: images blocked, a transparent test PNG opened directly in headless phone Chromium, WCAG text-spacing overrides at four sizes (no page-level overflow), landscape phone, phone folds with stub images, and the filter-then-open path. Web fonts and Wix images are blocked, so type is judged in fallback fonts and photo quality and crops are not judged. The live site and one Wix equation image could not be fetched (https://kmkar31.github.io/website/ and https://static.wixstatic.com/media/84da68_b6c64d60aa0c44b19ef20fe814c32e4e~mv2.png: permission requests went unanswered). The gps.gov accuracy page redirected in a loop and was not read. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles plus searches). Edited no site files.

## Sources consulted
Topics this cycle: heading-led scanning, case-study role statements, equations as images, profile structured data.
- NN/g, Layer-cake pattern of scanning: https://www.nngroup.com/articles/layer-cake-pattern-scanning/
- NN/g, UX design portfolios (a design-field source; the role advice carries over): https://www.nngroup.com/articles/ux-design-portfolios/
- W3C, Understanding 1.4.5 Images of Text: https://www.w3.org/WAI/WCAG22/Understanding/images-of-text
- W3C, MathML Core explainer: https://w3c.github.io/mathml-core/docs/explainer.html
- Google, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page

## Scores
- **AI-tell: 2/10** (was 3). Moved: the eight-page "The question: How do we..." stamp is gone, and the hero link is no longer over-decorated. What is left is mild: every page closes with the same "More on X" line plus pager. No gradients, glass, glow, stat strip, card trio or photo chips seen.
- **Looks good: 7/10** (unchanged). Flat paper, ink rules and the dark theme hang together. Held back by heading-less text walls (finding 2), a nearly empty ARGUS page and nine near-identical text rows when media is absent.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD, sitemap, robots, noindex 404. Held back by hotlinked media, thin pages and weak alt text. Live indexing not verified.
- **UX: 7/10** (unchanged, marginal). Name, degree, resume and LinkedIn are on the first phone screen. Held back by findings 1, 2, 5 and 8.
- **Fun and personality: 7/10** (unchanged). The hold-to-run stamp, the struck "three weeks" and the plain colophon are earned. Little else rewards a second page.

No axis is below 7. Findings 1, 2, 4, 5, 6 and 7 are Major on their own merits.

## Cycle 252 fixes
Seen: question line gone; Hasselhoff link names the account; hero link is "intern at Seagate"; at a 32px font the header wraps without overflow in the automated pass (it is tall, three lines of type on Home, but usable); tethered wording changed. check.py now covers the lightbox rule. One possible regression: finding 1. Print was not re-tested.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met, and better than last cycle. The critic's penalty now falls on very little.

## Ranked findings

1. **Major if the files are transparent (phone, possible cycle 252 regression). Equation images may open as black on dark grey.** aerobraking-drl (two reward equations, comparison table) and quadrotor-sysid (translational, rotational, final model), phones. These six carry `class="plain"`, which adds `background:#fff` on the page and in the lightbox. Since cycle 252 a phone tap bypasses both and opens the raw PNG. Measured in headless phone Chromium with a transparent test PNG: the browser's image view painted a #0e0e0e page and #525252 behind the image, so black strokes sit at about 2.7:1. **Not verified:** whether the Wix files are transparent (fetch blocked), and how real iOS Safari or Android Chrome paint them. Fix that is safe either way: for `figure.plain` only, keep the overlay on phones, with its white ground, the image at natural width in a scrollable box and close on the button only. Once media is local, flatten onto white. Add a transparent-PNG case to check.py.

2. **Major (phone readability, hierarchy). Two of the denser pages have no subheadings at all.** tethered-nanosatellite: zero h2, about 470 words including captions, five body paragraphs with no signposts, the fourth filling much of a phone screen. quadrotor-landing: zero h2, about 315 words, with nothing to mark where the pad tests begin (paragraph three). Their neighbours (aerobraking, Hasselhoff, tricycle) have subheads, so these read unfinished. Without headings readers fall back to F-pattern skimming and miss content ([NN/g](https://www.nngroup.com/articles/layer-cake-pattern-scanning/)). No new facts needed. Tethered: "Space debris" / "Dragging with a tether" (split that long paragraph before "Prior to launch") / "Libration, power and heat". Quadrotor: "Landing on a moving deck" / "Search, then land" / "Two pads". LOG declined tricycle subheads as guesswork, then added three in cycle 251; the same method works here.

3. **Minor (robustness, bug). If images fail, sysid ends on an empty "Final model" heading.** quadrotor-sysid, all widths, seen at 390 and desktop in the non-stub render. The script hides the lead-in "With the four coefficients fitted, the system model is:" and the figure, leaving a heading, then "More on Robotics". The symbolic model at the top vanishes too, with its caption defining C_t and the others, which later text relies on. The audit of every page found only this empty heading. Fix: in `gone()`, replace a failed figure with a one-line link ("Resultant system model: open image") instead of deleting it, or hide a heading whose section is empty. Test with images aborted.

4. **Major (technical credibility; owner to confirm). "Global positioning system" will read as GPS.** quadrotor-landing, paragraph 2: the Tumbller's position "was made available to the CrazyFlie via a global positioning system". The test is a 0.8 m circle with a reported 2.5 cm error. Satellite GPS is normally far coarser than that (general knowledge; no source read this cycle), and a robotics professor will wonder whether this was motion capture or an indoor positioning system. Do not guess which. Designer can make it strictly less specific now: "The CrazyFlie was sent the Tumbller's position as it drove." Owner: name the system. Also say what "30% less platform instability" measures, and how many landings "100%" covers.

5. **Major (information architecture). Rows 02 and 03 are the two thinnest pages, and "Start here" feeds straight into them.** Home, Projects, pager. Aerobraking's Next is snake robots (no method or result), then ARGUS, whose whole body is "Why not use GPS or the ground? GPS has export restrictions, and large ground stations are expensive." A visitor following the site's own path gets two stubs before reaching quadrotor landing. LOG (the lead-row ordering decline near line 1159) kept the order partly because of "Sheet n of 9" captions; those were removed in cycle 249, so that reason has lapsed. Fix: order by evidence on the page, for example aerobraking, quadrotor landing, Raftar, then snake, with ARGUS last. Snake is the CMU research, so the owner may prefer it second once it has substance; ARGUS has no such claim on third place. Owner: add ARGUS's status and his part, and the snake method and result.

6. **Major (credibility; owner). Role is still missing where teams are implied.** Hasselhoff (code under `scott-wade`, all passive), quadrotor landing ("This project built"), tethered ("This project aims"), ARGUS (nothing). Raftar shows the right form ("My part was..."). NN/g advises stating your specific role and making your contribution clear in team work ([source](https://www.nngroup.com/articles/ux-design-portfolios/)). Needs one owner sentence per page. Invent nothing.

7. **Major (performance, robustness; owner). Images and resume are still hotlinked from Wix.** Nine requests for originals on Home and Projects, no width or height, alt text like "second view", "third view", "team figure". If the Wix account lapses the portfolio loses all photographs and the resume. Needs files in the repo.

8. **Minor (UX, IA). The only big button on Home goes to a copy of what is directly under it.** index.html, all widths. "See the projects" leads to projects.html, which lists the same nine rows with the same text and stamps; at 390 the Home "Projects" heading starts just below the button. The recruiter's likelier action, the resume, is a small text link beside it, and on phones it is not in the header. Fix: make "Resume (PDF)" the boxed button and drop "See the projects" (nav and the list already do that job), or point the button at the aerobraking page with its real title.

9. **Minor (content). Aerobraking's Result says the same thing twice.** The pull quote: on the physics simulator the agent's inputs reach the target in 46 orbits. The next paragraph: to verify, the inputs "were fed into the simulator", and the NN model "was accurate enough that those inputs still brought the spacecraft to a target orbit". Fix: delete that paragraph and add to the NN-model paragraph under Method: "Inputs found on this model still reached the target on the physics simulator." This also removes the odd "a target orbit". The figure and caption stay.

10. **Minor (accessibility, content). The sysid and reward equations exist only as images, with alts that do not state them.** "Translational dynamics", "Rotational dynamics", "Resultant system model". A screen reader or search engine gets no model from a system identification page. W3C asks for real text over images of text where the technology can show it, unless a presentation is essential ([1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text); the page does not discuss equations, so applying it here is my reading). MathML renders as page text and is searchable ([explainer](https://w3c.github.io/mathml-core/docs/explainer.html)). Needs the owner's source equations; do not transcribe unseen images. This would also settle finding 1.

11. **Minor (figures and numbers; owner, carried over).** Red against green is the only stated key on the aerobraking model plot; the action list has no units; the debris shares (under 1% and 98%) have no source and sit oddly beside "tracks nearly 40,000 objects"; confirm which end of the tether collects charge.

12. **Nit (SEO). About's ProfilePage has no image.** Google lists `image` as recommended for the main entity, and warns against placeholders ([source](https://developers.google.com/search/docs/appearance/structured-data/profile-page)). The About portrait is a real image already in the page: add its URL to `mainEntity.image`. `dateModified` is meant to reflect human edits to the profile, so do not stamp it with the build date. LOG once called the wrapper optional; this is only the one extra property.

13. **Nit (fun; taste).** The tethered drawing says "Not to scale". It could say how far off in one plain clause drawn from its own facts, for example that the 500 m tether is thousands of times longer than the small satellite (confirm the 1U edge length before printing a figure). One dry aside, no new device or animation.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; the struck "three weeks"; "intern at Seagate" as a normal link.
- Question formula gone; do not replace it with another repeated line.
- No page-level overflow under text-spacing overrides or the 32px-font pass.
- Raftar's "My part was..." sentence; plain voice on tricycle; Hasselhoff's honest "not yet been tested in a large body of water".
- Hold-to-run stamp with its hint; "Module count is illustrative".
- Real photos first on project pages; image links that work without JS; Previous/Next with specific teasers; styled noindex 404; social card.

## Verdict
The matte, print-era direction holds and cycle 252 removed the clearest remaining template habit. The site is now more plain than generic; its weakness is uneven substance and structure. Several things can be done now without any new fact: protect the equation images on phones, give tethered and quadrotor landing subheadings, fix the empty "Final model" fallback, stop the "global positioning system" phrase implying GPS, move ARGUS down the order, trim the repeated aerobraking result and give Home's main button a better job. What would most change a professor's or recruiter's view still needs the owner: his role on team projects, a result for the snake research, substance on ARGUS, and local media and resume.

# Critique, 2026-12-05 (cycle 264, reviewing the cycle 263 fixes)

Method: ran `python3 tools/check.py . agents/shots` (exit 0, 307 OK lines, no failures). Viewed contact sheets of its screenshots (phone light and dark, tablet, desktop, placeholder-image "stub" passes, 320 reflow, large font) and six social cards. Rendered the aerobraking and tether pages with all remote requests blocked, read the text, titles, descriptions, JSON-LD and sitemap, and measured Home positions at 320, 390 and 1366. Read the recent part of `agents/LOG.md` and searched the older entries. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photos, crops, GIFs, charts and equation images are not judged. Edited no site files.

## Sources consulted
Topics this cycle: scanning and headings, search titles and profile markup, motion, colour in charts, alt text.
- NN/g, F-shaped pattern: https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
- NN/g, layer-cake scanning: https://www.nngroup.com/articles/layer-cake-pattern-scanning/
- Google Search Central, title links: https://developers.google.com/search/docs/appearance/title-link
- Google Search Central, ProfilePage: https://developers.google.com/search/docs/appearance/structured-data/profile-page
- W3C, Understanding 2.2.2 Pause, Stop, Hide: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
- W3C, Understanding 1.4.1 Use of Color: https://w3.org/WAI/WCAG21/Understanding/use-of-color
- W3C WAI, alt decision tree: https://w3.org/WAI/tutorials/images/decision-tree/
- web.dev, Fetch Priority: https://web.dev/articles/fetch-priority
- Carried from earlier cycles, not re-fetched: https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/ , https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf , https://nu-msr.github.io/portfolios.html , https://web.dev/articles/optimize-cls , https://www.w3.org/WAI/tutorials/images/complex , https://www.analog.com/en/analog-dialogue/articles/introduction-to-spi-interface.html , https://en.wikipedia.org/wiki/Electrodynamic_tether

Web search and fetch worked (WebFetch marked several results as stored copies). Blocked: https://kmkar31.github.io/website/ (permission request unanswered; not retried or fetched another way). Treat the live site, live images and outbound links as unverified.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or photo chips. Paper, ink rules, hard shadows, the struck "three weeks", stamps, the notch strip and the SpongeBob story read as chosen. Moved since last cycle: the "Why snake robots" heading is gone, the tricycle's two-loose-shapes drawing is gone, tether and Hasselhoff restatement is reduced, and the notch strip now has its payoff sentence (all better). Residue: the snake page's only prose is still textbook, three pages still say things twice (finding 6), nine evenly built rows (deliberate, taste).
- **Looks good: 7/10** (unchanged). One coherent system in both themes, a calm centred desktop column, clear drawings at 320. Held back by ARGUS, Raftar and snake being mostly empty or photo stacks, long unbroken prose on aerobraking, and more pages now depending wholly on hotlinked pictures for any visual interest. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique descriptive titles ([Google](https://developers.google.com/search/docs/appearance/title-link)), canonicals, one h1, JSON-LD, per-project cards, sitemap and robots. Held back by thin pages (ARGUS, Raftar, snake: about 60 to 90 words in `main` before the pager), hotlinked images without dimensions and equations as images. Indexing not verified.
- **UX: 8/10** (unchanged). At 390x844 Home shows name, degree, Resume, LinkedIn, both result links and the Projects heading (top at 724 px). Project pages name the owner and link back; the pager avoids dead ends. Held back by the unanswered "did it beat anything", missing dates and status, and finding 7.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", "failed to land on the target", the naming story, "0 no burn". Snake, ARGUS, Raftar, sysid, tether and tricycle have no such moment. Concrete idea in finding 6: a small ruled ledger of the four sysid unknowns, each with the test that finds it. It uses only facts already on the page.

No axis is below 7.

## Cycle 263 fixes
Holding: "simulated" travels with 46 on Home, row stamp and pager; snake order is photo, prose, photos; Raftar sentence reads correctly; tether drawing removed, so no satellite order is drawn; tricycle drawing removed; Home fallback drawing is captioned "Orbits shrinking around Mars"; Raftar card rule and stamps now end together; notch sentence reads well at 390.
Regressed or incomplete: findings 2 and 5 (both side effects), finding 3 (the new lede), finding 6 (tether still repeats itself).

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed, in both themes.
2. Must not look AI-generated: largely met. Remaining risk is filler and restatement (findings 4 and 6), not visual style.

## Ranked findings

1. **Major (content, evidence; owner, carried).** The lead project still does not say whether it beat anything. aerobraking-drl, all widths: it aims to aerobrake "faster and on less fuel", then gives 46 orbits, 8.4 km and +5 with no fuel total, duration or baseline, and ends on an image captioned only "Comparison of traditional and RL based methods." A professor will ask first. [MIT AeroAstro](https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/) asks what came of the design. Owner: one sentence on the comparison, and why episodes start at 10038 km. Do not read it off an unseen image.

2. **Major (robustness, content; designer; regression from cycle 263).** The Kessler explanation moved from body text into the debris image's caption. `site.js` plus `.project figure.broken-fig{display:none}` hide the whole figure, caption included, when its Wix image fails. With remote requests blocked, the tether page at 390 contains neither "Kessler" nor "IEEE Spectrum": the only support for "demonstration for clearing debris" and its source both vanish. The magnetorquer explanation and CubeSatShop link vanish the same way (that one is older). Fix: put the Kessler sentence and its source back in a paragraph, preferably right after the "only orbit this pair lowers is its own" sentence, and leave the caption short. Better still, keep any caption that carries a link or explanation visible when its image drops, and add a check.py assertion on the blocked-image pass.

3. **Major (clarity of the lead project; designer; cheap).** The new lede reads "Trained a PPO agent to pick the burns during aerobraking at Mars. Replayed on a physics simulator, its inputs reached the target." A reader who stops here (most do; [NN/g](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) says to front-load the key point) cannot tell why anything was "replayed", because the neural-network stand-in appears only under Method and again under Result. That stand-in is the most interesting engineering choice on the page. Fix, from facts already there: "Trained a PPO agent on a neural-network stand-in for the physics to pick the burns during aerobraking at Mars. Replayed on the physics simulator itself, its inputs reached the target." Do not claim a speed-up figure. Also reword the meta and JSON-LD description, "reaches its target orbit after 46 simulated orbits": it repeats "simulat-", and the page only claims the apoapsis target (periapsis-raising burns are described as a later step, with no result). Say "brings the apoapsis to its 4906 km target within 46 orbits in simulation".

4. **Major (content; owner, carried).** Snake robots, the research Home names first, and ARGUS still have almost no page: no gait, hardware, terrain, individual role, status or result. The snake page's only prose is a general statement about snake robots, and its three photos have no captions. Owner: three or four sentences each and a caption per photo. Designer: nothing to invent, no filler drawings.

5. **Minor (accessibility, writing; designer; regression from cycle 263).** The new alt on the aerobraking comparison image is a note about the page: "Image of the comparison; its entries are not repeated in the page text". Because this is a `plain` figure, a failed load turns that alt into visible link text: at 390 with images blocked the last thing on the lead project is a red link reading "Image of the comparison; its entries are not repeated in the page text (open image)", then the caption. It reads like an editor's comment. [W3C's decision tree](https://w3.org/WAI/tutorials/images/decision-tree/) asks for a short identification plus the information elsewhere on the page. Fix now: alt "Methods comparison, full image", which gives the link "Methods comparison, full image (open image)". Do not say table or chart unless confirmed. Owner: type the comparison as text.

6. **Minor (scannability, delight; designer; cheap).** Three pages still say things twice.
   - Tether: the lead caption says "The daughter satellite is housed within the mother satellite until they are inserted into orbit", and the body says "Prior to launch, the 1U "daughter" satellite is housed within the 3U "mother" satellite." Cut the caption's second sentence.
   - Tricycle: the lede says "A tricycle for riders with one working leg", and the next paragraph on screen says "This tricycle is for people with lower-limb disabilities who have full function in only one leg." Merge the precise wording into the list lead-in: "For riders with full function in only one leg, it has to:".
   - Sysid: "The tests" explains hover and sinusoidal rotation, then both "Results of the ... tests" captions explain them again. Replace the prose repetition with a ruled four-row ledger: Ct, hover (thrust balances weight); Croll, Cpitch, Cyaw, sinusoidal rotation about that axis. Leave values out until the owner types them, and do not settle the "displacements" versus "accelerations" wording in the ledger.
   [NN/g](https://www.nngroup.com/articles/layer-cake-pattern-scanning/) finds readers scan by distinct, informative blocks; repeated text dilutes them.

7. **Minor (UX, findable contact; designer; cheap).** About, phone: the opening offers "Resume (PDF)" but no LinkedIn; the phone header has none either, so the site's only contact route is in the footer below Experience, Education and Skills. Add the LinkedIn text link beside Resume, as Home does. LinkedIn-only contact itself is the documented decision.

8. **Major (credibility, recency; owner, carried).** Aerobraking, quadrotor landing, sysid, Hasselhoff, tricycle, tether and ARGUS have no date or context, and nothing says what he is doing after the 2023-2025 MS. About's York 2022 entry resembles the tether work but neither links the other; do not infer a link. [BU](https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf) asks for project context.

9. **Major (credibility; owner, carried).** Individual role is missing or passive where a team is implied: Hasselhoff, quadrotor landing, tether ("The thermal profile was calculated too"), aerobraking, ARGUS. Quadrotor gives "100%" with no number of landings, and the 5.6 s, 2.5 cm run at top speed is one "successful landing" with no rate. Owner: role per project and trial counts. Raftar: alone, or leading a subteam?

10. **Major (delight, evidence; owner, carried).** No video for quadrotor landing, snake robots or Hasselhoff, all about motion. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video. No placeholders.

11. **Major (performance, robustness; owner, carried).** Photos and the resume still depend on Wix, including Home's one boxed button, and figures have no width and height ([web.dev](https://web.dev/articles/optimize-cls)). Tether and tricycle now have no repo-local visual at all. Owner: commit `media/` and `resume.pdf`, and check one live page. The first project figure already has `fetchpriority="high"` ([web.dev](https://web.dev/articles/fetch-priority)); keep it.

12. **Minor (technical credibility; owner, carried).** Tether text puts the Spindt array on the 1U, and which satellite flies lower, the inclination and the emitting end are unstated; check against the usual arrangement ([Wikipedia](https://en.wikipedia.org/wiki/Electrodynamic_tether)). Hasselhoff says every remote command goes over SPI without saying what physically carries it to the submarine ([Analog Devices](https://www.analog.com/en/analog-dialogue/articles/introduction-to-spi-interface.html)). Aerobraking action units are unstated. Was the tricycle built, and what did FEA find?

13. **Minor (accessibility, content as images; owner, carried).** Aerobraking's network-model plot is keyed only "red lines" against "green lines". [WCAG 1.4.1](https://w3.org/WAI/WCAG21/Understanding/use-of-color) requires a visible cue besides colour, and alt text alone does not satisfy it. Owner: re-export with solid versus dashed lines or direct labels. Sysid coefficients and final model, and both reward equations, exist only as images ([W3C complex images](https://www.w3.org/WAI/tutorials/images/complex)).

14. **Nit (writing; designer).** Aerobraking mixes "physics based" (five times in the markup, counting one alt) with "physics-based" (twice); hyphenate all. "ΔV's" needs no apostrophe.

15. **Nit (SEO; designer; optional).** About's ProfilePage markup has no `dateModified`, which [Google recommends](https://developers.google.com/search/docs/appearance/structured-data/profile-page) for human-edited changes. build.py already carries content-based dates for the sitemap; reuse the About one. No ranking gain is promised.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; one dark palette for system and toggled dark.
- Name-first Home with dates, boxed "Resume (PDF)", LinkedIn, two result links with conditions, all on the first 390x844 screen.
- "Simulated" attached to the 46-orbit claim.
- Notch strip with "0 no burn" and the plain sentence under it.
- Owner's name on the first phone screen of project pages; readable "All projects" link; wide pager.
- Quadrotor numbers kept with their conditions; clear drawing labels at 320.
- Ruled "How a round goes" list, hold-to-run stamp, struck "three weeks", 404 line with two ways out.
- GIF Pause control ([WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide)), large-text handling, forced-colors cues.
- No unsourced debris figures; tether summaries claim only self de-orbit; honest "not to scale" and "not yet been tested in a large body of water".
- Per-project social cards, content-based sitemap dates.

## Verdict
The site is matte, coherent and recognisably authored, and most of last cycle's fixes hold. Two of them leaked: moving the debris explanation into a caption makes it disappear whenever Wix fails, and the new comparison alt shows up as an editor's note in the same case. The lead project's lede also mentions a replay without saying what was replayed from. Those, the remaining repetition and the missing LinkedIn link on About are cheap designer work. The scores will not move much further without what only the owner can supply: the aerobraking comparison, dates and current status, substance for snake and ARGUS, video, his role on team work, typed results, and media and a resume that do not depend on Wix.

# Critique, 2026-12-04 (cycle 254)

Method: ran `python3 tools/check.py . agents/shots` (no failures seen, including stub, 32px-font and equation passes) and viewed a selection of screenshots: Home (phone, tablet dark, desktop, with and without placeholder images), Projects, About, ARGUS, snake, tethered, quadrotor landing, sysid, Hasselhoff, aerobraking, 404, the equation overlay and og.png. Added probes: equation overlay at three synthetic image shapes, browser Back with the overlay open, 360x640 and landscape folds, no-JS sysid. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photo quality, crops and the real equation image sizes are not judged. The live site was not fetched. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles plus searches). Edited no site files.

## Sources consulted
Topics this cycle: overlays and the Back button, zoom and two-dimensional content on phones, conclusion-first ordering, video and role in engineering portfolios.
- NN/g, Accidental overlay dismissal: https://www.nngroup.com/articles/accidental-overlay-dismissal/
- Baymard, Back button expectations: https://baymard.com/blog/back-button-expectations
- Baymard, Mobile image gestures (tested on shop product images; applying it here is my reading): https://baymard.com/blog/mobile-image-gestures
- W3C, Understanding 1.4.10 Reflow: https://www.w3.org/WAI/WCAG22/Understanding/reflow
- NN/g, Inverted pyramid: https://www.nngroup.com/articles/inverted-pyramid/
- Northwestern MS Robotics, portfolio advice: https://nu-msr.github.io/portfolios.html
- MIT MechE Communication Lab, portfolios: https://mitcommlab.mit.edu/meche/commkit/portfolio/
- web.dev, LCP misconceptions (used only to confirm lead images are set up sensibly): https://web.dev/blog/common-misconceptions-lcp

## Scores
- **AI-tell: 2/10** (was 2). Moved: the stamped "More on X" close is gone, which was the main repeated device left. What remains is mild: the evenly built ledger rows and "For the record" box. No gradients, glass, glow, stat strip, card trio or photo chips seen. The two hand-written cross-links read as authored.
- **Looks good: 7/10** (unchanged). Paper, ink rules, hard shadow and the dark theme are coherent; the new subheads fix the two text walls. Held back by the nearly empty ARGUS page, the equation overlay (a thin image floating in a screen-high white sheet) and uneven row metadata on phones.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD (About now has an image), sitemap, robots, noindex 404, descriptive pager links. Held back by hotlinked media, two very thin pages (ARGUS about 75 words, snake about 120 in main) and equations that exist only as images. Live indexing and rich results not verified.
- **UX: 7/10** (unchanged, marginal). Name, degree, a boxed resume button and LinkedIn are on the first screen at 390x844 and 360x640. Findings 2, 3 and 4 keep it from going higher.
- **Fun and personality: 7/10** (unchanged). The hold-to-run stamp, struck "three weeks", the 404 "failed to land on the target" and the tether scale remark are earned. Nothing on the site moves or shows a robot working, which caps it (finding 1).

No axis is below 7. Findings 1 to 6 are Major on their own merits.

## Cycle 253 fixes
Seen and holding: equation figures use the overlay on a white ground; failed equation images become "(open image)" links, so "Final model" is no longer empty; subheads on tethered and quadrotor landing; "global positioning system" phrase gone; new project order; Resume is the Home button; repeated aerobraking verification paragraph gone; ProfilePage image; "More on" close removed. Follow-on problems: findings 2, 3 and 7.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met, slightly better than last cycle.

## Ranked findings

1. **Major (credibility, delight; owner). A robotics portfolio with no video.** All project pages; no video or embed was seen in any page text or screenshot. LOG's baseline entry says the original Wix project pages had embedded videos that are missing here. Snake gaits, a drone landing on a moving robot, a driven submarine and a race car are all motion claims shown only as text, stills and drawings. Northwestern's robotics programme advises an edited video of each project working, placed first ([source](https://nu-msr.github.io/portfolios.html)). Owner: supply clips or YouTube links, starting with quadrotor landing, snake and Hasselhoff. Designer, once files exist: click-to-play with a local poster, no autoplay, one line saying what the viewer is seeing. Add no placeholder before then.

2. **Major (phone readability; follow-on to cycle 253). The equation and table overlay can never show the whole image on a phone.** aerobraking-drl and quadrotor-sysid, 390 px. The plain overlay renders at natural width up to 1200 px in a 374 px box: with a synthetic 1200x200 or 2000x300 image about 31% is visible, with 900x600 about 40%. Pinching out cannot shrink a fixed overlay below the page's normal scale, there is no "fit" control and nothing says to drag sideways. A short equation sits in the middle of a 724 px white sheet (plain-lightbox-aerobraking-drl-phone.png). **Not verified:** real Wix image sizes, real iOS/Android gestures. W3C allows two-dimensional scrolling for content that needs it but keeps it confined and advises fitting graphics to the viewport where possible ([1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow)); shoppers in Baymard's tests expected pinch and double-tap zoom on images ([source](https://baymard.com/blog/mobile-image-gestures)). Fix: open fitted to width (whole equation, white ground), and let a tap or an "Actual size / Fit" button switch to the pannable view with a visible "drag to see the rest" line. Size the white ground to the image. check.py currently asserts natural size, so update that assertion too.

3. **Major (navigation). Back with the overlay open throws the reader off the page.** Both equation pages on phones (new reach since cycle 253), and any overlay above 620 px. Verified headlessly: Projects, then aerobraking, open an equation, press Back: lands on projects.html. On Android, Back is the natural way to dismiss a full-screen sheet; the reader loses their place deep in the longest page. NN/g and Baymard both say Back should close the overlay ([NN/g](https://www.nngroup.com/articles/accidental-overlay-dismissal/), [Baymard](https://baymard.com/blog/back-button-expectations)). Fix: `history.pushState` on open; `popstate` closes; Close and Escape call `history.back()` so no stale entry remains. Check it against the projects filter's `replaceState` and `hashchange` handling, and add the case to check.py.

4. **Major (content, IA; owner). The research the Home page leads with has almost no page.** The second sentence on Home links to snake robots; that page has a lede, three photos, one "Why snake robots" paragraph, a drawing with an "illustrative" module count and a lab link. Nothing says which gaits, what "compliant" was done with, what terrain or what happened. ARGUS is two sentences and two facts, with no status or role. Both fail "show how it performed" ([MIT CommLab](https://mitcommlab.mit.edu/meche/commkit/portfolio/)). Owner: three or four sentences each (what you did, on what hardware, what happened). The reorder to row 04 and 09 was the right interim; invent nothing.

5. **Major (credibility; owner, carried). Role is missing where teams are implied.** Hasselhoff (code under `scott-wade`, passive throughout), quadrotor landing ("This project built"), tethered ("This project aims"), ARGUS. Raftar's "My part was..." is the model. Both portfolio guides ask for your specific contribution on group work ([Northwestern](https://nu-msr.github.io/portfolios.html), [MIT](https://mitcommlab.mit.edu/meche/commkit/portfolio/)). One owner sentence per page.

6. **Major (performance, robustness; owner, carried). Every photograph and the resume still live on Wix.** The resume is now the one boxed button on Home, so a single lapsed Wix URL breaks the main call to action. Thumbnails request originals; images lack width and height. Owner: commit `media/` and `resume.pdf`.

7. **Minor (content order; partly a cycle 253 regression). Aerobraking's Method announces a result before the reader knows what it refers to.** aerobraking-drl, all widths. "Inputs found on this model still reached the target on the physics simulator" is the last line of Method paragraph one, before reward, policy or any "inputs" have been introduced. The "within 1 km" accuracy appears twice, in the Setup figure caption and again in that paragraph, and the network-model figure sits under Setup although Method is what explains it. Fix: move the figure under that Method paragraph; cut the accuracy sentence from the caption (keep the red/green key); move the "inputs" sentence into Result: "Those inputs were found on the neural-network model of the physics and still reached the target on the simulator itself." Owner: Method says the network was built "to reduce training time" from 1 week on 50 cores, but never says what the time became. That number is the payoff.

8. **Minor (hierarchy, phone). Sysid opens on equations before saying what the project is for.** quadrotor-sysid, phone fold (sys-fold probe, synthetic images): lede, facts, two shrunken equation images, a symbol caption, and only then "The objective of this project is...". Cycle 251 moved the model up to lead with a figure, but equations are not a first look the way a photograph is: they need the objective to be readable, and with images failing the page opens on two bare links. NN/g: state the point first, detail after ([source](https://www.nngroup.com/articles/inverted-pyramid/)). Fix: objective paragraph and the frames-of-reference figure first, then a subheading "The symbolic model" over the two equations and caption.

9. **Minor (readability, copy). "Search, then land" is one dense passive paragraph with a doubled verb.** quadrotor-landing, phone: about a screen tall. "A secondary disturbance-rejection controller was implemented on the Tumbller to implement trajectory-following." "Each phase operated an individual..." Rewrite without new facts, split in two: "The CrazyFlie's maneuver has two phases, search and land, each with its own high-level model predictive controller. A finite state machine picks the phase and sets its objectives." Then: "On the Tumbller, a second disturbance-rejection controller keeps it on its path. The CrazyFlie is sent the Tumbller's position as it drives, but not the path, so a trajectory-prediction routine lets it move ahead of the platform." Keep the page's tense consistent.

10. **Minor (technical credibility; owner, carried). Open questions a professor would ask.** Which positioning system fed the CrazyFlie; what "30% less platform instability" measures; how many landings "100%" and "5.6 s, 2.5 cm" cover; sysid fitted coefficient values and any validation; red/green-only key on the aerobraking model plot; units of the action set; source for the debris "98%" figure; which end of the tether collects charge.

11. **Minor (accessibility, SEO; carried). Sysid and reward equations exist only as images.** Alts name them but do not state them. Needs the owner's equation source for MathML; do not transcribe unseen images.

12. **Nit (IA; taste). "For the record" has an odd first entry.** Home. "Built: Pin-puller for a 3U CubeSat, 2022" is a one-item category on a site full of built things, and it is not a link, while About#experience has the matching line. Relabel to "At York, 2022" or fold it into that internship entry, using only what About already says.

13. **Nit (phone rhythm). Row metadata stacks unevenly.** Home and Projects, 390 px: rows 02, 04, 07 to 09 read "02 Robotics / Controls" on one line; rows 03, 05 and 06 put the number alone, then the stamp, then tags (three lines, orphaned number). Let number and stamp share a line, as row 01 does with "Start here", wrapping the long Raftar stamp only if needed.

14. **Nit (copy). Tether scale note reads as a physical claim.** "Next to a true 500 m tether, neither satellite would be visible" can be read as being about seeing them in orbit. Plainer: "Not to scale: drawn to scale, neither satellite would show."

15. **Nit (link hygiene).** aerobraking-drl links Falcone et al. as `http://dx.doi.org/10.2514/6.2022-2497`; use `https://doi.org/10.2514/6.2022-2497` (target not fetched this cycle).

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; boxed "Resume (PDF)"; struck "three weeks"; "intern at Seagate" as a normal link.
- Subheads on the long pages; failed equation images turning into labelled links; white ground for equations.
- No repeated question line or "More on" formula; the two cross-links where subjects really overlap.
- Lead images on project pages are real `img` tags with `fetchpriority="high"` and no lazy loading.
- No overflow in the automated stub and 32px-font passes; image links work without JS.
- Raftar's "My part was..."; Hasselhoff's honest testing limit; hold-to-run stamp with hint; 404 line.

## Verdict
The matte, print-era direction is intact and the site no longer reads as templated. Cycle 253 fixed what it set out to, but its phone equation overlay is only half a solution: it guarantees contrast while hiding most of the image and leaving Back to eject the reader. Those two, plus the aerobraking ordering, the sysid opening and the quadrotor paragraph, can all be fixed now without a single new fact. The ceiling is set by what only the owner can supply: video of the robots moving, substance on the snake research and ARGUS, his role on team projects, and media and resume that do not depend on Wix.

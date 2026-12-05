# Critique, 2026-12-05 (cycle 261)

Method: ran `python3 tools/check.py . agents/shots` (the output tail was all OK with no FAIL line; the exit code was not captured because I piped it). Viewed a selection of screenshots: Home (phone full and fold, 320 fold, desktop light, tablet dark), Projects (phone dark, forced colors), About (desktop dark, phone stub), aerobraking (desktop, phone dark), snake phone, ARGUS desktop, tethered (tablet, phone stub), Hasselhoff desktop and its drawing at 390, quadrotor landing desktop stub, sysid desktop stub, tricycle phone stub, Raftar phone stub, 404 phone, snake social card. Extra probes: page text, titles, descriptions and alts of all pages; where the owner's name is rendered on three project pages at 320, 390 and 1366; which results and roles appear in Home and Projects text; sitemap dates against the git clone. Web fonts and Wix images are blocked, so type is judged in fallback fonts and photos, crops, GIFs and equation images are not judged. The live site was not tested. Edited no site files.

## Sources consulted
Topics this cycle: orientation on deep-linked pages, sitemap dates, text alternatives for charts, profile structured data.
- NN/g, "You are here" navigation: https://www.nngroup.com/articles/navigation-you-are-here/ (summarised read)
- Google Search Central blog, sitemap lastmod: https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping (long page; only a summarised later section was usable)
- W3C WAI, Complex images: https://www.w3.org/WAI/tutorials/images/complex
- Google, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page?authuser=2 (no new finding from it)
- Carried from earlier cycles, not re-fetched: https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/ , https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf , https://nu-msr.github.io/portfolios.html , https://web.dev/articles/optimize-cls , https://www.w3.org/WAI/WCAG22/Understanding/images-of-text

Not read, and not fetched by other means: Google's "Build and submit a sitemap" page (refused by robots rules); NN/g on opening links in new tabs (fetch service rate limit, twice); https://www.raftariitm.com/ and https://github.com/scott-wade/hasselhoff-bot (permission request unanswered, as last cycle). The CMU Biorobotics, CubeSatShop, IEEE, DOI and resume links were not checked this cycle. Treat all outbound links as unverified.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or photo chips. Paper, ink rules, hard shadows, the struck "three weeks", stamps and the SpongeBob story read as chosen. Residue: nine evenly built rows (deliberate, taste); the Hasselhoff drawing, four identical circles and a rounded box (finding 4); textbook openers ("This project builds off work done by", "The goal is"). Moved: ARGUS and snake filler drawings gone and unsourced debris numbers gone (improved). The Hasselhoff drawing is now the weakest piece of art.
- **Looks good: 7/10** (unchanged). Consistent retro system in both themes, centred desktop column, the wider pager fixes last cycle's cramping. Held back by text-only short pages (ARGUS, snake), the generic submarine drawing and long unbroken prose on aerobraking. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonicals, one h1, sitemap, JSON-LD, a card per project. Held back by thin pages (about 66 words in ARGUS main, 98 snake, 119 Raftar), hotlinked media without dimensions, equations as images and unreliable sitemap dates (finding 11). Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Home passes the 30-second test at 390x844: name, degree, resume, LinkedIn, lead title. Held back by two things a scanner meets next: a shared project link on a phone does not say whose it is, and the second project hides its numbers (findings 1 and 2).
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", "failed to land on the target", the naming story. Still no robot visibly moving apart from two knee GIFs (not seen here).

No axis is below 7.

## Cycle 260 fixes
Holding: debris figures are gone from the tether page; system dark matches toggled dark (check passes); forced colors marks the current page and active filter (viewed); the 1366 pager is no longer squeezed and a lone link spans it; ARGUS and snake drawings are off their pages; Hasselhoff says "tub" consistently. No functional regression found. Side effects: ARGUS and snake are now plainly short (finding 6), and "Why debris" is down to a stub (finding 13).

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed, in both themes.
2. Must not look AI-generated: largely met. Remaining risk is finding 4 and thin or evenly shaped content.

## Ranked findings

1. **Major (UX, identity; designer; cheap).** On a phone, a project page never says whose portfolio it is. Measured on aerobraking, snake and quadrotor landing at 320 and 390: the only rendered "Karumanchi" is the footer copyright, at y=5899 of 5963 px on aerobraking. `.brand-name` is hidden, leaving a "K" square; the H1 is the project title. A recruiter or professor opening a shared project link cannot answer "who is this" without scrolling to the end or leaving. [NN/g](https://www.nngroup.com/articles/navigation-you-are-here/) notes any page may be the first one seen and wants site identity visible, usually top left. The earlier decline ("name by K mark on phone ... name in H1") holds only for Home. Fix without growing the header: add a byline on project pages beside the subject line ("Karthik Karumanchi / Space / Controls", name linking Home), or show the name in the header where it fits at 360 px and up. Check the same on About.

2. **Major (UX, scannability; designer; reopens "row 02 has no hard fact").** The quadrotor result is the site's most concrete robotics number and appears on neither Home nor Projects. Row 02 reads "Landed a CrazyFlie on a Tumbller ... with model predictive control and a state machine"; no stamp. Neither page's main text contains "2.5 cm", "5.6 s", "100%" or "0.38". Meanwhile row 05 is stamped with a game rule (99 s) and row 06 with a design length (500 m). The page's own facts strip now states a hard result. Fix: add to the row blurb, and to the Home "Further down" link, wording such as "2.5 cm landing error with the platform at its 0.38 m/s top speed (5.6 s)". Keep the condition attached; the page describes that as a landing, so do not turn it into an average.

3. **Major (content, evidence; owner, carried).** The lead project still does not say whether it beat anything. aerobraking-drl aims at "faster and on less fuel"; the text gives 46 orbits, 8.4 km and return +5 but no fuel total, duration or baseline, and ends on a comparison image captioned only "Comparison of traditional and RL based methods." [MIT AeroAstro](https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/) asks what came of the design. Owner: one sentence under the table, and why episodes start at 10038 km.

4. **Major (AI-tell, information design; designer).** The Hasselhoff drawing is generic filler (viewed at 390 and 1366): a rounded rectangle, four identical circles and a target ring. The caption says two thrusters drive in the plane and two control depth, but the drawing does not show which is which. The target sits beside the sub, while the text puts the IR beam on the bottom of the tank, and the visible caption never says it is a top view (only the aria-label does). It would suit any four-thruster robot, and the page already has CAD figures. Fix: drop it, or replace it with the round as a labelled print-style sequence using only the page's words: spins and waits, joystick moves and 99 s start, over target with blue light, lands, resurfaces. That is information and the page's most playful material. Do not invent thruster positions.

5. **Major (credibility, recency; owner, carried, one sharper question).** Aerobraking, quadrotor landing, sysid, Hasselhoff, tricycle, tethered and ARGUS have no date or context, and nothing says what he is doing after "MS ... 2023-2025". About's York 2022 entry (pin-puller for a 3U CubeSat, incident solar energy, temperature range) closely overlaps the tether page (pin-puller, solar power, thermal profile), yet neither links the other. Owner: is it the same work? If so, say "York University, MITACS, 2022" on the tether page and link both ways. Do not infer it. Also one status line, and year plus course or lab per project ([BU](https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf) asks for context).

6. **Major (content; owner, carried).** Snake, the research Home names first, and ARGUS have almost no page: no gait, hardware, terrain, role, status or result. Owner: three or four sentences each. No more drawings or furniture in their place.

7. **Major (delight, credibility; owner, carried).** No video for quadrotor landing, snake or Hasselhoff. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video of each. No placeholder.

8. **Major (credibility; owner, carried).** Individual role is missing where a team is implied: Hasselhoff (code under another account, passive voice), quadrotor landing ("had", "was tested"), aerobraking, tethered, ARGUS. Quadrotor "100%" also has no trial count. Owner: role per project and number of landings.

9. **Major (performance, robustness; owner, carried).** Photos and the resume still depend on Wix; Home's one boxed button is a hotlinked PDF. Project figures have no width/height, which [web.dev](https://web.dev/articles/optimize-cls) says to include. Owner: commit `media/` and `resume.pdf`, and check one live page for the resized images.

10. **Minor (information architecture; designer; cheap, facts already on site).** Raftar's facts strip says Team, Result and "B.Tech, IIT Madras 2019-2023" but not his role, the one role the repo does know. "Captain" appears nowhere on Projects (row 03: "suspension and brakes"), and on the Raftar page only in the second paragraph below two photos. Fix: facts "My part: suspension and brakes" and "Role: captain, senior year"; add "captain in my senior year" to the row; fold the years into one of those labels.

11. **Minor (SEO, build; designer).** Sitemap dates are not trustworthy. All 12 `lastmod` values are 2026-12-05. `lastmod()` in build.py takes `git log -1 -- file`, and this clone is shallow (`is-shallow-repository` true, 1 commit), so every unchanged file reports the latest commit date, and the next run will re-date all pages again. [Google](https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping) says lastmod needs to consistently match reality and refers to significant changes. Fix: carry each page's date forward from the committed sitemap unless its main content or JSON-LD changed (ignore `?v=` and header or footer edits), or omit lastmod.

12. **Minor (content, accessibility; owner, carried and widened).** The sysid page's whole result, four fitted coefficients and the final model, exists only in images; no value or goodness of fit is in text. Charts there and on aerobraking have short alts such as "Roll coefficient estimation". [W3C WAI](https://www.w3.org/WAI/tutorials/images/complex) asks for a short alternative plus a text account of the essential information; equations and the comparison table also fall under [images of text](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text). Owner: type the four values, one line on fit quality, and the table. Do not read numbers from unseen images.

13. **Minor (writing; designer).** The tether page repeats itself and then trails off. The caption under the tether figure ("running a current through a thin strip of metal ... drag force") restates, less precisely, the paragraph above it that now explains the physics. "Why debris" is now two sentences, the first of which ("Debris is the reason to try a way down that burns no propellant") repeats the opening section. Fix: cut the caption to what the figure shows without guessing at its contents, and move the Kessler sentence and its sourced figure into the opening section.

14. **Nit (404, metadata; designer).** The 404's only button is "Back home", while its meta description says "Back to the project index". Add a "See the projects" text link, which also suits the landing joke, and make the description match. Quadrotor landing's description is 169 characters and may be cut in results.

15. **Minor (technical consistency and gaps; owner, carried).** aerobraking: "episode length (number of propulsive maneuvers)" while the actions include 0; action units unstated. sysid: text says rotational coefficients come from "global displacements", captions say "roll acceleration". tricycle: was it built? Evidence photos lack captions (snake, Raftar, ARGUS); about#skills names no programming language or robotics software. Tether orientation, emitter end and B-dot damping evidence remain unconfirmed.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; one dark palette for system and toggled dark.
- Name-first Home with dates, boxed "Resume (PDF)", result links and the lead title on the first phone screen.
- Centred desktop column, 57ch measure, even figure breakouts, wider pager.
- Forced-colors current-page and filter cues.
- No unsourced debris figures; tether summaries that claim only self de-orbit; honest "not to scale" and "not yet tested in a large body of water" notes.
- Labelled aerobraking result and quadrotor drawings.
- Struck "three weeks", hold-to-run stamp with its "ten times fast" hint, 404 line, per-project social cards, large-text handling, URL-hash filters.

## Verdict
The site is matte, coherent and recognisably authored, and cycle 260's fixes hold. The designer still has real work: put his name on project pages as seen on a phone, surface the quadrotor landing numbers where people scan, replace or drop the generic submarine drawing, state his Raftar role in the facts and rows, and stop the sitemap re-dating everything. Beyond those, the limits are the owner's material: whether aerobraking beat anything, dates and current status (and whether the tether work is the York internship), substance for snake and ARGUS, video, his role on team work, typed results for sysid, and media and a resume that do not hang on Wix.

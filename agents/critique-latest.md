# Critique, 2026-12-05 (cycle 262)

Method: ran `python3 tools/check.py . agents/shots` (exit code 0, 307 OK lines). Viewed a selection of screenshots: Home (320/390 stub fold, phone full, desktop stub, tablet dark), Projects (phone dark), About (phone stub, desktop), aerobraking (phone stub, desktop dark), Hasselhoff phone, Raftar phone, quadrotor landing (desktop, phone stub), tethered (tablet, phone stub), snake phone stub, ARGUS desktop, sysid phone stub, tricycle desktop stub, 404 phone, and three social cards. Extra probes: text, titles, descriptions, alts and links of all pages; small-text sizes and drawing label sizes at 320, 390 and 1366; element captures of the drawings; no-JS check on four pages; a rebuild in a scratch copy (no diff, so committed pages and sitemap match build.py). Web fonts and Wix images are blocked, so type is judged in fallback fonts and photos, crops, GIFs and equation images are not judged. Edited no site files.

## Sources consulted
Topics this cycle: concise writing and repetition, breadcrumb size on phones, title links.
- NN/g, Concise, scannable and objective: https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/?region=iberia
- NN/g, Breadcrumbs: https://www.nngroup.com/articles/breadcrumbs/
- Google Search Central, title links: https://developers.google.com/search/docs/appearance/title-link?hl=en&rd=1
- Carried from earlier cycles, not re-fetched: https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/ , https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf , https://nu-msr.github.io/portfolios.html , https://web.dev/articles/optimize-cls , https://www.w3.org/WAI/tutorials/images/complex , https://www.w3.org/WAI/WCAG22/Understanding/images-of-text

Blocked, and not fetched by other means (permission request unanswered): https://kmkar31.github.io/website/ (the live site), https://biorobotics.ri.cmu.edu/research/BiologicallyInspiredRobots.php , https://github.com/scott-wade/hasselhoff-bot , https://www.raftariitm.com/ , https://doi.org/10.2514/6.2022-2497 . The CMU faculty, CubeSatShop, IEEE Spectrum, LinkedIn and resume links were not tried. Treat the live site and all outbound links as unverified.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or photo chips. Paper, ink rules, hard shadows, the struck "three weeks", stamps, the ruled five-step round and the SpongeBob story read as chosen. Moved: the generic submarine drawing is gone (better); the Raftar page now says the same facts three times, which reads like slots filled from one record (new, finding 2). Residue: nine evenly built rows (deliberate, taste).
- **Looks good: 7/10** (unchanged). One coherent retro system in both themes, centred desktop column, a good ruled list on Hasselhoff. Held back by text-only short pages (ARGUS, snake), a drawing label struck through on phones (finding 9), a tiny back link (finding 10) and long unbroken prose on aerobraking. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonicals, one h1, JSON-LD, a card per project; sitemap dates now come from page content. Held back by thin pages (main text about 70 words on ARGUS, 100 on snake, 140 on Raftar, counted with byline and pager), hotlinked media without dimensions and equations as images. Indexing and rich results not verified.
- **UX: 8/10** (up from 7). The name is now on the first phone screen of project pages, Home gives name, degree, resume, LinkedIn and two results within 390x844, and quadrotor numbers are in the rows. Held back by a hard-to-read pointer sentence (finding 8), repetition (finding 2) and the unanswered "did it beat anything" on the lead project.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", "failed to land on the target", the naming story, the round as five steps. Most other pages have no such moment, and no robot is visibly moving apart from two knee GIFs (not seen here). One idea with information in it: print the aerobraking action set as a ruled row of notches with 0 marked "no burn", beside the page's own statement that the agent mostly stays near 0.

No axis is below 7.

## Cycle 261 fixes
Holding: name on phone project pages and in the About h1; quadrotor result in row 02 and the Home pointer, with its condition; Hasselhoff drawing replaced by a readable ruled list; Raftar role in the facts; tether caption cut and "Why debris" removed; 404 "See the projects" link; rebuild leaves the sitemap unchanged. Side effects: findings 2, 8 and 11.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed, in both themes.
2. Must not look AI-generated: largely met. Watch the templated repetition in finding 2 and the thin pages in finding 4.

## Ranked findings

1. **Major (content, evidence; owner, carried; small designer part).** The lead project still does not say whether it beat anything. aerobraking-drl aims at "faster and on less fuel", yet the text gives 46 orbits, 8.4 km and a return of +5 with no fuel total, duration or baseline, and ends on an image captioned only "Comparison of traditional and RL based methods." [MIT AeroAstro](https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/) asks what came of the design. Owner: one sentence on the comparison, and why episodes start at 10038 km. Designer: the facts strip says "Orbits to target 46" without "simulated", which Home does say; label it "Orbits to target (physics simulator)".

2. **Major (writing, scannability; designer; cheap; partly caused by last cycle's advice).** Raftar says everything two or three times. At 390x844 the lede, facts strip and second paragraph are nearly all on the first screen: "suspension and brakes" appears three times, "captain" three times, the podium and "first electric" twice. A reader scrolls past the repeats and finds nothing new. [NN/g](https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/?region=iberia) measured better usability when pages cut less important text to about half. Fix: let the facts carry result, part and role; make the lede one short line about the car; reduce the second paragraph to the only new detail ("modeled, designed and manufactured" for the RFR23). The card at assets/og-raftar-formula-racing.png repeats the same pair of facts twice in one image, so give it the shorter lede too. Same habit, smaller, on Hasselhoff: 99 seconds appears in the stamp, the intro and step 2, and four thrusters in the lede, facts and Design.

3. **Major (credibility, recency; owner, carried).** Aerobraking, quadrotor landing, sysid, Hasselhoff, tricycle, tethered and ARGUS have no date or context, and nothing says what he is doing after "MS ... 2023-2025". About's York 2022 entry (pin-puller, 3U CubeSat, incident solar energy, temperature range) closely overlaps the tether page, but neither links the other. Owner: is it the same work? If so, say so and link both ways. Do not infer it. Add one status line and year plus course or lab per project ([BU](https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf) asks for context).

4. **Major (content; owner, carried).** Snake robots, the research Home names first, and ARGUS have almost no page: no gait, hardware, terrain, individual role, status or result. Owner: three or four sentences each. No filler drawings.

5. **Major (delight, credibility; owner, carried).** No video for quadrotor landing, snake or Hasselhoff. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video of each. No placeholder.

6. **Major (credibility; owner, carried).** Individual role is missing where a team is implied: Hasselhoff (code under another account, passive voice), quadrotor landing ("had", "was tested"), aerobraking, tethered, ARGUS. Quadrotor's "100%" has no trial count. Owner: role per project and number of landings.

7. **Major (performance, robustness; owner, carried).** Photos and the resume still depend on Wix; Home's one boxed button is a hotlinked PDF. Project figures have no width/height, which [web.dev](https://web.dev/articles/optimize-cls) says to include. Owner: commit `media/` and `resume.pdf`, and check one live page for the resized images.

8. **Minor (writing, scannability; designer; cheap).** The Home pointer is now a garden path: "...and a CrazyFlie drone makes a 5.6 s landing, 2.5 cm off, on a robot at its 0.38 m/s top speed." Four clauses and three numbers; "off" has no referent until later, and "a robot at its top speed" arrives last. Seen as four lines on the first phone screen. Fix: two short sentences, for example "A CrazyFlie landed on a robot driving at its 0.38 m/s top speed: 5.6 s, 2.5 cm position error." Row 02 has the same load: the number is the third sentence-line of the longest blurb, while rows 01, 03, 05 and 06 get a scannable stamp. Try a stamp such as "2.5 cm at 0.38 m/s" and drop the extra blurb sentence, after checking it fits at 320.

9. **Minor (visual polish, legibility; designer; cheap).** Quadrotor landing drawing: on phones the dashed circle runs straight through the "o" of "origin" (element captures at 320 and 390, and the phone page screenshot). Labels grow relative to the geometry on small screens, and the check only tests label against label and edge. At 1366 it clears. Fix: move the label inside the circle to the right, under the radius line, or give label text a paper-coloured stroke (`paint-order:stroke`), and add label-against-stroke to the check if practical.

10. **Minor (navigation, readability; designer; cheap).** The in-page "all projects" back link is 13.6px, forced to lowercase small caps with wide tracking, beside a 17.6px name in the phone byline and alone above the title on desktop and tablet. It looks like a footnote; in the 390 screenshot it is the faintest thing in the header block. The 44px target passes, so this is legibility and hierarchy (size is measured, the weakness is judgement; real Source Serif 4 small caps not seen). [NN/g](https://www.nngroup.com/articles/breadcrumbs/) advises against shrinking breadcrumb links on phones. Fix: normal sentence case "All projects" at about 1rem.

11. **Minor (writing, page order; designer, with one owner check).** The tether merge reads awkwardly: "The pair is meant to demonstrate EDTs for clearing space debris, and the orbit it lowers is its own. Debris matters because of Kessler syndrome, a runaway: debris collides..." On the phone a borrowed debris figure then sits between that paragraph and the paragraph that finally describes his design. Fix: "It is a demonstration: the only orbit it lowers is its own. The larger worry is Kessler syndrome, where collisions make debris that causes more collisions, until orbits are unusable." Put the design paragraph before the Kessler figure, or move that figure to the page end. Owner: where does the "An electrodynamic tether." image come from, and may the debris and magnetorquer images be reused? Neither permission nor the first source is shown.

12. **Minor (content, accessibility; owner, carried).** The sysid page's whole result, four coefficients and the final model, exists only in images; no value or fit quality is in text. Chart alts there and on aerobraking are short ("Roll coefficient estimation"). [W3C WAI](https://www.w3.org/WAI/tutorials/images/complex) asks for a text account of essential information; equations and the comparison table also count as [images of text](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text). Owner: type the values, one line on fit, and the table. Do not read numbers from unseen images.

13. **Minor (technical consistency and gaps; owner, carried).** aerobraking: "episode length (number of propulsive maneuvers)" while actions include 0; action units unstated. sysid: text says rotational coefficients come from "global displacements", captions say "roll acceleration". Tricycle: was it built? Snake, Raftar and ARGUS photos lack captions; About's skills name no programming language or robotics software. Tether orientation, emitter end and B-dot damping evidence remain unconfirmed.

14. **Nit (SEO; designer).** Long titles with the name appended: aerobraking 74 characters, quadrotor landing 69. [Google](https://developers.google.com/search/docs/appearance/title-link?hl=en&rd=1) sets no limit but truncates and advises against verbose titles. The aerobraking title also omits Mars. Consider "Mars aerobraking with deep reinforcement learning | Karthik Karumanchi" or a shorter title tag with the H1 unchanged. Truncation in real results not verified.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; one dark palette for system and toggled dark.
- Name-first Home with dates, boxed "Resume (PDF)", result links and the lead title on the first phone screen.
- Owner's name on the first phone screen of project pages; "About Karthik Karumanchi".
- Quadrotor numbers kept with their conditions.
- Ruled "How a round goes" list, hold-to-run stamp with its "ten times fast" hint, struck "three weeks", 404 line with two ways out.
- Centred desktop column, 57ch measure, even figure breakouts, wide pager.
- Labelled aerobraking result drawing (readable at 320); honest "not to scale" and "not yet tested in a large body of water" notes.
- No unsourced debris figures; tether summaries claim only self de-orbit.
- Content and navigation usable without JavaScript; per-project social cards; large-text handling; forced-colors cues; content-based sitemap dates.

## Verdict
The site is matte, coherent and recognisably authored, and last cycle's fixes hold, with UX a step better now that a shared project link says whose it is. What the designer can still do is mostly editing: stop Raftar (and to a lesser degree Hasselhoff) repeating itself, untangle the Home pointer and the tether opening, clear the struck-through "origin" label and make the back link readable. The things that would most change a recruiter's or professor's judgement are still the owner's to supply: whether aerobraking beat anything, dates and current status, substance for snake and ARGUS, video, his role on team work, typed results, and media and a resume that do not hang on Wix.

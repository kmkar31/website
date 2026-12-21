# Critique, 2026-12-21 (reviewing cycle 358)

**Cycle 358's three changes are in and I saw no breakage: Raftar now opens with what the team is, the Snake lede says "I implemented", and the comparison picture has a plain alt. The site looks settled. The gaps left are mostly facts only the owner has, led by the flagship page: it sets out to be faster, cheaper on fuel and quicker to train, and states none of the three outcomes in text.**

Method: full `python3 tools/check.py . agents/shots` ran to completion in the background (no FAIL, WARN or traceback lines; the exit code was not captured). I viewed Home (phone, 320px, desktop light and dark, phone dark), Projects, Aerobraking, Quadrotor landing, Snake, ARGUS, About, Tricycle and Sysid (phone), Hasselhoff and Raftar (desktop), Tethered (tablet dark), 404 and assets/og.png. Long pages were viewed from the top down to a crop height, not in full. I did not view every screenshot, the lightbox or the large-text set. Text, alt text and descriptions were read for all 13 pages. Wix images are blocked, so picture content, crops and layout shift are unjudged. 404 fallback fonts in the shot come from root-absolute paths on a local file, not a site bug. Not checked: live site, resume PDF, external links, field Core Web Vitals.

## Sources consulted
- W3C WAI, alt decision tree: https://www.w3.org/WAI/tutorials/images/decision-tree/ (complex images need their information elsewhere on the page; informative ones need a description of their meaning)
- WCAG 2.2, 2.4.11 Focus Not Obscured (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (sticky header check: `scroll-padding-top:80px` is set and check.py has a header pass; no finding)
- web.dev, resource hints: https://web.dev/learn/performance/resource-hints (preconnect for an image host, sparingly; `fetchpriority` for the LCP image)
- Blocked: the NN/g article on photos as web content could not be fetched (permission request unanswered). Nothing here relies on it.

## Scores
- **AI-tell: 2/10** (unchanged; no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" drawings, the 99-second stamp, the SpongeBob note.
- **Looks good: 7/10.** Warm paper, clear serif hierarchy, consistent rules, one hard-shadow button; dark mode holds and the tether drawing inverts cleanly. Against: Snake and ARGUS are thin; phone Home opens with two dense paragraphs holding four links.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, social cards, sitemap, robots.txt, JSON-LD (Person, ProfilePage, CreativeWork, breadcrumbs). Against: media and resume on Wix; Snake and ARGUS give search little to index; project images lack width and height.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen; pagers work. Against: roles unstated, no current status, one contact route.
- **Fun and personality: 7/10.** The 99-second stamp, orbit drawing, SpongeBob note, 404 line. ARGUS, Snake, Raftar and Sysid are plain.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes. No drift to gloss.
- Not AI-looking: met at 2/10.
- No new notes.

## Findings, ranked
1. **Major. The flagship page leaves its three promises open.** aerobraking-drl.html, all viewports. (a) "Aiming to aerobrake faster and on less fuel", but "Against traditional methods" is a heading, a picture and a caption with no verdict. (b) "To reduce training time, a neural-network-based system model was trained", after quoting 1 week on 50 cores, but the new training time is never given. Cycle 358's alt says what is compared, not what came out, so a reader with a blocked image or a screen reader still gets no result (WAI complex images). Owner: one sentence each on fuel and time against the baseline, and on training time with the surrogate.
2. **Major. Most project pages do not say what Karthik did.** Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered. Passive voice right after another team's work ("a neural-network-based system model was trained"; "B-dot control... damped the swing"). Owner: "solo or team of N; my part was X", Aerobraking first.
3. **Major. No current status.** Home and About stop at 2025; it is December 2026. Owner: one line (`STATUS` in build/build.py).
4. **Major. Snake, the named CMU research, is the thinnest evidence.** A lede, one sentence, three stacked pictures with no captions and alt "image 1 of 3", and a lab link. The alt fails WAI's informative-image guidance. Raftar's two pictures are the same. Owner: one line per picture and a result or honest current state.
5. **Major. Media and resume are still on Wix.** If the old site closes, portrait, figures, equations and Resume break; it also blocks width and height on project images. Owner: original files.
6. **Major. One contact route, and ARGUS shows no progress.** "Message me on LinkedIn" is the only way to reach him. ARGUS is an aim and a motive, with no role, stage or flight status, and alt "ARGUS Mission project image". Owner decision and facts.
7. **Minor. "Error in training" reads like the surrogate's error.** aerobraking-drl.html fact box, all viewports. The box says "Error in training (target 4906 km): 8.4 km"; further down the neural-network model is "accurate to within 1 km". A skimmer can read these as two conflicting model errors. The prose calls 8.4 km "the trained agent's terminal error". Designer can act now: a short label that names what missed, for example "Agent's final error, training" (keep it to two lines on desktop; an earlier longer wording wrapped to four).
8. **Minor. Tricycle names the load cases two ways.** assistive-tricycle.html. The text says "fatigue, 3g bump and 2g torsional"; the caption under the three frame pictures says "static, 3g bump and 2g torsional". An engineer will ask whether fatigue or static was run. Owner: which is right (or both).
9. **Minor. Sysid's equations and final result exist only as pictures.** quadrotor-sysid.html. Alt text is a name only, and the page ends on the image with nothing on fit quality. Owner: equations as text or LaTeX, and how the model was checked.
10. **Nit. Raftar now introduces the car twice.** raftar-formula-racing.html. The lede says "IIT Madras's first electric Formula SAE car" and the next line, moved up in cycle 358, says "builds, tests and races an electric formula-style car". The order is right; the echo is small. Designer can act now: shorten the second to "The team, 40+ students, designs, builds, tests and races at Indian and European competitions."

## Good and must not regress
- Lede that names where to start, struck "three weeks", Resume as the one primary button.
- "Landed at 0.38 m/s" and "A successful landing: 5.6 s, 2.5 cm error".
- Raftar's new order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with honest captions.
- Stamps, START HERE, the 99-second stamp and its hint.
- Hasselhoff's round and design lists and "not yet been tested in a large body of water".
- About: dated experience and outcome bullets.
- Previous/Next with a plain line about each neighbour.
- 320px layouts that reflow.

## Verdict
The design is coherent, matte and clearly made by a person, with no regression found in what I viewed. All five scores are at 7 or better on the good axes (AI-tell 2), and further layout work will return little: only findings 7 and 10 are the designer's to take. The rest needs one message to the owner asking for the aerobraking outcomes, per-project roles, a status line, Snake and ARGUS substance, and the original files.

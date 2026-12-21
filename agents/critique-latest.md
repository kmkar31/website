# Critique, 2026-12-21 (reviewing cycle 359)

**Cycle 359's two edits are in and I saw no regression: the aerobraking fact box now reads "Agent's final error, training" and Raftar no longer introduces the car twice. The site is settled and looks authored. What is left is what the designer cannot invent: outcomes, roles, status and Snake/ARGUS substance. Those are now the only things standing between a 7 and an 8.**

Method: `python3 tools/check.py . agents/shots` was started and had reached its late passes (plain-mid/phone) when I wrote this; the log had no FAIL, WARN or traceback lines so far, but I did not see it finish. I viewed Home (phone light, tablet dark, desktop light), Aerobraking (phone light), Snake (tablet light), ARGUS (phone dark) and Hasselhoff (tablet light). I read the text of About and ARGUS and the HTML head of Home, the sitemap and robots.txt. I did not view every screenshot, the lightbox or the large-text set. Wix images are blocked, so picture content, crops and layout shift are unjudged. Not checked: the live site, the resume PDF, external links, field Core Web Vitals.

## Sources consulted
- web.dev, Optimize Cumulative Layout Shift: https://web.dev/articles/optimize-cls (always put `width` and `height` on images; browsers derive the aspect ratio from them, then `height:auto`). Used for finding 5.
- W3C WCAG 2.2, Understanding 1.4.10 Reflow: https://www.w3.org/WAI/WCAG22/Understanding/reflow (no two-dimensional scroll at 320 CSS px). Checked: the check.py reflow320 passes are OK so far; no finding.
- Lyssna summary of NN/g portfolio findings: https://www.lyssna.com/blog/ux-designer-portfolio/ (secondary source; it says hiring managers prefer candidates who are truthful about their own contribution versus the team's, and that outcomes should sit near the top for skimmers; if there is no outcome data, say why). Used for findings 1 and 2. I could not reach NN/g itself, so treat this as second-hand.

## Scores
- **AI-tell: 2/10** (unchanged; no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" drawings, the 99-second stamp, the SpongeBob note. A mild residue: some copy rhythm ("Trained X. It learned on Y. Replayed on Z, ...") is tidy, but it is specific.
- **Looks good: 7/10.** Home on desktop is balanced: one serif hierarchy, one hard-shadow button, ruled list with stamps in a right column. Dark mode holds. Against: Snake and ARGUS pages are one screen of text with a big empty paper area under the pager (Snake tablet: about 40% of the viewport is blank before the footer); phone Home opens with two dense paragraphs.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, og/twitter tags with absolute og:image and alt, sitemap, robots.txt, JSON-LD. Against: all media on Wix; project images have no width/height (1 `width=` match each in Snake and Aerobraking); Snake and ARGUS give little to index; sitemap lastmod is 2026-12-21 for 11 of 12 URLs, which will read as noise (taste, minor).
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen; Previous/Next work. Against: roles unstated, no current status, one contact route.
- **Fun and personality: 7/10.** 99-second stamp, orbit drawing, SpongeBob note, "End of the list" pager. ARGUS, Snake, Raftar and Sysid are plain. All four axes are at or above 7, so none is raised as a Major by score; Majors below are for content.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes. No drift to gloss.
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. The flagship page still states none of its three outcomes.** aerobraking-drl.html, all viewports. It sets out to aerobrake faster and on less fuel and to cut training time, then gives 1 week on 50 cores as the problem. "Against traditional methods" is still a heading, a picture and a caption. A reader with images blocked, or a screen reader, gets no verdict (same for a skimmer who does not open the picture). NN/g-derived advice is to put outcomes near the top. Owner: one sentence each on fuel and time against the baseline, and on training time with the surrogate; or say it was not measured.
2. **Major. Most project pages do not say what Karthik did.** Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered. Hasselhoff's code link goes to `scott-wade/hasselhoff-bot`, a repo under another name, and the page never says whose work the firmware or the hull was. The first-person "I" appears on Home and About but is mostly absent from the project pages. Hiring managers want your part separated from the team's (source above). Owner: per project, "solo or team of N; my part was X". Hasselhoff and Aerobraking first.
3. **Major. No current status.** Home and About stop at 2025; it is December 2026, so a visitor cannot tell if he is a student, employed or looking. `STATUS = ""` in build/build.py is the slot, and it is empty. Owner: one line.
4. **Major. Snake, the named CMU research, is the thinnest evidence.** A lede, one sentence, three stacked pictures with alt "Snake robots project, image 1 of 3", and a lab link. That alt tells a screen reader nothing about the picture (WAI alt decision tree: informative images need their meaning). Raftar ("image 1 of 2") and ARGUS ("project image") are the same. Owner: one line per picture and a result or an honest current state.
5. **Major. Media and resume are still hotlinked from Wix.** If the old site is closed, the portrait, figures, equations and the Resume button all break; the Resume link is a `filesusr.com` URL. Project images also lack `width`/`height`, which web.dev lists as the first CLS fix; I could not measure the shift here because the images are blocked. Owner: the original files; then the designer can self-host them and add dimensions.
6. **Major. One contact route, and ARGUS shows no progress.** "To get in touch, message me on LinkedIn." is the only route. ARGUS is a motive and an aim, with no role, stage or flight status. Owner decision on a second route; owner facts on ARGUS.
7. **Minor. Dead space on short project pages.** Snake and ARGUS leave a large blank block between the pager and the footer at tablet and desktop. If content cannot be added, a smaller bottom margin on those pages would make them look finished rather than empty. Designer can act now; low value if findings 4 and 6 get content.
8. **Minor. Tricycle names the load cases two ways** ("fatigue" in the text, "static" in a caption). Owner: which one was run, or both.
9. **Minor. Sysid's equations and result exist only as pictures.** Alt text is a name only. Owner: equations as text or LaTeX and how the fit was checked.
10. **Nit (taste). Sitemap lastmod is the same date on nearly every URL.** It signals "everything changed today" to crawlers. Set it from each page's real last content change.

## Good and must not regress
- Lede that names where to start, struck "three weeks", Resume as the one primary button.
- "Landed at 0.38 m/s" and the 5.6 s, 2.5 cm landing box.
- "Agent's final error, training" in the aerobraking fact box.
- Raftar's order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with honest "not to scale" captions.
- Stamps, START HERE, the 99-second stamp and its hint.
- Hasselhoff's round and design lists and "has not yet been tested in a large body of water".
- About: dated experience and outcome bullets.
- Previous/Next with a plain line about each neighbour, and "End of the list".
- Reflow at 320px.

## Verdict
The design is coherent, matte and plainly made by a person, with no regression found in what I viewed. AI-tell is 2 and the four quality axes sit at 7. Further layout work returns little: only finding 7 (and 10, if the designer can date pages) is theirs to take. The other findings need one message to the owner asking for the aerobraking outcomes, per-project roles, a status line, Snake and ARGUS substance, a second contact route and the original media files. Until those arrive, expect the scores to stay put.

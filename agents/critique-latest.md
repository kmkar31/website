# Critique, 2026-12-09 (cycle 283, reviewing cycle 282)

Method: `tools/check.py` ran to completion and the log lines I read were all OK. `tools/focus_check.py` passed. Screenshots viewed are a sample:
- Home: phone light, tablet light, desktop dark, phone with stand-in images.
- Aerobraking: desktop light, phone dark, desktop and phone fold with stand-in images.
- Other pages: About (tablet dark, desktop with stand-in images), Projects desktop light, Snake phone dark, ARGUS and Hasselhoff phone light, Tethered desktop dark, Raftar desktop light, Quadrotor landing tablet light, Sysid (phone light, desktop with stand-in images), Tricycle (tablet light, phone with stand-in images), 404 phone dark.
- Extra renders: Home at 900px and 320x568, Aerobraking at 844x390.
- Measurements: row 01 geometry at eight widths from 621 to 1024px; WCAG 1.4.12 text-spacing override on every page at 320, 390, 820 and 1366px (nothing clipped or pushed off screen).

Web fonts and Wix photos do not load here, so type pairing, photo quality and plot contents are not verified. Live site not fetched.

## Sources consulted
- W3C WAI, groups of images: https://w3.org/WAI/tutorials/images/groups/ (each image in a related set can carry its own caption inside a captioned group; finding 6)
- NN/g, proximity: https://www.nngroup.com/articles/gestalt-proximity/ (closeness signals grouping, and stacking on small screens can break it; findings 5 and 6)
- NN/g, sticky headers: https://www.nngroup.com/articles/sticky-headers/ (keep sticky chrome small, especially on phones; finding 12)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat band or card trio. The struck "three weeks", ruled ledgers, ink stamps and drawn plates belong to this content. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes with a clear reading order. Against: Snake, ARGUS and Raftar read as stubs; row 01 now has a large hole on tablet (5).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, canonical and social tags, JSON-LD, sitemap. Against: generic alt text, equations as images, hotlinked media.
- **UX: 7/10** (unchanged). Name, field and Resume come first on a 390px phone; filters and previous/next work. Against: no current status; LinkedIn is the only contact; unlabelled plots on phones (6).
- **Fun and personality: 7/10** (unchanged). The stamp clock, SpongeBob aside, "not to scale" drawings and the linked 404 line are earned. I propose nothing new: more ornament would dilute these.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 282 fixes
- Aerobraking order: holding. "Training" closes Method and the comparison has its own heading under Result. One loose end: finding 7.
- Row 01 on tablet: the summary has its width back, but the fix traded a squeeze for a hole: finding 5.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest study date is 2025 and it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. The Hasselhoff code link is on another person's account. A professor cannot tell what to credit.
3. **Major (carried, owner). The lead project states an aim and never answers it in text.** Aerobraking. The aim is "faster and on less fuel", but no fuel or duration figure is typed against any baseline; the comparison is one picture with alt "Methods comparison, full image". Training time with the neural stand-in is also never given. Needs numbers from the owner.
4. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS and Snake have one or two sentences of body. Photos and the Resume link depend on Wix, and figures have no reserved size. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor, fix first. Row 01 has a blank block under its summary on tablet.** Home, 621 to 979px, `assets/style.css` (generated from `build/build.py`). The row is 306px tall at every width in the band, while the same row is 189 to 200px at 980px and up. At 979px the title and summary take about 80px, so roughly 200px by 660px of the lead row is empty paper, with the drawing hanging under the labels in the right column, away from the text it illustrates (NN/g: closeness is what groups things). It reads as unfinished (see the 820px and 900px renders). Fix: put the drawing under the summary in the left column (labels stay in column two and span both rows), as a shallow full-column plate of about 140 to 150px, as the phone layout already does. Check 621, 760, 820, 900 and 979px; do not return to the three squeezed columns.
6. **Minor. Shared captions lose their pairing when plots stack.** Sysid, Tricycle and Aerobraking, phone widths (`.fig-row` wraps below about 460px of column). On Sysid, four plots carry two captions, "Results of the Ct and Croll identification tests" and the pitch/yaw one: stacked, each caption sits under the second plot only and the first looks unlabelled. The sprocket adapter pair ("Deformation and stress") and the aerobraking training curves do the same. W3C shows a caption per image inside a captioned group. Fix with words already in the alt text, as short visible per-figure captions: "Thrust coefficient estimation", "Roll ...", "Pitch ...", "Yaw ...", "Deformation", "Stress", "Episode length", "Average episodic return". Keep the group caption where it adds something. Leave the three frame FEA pictures alone until the owner settles finding 13.
7. **Minor. Aerobraking reports a trained behaviour in "Setup".** All widths. "Once trained, the agent mostly picks actions at or near 0 ... in line with the goal of saving fuel" comes before the method or any training is described, and its evidence, the action-use chart, is now far below under Result. It is the only typed statement about fuel, and a reader skimming Result misses it. Fix: move that sentence to Result, next to the action-use chart. No new wording needed.
8. **Minor. The project sequence ends in a half-empty pager.** ARGUS (09), all widths. Only "Previous" is offered; on a phone the way out is the header or a breadcrumb at the top of the page. A reader who has paged through all nine gets no next step at the bottom. Fix: in the empty "next" slot link to All projects (or back to 01), with its title as the text. The same slot on 01 may stay empty.
9. **Minor (carried, owner). Headline results lack their conditions.** How many landings stand behind "2.5 cm error at 0.38 m/s"; whether the 8.4 km error is from training (facts label) or from the trained agent (body text); whether the tether damping was simulated; units on the thirteen ΔV actions; whether the tricycle was built; how well the fitted quadrotor model matches flight data.
10. **Minor (carried, owner). Generic alt text and image-only equations.** "image 1 of 3" and "ARGUS Mission project image" on Snake, Raftar and ARGUS; equations on Sysid and Aerobraking exist only as pictures. Needs one line per picture and the equation source.
11. **Nit. Sysid's search description says more than the page.** `<meta name="description">`, social tags and JSON-LD say "sinusoidal-rotation flight tests"; the visible page never says the rotation tests were flown. Drop the word "flight" unless the owner confirms it.
12. **Nit (taste). The sticky header is heavy on a landscape phone.** 844x390: the header takes about 61px of 390 and the first screen of Aerobraking holds the title and one line of summary. Making the header static under about 500px of height would give that space back. Declining is fine if one-tap navigation matters more.
13. **Nit (carried, owner). Tricycle load cases disagree:** text says "fatigue, 3g bump and 2g torsional", the figure caption says "static, ...". Ask; do not pick one.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking: Training under Method, comparison under its own heading.
- Text-spacing override and keyboard focus pass on all pages.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Titles, canonical and social tags, JSON-LD, sitemap dates.

## Verdict
The site is matte, coherent and reads as authored; all four axes hold at 7 and nothing I tested is broken in function. The designer has four small, fact-free jobs: close the hole in tablet row 01 (5), label stacked plots (6), move one sentence on the aerobraking page (7) and give the last project page a next step (8). What would raise the scores is still with the owner: current status, his part on each project, the aerobraking comparison in numbers, and his own copies of the media and resume.

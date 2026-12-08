# Critique, 2026-12-08 (cycle 277, reviewing cycle 276)

Method: `tools/check.py . agents/shots` finished with rc=0, no failing lines (about 9 minutes). Viewed as contact sheets: Home, Projects, About, Aerobraking, Quadrotor landing, Sysid at phone light; the other six project pages at phone dark; Home at phone dark; Home, Projects, About, Snake, Hasselhoff, ARGUS at tablet light; Home, Projects, About at desktop light; Home, Aerobraking, 404 at desktop dark. Not every page was viewed in every theme and width. Web fonts and Wix photos do not load in these renders, so type pairing, photo quality and cropping are not judged. Live site not fetched.

## Sources consulted (fetched this cycle)
- NN/g, UX design portfolios: https://nngroup.com/articles/ux-design-portfolios/ (about UX portfolios; applied here by analogy to engineering ones)
- web.dev, optimize CLS: https://web.dev/articles/optimize-cls (image sizes and font fallbacks; both already declined with reasons, not reopened)
- W3C, Focus Not Obscured (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (no new defect raised)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", mono ledgers, ruled rows and ink stamps are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes, clear hierarchy, steady rules. Against: Snake and ARGUS are mostly empty page at tablet; stamp column is ragged.
- **SEO: 7/10** (unchanged). Unique title and description per page, canonical, social cards, JSON-LD, sitemap, robots. Against: generic alt text, equations as images, hotlinked media.
- **UX: 7/10** (unchanged). Phone first screen gives name, field, the Seagate result, Resume and two direct result links. Against: nothing says what he is doing now (1); contact is LinkedIn only.
- **Fun and personality: 7/10** (unchanged). Stamp clock, "99 s to land", the SpongeBob aside and "This page failed to land on the target." are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and warm near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 276 fixes
No regression seen. The Snake sentence reads correctly, the aerobraking summary is easier, the submarine row has its aside, and "Start here" no longer competes with Resume.

## Findings, ranked
1. **Major. Nothing says what Karthik is doing now or what he wants.** Where: Home and About, all widths. The newest dated item is the MS, 2023 to 2025, and the newest job is summer 2024. It is December 2026. "I work on control of robots and spacecraft" is present tense with no employer, lab or "looking for". A recruiter cannot tell whether he is available. `build/build.py` already has an empty `STATUS` slot for this. Owner fact: one line. The designer must not guess.
2. **Major. Most project pages do not say who did what.** Where: ARGUS, Hasselhoff, Tethered and Tricycle have no "I", role or team size. The two flagship pages (Aerobraking, Quadrotor landing) are passive or subjectless and never say solo or team. NN/g lists "your role and collaboration" among the things hiring managers want. Owner fact: one sentence per page, as Raftar already has.
3. **Major (carried, owner-blocked). Thin pages, hotlinked media and resume, no email.** Snake and ARGUS have almost no body. Every photo and the Resume link depend on Wix, so one change there removes them. Needed: `resume.pdf` and photos under `assets/` (with reuse permission for the third-party tether, debris and magnetorquer pictures), 3 or 4 specific sentences per thin page, a yes or no on email.
4. **Minor. Regression from cycle 274: Home lists the internships twice.** Where: Home, all widths; side by side on desktop, stacked on tablet. The intro ends "Earlier internships were at York University (2022) and Tube Investments (2021)" and names Seagate; the "For the record" ledger then says "Internships: Seagate, York University, Tube Investments". The repeat costs a ledger row and reads as unedited. Fix, no new facts: replace that row with grades already on About ("GPA: 4.0 / 4.0 at CMU, 9.3 / 10 at IIT Madras"), which Home currently lacks. Change `build/build.py` (the Home ledger, near line 480).
5. **Minor (owner). Headline results lack the conditions that make them believable.** "2.5 cm error at 0.38 m/s" reads like one run, and "100%" has no trial count. Aerobraking states an aim of "faster and on less fuel" but the only comparison is an image. The tether page says B-dot control "damped the swing" without saying whether that was in simulation. A professor will ask all three. Needed: number of landings, the baseline for 46 orbits, simulation or hardware for the tether.
6. **Minor. The Sysid page says the same thing three times in the first two screens.** Where: lede ("four unknown coefficients... hover and sinusoidal-rotation tests"), then the facts strip ("Unknowns 4 coefficients / Tests Hover and sinusoidal rotation"), then "The tests" ledger. The strip adds nothing. Fix: remove `results` for this project in `build/build.py` (around line 316) so the text starts sooner. Check the social card still builds.
7. **Minor (reopened; looks and scanning). The decline "no facts for rows 07 and 08" is not accurate.** Sysid has "4 coefficients" and Tricycle has "12 km/h" (its stated target) on their own pages. Fix: stamp row 07 "4 fitted coefficients" and row 08 "12 km/h target", and take the count out of row 07's sentence so it is not said twice ("I fitted a physics-based quadrotor model from hover and sinusoidal-rotation tests."). Keep the word "target": it is a requirement, not a measured result. Rows 04 and 09 stay bare. Trade-off (taste): more stamps slightly dilute the three result stamps; if the designer keeps stamps for outcomes only, say that as the reason instead.
8. **Minor (carried, owner). Generic alt text** ("image 1 of 3" and the like). Needs one line per photo.
9. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.
10. **Nit. "Training terminal error" is an opaque label.** Where: Aerobraking facts strip, second item, beside the plainer "Orbits to target". Fix without new claims: "Error at episode end, in training".

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, direct links to the two results on phone, ledger after projects on phone.
- Honest wording: "simulated orbits", "not to scale", "has not yet been tested in a large body of water".
- Drawings and image-failure fallbacks that keep explanations and links.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line.
- Titles, canonical and social tags, sitemap, robots.

## Verdict
The site is coherent, matte and reads as authored, and all four axes hold at 7. The designer can take 4, 6, 7 and 10; they are small. The things that would raise the scores need the owner: what he is doing now, what his part was on each project, how the headline numbers were measured, and his own copies of the media and resume.

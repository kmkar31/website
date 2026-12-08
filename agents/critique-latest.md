# Critique, 2026-12-08 (cycle 278, reviewing cycle 277)

Method: `tools/check.py . agents/shots` ran to completion (about 8 minutes); every check line reads OK. Screenshots viewed:
- Home: phone light, tablet dark, desktop light.
- Projects: phone dark, desktop light. About: phone light, desktop light.
- All nine project pages on phone (mixed themes). ARGUS desktop light, Raftar tablet dark, Sysid tablet light, Hasselhoff desktop dark.
- 404: phone light, desktop dark.
- Placeholder-image renders: Home desktop, Projects phone, About, Tether and Aerobraking desktop.
- A separate no-JS phone pass on Projects, Hasselhoff and Sysid.

Not every page was viewed in every theme and width. Web fonts and Wix photos do not load here, so type pairing, photo quality and cropping are not judged. Live site not fetched.

## Sources consulted (fetched this cycle; the fetch tool served stored copies)
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page (About already has `mainEntity`, `name`, `image`, `sameAs`, `dateModified`; no defect)
- NN/g, inverted pyramid: https://www.nngroup.com/articles/inverted-pyramid/ (used in findings 4 and 8)
- W3C, Link Purpose (In Context): https://www.w3.org/WAI/WCAG21/Understanding/link-purpose-in-context (pager, row and fallback links have enough context; no defect)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", ruled ledgers and ink stamps are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes with clear hierarchy. Against: Snake, ARGUS and Raftar read as stubs; the GPA ledger value breaks mid-phrase (finding 5).
- **SEO: 7/10** (unchanged). Unique title and description per page, one h1, canonical and social tags, JSON-LD, sitemap. Against: generic alt text on three pages, equations as images, hotlinked media, and `robots.txt` under `/website/` is not at the host root (known host limit).
- **UX: 7/10** (unchanged). The phone first screen gives name, field, the Seagate result, Resume, LinkedIn and two result links. No-JS pages read correctly. Against: no current status; LinkedIn is the only contact.
- **Fun and personality: 7/10** (unchanged). The stamp clock, "99 s to land", the SpongeBob aside and "This page failed to land on the target." are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and warm near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 277 fixes
No regression in checks or screenshots. Sysid now starts on its text, the two new stamps fit at all widths viewed, and the aerobraking label is clearer. The GPA row removed the internship repeat only partly (finding 4).

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest dated item is the MS ending 2025, and it is December 2026. "I work on control of robots and spacecraft" names no employer, lab or search. A recruiter cannot tell whether he is available. The `STATUS` slot in `build/build.py` is empty. One line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. Hasselhoff's code link goes to another person's account (`scott-wade`), which makes the question sharper. Needed: one sentence per page, as Raftar has. For Tethered, About's York bullets (pin-puller, solar power, temperature range) look close to the page, but nothing in the repo says they are the same work, so ask rather than link.
3. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** Snake and ARGUS are two or three sentences of body. Every photo and the Resume link depend on Wix. Needed: `resume.pdf` and photos under `assets/` (with reuse permission for third-party pictures), a few specific sentences per thin page, and a yes or no on email.
4. **Minor. York is still said twice on Home, and the intro sentence carries no information.** All widths. The intro ends "Earlier internships were at York University (2022) and Tube Investments (2021)", then the ledger says "At York, 2022: Pin-puller for a 3U CubeSat". The reader has to join them, and Tube Investments gets a name with no work. NN/g: put the substance in the sentence people actually read. Fix, using About's facts only: "Earlier, I implemented a CubeSat pin-puller at York University (2022) and checked an electric three-wheeler's rear axle at Tube Investments (2021)." Then drop the York ledger row. Check that the two-item ledger does not leave a hole in the tablet three-column layout, and that Resume stays on the first phone screen.
5. **Minor. The GPA value breaks mid-phrase.** Home desktop and tablet: "4.0 / 4.0 at CMU, 9.3 / 10 at / IIT Madras". It reads as an accident in the one block meant to be scanned. Fix: two explicit lines in the `dd`, "4.0 / 4.0, CMU" and "9.3 / 10, IIT Madras" (`build/build.py`, Home ledger, about line 481).
6. **Minor (carried, owner). Headline results lack their conditions.** Number of landings behind "100%" and "2.5 cm"; what 46 orbits compares with, given the page's own aim of "faster and on less fuel"; whether the tether damping was simulated; whether the tricycle was built. A professor will ask all four.
7. **Minor. "Stable" in the Quadrotor facts strip has no subject.** Quadrotor landing, all widths: "100% (small pad, stable, under 0.25 m/s)". A skimmer cannot tell what was stable; the body says it was the platform. Fix: label "Landing success, small pad", value "100% with the platform stable and under 0.25 m/s" (`build/build.py` about line 304). Check the wrap at 320px.
8. **Nit. Tricycle body opens on "it" with nothing to point to.** "For riders with full function in only one leg, it has to:" follows the facts strip and repeats the summary's rider description. Fix: "The tricycle has to:" (`build/build.py` about line 217).
9. **Nit. Raftar's second sentence circles back.** "The car came from Raftar Formula Racing, the FSAE team of IIT Madras, which..." repeats the title and the summary. Fix: "The team designs, builds, tests and races an electric formula-style car at Indian and European competitions."
10. **Minor (carried, owner). Generic alt text** ("image 1 of 3") on Snake, Raftar and ARGUS. Needs one line per photo.
11. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links, ledger after projects on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Drawings, image-failure fallbacks and the no-JS behavior.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line.
- Titles, canonical and social tags, JSON-LD, sitemap.

## Verdict
The site is coherent, matte and reads as authored, and all four axes hold at 7. Nothing is broken. The designer can take 4, 5, 7, 8 and 9; they are small copy and layout fixes. What would raise the scores is still with the owner: current status, his part on each project, how the headline numbers were measured, and his own copies of the media and resume.

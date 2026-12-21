# Critique, 2026-12-21 (reviewing cycle 355)

**Cycle 355 worked: the first project row on a 390x844 phone moved from y=1094 to 803, and the Seagate date, landing label and stamp fixes are in. It left one small side effect (finding 8). The largest problem not raised last cycle: most project pages never say what Karthik himself did (finding 1).**

Method: full `python3 tools/check.py . agents/shots` ran to completion, exit 0. I looked at Home (phone, tablet light and dark, desktop), About, Projects, Snake, ARGUS, Raftar, Tricycle, Tethered, Hasselhoff, Quadrotor landing (dark phone), Aerobraking (phone, plus its text), 404 and the social card. Not every screenshot was opened, and the lightbox was not viewed. Wix images are blocked, so layout with images was judged from the grey `stub-*.png` set; real crops and picture content are unjudged. Extra measurements were taken in Chromium at short laptop viewports. Not checked: live site, resume PDF, external links, Core Web Vitals.

## Sources consulted
- NN/g, UX design portfolios: https://nngroup.com/articles/ux-design-portfolios/ (hiring-manager survey; case studies should state your specific role, the result and what was hard; written for UX roles, applied here by analogy)
- W3C WAI, complex images: https://www.w3.org/WAI/tutorials/images/complex (charts need a short label and a text equivalent of what they show)
- web.dev, lazy loading and LCP: https://web.dev/articles/lcp-lazy-loading (do not lazy-load the first visible image; the project pages I sampled already do this, except Tricycle, whose first figure was not measured: no finding)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" plates, the tether drawing and its caveat, the 99-second stamp. Moved since last cycle: the "PORTFOLIO" eyebrow is gone from the social card. The weakest habit left is the fact box on Tricycle and Tethered, which shows parameters in the same style as results (finding 7); that is taste.
- **Looks good: 7/10.** Warm paper, a clear serif hierarchy, consistent ink rules, one hard-shadow button; dark mode holds. Against: Snake and ARGUS desktop pages are a few lines in wide margins; on phones the home page opens with two dense paragraphs and no picture.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter, sitemap, JSON-LD, noindex 404. Against: media and resume on Wix hosts; Snake (84 words) and ARGUS (76 words) give search little to index.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen; pagers are clear. Against: unstated role, one contact route, no current status.
- **Fun and personality: 7/10.** The 99-second stamp, the SpongeBob note, the orbit plate, the 404 line. Rows 04 and 06 to 09 are plain.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes.
- Not AI-looking: met at 2/10.
- No new notes.

## Findings, ranked
1. **Major. Project pages do not say what he did.** All viewports. Counted in `<main>`: Aerobraking (718 words), Hasselhoff (415), Tricycle (365), Quadrotor landing (391) and ARGUS (76) contain no "I" or "my"; Sysid has one. The text is passive ("The policy was represented by...", "a neural-network-based system model was trained"). Hasselhoff's only code link is another account's repo (`scott-wade/hasselhoff-bot`), so it was evidently not a solo project, yet no teammate or role is mentioned. NN/g lists "your specific role" among the things a case study must state. A professor cannot tell whether he built the Aerobraking surrogate model or reproduced Falcone et al. Cycle 1 declined this as "not on the original site". That is right about not inventing it, but it has not been put to the owner as a plain question since. Fix: the owner answers, for each project, "solo or team of N; my part was X" (Aerobraking, Quadrotor landing, Hasselhoff first). Then one line under the lede. Do not guess.
2. **Major. No current status.** Home subhead "... 2023–2025", all viewports and the social card. It is December 2026. Nothing says where he is or whether he is looking. Owner: one line.
3. **Major. Snake, named on Home as the CMU research, is the weakest page.** Two sentences, a lab link, and three pictures with no captions and alt text "Snake robots project, image 1 of 3" (and 2, 3) (WCAG 1.1.1). Nothing says what worked. Owner: a result or honest current state, and one caption per picture.
4. **Major. Media and resume are still hotlinked from Wix and filesusr.** If the old site closes, the portrait, thumbnails, figures, reward equations and Resume can all break. The Aerobraking comparison "Against traditional methods" is a heading followed only by an image (alt "Methods comparison, full image"), so the page ends on a claim nobody can read with images off, and the text never says whether "on less fuel" was achieved. WAI asks for a text equivalent for charts. Owner: original files and one sentence stating the comparison result.
5. **Major. One contact route.** "Message me on LinkedIn." Owner's decision, since any other route publishes an address.
6. **Major. ARGUS is two short paragraphs** with no role, progress or flight status. Owner facts.
7. **Minor. Some fact boxes hold parameters, not outcomes, and two pages leave "was it built?" open.** Tricycle: "Target speed 12 km/h / Sprocket ratio 2 / Checked with ANSYS FEA". The text ends at CAD and drawings, while the lede "A tricycle for riders with one working leg" reads as a finished vehicle. Tethered: "500 m / 3U + 1U". The designer can label these "Design targets". Owner: say whether the tricycle was built.
8. **Minor. Phone "For the record" is now a stranded appendix (side effect of cycle 355, which followed my suggestion).** Home, 390x844: it sits at y≈2800, after all nine projects and just above the footer. Its "GPA" entry shows only "9.3 / 10, IIT Madras" because the CMU line is hidden there, which reads as if that were the only or latest GPA. Fix, up to 620px: hide the aside and fold "IIT Madras 9.3/10" and the toolbox into About (both facts are already there), or keep both GPAs in it.
9. **Minor. On short laptop screens a redundant link list pushes Projects down.** Home, 1366x657 and 1280x650 (`min-width:621px` and `max-height` under 700). `ul.pointer` starts at y=633, so only its top rule and a sliver of its first link show, and it moves the first project title from y=739 to 852. At 844x390 it moves it from 860 to 973. It repeats the stamps on rows 01 and 02. Fix: delete `ul.pointer` at all sizes; it is already hidden on phones and tall screens.
10. **Minor. Tethered and the York internship look like the same work and are not connected.** About: York University, pin-puller for a 3U CubeSat, solar power and temperature range. Tethered page: 3U + 1U, pin-puller, solar power, thermal profile. A reader could not tell this was a research internship. This is my inference from the two texts; the owner should confirm, then add one line ("Done as a MITACS intern at York University, 2022") with a link to About#experience.
11. **Minor. Quadrotor "100%" has no trial count.** "Landing success, small pad: 100% ..." A professor will ask out of how many. Owner: add n, or leave as is if unrecorded.
12. **Nit. Phone preamble is still long.** At 390x664 (roughly a phone with browser bars) the first project title is at y=724, below the screen. The sentence "Earlier: a CubeSat pin-puller ... (2021)" repeats About; dropping it on Home saves about three lines. Taste; keep it if the owner wants internships visible.
13. **Nit. Snake phone figure gaps are uneven** (about 32px then 20px, `stub-snake-robots-phone.png`).

## Good and must not regress
- Lede that names where to start, struck "three weeks", Resume as the one primary button.
- Orbit and tether drawings with honest "not to scale" captions.
- Stamped results and START HERE; the 99-second stamp with its hint.
- Result boxes on Aerobraking and Quadrotor landing ("5.6 s to land, 2.5 cm error" now reads clearly).
- Hasselhoff's round and design lists, and its plain "not yet tested in a large body of water".
- About: dated experience, outcome bullets, three-column skills.
- Previous/Next with a plain line about each neighbour.
- Self-hosted fonts, local social cards, dark footer band.

## Verdict
The design is coherent, matte and clearly made by hand, and I found no visual breakage in what I viewed. What limits it now is substance that only the owner can supply: his role on each project, current status, Snake and ARGUS results, and original media. The most useful single request to send the owner is findings 1 and 2 together. The designer can act without the owner on findings 8 and 9, and on the relabelling in finding 7.

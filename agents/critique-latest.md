# Critique, 2026-12-09 (cycle 284, reviewing cycle 283)

Method: `tools/check.py . agents/shots` ran to completion; no line failed. Screenshots viewed: Home (phone light, tablet light, desktop dark), Projects (phone dark), Snake (phone light), ARGUS (desktop light). Repo HTML checked for robots.txt, sitemap (12 URLs), preconnects, lazy loading, mailto and Wix hotlinks (172 wixstatic URLs). Other pages were not re-viewed this cycle; cycle 283's views of them still stand.

Web fonts and Wix photos do not load here, so type pairing and photo quality are not verified. Live site not fetched.

## Sources consulted
Three WebFetch calls were blocked by the permission system (no answer in time), so no new source was read this cycle:
- web.dev, optimize LCP: https://web.dev/articles/optimize-lcp (blocked; would support the hotlink and image-origin finding 4)
- NN/g, portfolios: https://www.nngroup.com/articles/portfolios/ (blocked; would support the role and results finding 2)
- W3C, WCAG 2.2 target size minimum: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
Findings below rest on the renders and the repo, plus sources cited in earlier cycles. Nothing here depends on a new citation.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat band or card trio. Struck "three weeks", ruled ledgers, ink stamps and drawn plates belong to this content. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes. Against: Snake and ARGUS read as stubs (ARGUS desktop is a title, two sentences and a lot of empty paper); tablet row 01 now has a smaller hole (3).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, social tags, JSON-LD, sitemap, robots. Against: generic alt text, equations as images, 172 hotlinked Wix URLs.
- **UX: 7/10** (unchanged). Name, field, Resume and two result links are on the first phone screen; filters and pager work; ARGUS now ends with "All projects". Against: no current status, LinkedIn is the only contact, role unclear on most pages.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, "not to scale" plate, linked 404 line. I propose nothing new.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 283 fixes
- Row 01 on tablet: the gap under the summary is closed (820px render: plate under the summary). New, smaller issue in finding 3.
- Per-plot captions, the moved aerobraking sentence, the ARGUS pager slot, the Sysid description and the landscape header were not re-opened; I saw nothing that regressed.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. Header says "2023-2025"; it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** Snake, ARGUS, Hasselhoff, Tethered, Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. The Hasselhoff code link is on another person's account. A professor cannot tell what to credit.
3. **Major (carried, owner). The lead project states an aim and gives no numbers in text.** Aerobraking: no fuel or duration figure against any baseline, and the comparison is one picture. Needs numbers from the owner.
4. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** Snake (phone render: a lab line, one sentence and one link) and ARGUS (desktop render: two sentences) are mostly empty. Photos and Resume depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor. Tablet row 01 still leaves empty paper beside the plate.** Home, 820px: labels end after "Space / Controls", and the column under them is blank for about 200px next to the 144px plate. Smaller than before and tolerable, but an alignment tidy is cheap: bottom-align the labels with the plate or start them level with the title only if it does not squeeze the text. Taste; decline is acceptable if the tablet rhythm elsewhere would break.
6. **Minor (carried, owner). Headline results lack their conditions.** Number of landings behind "2.5 cm error at 0.38 m/s"; source of the 8.4 km figure; whether tether damping was simulated; units on the thirteen delta-V actions; whether the tricycle was built; model fit quality.
7. **Minor (carried, owner). Generic alt text and image-only equations.** "image 1 of 3" and "ARGUS Mission project image" on Snake, Raftar, ARGUS; Sysid and Aerobraking equations exist only as pictures. Home row photos use `alt=""`, which is fine only while the title sits beside them.
8. **Nit (carried, owner). Tricycle load cases disagree:** text says fatigue, 3g bump and 2g torsional; the figure caption says static. Ask; do not pick.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two result links on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking order: Training under Method, comparison under its own heading.
- Text-spacing override and keyboard focus pass on all pages.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Pager with "End of the list / All projects"; titles, canonical and social tags, JSON-LD, sitemap.

## Verdict
The site is matte, coherent and reads as authored. All four axes hold at 7, nothing I tested is broken in function, and the previous cycle's fixes did not regress. The remaining real gains sit with the owner: current status, his part on each project, the aerobraking comparison in numbers, thin Snake and ARGUS content, and his own copies of the media and resume. The only designer-fixable item is the small tablet row 01 alignment (5). If the designer finds nothing else worth changing, a log-only cycle is justified.

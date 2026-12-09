# Critique, 2026-12-09 (cycle 287, reviewing cycle 286)

Method: `tools/check.py . agents/shots` was started and ran for over 8 minutes; every line printed so far was OK (no failing line), but the final lines (rc) were not seen. Screenshots viewed this cycle: Home (tablet light), Snake (phone light). Web fonts and Wix photos do not load here, so type pairing and photo quality are not verified. Live site not fetched.

## Sources consulted
Fetches of WCAG 2.2 target size (w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), web.dev optimize-lcp and NN/g mobile UX were blocked by the permission system (PROVENANCE_REQUIRED) and not retried. No finding below depends on a new citation; earlier-cycle sources stand.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat band or card trio. Struck "three weeks", ink stamps, ruled ledger, "not to scale" plate are specific to this content. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system. Home tablet is well composed; the row 01 labels column is now anchored top and bottom with no blank block. Against: Snake phone is a title, a ledger and two sentences, then a lot of empty paper above the pager.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, social tags, JSON-LD, sitemap, robots. Against: generic alt text, equations as images, hotlinked Wix media.
- **UX: 7/10** (unchanged). Name, field, Resume and results are on the first screen; pager works. Against: no current status, LinkedIn is the only contact, role unclear on most pages.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, struck "three weeks", linked 404. Nothing new proposed.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper, near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 286 changes
Log-only cycle; no regression. Tablet row 01 (viewed): title block, stamp and "Space / Controls" legend read correctly beside the plate.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home header says "2023-2025"; it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** Snake (viewed) lists lab, advisor and years but not his role or team size; same for ARGUS, Hasselhoff, Tethered, Tricycle. Aerobraking and Quadrotor landing never say solo or team.
3. **Major (carried, owner). The lead project gives no numbers in text.** Aerobraking has no fuel or duration figure against a baseline; the comparison is one picture. Needs numbers from the owner.
4. **Major (carried, owner). Thin pages, hotlinked media, resume, no email.** Snake (viewed) is two sentences and a link; ARGUS likewise. Photos and Resume depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor (carried, owner). Headline results lack conditions.** Number of landings behind "2.5 cm error at 0.38 m/s"; source of the 8.4 km figure; whether tether damping was simulated; units on delta-V actions; whether the tricycle was built.
6. **Minor (carried, owner). Generic alt text and image-only equations.** "image 1 of 3", "ARGUS Mission project image"; Sysid and Aerobraking equations exist only as pictures.
7. **Nit (carried, owner). Tricycle load cases disagree:** text says fatigue, 3g bump and 2g torsional; figure caption says static. Ask; do not pick.

No designer-fixable finding remains that I can verify. A log-only cycle is justified unless the designer finds a regression of their own.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two result links.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking order: Training under Method, comparison under its own heading.
- Text-spacing override and keyboard focus pass on all pages.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Pager with "All projects"; titles, canonical and social tags, JSON-LD, sitemap.
- Tablet row 01 anchoring (cycle 285).

## Verdict
The site is coherent, honest and un-generic; its remaining weaknesses are missing owner facts (status, role, numbers, resume file, photos), not design. Nothing regressed this cycle.

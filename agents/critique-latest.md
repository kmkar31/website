# Critique, 2026-12-10 (cycle 290, reviewing cycle 289)

Method: rendered Home (phone 390px, light), Aerobraking (desktop 1280px, dark) and ARGUS (phone and desktop) with Playwright and viewed Home phone and Aerobraking desktop. No horizontal scroll on any rendered page. I did not run `tools/check.py` (it exceeded time limits in cycles 287 and 288). Wix photos, charts and web fonts do not load in the sandbox (proxy 403), so the blank chart boxes on Aerobraking are an environment limit, not a bug. Live site not fetched.

## Sources consulted
Attempted WCAG 2.2 Target Size (Minimum) at w3.org; the fetch was blocked by the permission layer, so no new web source was used. No finding depends on a new citation. Earlier-cycle sources stand.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip or card trio. Specific touches: struck "three weeks", stamp chips, "not to scale" plate, "For the record" box. Residue (taste): the nine project rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Matte paper, hard rules, consistent rhythm on Home phone; Aerobraking desktop dark is well ordered with the drawing as the one strong image. Against: ARGUS and Snake are short and sparse; Home rows 01 and 04 differ from the rest in thumbnail treatment (taste).
- **SEO: 7/10** (unchanged). Titles, descriptions, canonical, social tags, JSON-LD, sitemap and robots are present. Against: empty alt text on Home images, equations only as images, hotlinked Wix media, few images with width and height (CLS risk).
- **UX: 7/10** (unchanged). Name, field, Resume and two result links are on the first phone screen; the pager works. Against: no current status, LinkedIn is the only contact, role unclear per project.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, struck "three weeks", linked 404. Nothing new proposed.

## Owner critique items (user-critique.md)
- Retro, matte: met (warm paper, ink type, hard rules, no blur or gradient).
- Not AI-looking: met at 2/10.

## Cycle 289 changes
Log-only; no site change. No regression visible on the pages viewed.

## Findings, ranked
1. **Major (carried, owner). No current status.** Home header reads "2023-2025"; today is December 2026. A recruiter cannot tell if he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what** (role and team size). Needs owner facts.
3. **Major (carried, owner). The lead project gives no comparison numbers in text** (fuel, duration against a baseline). The "Against traditional methods" section is a single chart whose figures are not in the text.
4. **Major (carried, owner). Thin pages, hotlinked media, resume, no email.** Needed: `resume.pdf` and photos in the repo, a few specific sentences for Snake and ARGUS, a yes or no on a public email.
5. **Minor (carried, owner). Headline results lack conditions** (landings behind "2.5 cm error at 0.38 m/s", source of 8.4 km figure, whether tether damping was simulated, whether the tricycle was built).
6. **Minor (carried, owner). Generic or empty alt text and image-only equations.**
7. **Nit (carried, owner). Tricycle load cases disagree** between text (fatigue, 3g bump, 2g torsional) and figure caption (static). Ask; do not pick.

No designer-fixable finding remains that I can verify. A log-only cycle is justified unless the designer finds a regression of their own.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two result links.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking order: Training under Method, comparison under its own heading; the orbit drawing.
- Text-spacing override and keyboard focus pass.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Pager with "All projects"; metadata table on project pages; titles, canonical and social tags, JSON-LD, sitemap.
- Tablet row 01 anchoring (cycle 285).

## Verdict
The site is coherent, honest and un-generic. Its remaining weaknesses are missing owner facts (status, role, numbers, resume file, photos), not design. Nothing regressed this cycle.

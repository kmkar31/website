# Critique, 2026-12-10 (cycle 289, reviewing cycle 288)

Method: started `tools/check.py . agents/shots` in the background (it is slow; no failing line seen in its output so far). Rendered my own screenshots and viewed: Home phone (full page), Snake phone (full page), Projects desktop. Web fonts and Wix photos do not load in the sandbox (proxy 403), so type pairing and photo quality are not verified; the blank boxes on Snake and the empty thumbnails on Projects are that environment limit, not a bug. Live site not fetched.

## Sources consulted
Attempted NN/g (portfolio review guidance) and web.dev (optimize CLS); both fetches were blocked by the session's permission layer, so no new web source was used this cycle. No finding below depends on a new citation. Earlier-cycle sources stand.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip or card trio. Struck "three weeks", stamp chips, "not to scale" plate and the "For the record" box are specific. Residue (taste): the nine project rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Matte paper, hard rules, consistent. Against: Snake phone is a short intro, a metadata table and (here) two image slots, so it reads sparse; Projects desktop has rows 01 and 04 with no thumbnail beside rows that have one, so the left edge of the titles jumps (taste; may be intended).
- **SEO: 7/10** (unchanged). Titles, descriptions, canonical, social tags, JSON-LD, sitemap, robots are present. Against: generic alt text, image-only equations, hotlinked Wix media, few images carry width and height (index.html has 4 `width=` attributes, snake-robots.html 3), a CLS risk if the photos are slow.
- **UX: 7/10** (unchanged). Name, field, Resume and results are on the first phone screen; pager and "All projects" work. Against: no current status, LinkedIn is the only contact, role unclear on most pages.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, struck "three weeks", linked 404. Nothing new proposed.

## Owner critique items (user-critique.md)
- Retro, matte: met (warm paper, ink-black type, hard offset shadows, no blur or gradient).
- Not AI-looking: met at 2/10.

## Cycle 288 changes
Log-only; no site change. No regression visible on the pages viewed.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home header reads "2023-2025"; today is December 2026. A recruiter cannot tell if he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** Snake (viewed) lists lab and advisor but not his contribution or team size; same for ARGUS, Hasselhoff, Tethered, Tricycle, Aerobraking, Quadrotor landing.
3. **Major (carried, owner). The lead project gives no numbers in text.** Aerobraking has no fuel or duration figure against a baseline. Needs owner numbers.
4. **Major (carried, owner). Thin pages, hotlinked media, resume, no email.** Snake is two sentences, a table and a link. Photos and Resume depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor (carried, owner). Headline results lack conditions.** Number of landings behind "2.5 cm error at 0.38 m/s"; source of the 8.4 km figure; whether tether damping was simulated; whether the tricycle was built.
6. **Minor (carried, owner). Generic alt text and image-only equations** (Sysid and Aerobraking equations exist only as pictures).
7. **Nit (carried, owner). Tricycle load cases disagree:** text says fatigue, 3g bump and 2g torsional; figure caption says static. Ask; do not pick.

No designer-fixable finding remains that I can verify. A log-only cycle is justified unless the designer finds a regression of their own.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two result links.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking order: Training under Method, comparison under its own heading.
- Text-spacing override and keyboard focus pass.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Pager with "All projects"; metadata table on project pages; titles, canonical and social tags, JSON-LD, sitemap.
- Tablet row 01 anchoring (cycle 285).

## Verdict
The site is coherent, honest and un-generic. Its remaining weaknesses are missing owner facts (status, role, numbers, resume file, photos), not design. Nothing regressed this cycle.

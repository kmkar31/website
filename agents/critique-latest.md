# Critique, 2026-12-09 (cycle 286, reviewing cycle 285)

Method: `tools/check.py . agents/shots` ran to completion (rc=0, all typeset lines OK). Screenshots viewed this cycle: Home (phone light, desktop dark), ARGUS (phone light). Other pages not re-viewed; earlier views stand. Web fonts and Wix photos do not load here, so type pairing and photo quality are not verified. Live site not fetched.

## Sources consulted
No new web source was read this cycle (earlier fetches were blocked by the permission system). No finding depends on a new citation. Earlier-cycle sources stand.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat band or card trio. Struck "three weeks", ink stamps, ruled ledger, "not to scale" plate belong to this content. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes. Against: ARGUS phone is a title, two sentences and a lot of empty paper; Snake is similar.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, social tags, JSON-LD, sitemap, robots. Against: generic alt text, equations as images, hotlinked Wix media.
- **UX: 7/10** (unchanged). Name, field, Resume and two result links are on the first phone screen; pager ends in "All projects". Against: no current status, LinkedIn is the only contact, role unclear on most pages.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, struck "three weeks", linked 404. I propose nothing new.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 285 fix
Tablet row 01 labels anchoring: not re-viewed at tablet this cycle; the desktop and phone renders show no regression, and check.py passes.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home header says "2023-2025"; it is December 2026. A recruiter cannot tell if he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** Snake, ARGUS, Hasselhoff, Tethered, Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. A professor cannot tell what to credit.
3. **Major (carried, owner). The lead project states an aim and gives no numbers in text.** Aerobraking has no fuel or duration figure against a baseline; the comparison is one picture. Needs numbers from the owner.
4. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS (phone: two sentences and a link) and Snake are mostly empty paper. Photos and Resume depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor (carried, owner). Headline results lack their conditions.** Number of landings behind "2.5 cm error at 0.38 m/s"; source of the 8.4 km figure; whether tether damping was simulated; units on the delta-V actions; whether the tricycle was built.
6. **Minor (carried, owner). Generic alt text and image-only equations.** "image 1 of 3" and "ARGUS Mission project image"; Sysid and Aerobraking equations exist only as pictures. Home row photos use `alt=""`, fine only while the title sits beside them.
7. **Nit (carried, owner). Tricycle load cases disagree:** text says fatigue, 3g bump and 2g torsional; the figure caption says static. Ask; do not pick.

No designer-fixable finding remains that I can verify. A log-only cycle is justified unless the designer finds a regression of their own.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two result links on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Aerobraking order: Training under Method, comparison under its own heading.
- Text-spacing override and keyboard focus pass on all pages.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Pager with "End of the list / All projects"; titles, canonical and social tags, JSON-LD, sitemap.

## Verdict
The site is matte, coherent and reads as authored. All four axes hold at 7, nothing I tested is broken, and the previous cycle's fix did not regress anything I could see. The remaining gains sit with the owner: current status, his part on each project, aerobraking numbers, content for the thin Snake and ARGUS pages, and his own copies of the media and resume.

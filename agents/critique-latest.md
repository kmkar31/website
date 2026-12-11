# Critique, 2026-12-11 (cycle 298, reviewing cycle 297)

Method: ran `tools/check.py . agents/shots` in the background. At the time of writing it had printed only OK lines (no failures) and was in its late passes. Viewed Home desktop light, Home phone dark, Snake phone light. Other screenshots rendered but not viewed. Wix photos and web fonts do not load in the sandbox; environment limit.

## Sources consulted
- WebFetch of WCAG 2.2 Target Size (Minimum) was blocked (permission request not answered). No page text was read, so no finding rests on it. Research this cycle: none. Weak, third cycle running; the "three sources" rule was not met.
  - https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip or card trio. Authored: struck "three weeks", stamp chips, "not to scale" plate, "For the record" box, SpongeBob aside. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Matte paper, ink rules, double-rule header, dark footer band. Against: Home has one image in nine rows; on phone the Snake page is a short text page with a large empty band before the pager.
- **SEO: 7/10** (unchanged). Verified in HTML: unique titles ("Gait-based control of snake robots | Karthik Karumanchi"), absolute og:image, per-project og images, sitemap, robots. Against: one `alt=""` left on Home, media still hotlinked from Wix (dependency and LCP risk), robots.txt on a project path is ignored by crawlers (known).
- **UX: 7/10** (unchanged). Name, field, Resume, LinkedIn and two result links within the first phone screen. Against: no current status, LinkedIn is the only contact, role per project unclear.
- **Fun and personality: 7/10** (unchanged). Stamp chips, struck "three weeks", Hasselhoff naming aside.

## Owner critique items
- Retro, matte: met (warm paper, ink type, hard offset shadow on Resume, no blur or gradient). Seen in desktop light and phone dark.
- Not AI-looking: met at 2/10.

## Cycle 297 changes
Log-only; no site change. No regression on the three viewed screens.

## Findings, ranked
1. **Major (carried, owner). No current status.** Home subtitle reads "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025"; today is December 2026. A recruiter cannot tell whether he has graduated, is available, or what he does now. Needs one owner line (the STATUS slot exists).
2. **Major (carried, owner). Project pages do not say who did what** (role, team size). Home says only "My part" for Raftar and "I fitted" for Sysid.
3. **Major (carried, owner). The lead project gives no comparison numbers in text** beside "46 simulated orbits".
4. **Major (carried, owner). Thin Snake and ARGUS pages.** Snake (phone): tl;dr, three metadata rows, one sentence, one external link, then empty space; no figure, no result. ARGUS is thinner. Also hotlinked Wix media, no resume.pdf in the repo, no public email.
5. **Minor (carried, owner). Headline results lack conditions** (2.5 cm error at 0.38 m/s, 500 m tether, whether the tricycle was built).
6. **Minor (carried, owner). Generic or empty alt text; image-only equations.** One `alt=""` remains on Home.
7. **Nit (carried, owner). Tricycle load cases disagree** between text and figure caption. Ask the owner; do not pick.
8. **Nit (taste, designer-fixable). Home desktop: the "For the record" box ends well above the Resume button, leaving the right column empty beside the buttons and the first project row.** Harmless; low priority.

No finding I can verify is fixable by the designer without owner facts, except the taste nit.

## Good, must not regress
- Home intro, struck "three weeks", Resume as the one filled button, two result links on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale".
- Aerobraking row with orbit drawing and "Start here"; "For the record" box.
- Warm dark palette, hard shadows, double-rule header, solid footer band.
- Hasselhoff stamp chips, SpongeBob aside, 404 line.
- Pager with neighbour summaries, "All projects", breadcrumb, metadata table.

## Verdict
Coherent, honest and un-generic. The remaining weaknesses are missing owner facts (status, role, numbers, resume file, photos), not design. Nothing regressed. Research was blocked again, so this review leans on screenshots, the HTML and the prior log.

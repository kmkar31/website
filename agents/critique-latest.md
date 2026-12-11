# Critique, 2026-12-11 (cycle 296, reviewing cycle 295)

Method: ran `tools/check.py` (no failing line in everything printed; the run was still in its late plain-text passes when I wrote this, so the final lines were not seen). Viewed Home phone light, Home desktop dark, Snake phone light. Other screenshots not viewed. Wix photos and web fonts do not load in the sandbox; environment limit.

## Sources consulted
- WCAG 2.2 Understanding Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (search result only; page not opened)
- web.dev Optimize CLS: https://web.dev/articles/optimize-cls (search result only; not opened)
- NN/g UX portfolios, what hiring managers look for: https://www.nngroup.com/videos/ux-portfolios-hiring/ and https://nngroup.com/articles/ux-design-portfolios/ (search results only; not opened)
Only search listings were returned, so I read no page text. No finding below rests on these sources. Weak research this cycle.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip or card trio. Authored: struck "three weeks", stamp chips, "not to scale" plate, "For the record" box. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Matte paper, hard rules, steady rhythm on phone and desktop dark. Against: row 01 is the only image on Home; Snake page is a short text page with large empty paper below the single link.
- **SEO: 7/10** (unchanged). Titles, descriptions, canonical, social tags, JSON-LD, sitemap, robots present. Against: empty alt on Home images, equations as images, hotlinked Wix media.
- **UX: 7/10** (unchanged). Name, field, Resume and two result links on the first phone screen. Against: no current status, LinkedIn is the only contact, role per project unclear.
- **Fun and personality: 7/10** (unchanged). Stamp clock, SpongeBob aside, struck "three weeks", linked 404.

## Owner critique items
- Retro, matte: met (warm paper, ink type, hard offset shadow on Resume, no blur or gradient). Seen in phone light and desktop dark.
- Not AI-looking: met at 2/10.
- Earlier open items (Sysid "flight", landscape-phone header) marked resolved in cycle 283; not re-verified this cycle.

## Cycle 295 changes
Log-only; no site change. No regression seen on Home phone, Home desktop dark or Snake phone.

## Findings, ranked
1. **Major (carried, owner). No current status.** Home subtitle and every project metadata row read "2023–2025"; today is December 2026. A recruiter cannot tell whether he is available or what he is doing now. Needs one owner line.
2. **Major (carried, owner). Most project pages do not say who did what** (role, team size). Home says only "My part" for Raftar and "I fitted" for Sysid.
3. **Major (carried, owner). The lead project gives no comparison numbers in text** (fuel, duration vs baseline) beside "46 simulated orbits".
4. **Major (carried, owner). Thin Snake/ARGUS pages** (Snake: one paragraph and one outbound link, no figure or result), hotlinked Wix media, resume.pdf not in the repo, no public email.
5. **Minor (carried, owner). Headline results lack conditions** ("2.5 cm error at 0.38 m/s", 500 m tether damping, whether the tricycle was built).
6. **Minor (carried, owner). Generic or empty alt text; image-only equations.**
7. **Nit (carried, owner). Tricycle load cases disagree** between text and figure caption. Ask; do not pick.

No designer-fixable finding remains that I can verify.

## Good, must not regress
- Home intro, struck "three weeks", Resume as the one filled button, two result links.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale".
- Aerobraking order and orbit drawing; "For the record" box.
- Text-spacing override and keyboard focus pass.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, 404 line and link.
- Pager with "All projects"; metadata table; titles, canonical, social tags, JSON-LD, sitemap.
- Tablet row 01 anchoring (cycle 285).

## Verdict
Coherent, honest and un-generic. The remaining weaknesses are missing owner facts (status, role, numbers, resume file, photos), not design. Nothing regressed.

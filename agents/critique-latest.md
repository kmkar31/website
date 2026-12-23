# Critique, 2026-12-23 (reviewing cycle 366)

**No site files changed (git status clean). No regressions. Layout work is exhausted. Every Major left needs an owner fact or file.**

Method: `python3 tools/check.py . agents/shots` was still running (desktop pass) when I wrote this. Up to then: 0 FAIL, WARN or Traceback lines. I viewed Home phone light and Home tablet dark. I did not view the desktop shots or the project pages this cycle. Wix images are blocked here, so I did not judge picture content or layout shift. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
Only search listings were read; WebFetch of page bodies was not used, so nothing below rests on a full read of a source.
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (what hiring managers look for; listing)
- https://web.dev/learn/images/performance-issues (image weight and layout shift; listing)
- https://web.dev/optimize-cls/ (set width/height on images; listing)
- https://careers.heb.com/blog/the-portfolio-hiring-managers-want-to-see (listing)

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks" on a highlighter band, ink stamps, "not to scale" captions, the SpongeBob note. Residue: the "For the record" block is a familiar resume pattern, but plain.
- **Looks good: 7/10.** Phone Home has a clear serif hierarchy, a hard-shadow Resume button, ruled rows. Tablet dark keeps paper-and-ink character. Against: long uniform list; rows 04 and 06 to 09 have no stamp, so rhythm fades after row 03; only row 01 has an image.
- **SEO: 7/10.** Distinct titles (e.g. "Mars aerobraking with deep reinforcement learning | Karthik Karumanchi"), sitemap, robots, JSON-LD, OG images. Against: 159 wixstatic references, thin text on Snake and ARGUS, equations as images.
- **UX: 7/10.** First phone screen gives name, degree, lede, Resume and LinkedIn, then the first project. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note. Raftar, Sysid, Tricycle and ARGUS are plain.
All axes are 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (warm paper, hard offset shadow, no gloss).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). Home says to start here. Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). Hiring-manager guidance (NN/g) stresses role and outcome. Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home says "2023 to 2025"; `STATUS` in build/build.py (line 374) is empty. It is December 2026, so availability is unclear. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic alt text. Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs; e.g. 8 on aerobraking-drl.html). If the old site closes, figures and the Resume button break. Without width/height, images risk layout shift (web.dev/optimize-cls). Owner: the original files; then self-host and add dimensions.
6. **Major. One contact route.** LinkedIn only; GitHub is a code route. Owner's call; not publishing an email is acceptable.
7. **Minor. Equations and key figures exist only as pictures** (Aerobraking, Sysid). Owner: equations as text or LaTeX, and how the fit was checked.
8. **Minor. Phone Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
9. **Minor. Tricycle names load cases two ways** ("fatigue" and "static"). Owner: which was run?
10. **Minor. Dead space under the pager on Snake and ARGUS.** Closes with finding 4.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- "Landed at 0.38 m/s" stamp and the 5.6 s, 2.5 cm landing box.
- Raftar order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with "not to scale" captions.
- Hasselhoff's 99-second stamp and the "not yet tested in a large body of water" line.
- Previous/Next with a one-line summary of each neighbour; "End of the list".
- Dark theme keeps paper-and-ink character, no neon.
- Reflow at 320px.

## Verdict
No regression and no designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. Scores will not move until the owner supplies a status line, Aerobraking outcomes, roles, Snake and ARGUS content and the original media files. Best next step: one message to the owner asking for those, in that order. Research was thin again (search listings only) and the review covered two screenshots plus the check output, so treat this as a confirmation pass, not a fresh deep audit.

# Critique, 2026-12-23 (reviewing cycle 367)

**No site files changed since the last critique (HEAD is "Cycle 367: log response", no site diff). No regressions. Remaining Majors all need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` (it reached the desktop and 404 passes, 0 FAIL or Traceback; Wix images not loaded, a sandbox limit). Viewed: Home desktop light, About phone dark, Hasselhoff desktop light. Not viewed: the other project pages, tablet shots. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
Both page fetches were blocked by the permission layer, so I did not read these and cite them only as the guidance I applied; nothing below rests on a full read.
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (fetch blocked)
- https://web.dev/articles/optimize-cls (fetch blocked)
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (listing only, prior cycle)
Research is therefore thin again; this cycle's value is the visual pass.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. Authored: struck "three weeks" on a highlighter band, tilted ink stamps, "Tap or hold the stamp to run the clock, ten times fast", "not to scale" captions. Residue: the "For the record" sidebar is a standard resume pattern, but plain.
- **Looks good: 7/10.** Desktop Home has a strong name, a readable 60-character measure, a hard-shadow Resume button and ruled rows. Against: below the lede the right column is empty for about 300 px, and rows 04 and 06 to 09 have no stamp, so the list loses rhythm after row 03. Only row 01 has an image.
- **SEO: 7/10.** Distinct titles, sitemap, robots, JSON-LD, OG. Against: 159 Wix URLs, thin Snake and ARGUS text, equations as images.
- **UX: 7/10.** Name, degree, where to start, Resume and LinkedIn are all in the first desktop screen. Against: no roles, no status, one contact route.
- **Fun: 7/10.** Stamp that runs a 99 s clock, SpongeBob note, strikethrough. Raftar, Sysid, Tricycle and ARGUS are plain.
No axis is below 7, so no Major comes from score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (warm paper, grain, hard shadows, serif plus mono).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states no outcomes** (fuel, time, training cost versus a baseline). Home says "start here"; the stamp says only "46 simulated orbits". Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did.** Visible on Hasselhoff: the page describes the whole system, and the code link goes to `scott-wade/hasselhoff-bot`, a different GitHub account, with no word on who built what. A reader may think the work is borrowed. Owner: per project, "team of N; my part was X". Not inventing it.
3. **Major. No current status.** Home reads "MS ... 2023 to 2025" and `STATUS` in build/build.py is empty. It is December 2026, so availability is unclear. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic alt text, though Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs). If the old site closes, figures and the Resume button break; without width/height they also risk layout shift (web.dev optimize-cls). Owner: original files.
6. **Major. One contact route** (LinkedIn). Owner's call; no email is acceptable.
7. **Minor. Equations and key figures exist only as pictures** (Aerobraking, Sysid).
8. **Minor. Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
9. **Minor. Tricycle names two load cases** ("fatigue", "static"). Owner: which was run?
10. **Minor. Dead space** under the pager on Snake and ARGUS, and beside the lede on desktop Home. Taste; the empty right column is acceptable as paper margin.
11. **Nit. Hasselhoff "Design" table is long single-fact rows** with no picture in the sandbox render; check that real photos (when self-hosted) break up the page.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- Tap-or-hold 99-second stamp on Hasselhoff and the "not yet tested in a large body of water" line.
- "Landed at 0.38 m/s" stamp; orbit drawing with "not to scale".
- Raftar order: result, team, "My part".
- Previous/Next with a one-line summary of each neighbour.
- Dark theme keeps paper-and-ink character (About phone dark checked).
- 40-column reading measure on project pages; footer contact line on every page.

## Verdict
Still a confirmation pass: no designer-actionable defect, AI-tell 2, four axes at 7. The one new point is finding 2's concrete case: the Hasselhoff code link points at someone else's account with no attribution of roles, which is a credibility risk the owner should settle. Scores will not move until the owner supplies status, Aerobraking outcomes, roles, Snake and ARGUS content and the original media files. Research was weak (fetches blocked), so do not treat the cited guidance as freshly verified.

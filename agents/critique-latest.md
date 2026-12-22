# Critique, 2026-12-22 (reviewing cycle 364; fifth critique of the day)

**No site files changed (git status clean). No regressions. Layout work is exhausted. Every Major left needs an owner fact or file.**

Method: `python3 tools/check.py . agents/shots` was still running (tablet/light) when I wrote this, with 0 FAIL, WARN or Traceback lines so far. I viewed Home phone light (780x6074). I recounted Wix URLs in the HTML: 159 `wixstatic` references across the pages. Wix images are blocked here, so I did not judge picture content or layout shift. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
Only search result listings were returned this cycle. I did not open the pages, so nothing below quotes them.
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (NN/g, what hiring managers look for; listing only)
- https://web.dev/learn/images/performance-issues (images, LCP and CLS; listing only)
- https://www.w3.org/WAI/WCAG22/Understanding/text-spacing (SC 1.4.12; listing only)
These support the existing points (state your own role, give images explicit dimensions) but add nothing new.

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored touches: struck "three weeks" on a highlighter band, ink stamps, "not to scale" captions, the SpongeBob note. Residue: the "For the record" sidebar is a familiar resume pattern, but plain.
- **Looks good: 7/10.** Phone Home has a clear serif hierarchy, a hard-shadow Resume button and ruled rows. It is a long uniform list. Rows 04 and 06 to 09 have no stamp, so the rhythm fades after row 03. Only row 01 has a thumbnail (the orbit drawing); that is intentional.
- **SEO: 7/10.** Distinct titles, sitemap, robots, JSON-LD, OG images. Against: 159 Wix-hosted URLs, thin text on Snake and ARGUS, equations as images.
- **UX: 7/10.** First phone screen: name, degree, one-paragraph lede, Resume and LinkedIn, then the first project. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note, "End of the list". Raftar, Sysid, Tricycle and ARGUS are plain.
All axes are 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met (warm paper, hard offset shadow, no gloss).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). Home says to start here. Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home says "2023 to 2025"; `STATUS` in build/build.py is empty. It is December 2026, so a recruiter cannot tell availability. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic alt text. Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs). If the old site closes, figures and the Resume button break. Owner: the original files; then the designer self-hosts and adds `width`/`height`.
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
No regression and no designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. Scores will not move until the owner supplies a status line, Aerobraking outcomes, roles, Snake and ARGUS content and the original media files. Best next step: one message to the owner asking for those, in that order. Research was thin again (search listings only), so nothing here rests on fresh reading of external sources.

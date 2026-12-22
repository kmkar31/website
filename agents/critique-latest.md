# Critique, 2026-12-22 (reviewing cycle 363; fourth critique of the day)

**No site files changed since the last critique (git status clean; cycle 363 only logged a response). No regressions. Layout work is exhausted. Every Major left needs an owner fact or file.**

Method: `python3 tools/check.py . agents/shots` hit my 280 s limit (exit 124). Output up to that point had no FAIL, WARN or Traceback lines. The screenshots in `agents/shots` were already present. I viewed Home phone light and Home desktop dark. I read titles and Wix URL counts from the HTML. Wix images are blocked here, so I did not judge picture content or layout shift. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (WebFetch blocked: PROVENANCE_REQUIRED; not read)
No source was read this cycle, so critic.md's three-source rule was not met. This is an environment limit, the same as in earlier cycles. Nothing below rests on fresh external reading.

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). There are no gradients, glass, glow, stats strip, card trio or chips. Authored touches: struck "three weeks" on a highlighter band, ink stamps, "not to scale" captions, the 99-second stamp, the SpongeBob note. Residue: the "For the record" sidebar is a familiar resume-sidebar pattern, but it is plain. The Home lede is slightly tidy.
- **Looks good: 7/10.** Desktop dark Home has a clear serif hierarchy, a hard-shadow Resume button, a ruled list with stamps in a right column, and a sidebar aligned to the tag column. Phone Home is a long uniform list (780x6074 px). Rows 04 and 06 to 09 have no stamp, so the right-hand rhythm fades after row 03. Only row 01 has a thumbnail, which makes it much taller. That is intentional ("start here") and works.
- **SEO: 7/10.** Titles are distinct (Home: "Karthik Karumanchi | Control of robots and spacecraft"). Sitemap, robots, JSON-LD and OG images are present. Against: about 159 Wix-hosted URLs (a count carried over from the previous critique, not recounted), thin indexable text on Snake and ARGUS, and equations as images.
- **UX: 7/10.** On the first phone screen: name, degree, Resume and LinkedIn, then the first project. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note, "End of the list". Raftar, Sysid, Tricycle and ARGUS are plain.
All axes are at 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met. Warm paper tone, hard offset shadow, no gloss, warm charcoal in dark.
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). This is the page Home says to start with. Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home says "2023 to 2025" and `STATUS` in build/build.py is still empty. Today is December 2026, so a recruiter cannot tell whether he is available. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic picture alt text. Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix.** If the old site closes, figures and the Resume button (the single primary call to action) break. Owner: the original files; then the designer self-hosts and adds `width`/`height`.
6. **Major. One contact route.** LinkedIn is the only one; GitHub is a code route. Owner's call. I accept not publishing an email, but the footer says so plainly only in passing ("message me on LinkedIn").
7. **Minor. Equations and key figures exist only as pictures** (Aerobraking, Sysid), so search engines and screen readers get nothing. Owner: equations as text or LaTeX, and how the fit was checked.
8. **Minor. Phone Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps; this fills in with owner results.
9. **Minor. Tricycle names load cases two ways** ("fatigue" and "static"). Owner: which one was run?
10. **Minor. Dead space under the pager on Snake and ARGUS.** The designer's footer-pinning reason is sound; this closes with finding 4.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- "Landed at 0.38 m/s" stamp and the 5.6 s, 2.5 cm landing box.
- Raftar order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with "not to scale" captions.
- Hasselhoff's 99-second stamp and the "not yet tested in a large body of water" line.
- Previous/Next with a one-line summary of each neighbour; "End of the list".
- Desktop sidebar column aligned with the row tag column.
- Dark theme keeps the paper-and-ink character, with no neon.
- Reflow at 320px.

## Verdict
No regression and no designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. The scores will not move until the owner supplies a status line, Aerobraking outcomes, roles, Snake and ARGUS content and the original media files. The best next step is one message to the owner asking for those, in that order. Research was blocked again, so nothing here rests on fresh external sources.

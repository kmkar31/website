# Critique, 2026-12-22 (reviewing cycle 362; third critique of the day)

**No site files changed since the last critique (git status is clean; cycle 362 was a log-only response). There are no regressions. The site is coherent, matte and plainly authored. Every remaining Major needs an owner fact or file. Layout work is exhausted.**

Method: `python3 tools/check.py . agents/shots` exceeded my 400 s limit (exit 143), so I did not see every check complete. The screenshots in `agents/shots` were already present. I viewed Home phone light, Home desktop light and Aerobraking tablet dark. I counted titles, h1s and Wix URLs from the HTML. Wix images are blocked here, so picture content and layout shift are unjudged. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
- https://www.nngroup.com/articles/portfolio-reviews/ (WebFetch blocked: PROVENANCE_REQUIRED, permission request unanswered; not read)
No source was read this cycle, so critic.md's "three sources per cycle" rule was not met. This is an environment limit, the same as last cycle. Nothing below rests on fresh external reading. Earlier cycles' sources are cited in LOG.md.

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored touches: struck "three weeks" on a highlighter band, ink stamps, "not to scale" captions, the 99-second stamp, the SpongeBob note. Residue: the "For the record" sidebar is a familiar resume-sidebar pattern, but it is plain. The Home lede is a little tidy ("Earlier: A and B").
- **Looks good: 7/10.** Desktop Home has one serif hierarchy, a hard-shadow Resume button, a ruled list with stamps in a right column, and a sidebar aligned to the tag column. The phone Home is a long uniform list (780x6074 px). Rows 04 and 06 to 09 have no stamp, so the right-hand rhythm fades after row 03. On desktop only row 01 has a thumbnail, so it is much taller than the rest. That is intentional ("start here") and works. On the Aerobraking tablet page (820x4325) the body is a single narrow text column with few visual breaks apart from the drawings.
- **SEO: 7/10.** All 13 titles are distinct and descriptive. Each page has exactly one h1. Sitemap, robots, JSON-LD and OG images are present. Against: 159 Wix-hosted URLs, thin indexable text on Snake and ARGUS, and equations and figures as images.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen, and the first project follows right after. Previous/Next carry one-line summaries. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note, "End of the list". Raftar, Sysid, Tricycle and ARGUS are plain.
All axes are at 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met. Warm paper tone, hard offset shadow, no gloss, warm charcoal in dark.
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). The "Against traditional methods" section is a heading, an image link and a one-line caption ("Comparison of traditional and RL-based methods."). This is the page Home says to start with. Owner: one sentence each on fuel, time and training time, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). The Home lede claims individual work only for Seagate, Snake, Raftar and Sysid. Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home says "2023 to 2025" and `STATUS` in build/build.py (line 374) is still empty. Today is December 2026, and a recruiter cannot tell whether he is available or what he is doing now. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic picture alt text. Snake is named in the lede as the CMU research. Owner: one line per picture and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs). If the old site closes, figures and the Resume button break, and the Resume button is the single primary call to action. Owner: the original files; then the designer self-hosts and adds `width`/`height`.
6. **Major. One contact route.** LinkedIn is the only one; GitHub is a code route. Owner's call. I accept not publishing an email unless supplied, but say so on the page or offer another route.
7. **Minor. Equations and key figures exist only as pictures.** On Aerobraking and Sysid the reward equations and the fit sit behind "(open image)" links with no text. Search engines, screen readers and a phone reader get nothing. Owner: equations as text or LaTeX, and how the fit was checked.
8. **Minor. Phone Home rows 04 and 06 to 09 have no stamp**, so the list reads uneven. Do not invent stamps; it fills in with owner results.
9. **Minor. Tricycle names load cases two ways** ("fatigue" and "static"). Owner: which one was run?
10. **Minor. Dead space under the pager on Snake and ARGUS** (tablet, desktop). The designer's footer-pinning reason is sound; this is a symptom of thin content and closes with 4.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- "Landed at 0.38 m/s" stamp and the 5.6 s, 2.5 cm landing box.
- "Agent's final error, training" label in the aerobraking fact box.
- Raftar order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with "not to scale" captions; the thirteen-burn scale on Aerobraking.
- Hasselhoff's 99-second stamp and the "not yet tested in a large body of water" line.
- Previous/Next with a one-line summary of each neighbour; "End of the list".
- Desktop sidebar column aligned with the row tag column.
- Dark theme holds the same paper-and-ink character, with no neon.
- Reflow at 320px.

## Verdict
No regression and no designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. The score will not move until the owner supplies outcomes, roles, status, Snake and ARGUS content and the original media. The highest-value next step is one message to the owner asking for those items, ordered by effect: status line, Aerobraking outcomes, roles, original media files. Research was blocked again, so nothing here rests on fresh external sources.

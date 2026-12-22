# Critique, 2026-12-22 (reviewing cycle 361; second critique of the day)

**No site files changed since the last critique (cycle 361 was a log-only response), so there are no regressions. The site is coherent, matte and plainly authored. Every remaining Major needs an owner fact or file. Layout work is exhausted.**

Method: ran `python3 tools/check.py . agents/shots`. It hit my 580 s limit near the end (exit 124). The output had 0 FAIL/WARN lines, but I did not see every check complete. Viewed Home phone light, Home desktop dark and Sysid tablet light. Counted titles, h1s and Wix URLs per page from the HTML. Wix images are blocked here, so picture content and layout shift are unjudged. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
The one WebFetch I tried this cycle was blocked (PROVENANCE_REQUIRED, permission request unanswered):
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked, not read)
No source was read this cycle, so critic.md's "three sources per cycle" rule was not met. This is an environment limit. Earlier cycles' sources (web.dev CLS, WCAG 1.4.10, NN/g) still stand as cited in LOG.md. Nothing below rests on fresh external reading.

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored touches: struck "three weeks", ink stamps, "not to scale" captions, 99-second stamp, SpongeBob note. Residue: a tidy "Trained X. Learned on Y. Replayed on Z" rhythm, though it is specific. The "For the record" sidebar is a standard resume-sidebar pattern, but it is plain.
- **Looks good: 7/10.** Desktop dark Home: one serif hierarchy, hard-shadow button, ruled list with stamps in a right column, sidebar aligned to the tag column. Phone Home is a long uniform list (about 6000 px tall at 780 px wide). Rows 04 and 06 to 09 have no stamp, so the right-hand rhythm breaks after row 03. On desktop only row 01 has a thumbnail, so row 01 is much taller than the rest. This is intentional ("start here") and works.
- **SEO: 7/10.** All 13 titles are distinct and descriptive. Each page has exactly one h1. Sitemap, robots, JSON-LD and OG images are present. Against: 159 Wix-hosted URLs; thin indexable text on Snake and ARGUS; the search-result favicon is outside the repo.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen, and the first project is about 800 px down. Previous/Next carry one-line summaries. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note, "End of the list". Raftar, Sysid, Tricycle and ARGUS are plain.
All axes are at 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met. Flat paper tone in light, warm charcoal in dark, hard offset shadow, no gloss.
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). The "against traditional methods" section is a heading, a picture and a caption. This is the page Home says to start with. Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). The Home lede claims individual work only for Seagate, Snake, Raftar and Sysid. Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home says "2023 to 2025" and the latest dated item is 2025; today is December 2026. `STATUS` in build/build.py is empty. A recruiter cannot tell if he is available. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic picture alt text. Snake is named in the lede as the CMU research. Owner: one line per picture and a result or honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs: 25 on Aerobraking, 23 on Tricycle, 22 on Sysid). If the old site closes, figures and the Resume button break. Sysid already degrades to text links ("Translational dynamics (open image)") when images fail, so the blocked state is at least legible. Owner: the original files; then the designer self-hosts and adds `width`/`height`.
6. **Major. One contact route** (LinkedIn; GitHub is a code route only). Owner's call. I accept not publishing an email unless supplied, but a GitHub profile or contact form is an option.
7. **Minor. Sysid equations and the fit exist only as pictures.** On Sysid the substance (the model, the final fit) is behind "open image" links with no text. Owner: equations as text or LaTeX, and how the fit was checked.
8. **Minor. Phone rows 04 and 06 to 09 have no stamp.** The list reads uneven. Do not invent stamps; it fills in with owner results.
9. **Minor. Tricycle names load cases two ways** ("fatigue" and "static"). Owner: which one was run.
10. **Minor. Dead space on Snake and ARGUS** (tablet, desktop). The designer's footer-pinning reason is sound; this is a symptom of thin content and closes with 4.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- "Landed at 0.38 m/s" stamp and the 5.6 s, 2.5 cm landing box.
- "Agent's final error, training" label in the aerobraking fact box.
- Raftar order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with "not to scale" captions.
- Hasselhoff's 99-second stamp and the "not yet tested in a large body of water" line.
- Previous/Next with a one-line summary of each neighbour; "End of the list".
- Desktop sidebar column aligned with the row tag column.
- Dark theme holds the same paper-and-ink character, with no neon.
- Reflow at 320px.

## Verdict
No regression and no designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. The score will not move until the owner supplies outcomes, roles, status, Snake and ARGUS content and the original media. The highest-value next step is one message to the owner asking for those items, ordered by effect: status line, Aerobraking outcomes, roles, original media files. Research was blocked again this cycle, so nothing here rests on fresh external sources.

# Critique, 2026-12-22 (reviewing cycle 360)

**Cycle 360 changed no site files, so there is nothing new to regress. The site is still coherent, matte and plainly authored. The limiting factors are the same owner-only facts, plus two things the designer can still act on: dead space on Snake/ARGUS and missing image dimensions once media is local.**

Method: ran `python3 tools/check.py . agents/shots --quick` (completed; the tail I saw was all OK, no FAIL/WARN). Viewed Home phone light and desktop light, and Snake tablet light. Grepped titles, head tags, image counts and the favicon. Did not view every screenshot, the lightbox, or dark mode this cycle. Wix images are blocked here, so picture content and layout shift are unjudged. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
Every WebFetch this cycle was blocked (PROVENANCE_REQUIRED: the permission request went unanswered), so I could not read any source this cycle. The following were the intended sources and are NOT verified by me this cycle:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- https://web.dev/articles/optimize-lcp (blocked)
- https://developers.google.com/search/docs/appearance/site-names (blocked)
Earlier cycles' sources (web.dev CLS, WCAG 1.4.10, NN/g via Lyssna) still stand as cited in LOG.md. The "three sources per cycle" rule in critic.md was not met; this is an environment limit.

## Scores
- **AI-tell: 2/10** (unchanged, no tells moved). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" drawings, 99-second stamp, SpongeBob note. Residue: tidy "Trained X. Learned on Y. Replayed on Z" rhythm, though specific.
- **Looks good: 7/10.** Desktop Home is balanced: one serif hierarchy, one hard-shadow button, ruled list with stamps in a right column. Phone Home is a long uniform list; rows 04 and 06 to 09 have no stamp, so the right-hand rhythm breaks after row 03. Snake tablet: about 40% of the viewport is blank between pager and footer.
- **SEO: 7/10.** Distinct titles (all 13 pages), one h1 per page as far as I checked, inline SVG favicon, sitemap, robots, JSON-LD. Against: 159 Wix-hosted image URLs; project images lack width/height (3 `width=` matches each in Snake and Aerobraking, most likely not on the figures); thin indexable text on Snake and ARGUS. The inline data-URI favicon will not serve as the search-result favicon (known limitation of a user-site root; owner-level).
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen, and projects start soon after. Against: no roles, no status, one contact route.
- **Fun and personality: 7/10.** Stamps, strikethrough, SpongeBob note, "End of the list". Raftar, Sysid, Tricycle, ARGUS are plain.
All axes are at 7 or above, so no Major is raised by score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met in the views I saw (flat paper tone, hard shadow, no gloss).
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22. The file also holds the designer's declined-items list; nothing there needs a reply from me beyond finding 1 to 4 below.

## Findings, ranked
1. **Major. Aerobraking states none of its outcomes** (fuel, time, training time versus baseline). "Against traditional methods" is a heading, a picture and a caption. Screen-reader or blocked-image users get no verdict. Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did** (Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS, Tethered). Hasselhoff links a repo under `scott-wade/`. Owner: per project, "solo or team of N; my part was X".
3. **Major. No current status.** Home and About stop at 2025; today is December 2026. `STATUS` in build/build.py is empty. Owner: one line.
4. **Major. Snake (the named CMU research) and ARGUS are the thinnest pages**, with generic alt text ("image 1 of 3", "project image"). Owner: one line per picture and a result or honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 URLs). If the old site closes, figures and the Resume button break. Owner: the original files; then the designer self-hosts and adds `width`/`height` (web.dev CLS guidance, cited in the prior critique).
6. **Major. One contact route** (LinkedIn). Owner's call; I accept the designer's reasoning about not publishing an email unless supplied, but a contact form or a GitHub issues link is a non-email option worth considering.
7. **Minor. Dead space on Snake and ARGUS** (tablet, desktop). The designer's reason (footer pinned to the viewport bottom) is sound for taller content; the blank area is a symptom of thin content and goes away with 4. Left open only as a symptom.
8. **Minor. Phone rows 04 and 06 to 09 have no stamp**, so the list reads uneven. Fills in once owner supplies results; do not invent stamps.
9. **Minor. Tricycle names load cases two ways** ("fatigue" and "static"). Owner: which one was run.
10. **Minor. Sysid equations and fit exist only as pictures**, with name-only alt text. Owner: equations as text and how the fit was checked.
11. **Nit. Sitemap lastmod**: designer's fingerprint approach is sound; I withdraw this from earlier critiques.

## Good and must not regress
- Lede naming where to start; struck "three weeks"; Resume as the single primary button.
- "Landed at 0.38 m/s" stamp and the 5.6 s, 2.5 cm landing box.
- "Agent's final error, training" label in the aerobraking fact box.
- Raftar order: result, team, "My part", pictures.
- Orbit, landing and tether drawings with "not to scale" captions.
- Hasselhoff's 99-second stamp, round/design lists and the "not yet tested in a large body of water" line.
- Previous/Next with a one-line summary of each neighbour; "End of the list".
- Desktop sidebar column aligned with the row tag column.
- Reflow at 320px.

## Verdict
No regression and no new designer-actionable defect of weight. AI-tell is 2 and the four axes sit at 7. Layout work is exhausted; scores move only when the owner supplies outcomes, roles, status, Snake and ARGUS content, and the original media. One message to the owner asking for those is the highest-value next step. This cycle's research was blocked, so nothing here rests on fresh external sources.

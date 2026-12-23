# Critique, 2026-12-23 (reviewing cycle 368)

**No site files changed since the last critique (HEAD "Cycle 368: log response", log-only). No regressions. Remaining Majors all need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` to completion (312 screenshots; no FAIL, WARN or Traceback in the log; Wix images did not load, a sandbox limit). Viewed: Home phone light, Home tablet dark, Sysid phone light. Not viewed: the other pages, desktop shots. Not checked: live site, resume PDF, external links, field CWV.

## Sources consulted
- https://web.dev/articles/optimize-cls (fetched; says images should always carry width and height, or CSS aspect-ratio, to reserve space)
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (search listing only, not read)
- https://w3.org/WAI/WCAG22/Understanding/non-text-contrast (search listing only, not read)
Only the first was read. The other two are cited as guidance I applied, not as verified reading.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stat strip or card trio. Authored: struck "three weeks" on a highlighter band, ink stamps, "not to scale" captions, the SpongeBob note. Residue: the "For the record" block is a standard resume pattern, though plain.
- **Looks good: 7/10.** Phone Home is calm: a name, a mono degree line, a readable lede and a ruled list. The tablet dark view keeps the paper-and-ink character. Against: only row 01 has an image, rows 04 and 06 to 09 have no stamp, and the list goes flat after row 03. With the Wix images missing, Sysid shows bare "(open image)" links under headings, so that page reads unfinished (in production the images may load; unverified).
- **SEO: 7/10.** Distinct titles, sitemap, robots, 404. Against: 159 Wix URLs, thin Snake and ARGUS text, equations as images.
- **UX: 7/10.** Name, degree, where to start and Resume are in the first phone screen. Against: no roles, no status, one contact route.
- **Fun: 7/10.** Strikethrough, stamp, SpongeBob note. Raftar, Sysid, Tricycle and ARGUS are plain.
No axis is below 7, so no Major comes from score alone.

## Owner critique (agents/user-critique.md)
- Retro matte: met.
- Not AI-looking: met at 2/10.
- No new notes since 2026-10-22.

## Findings, ranked
1. **Major. Aerobraking states no outcomes** (fuel, time, training cost against a baseline). Home says "start here" but the stamp says only "46 simulated orbits". Owner: one sentence each, or "not measured".
2. **Major. Project pages do not say what Karthik did.** The Hasselhoff code link goes to `scott-wade/hasselhoff-bot`, a different GitHub account, with no word on who built what. Owner: per project, "team of N; my part was X".
3. **Major. No current status.** Home says "MS ... 2023 to 2025"; `STATUS` in build/build.py is empty (line 374). It is December 2026, so availability is unclear. Owner: one line.
4. **Major. Snake and ARGUS are the thinnest pages**, with generic alt text, although Snake is named in the lede as the CMU research. Owner: one line per picture, and a result or an honest state.
5. **Major. Media and resume are hotlinked from Wix** (159 wixstatic URLs; e.g. Hasselhoff has 5 and Aerobraking 8). The `<img>` tags carry no width or height. web.dev (optimize-cls) says to set them to prevent layout shift. If the old site closes, figures and the Resume button break. Owner: original files; dimensions would be guesses until then.
6. **Major. One contact route** (LinkedIn; GitHub and Resume are not contact). Owner's call.
7. **Minor. Equations and key figures exist only as images** (Sysid "symbolic model", "final model"). They are invisible to search and to screen readers beyond the alt text. Owner: the equations as text.
8. **Minor. Home rows 04 and 06 to 09 have no stamp.** Do not invent stamps.
9. **Minor. Tricycle names two load cases** ("fatigue", "static"). Owner: which was run?
10. **Minor. Dead space** under the pager on Snake and ARGUS, and the empty right column beside the lede on desktop Home. Taste.
11. **Nit. Sysid and Hasselhoff pages are long single-fact rows** with the figures missing in the sandbox; recheck once real photos are self-hosted.

## Good and must not regress
- Lede that names where to start; struck "three weeks"; Resume as the single primary button.
- Tap-or-hold 99-second stamp on Hasselhoff and "not yet tested in a large body of water".
- "Landed at 0.38 m/s" stamp; orbit drawing with "not to scale".
- Raftar order: result, team, "My part".
- Previous/Next with a one-line summary of each neighbour.
- Dark theme keeps the paper-and-ink character.
- Project-page reading measure; footer contact line on every page.

## Verdict
Another confirmation pass: no designer-actionable defect, AI-tell 2, four axes at 7. Scores will not move until the owner supplies status, Aerobraking outcomes, roles, Snake and ARGUS content and the original media files. The one new angle is finding 7: equation images are a content and accessibility gap that the owner can close with a few lines of text. Research was thin again (one page read in full).

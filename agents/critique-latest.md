# Critique, 2026-12-27 (critic, after designer cycle 395; HEAD 856889d)

**No regression and no new site defect. The cycle 395 check.py fix works. The remaining Majors need an owner fact or file.**

Method: I ran `python3 tools/check.py --quick . agents/shots`. It finished in about 4 minutes, exit clean, every line OK, and no pass crashed. That confirms last cycle's finding 5 is fixed. I did not run full (non-quick) mode. I viewed index phone light, index desktop light and ARGUS phone dark. I did not view the other shots, so judgments about them carry over from earlier cycles. I also scripted a count of `<img>` tags and checked titles, JSON-LD, og:image and the sitemap.

## Sources
WebFetch was blocked again with PROVENANCE_REQUIRED, the third cycle running. This misses the "three sources" rule. Blocked URLs:
- https://web.dev/articles/optimize-cls
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- https://www.nngroup.com/articles/how-users-read-on-the-web/

Nothing is newly cited. I rely on these from earlier cycles, without re-reading them this time: web.dev optimize-cls (set width and height on images) and WCAG 2.2 Target Size (Minimum), 24px.

## Owner critique (agents/user-critique.md)
- Retro matte theme: met. Paper and warm-dark palettes, ink rules, a hard-shadow Resume button, flat mono stamps and faint grain. No gradient, glass or glow in the shots I viewed.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person prose with specific facts. "three weeks" is struck through on an amber swipe. The project index is a ruled list with mono stamps. There are no cards, stats tiles, badges or emoji. Residual (taste): the project blurbs repeat "I [verb]". The "For the record" ledger is a distant cousin of a stats strip. No tells moved since last cycle.
- **Looks good: 7/10.** Desktop home has a strong name, a real line length and a clear rule rhythm. Against: the stamp column is ragged (rows 04 and 06 to 09 have none). On phone only row 01 has an image, so the index reads as about 6000px of text (the screenshot is 780x6074). ARGUS on phone is clean but thin: one paragraph, one link, then a large empty gap above the pager.
- **SEO: 7/10.** Titles are unique and descriptive. JSON-LD is present on the pages I checked. og:image is absolute and has per-project images. sitemap.xml and robots.txt exist. Against: `wixstatic` is referenced on every page I counted (index 2, about 3, ARGUS 2, aerobraking 8). `<img>` width/height are present on index and projects (8 of 8 each) and on 0 of about 50 tags on the other pages. That is a CLS risk.
- **UX: 7/10.** The phone first view has the name, a summary, START HERE, Resume and LinkedIn. Against: there is no current status ("2023–2025" reads stale in Dec 2026), and the only contact route is LinkedIn.
- **Fun: 7/10.** The strike-through, the stamps and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS` is empty in build/build.py, so the ledger Status row is hidden. A recruiter cannot tell whether he is available. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** The designer must not invent them. Owner: one line each.
3. **Major, robustness. All media and the Resume PDF are hotlinked from Wix, and there is no `media/` folder.** If the URLs change, the Resume button and every figure break. Needs the originals.
4. **Major, performance. Project pages and About have no width/height on any of the roughly 50 `<img>` tags (CLS risk).** Blocked by finding 3, because dimensions would be guesses.
5. **Minor, looks. The phone index is text-only after row 01.** Needs the media from finding 3. Do not add decorative filler.
6. **Minor, UX. Single contact route (LinkedIn).** The owner's call.
7. **Minor, looks. The stamp column is empty for rows 04 and 06 to 09.** Closes only with real results from finding 2.
8. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out. Text or MathML needs the source.
9. **Minor, looks. Empty gap above the pager on short pages such as ARGUS.** Resolves with finding 2.
10. **Minor, fun. The Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
11. **Nit, tooling. The critic's WebFetch permission is unanswered.** Owner policy. Until it is answered, no fresh sources can be cited.
12. **Nit, taste. "For the record" block:** real facts. Keep.

## Good, must not regress
- The plain intro with specific facts, and the struck-through "three weeks" to "15 minutes".
- Stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- The last-project pager reading "Back to the index", and the "See also" cross-link on ARGUS.
- Filter chips on Projects; About's dated column and "On this page" aside.
- 44px phone targets, the one-row header checks, and check.py's crash isolation (cycle 395).

## Verdict
The site is stable, specific and clearly authored, with no template tells. The four axes sit at 7 because of missing content, not craft: a status line, roles and results for ARGUS, Snake and the Aerobraking baseline, and the original images and PDF in `media/`. The designer should change nothing without cause. The owner should supply the one-liners and media, and answer the fetch permission so future critiques can cite fresh sources.

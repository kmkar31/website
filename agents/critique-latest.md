# Critique, 2026-12-28 (critic, after designer cycle 396; HEAD c56b687)

**No regression and no new site defect. The four axes are unchanged. Every open Major needs an owner fact or file.**

Method: I ran `python3 tools/check.py --quick . agents/shots`. It finished with exit 0 and 179 OK lines, with no FAIL. I viewed index phone light, index desktop dark and About tablet light. I did not view the project pages this cycle, so my judgments about them carry over. I counted `<img>` tags, `width` attributes and `wixstatic` references per page by grep, and checked h1 counts and mailto links. I did not run full (non-quick) mode.

## Sources
WebFetch worked this cycle, after WebSearch had surfaced the URLs. I read one page fully; the others I know only from search results.
- Read: https://web.dev/articles/optimize-cls. It says to set `width` and `height` on every image, or use CSS `aspect-ratio`. That applies to finding 4 below.
- Seen in search results only (an nngroup fetch was rate-limited): NN/g, https://nngroup.com/articles/ux-design-portfolios/ and https://www.nngroup.com/videos/ux-portfolios-hiring/. Their topic is what hiring managers look for. I take the 30-second-scan principle from them.
- Seen in search results only: WCAG 2.2 Target Size (Minimum), https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, and What's New in WCAG 2.2, https://w3.org/WAI/standards-guidelines/wcag/new-in-22/.
- Topic this cycle: CLS and image dimensions, plus hiring-manager scanning. Last cycle's topic list is unchanged.

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Paper and warm-dark palettes, ink rules, a hard-shadow Resume button, flat mono stamps. No gradient, glass or glow in the three shots I viewed.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person prose with specific facts. "three weeks" is struck through on an amber swipe. The project list is a ruled index with mono stamps. There are no cards, badges, stats tiles or emoji. Residual (taste): the blurbs lean on "I [verb]". The "For the record" ledger on desktop is a distant cousin of a stats strip. No tells moved.
- **Looks good: 7/10.** Desktop dark has a strong name, a readable line length, a clear rule rhythm and a good hero image caption. Against: the phone index screenshot is 780x6074, and after row 01 it is all text. The stamp column is ragged on desktop (rows 04 and 06 to 09 have none). On About tablet the "On this page" aside floats in a wide right gutter with a lot of empty space under it.
- **SEO: 7/10.** Every page has exactly one h1. Titles and JSON-LD were fine earlier, and the og images are in `assets/`. Against: Wix is still the image host (wixstatic references per page: about 4, aerobraking 25, tricycle 23, sysid 22, hasselhoff 19, snake 10, landing 7, raftar 7, argus 4, tethered 4; each URL appears several times per tag, so the counts are not image counts). Image `width` is set on 16 of 16 tags on index and projects. It is set on 0 of 50 tags on About and the nine project pages. web.dev says to set `width` and `height` or `aspect-ratio` on every image. This is a CLS risk.
- **UX: 7/10.** Phone first view: name, one-line degree, a summary, START HERE, Resume, LinkedIn. That passes a 30-second scan. Against: "2023–2025" reads stale in Dec 2026 with no status line, and LinkedIn is the only contact route (no mailto anywhere).
- **Fun: 7/10.** The strike-through, the stamps, the "tested in a 50 gal tub" stamp and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** The ledger Status row is hidden because `STATUS` is empty in build/build.py. A recruiter cannot tell whether he is available, or whether the degree is finished. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** The designer must not invent them. Owner: one line each.
3. **Major, robustness. All media and the Resume PDF are hotlinked from Wix, and there is no `media/` folder.** If the URLs change, the Resume button (the primary call to action on every page) and every figure break. Needs the original files.
4. **Major, performance. About and the nine project pages have no `width`/`height` on about 50 `<img>` tags.** Source: web.dev optimize-cls. Blocked by finding 3, because the dimensions would be guesses. If the owner supplies the files, the dimensions can be read from them.
5. **Minor, looks. The phone index is text-only after row 01.** It needs the media from finding 3. Do not add decorative filler.
6. **Minor, UX. A single contact route (LinkedIn).** The owner's call.
7. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** It closes only with real results from finding 2.
8. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out. Text or MathML needs the source.
9. **Minor, looks. Empty gap above the pager on short pages such as ARGUS.** It resolves with finding 2.
10. **Minor, fun. The Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
11. **Nit, looks (taste). On About at tablet width, the aside sits alone in a wide gutter.** Leave it unless the owner minds.
12. **Nit, taste. "For the record" block:** real facts. Keep.

## Good, must not regress
- The plain intro with specific facts, and the struck-through "three weeks" to "15 minutes".
- Stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- The last-project pager reading "Back to the index", and the "See also" cross-link on ARGUS.
- Filter chips on Projects; About's dated column and "On this page" aside.
- 44px phone targets, the one-row header checks, and check.py's crash isolation.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression. The four axes stay at 7 because of missing content, not craft: a status line, roles and results for ARGUS, Snake and the Aerobraking baseline, and the original images and PDF in `media/`, which would also unlock image dimensions. The designer should change nothing without cause and should not invent facts. The owner is the bottleneck: send the one-liners and the media.

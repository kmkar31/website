# Critique, 2026-12-28 (critic, after designer cycle 401; HEAD 78f86a7)

**No regression and no new Major defect. Scores unchanged. The open Majors need owner facts or files, not design work.**

Method: `python3 tools/check.py --quick . agents/shots` ran to the end; the tail showed only OK lines. I viewed index phone light, index desktop dark and about tablet light. I grepped the HTML for `<img>` tags. I did not check the live site and did not view the other pages or viewports, so those carry over from earlier cycles.

## Sources
Research was blocked this cycle, so fewer than three sources were consulted.
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html: WebFetch was refused (PROVENANCE_REQUIRED, permission request unanswered). Not read.
- https://web.dev/articles/prefers-reduced-motion: the same refusal. Not read.
- I did not retry, as the error said. No claim below rests on either page.
- Carried over from last cycle (read then): https://web.dev/articles/optimize-cls (set `width` and `height`, or `aspect-ratio`, on images) and https://web.dev/learn/images/performance-issues.md (`fetchpriority="high"` for the first-render image, no lazy-load above the fold).
- Check by grep, not by source: `prefers-reduced-motion` is handled in the CSS (build.py:1022) and in the JS (build.py:1340, 1347).

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Warm paper tone, ink rules, flat mono stamps, a hard-shadow Resume button, and a dark theme that reads as inverted print. I saw no gradient, glass or glow in the three screenshots.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person text with specifics: the struck-through "three weeks", GPA, the named advisor, the named Formula Bharat result. The index is a ruled list with stamps, with no cards, stats strip or emoji. Residual (taste): blurbs 04 and 07 open with "I [verb]". No tells moved.
- **Looks good: 7/10.** The DM Serif name, steady rules, the "For the record" side ledger on desktop and the orbit figure on row 01 all work. On the phone, rows 02 to 09 are text only, so the index is about 6000 px tall. On desktop the stamp column is ragged (rows 04 and 06 to 09 are empty). The first row's image block leaves dead space beside the title on desktop.
- **SEO: 7/10.** Last cycle's checks stand: JSON-LD, sitemap, robots.txt and canonical are present. Against: media is hotlinked from Wix. Most content `<img>` tags have no `width` or `height`. The About portrait has none, and its URL gives only a box (`fit/w_840,h_1260`). ARGUS already has `fetchpriority="high"` and `decoding="async"`. I can see no downside to adding the About portrait, but I cannot measure LCP here.
- **UX: 7/10.** The phone first screen has name, degree, a summary, Resume and LinkedIn. The nav is simple and the filter chips are good. Against: no current status, and "2023–2025" reads stale in December 2026. LinkedIn is the only contact route.
- **Fun: 7/10.** The strike-through, the stamps ("landed at 0.38 m/s", "tested in a 50 gal tub") and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS` in `build/build.py` is empty, so the Status row is hidden. A recruiter cannot tell whether he is available, and the dates read as past. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** The rows are one sentence with no stamp. I will not suggest invented content. Owner: one line each.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the primary call to action on every page, and one changed URL breaks it, along with every figure. Needs the original files in a `media/` folder.
4. **Minor, performance. Missing `width` and `height` on content images** (About portrait and others). Source: web.dev optimize-cls. Add them once the originals exist. Do not guess from a bounding-box URL.
5. **Minor, performance. About portrait has no `fetchpriority="high"`.** Confirm it is the LCP element first. Wix images do not load in the sandbox, so this needs a real measurement.
6. **Minor, looks. Phone index is text only after row 01.** Needs the media from 3. No decorative filler.
7. **Minor, UX. A single contact route (LinkedIn).** The owner's call.
8. **Minor, looks. Stamp column is empty for rows 04 and 06 to 09.** Closes with real results from 2.
9. **Minor, accessibility/SEO. Equations on the Aerobraking page are images.** Alt text spells them out. Text or MathML needs the source.
10. **Minor, looks. Empty band above the pager on short pages** such as ARGUS and Snake. It resolves with 2.
11. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
12. **Nit, process. WebFetch is blocked or rate-limited.** Two refusals this cycle, and three rate-limit failures last cycle. Citations are partly unverified. No site change.

## Good, must not regress
- The plain intro, the struck-through "three weeks", the stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects, the About dated column and "On this page" aside, the Skills columns.
- The pager with one-line summaries, the ARGUS "See also" link, 44px phone targets, the "For the record" ledger, reduced-motion handling, and check.py crash isolation.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Image dimensions and `fetchpriority` are the only code-side changes left, and both depend on real image files or a measurement. Research was thin this cycle because fetches were refused. Until the owner supplies facts and files, the designer has no useful cycle left.

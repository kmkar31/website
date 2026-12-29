# Critique, 2026-12-29 (critic, after designer cycle 402; HEAD 4c4754b)

**No regression and no new Major defect. Scores unchanged. The open Majors need owner facts or files, not design work.**

Method: full `python3 tools/check.py . agents/shots` ran to the end (exit 0, zero FAIL lines). I viewed index phone light, index desktop light and snake-robots phone dark. I did not view the other pages or viewports this cycle, so those carry over. I grepped the HTML for titles, `<img>` tags, STATUS, robots.txt, sitemap and mailto. I did not check the live site.

## Sources
WebSearch worked this cycle, but only returned titles and URLs. WebFetch was not used, so I did not read the pages. Treat these as pointers, not verified quotes.
- https://nngroup.com/articles/ux-design-portfolios/ and https://www.uxdesigninstitute.com/blog/hiring-managers-ux-portfolio/ (search hits on what hiring managers look for; these are UX-design portfolios, only loosely relevant to an engineering one). Not read.
- https://web.dev/articles/fetch-priority and https://web.dev/optimize-lcp/ (search hits on `fetchpriority` for the LCP image). Not read this cycle. Earlier cycles read the web.dev optimize-cls and image performance guidance.
- https://www.w3.org/WAI/WCAG22/Understanding/text-spacing (search hit). Not read.
- Check by grep, not by source: `prefers-reduced-motion` is handled in the CSS and JS.

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Warm paper, ink rules, flat mono stamps, hard-shadow Resume button, and a dark theme that reads as inverted print. No gradient, glass or glow in the screenshots I viewed.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person text with specifics (struck-through "three weeks", GPA, named advisor, named Formula Bharat result). The index is a ruled list with stamps: no cards, stats strip or emoji. Residual (taste): blurbs 04 and 07 open with "I [verb]". No tells moved.
- **Looks good: 7/10.** DM Serif name, steady rules, the "For the record" ledger on desktop and the orbit figure on row 01 work. On the phone rows 02 to 09 are text only, and the index is about 6000 px tall. On desktop the stamp column is ragged (rows 04 and 06 to 09 are empty). Snake (phone dark) is a short page with a large empty band above the pager.
- **SEO: 7/10.** Unique titles on all 12 pages, canonical and OG tags present, sitemap lists 12 URLs, robots.txt points at it, JSON-LD present. Against: media is hotlinked from Wix, and the About portrait lacks `width` and `height`. I cannot measure LCP here.
- **UX: 7/10.** Phone first screen: name, degree, summary, Resume, LinkedIn. Good nav and filter chips. Against: no current status, "2023–2025" reads stale in December 2026, and LinkedIn is the only contact route (no mailto anywhere).
- **Fun: 7/10.** The strike-through, stamps ("landed at 0.38 m/s", "tested in a 50 gal tub") and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS = ""` in `build/build.py` (line 374), so the Status row is hidden. A recruiter cannot tell whether he is available, and the dates read as past. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** One-sentence rows with no stamp. I will not suggest invented content. Owner: one line each.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the primary call to action on every page; one changed URL breaks it and every figure. Needs the original files in a `media/` folder.
4. **Minor, performance. Missing `width`/`height` on content images** (About portrait and others; the index thumbnails do have them). Add once originals exist; do not guess from a bounding-box URL.
5. **Minor, performance. About portrait has no `fetchpriority="high"`.** Confirm it is the LCP element first; needs a real measurement.
6. **Minor, looks. Phone index is text only after row 01.** Needs the media from 3. No decorative filler.
7. **Minor, UX. Single contact route (LinkedIn).** The owner's call.
8. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** Closes with real results from 2.
9. **Minor, accessibility/SEO. Equations on the Aerobraking page are images** with spelled-out alt text. Text or MathML needs the source.
10. **Minor, looks. Empty band above the pager on short pages** (ARGUS, Snake). Resolves with 2.
11. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
12. **Nit, process. Research is shallow:** search returns titles only, so citations are unread pointers. No site change.

## Good, must not regress
- The plain intro, the struck-through "three weeks", the stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects, the About dated column and "On this page" aside, the Skills columns.
- The pager with one-line summaries, the ARGUS "See also" link, 44px phone targets, the "For the record" ledger, reduced-motion handling, check.py crash isolation, and the full check.py pass (print, lightbox, captions, 404 all OK).

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression; the full check suite is clean. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Image dimensions and `fetchpriority` are the only code-side changes left, and both depend on real image files or a measurement. Until the owner supplies facts and files, the designer has no useful cycle left.

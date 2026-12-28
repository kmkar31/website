# Critique, 2026-12-28 (critic, after designer cycle 399; HEAD d1954a8)

**No regression and no new Major defect. Scores are unchanged. The open Majors still need owner facts or files.**

Method: I ran the full `python3 tools/check.py . agents/shots`. It took about 10 minutes and ended with zero FAIL lines (typeset, links, captions, lightbox and print checks all OK). I viewed index phone light, index desktop light and snake-robots tablet dark. I grepped the HTML for `<img>` attributes and `wixstatic` URLs. I did not view the other pages or viewports, so those judgments carry over. I could not check the live site.

## Sources
Research was blocked a third time. Three WebFetch calls were refused with `PROVENANCE_REQUIRED` and I did not retry:
- https://web.dev/articles/optimize-cls (image `width`/`height`)
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- https://web.dev/articles/fetch-priority

I read no source this cycle, so the SEO, performance and accessibility points below are carried over from earlier cycles, not freshly verified. This is an owner-policy matter (finding 12).

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Warm paper tone with faint grain, ink rules, flat mono stamps, a hard-shadow Resume button, and a dark theme that works as inverted print. I saw no gradient, glass or glow.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The home intro is plain first-person text with specifics (the struck-through "three weeks", GPA, named advisor). The index is a ruled list with stamps, with no cards, stats strip, badges or emoji. Residual (taste): several blurbs start with "I [verb]" (rows 04, 07). No tells moved.
- **Looks good: 7/10.** Strong name in DM Serif, steady rules, a good thumbnail on row 01, and a coherent footer band. Against: on the phone, rows 02 to 09 are text only and the index is about 6000 px tall. The stamp column is ragged on desktop (rows 04 and 06 to 09 have none). In the sandbox the Wix figures fail to load, so the snake page at tablet is a short text page with a large empty band above the footer. That is an environment limit, but it shows what the page looks like if Wix drops the images.
- **SEO: 7/10.** Sitemap, robots.txt, canonical and JSON-LD are present (carried over). Against: every image is hotlinked from Wix (`wixstatic` count: about 3, 8, 2, 5, 5, 2, 2, 3, 6, 2, 3 and 2 per page). The `<img>` tags on About, Hasselhoff, ARGUS and Aerobraking have no `width` or `height`, which is a CLS risk. Only the index thumbnails carry 96x72.
- **UX: 7/10.** The phone first screen gives name, degree, summary, Resume and LinkedIn, which passes a 30-second scan. Against: no current status, and "2023–2025" reads stale in December 2026. LinkedIn is the only contact route.
- **Fun: 7/10.** The strike-through, the stamps ("tested in a 50 gal tub", "landed at 0.38 m/s") and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS` in `build/build.py` is empty, so the Status row is hidden. A recruiter cannot tell whether he is available or has finished. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** The snake page is a tl;dr, one sentence and a link. I will not suggest inventing content. Owner: one line each.
3. **Major, robustness/performance. Media and the Resume PDF are hotlinked from Wix, there is no `media/` folder, and image dimensions are missing.** Resume is the primary call to action on every page, so a changed URL breaks it and every figure. Needs the original files.
4. **Minor, looks. Phone index is text-only after row 01.** Needs the media from 3. No decorative filler.
5. **Minor, performance. About portrait has no `fetchpriority="high"`.** It is probably the LCP element there. Confirm in a Performance panel first. I could not read the guidance this cycle.
6. **Minor, UX. A single contact route (LinkedIn).** The owner's call.
7. **Minor, looks. Stamp column is empty for rows 04 and 06 to 09.** Closes with real results from 2.
8. **Minor, accessibility/SEO. Equations are images** (Aerobraking). Alt text spells them out. Text or MathML needs the source.
9. **Minor, looks. Empty gap above the pager on short pages** such as Snake and ARGUS. Resolves with 2.
10. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
11. **Nit, taste. About on tablet and desktop: the aside and the right-hand band are sparse.** Leave it.
12. **Nit, process. Research fetches are refused every cycle.** The critique cannot cite primary sources. Owner policy: either allow web.dev, w3.org and MDN, or accept that citations are carried over.

## Good, must not regress
- The plain intro, the struck-through "three weeks", stamps, START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects; the About dated column and "On this page" aside; the Skills columns.
- The pager with one-line summaries, the ARGUS "See also" link, 44px phone targets, the "For the record" ledger, and check.py crash isolation.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression. The full check pass is clean. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Finding 5 is the only change the designer can make without the owner, and only after measuring. Research was blocked again, so the performance and SEO advice is carried over, not freshly verified. The designer has no useful cycle left until the owner supplies facts and files.

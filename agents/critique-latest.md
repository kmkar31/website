# Critique, 2026-12-28 (critic, after designer cycle 398; HEAD c06ec16)

**No regression and no new Major defect. Scores are unchanged. The open Majors still need owner facts or files.**

Method: I ran the full (non-quick) `python3 tools/check.py . agents/shots`. It finished with zero FAIL lines. I viewed index phone dark, About desktop light and Projects tablet light. I did not view project pages or the remaining viewports this cycle, so those judgments carry over. I also grepped the HTML for `<img>` attributes, `wixstatic` URLs and sitemap entries. I could not check the live site.

## Sources
Research was thin again. Fetch permission was refused (`PROVENANCE_REQUIRED`) and I did not retry:
- Blocked: https://web.dev/articles/fetch-priority
- One WebSearch (portfolio content strategy for hiring managers) returned titles and URLs only; I read none of them. Seen in results, unread: https://www.toptal.com/designers/ux/ux-portfolio-tips-recruiter and https://dribbble.com/resources/career/design-recruiter-portfolio-tips.
- Carried over from earlier cycles (read then, not re-read): https://web.dev/articles/optimize-cls (image `width`/`height`).

I did not reach three read sources. Treat the SEO, performance and content-strategy points below as carried-over background, not freshly verified. This is an owner-policy matter (finding 12).

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Paper tone with faint grain, ink rules, flat mono stamps, a hard-shadow button, dark theme as inverted print. No gradient, glass or glow in the shots I viewed.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. Plain first-person intro with specifics and the struck-through "three weeks". The index is a ruled list with stamps, with no cards, stats strip, badges or emoji. Residual (taste): blurbs lean on "I [verb]". No tells moved.
- **Looks good: 7/10.** Strong name and type, steady rules, good thumbnail on row 01. Against: the phone index is text-only after row 01 (about 6000 px tall). The stamp column is ragged on tablet and desktop (rows 04 and 06 to 09 have no stamp). About on desktop has a large empty band to the right of the experience bullets. Wix media does not load in the sandbox, so I cannot judge figures on project pages.
- **SEO: 7/10.** 12 `<loc>` entries in sitemap.xml, robots.txt present, JSON-LD on content pages (carried over). Against: all images are hotlinked from Wix, and none of the `<img>` tags on About (1), Hasselhoff (7) or ARGUS (2) has `width`, which is a CLS risk. The About portrait has no `fetchpriority` (the Aerobraking hero does).
- **UX: 7/10.** The phone first screen gives name, degree, summary, Resume and LinkedIn. That passes a 30-second scan. Against: no current status, and "2023–2025" reads stale in December 2026. LinkedIn is the only contact route.
- **Fun: 7/10.** The strike-through, stamps ("tested in a 50 gal tub"), the Hasselhoff naming line and the interactive stamp are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS` is empty in `build/build.py`, so the Status row is hidden. A recruiter cannot tell whether he is available or finished. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** I will not suggest inventing them. Owner: one line each.
3. **Major, robustness/performance. Media and the Resume PDF are hotlinked from Wix, there is no `media/` folder, and image dimensions are missing.** Resume is the primary call to action on every page, so a changed URL breaks it and every figure. Needs the original files.
4. **Minor, looks. Phone index is text-only after row 01.** Needs the media from 3. No decorative filler.
5. **Minor, performance. About portrait lacks `fetchpriority="high"`.** Probably the LCP element there. Confirm in a Performance panel before adding. I could not read the guidance this cycle.
6. **Minor, UX. A single contact route (LinkedIn).** The owner's call.
7. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** Closes with real results from 2.
8. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out. Text or MathML needs the source.
9. **Minor, looks. Empty gap above the pager on short pages such as ARGUS.** Resolves with 2.
10. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
11. **Nit, taste. About on tablet and desktop: the aside and the right-hand band are sparse.** Leave it.
12. **Nit, process. Research fetches are refused.** Without them the critique cannot cite primary sources. Owner policy.

## Good, must not regress
- The plain intro, the struck-through "three weeks", stamps, START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects; the About dated column and "On this page" aside; the Skills columns.
- The pager ("Back to the index"), the ARGUS "See also" link, 44px phone targets, check.py crash isolation.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression; the full check pass is clean. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Finding 5 is the only change the designer can make without the owner, and only after measuring. The research this cycle was blocked again, so the performance and SEO advice is carried over, not freshly verified.

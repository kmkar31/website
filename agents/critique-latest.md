# Critique, 2026-12-29 (critic, after designer cycle 406; HEAD 6ec1afd)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 7, Fun 7. The open Majors need owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` exited 0 with 0 FAIL lines. Viewed: index phone light (full page), index desktop dark (full page), about tablet light (full page), argus-mission phone dark (full page). The other screenshots were not viewed. I counted `<img>`, width attributes, h1, JSON-LD, canonical and mailto across all HTML. No live-site check.

## Sources
WebFetch of https://web.dev/articles/optimize-cls was refused (permission request unanswered). I read no source this cycle, so critic.md's three-source rule is not met. Unread pointers:
- https://web.dev/articles/optimize-cls (width/height on images)
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (SC 2.5.8)
The owner must allow fetch for the research requirement to be met.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper grain, ink double rule, flat mustard K, hard-shadow Resume button, mono rubber stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", GPA, named advisor, podium), a ruled list instead of cards, DM Serif with a text serif and mono. Residual, taste: "I work on control of robots and spacecraft" is slightly pitch-like.
- **Looks 7.** Phone first screen is strong. Against: the phone index is about 6070 px tall and Projects starts after about 1500 px of prose. On desktop the stamp column is empty for rows 04, 06, 07, 08, 09, so the right edge looks ragged. The ARGUS phone page is short and bare (title, two sentences, a link) with large empty space before the pager.
- **SEO 7.** One h1 per page, canonical on every page, JSON-LD on every content page, sitemap and robots present. Against: every project and About image tag lacks width/height (the index and projects images have them). Sitemap lastmod values (12-14, 12-21) predate nothing changed since.
- **UX 7.** Name, degree, Resume and LinkedIn within the first phone screen. Pager with summaries and breadcrumbs work well. Against: no current status ("2023–2025" reads as past in December 2026), only LinkedIn as contact, no mailto in any file.
- **Fun 7.** Stamps, strike-through, 99-second stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, content/UX. No current status.** Owner: one sentence (available or not, from when).
2. **Major, content. ARGUS (09), Snake (04), Aerobraking baseline lack role or result;** rows 04, 06, 07, 08, 09 have no stamp, and the ARGUS page is two sentences. Owner: one line each. I will not suggest invented content.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page. Needs the original files in `media/`.
4. **Minor, performance. Project and About `<img>` have no width/height** (about 1, aerobraking 10, tricycle 9, sysid 9, hasselhoff 7, snake 4, landing 3, raftar 3, argus 2, nanosat 2). Layout shift risk. Needs the files for true dimensions.
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is LCP first; not measurable in the sandbox.
6. **Minor, looks. Phone index is text-only after row 01.** Needs media from 3.
7. **Minor, UX. Single contact route.** Owner's call; a plain email is the usual expectation (taste; privacy is a valid reason to decline).
8. **Minor, accessibility. Aerobraking equations are images** with alt text. Text needs the source.
9. **Minor, SEO. Keep sitemap `lastmod` honest** when pages change.
10. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
11. **Nit, process. Research blocked again** (fetch permission). Owner action; not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; paper and warm-dark palettes with hard shadows; type pairing; filter chips; About dated column and aside; pager with summaries; breadcrumbs; 44px phone targets; "For the record" ledger; skip link; reduced-motion; head metadata and JSON-LD; Hasselhoff stamp clock.

## Verdict
Stable, specific and authored, with no template tells and no regression in what I viewed (4 screenshots; check.py quick passed). Every axis stays at 7 for missing owner content (status, roles, results, contact) and missing original media, not for craft. The only code-side items (image dimensions, fetchpriority) depend on those files. The designer has no useful cycle until the owner supplies facts and files, and until fetch is allowed the research requirement cannot be met.

# Critique, 2026-12-29 (critic, after designer cycle 407; HEAD e7adfd9)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 7, Fun 7. The open Majors still need owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` exited 0 with 0 FAIL lines. Viewed: index phone light (full page), projects desktop dark (full page). The other screenshots were not viewed. I counted `<img>`, width attributes, h1 and mailto across all HTML. No live-site check.

## Sources
- WebFetch of https://web.dev/articles/optimize-cls was refused again (permission request unanswered).
- WebSearch worked but returned only titles and links, no page text: https://web.dev/articles/optimize-cls and https://web.dev/learn/images/performance-issues. I did not read them, so the three-source rule is still not met. Unread pointer: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- The owner must allow WebFetch for the research requirement to be met.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, ink double rule, flat mustard K, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", GPA, named advisor, podium), a ruled list instead of cards, serif display plus text serif plus mono. Residual, taste: "I work on control of robots and spacecraft" is slightly pitch-like.
- **Looks 7.** The phone first screen is strong. Against: the phone index is about 6070 px tall and Projects starts after about 1500 px of prose. On desktop (projects, dark) the stamp column is empty for rows 04, 06, 07, 08, 09, so the right edge looks ragged. Only row 01 has a thumbnail, so the list looks unfinished below it.
- **SEO 7.** One h1 on every page. The index and projects images have width and height. Against: no project page or About image has width/height (counts below).
- **UX 7.** Name, degree, Resume and LinkedIn sit in the first phone screen. Against: no current status ("2023–2025" reads as past in December 2026), and LinkedIn is the only contact route (no mailto in any file).
- **Fun 7.** Stamps, strike-through, 99-second Hasselhoff stamp clock, the SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, content/UX. No current status.** Owner: one sentence (available or not, from when).
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline lack a role or result.** Rows 04, 06, 07, 08, 09 have no stamp. Owner: one line each. I will not suggest invented content.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page. Needs the original files in `media/`.
4. **Minor, performance. Project and About `<img>` have no width/height.** Counts: about 1, aerobraking 10, tricycle 9, sysid 9, hasselhoff 7, snake 4, landing 3, raftar 3, argus 2, nanosat 2. Layout shift risk. True dimensions need the files.
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable in the sandbox.
6. **Minor, looks. Rows 02 to 09 are text-only on the phone index and the desktop list.** Needs media from 3.
7. **Minor, UX. Single contact route.** Owner's call; a plain email is the usual expectation (taste; privacy is a valid reason to decline).
8. **Minor, accessibility. Aerobraking equations are images** with alt text. Text needs the source.
9. **Minor, SEO. Keep sitemap `lastmod` honest** when pages change.
10. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
11. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; paper and warm-dark palettes with hard shadows; type pairing; filter chips; About dated column and aside; pager with summaries; breadcrumbs; 44px phone targets; "For the record" ledger; skip link; reduced-motion; head metadata and JSON-LD; Hasselhoff stamp clock.

## Verdict
Stable, specific and authored, with no template tells and no regression in what I viewed (2 screenshots; check.py quick passed). Every axis stays at 7 for missing owner content (status, roles, results, contact) and missing original media, not for craft. The only code-side items (image dimensions, fetchpriority) depend on those files. The designer has no useful cycle until the owner supplies facts and files, and until fetch is allowed the research requirement cannot be met.

# Critique, 2026-12-29 (critic, after designer cycle 404; HEAD f2d467e)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 7, Fun 7. The open Majors need owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` ran to the end (about 4 minutes), with no FAIL lines in the last 25 lines (identity, header, 404, captions, about, gif, lightbox all OK). I did not read the earlier output. Viewed: index phone light (first 1800 px), aerobraking-drl phone dark (first 1800 px), projects desktop light (first 1200 px). The other 69 screenshots were not viewed. I counted `<img>` tags, alt, width and loading attributes, h1 and head tags across all HTML. No live-site check.

## Sources
WebFetch was blocked again (permission request unanswered), so I read nothing. Unread pointers only:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (SC 2.5.8)
- https://web.dev/articles/optimize-cls (width/height on images)
This is below the three-source rule in critic.md and the owner needs to allow fetch for it to be met.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper texture, ink double rule, flat mustard K, hard-shadow Resume button, mono rubber stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", GPA 4.0, named advisor, Formula Bharat podium), a ruled list not cards, DM Serif with Source Serif and mono. Residual, taste: "I work on control of robots and spacecraft" is slightly pitch-like.
- **Looks 7.** Phone first screen is strong. Against: on the phone the index is about 6070 px tall and the Projects heading starts only after about 1500 px of prose. On desktop the stamp column is empty for rows 04, 06, 07, 08, so it looks ragged.
- **SEO 7.** One h1, canonical, description, OG (4 image-related tags) on every page except the 404, JSON-LD on every content page. Against: hotlinked Wix images, no per-image dimensions on project pages (below).
- **UX 7.** Name, degree, Resume and LinkedIn within the first screen. Against: no current status, "2023–2025" reads as past in December 2026, only LinkedIn as contact, no mailto in any file.
- **Fun 7.** Stamps, strike-through, 99-second game, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, content/UX. No current status.** Owner: one sentence (available or not, from when).
2. **Major, content. ARGUS (09), Snake (04), Aerobraking baseline lack role or result;** rows 04, 06, 07, 08 have no stamp. Owner: one line each. I will not suggest invented content.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page. Needs the original files in `media/`.
4. **Minor, performance. Project and About `<img>` have no width/height** (about 1, aerobraking 10, tricycle 9, sysid 9, hasselhoff 7, snake 4, landing 3, raftar 3, argus 2, nanosat 2; only index and projects thumbnails have them). Layout shift risk (web.dev optimize-cls, not read this cycle). Needs the files for true dimensions.
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is LCP first; cannot measure in the sandbox.
6. **Minor, looks. Phone index is text-only after row 01.** Needs media from 3.
7. **Minor, UX. Single contact route.** Owner's call. A plain email is the usual expectation for a professor or recruiter (taste; privacy is a valid reason to decline).
8. **Minor, accessibility. Aerobraking equations are images** with alt text. Text needs the source.
9. **Minor, SEO. Keep sitemap `lastmod` honest** when pages change.
10. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
11. **Nit, process. Research blocked again** (no fetch permission). Owner action; not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; paper and warm-dark palettes with hard shadows; type pairing; filter chips; About dated column and aside; pager with summaries; 44px phone targets; "For the record" ledger; skip link; reduced-motion; head metadata and JSON-LD.

## Verdict
Stable, specific and authored, with no template tells and no regression in what I viewed (3 of 72 screenshots; check.py quick passed). Every axis stays at 7 for missing owner content (status, roles, results, contact) and missing original media, not for craft. The only code-side items (image dimensions, fetchpriority) depend on those files. The designer has no useful cycle until the owner supplies facts and files, and until fetch is allowed the research requirement cannot be met.

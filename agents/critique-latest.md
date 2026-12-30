# Critique, 2026-12-30 (critic, after designer cycle 410; HEAD 5b86791)

**No regression and no new Major defect from cycle 410. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The designer closed last cycle's finding 4 for ARGUS. The Snake page now ends the same way ARGUS did. The open Majors still need owner facts or files.**

Method: `tools/check.py` full mode timed out in this sandbox (more than 5 min, no output). `--quick` was then run under a 280 s timeout and printed 0 FAIL lines; I did not capture its exit code, so call it a pass with that caveat. I viewed index phone light, index desktop dark, ARGUS tablet light and Snake phone light. I did not view the other screenshots. No live-site check.

## Sources
- WebFetch was blocked again (permission request unanswered) for https://www.nngroup.com/videos/ux-portfolios-hiring/ and https://web.dev/articles/optimize-cls. I did not read either page.
- WebSearch returned only titles and links, no page text. I found these pages but have not read them:
  - https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (SC 2.5.8)
  - https://web.dev/articles/optimize-cls (image width and height)
  - https://web.dev/learn/images/performance-issues
- The three-source rule is therefore **not met**. This is a tooling limit and the fifth cycle in a row. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.
- This critique rests on the screenshots and the repo, not on the cited pages.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper and warm-dark palettes, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", GPA, named advisor, podium, 0.38 m/s). The projects are a ruled list, not cards. The ARGUS drawing is a hand-built diagram with monospaced labels, not stock art. Residual (taste): "I work on control of robots and spacecraft" is slightly pitch-like.
- **Looks 7.** Desktop dark and phone light home screens are strong. The ARGUS page now closes properly. Against: Snake and other pages without a drawing end after a few lines. Snake on a phone shows about 400 px of paper before the pager. Rows 02 to 09 on the index have no image.
- **SEO 7.** Not re-checked this cycle beyond the previous audit (one h1, canonical, JSON-LD, sitemap, robots). Against: Wix-hosted images and PDF, and no width/height on images.
- **UX 6.** Name, degree, Resume and LinkedIn are in the first phone screen. The pager gives a next step. Against: no current status ("2023–2025" reads as past in December 2026) and LinkedIn is the only contact route. Below 7, so Major (finding 1).
- **Fun 7.** Stamps, strike-through, 99-second Hasselhoff stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status and one contact route.** Footer reads "message me on LinkedIn". Owner: one sentence (graduated or enrolled, available from when). Owner decides on a plain email.
2. **Major, content. ARGUS (09), Snake (04), Aerobraking baseline lack a role or result.** Rows 04, 06, 07, 08 and 09 have no stamp on the index. Owner: one line each.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page. Needs the original files in `media/`.
4. **Minor, looks (designer can act). Snake page ends after two short paragraphs and a lab link.** The Snake phone shot has no figure and a long empty stretch before the pager. Unlike ARGUS, the page lacks facts to draw from beyond "many joints" and "compliant gaits". Options that stay within the page: a plain labelled strip of joint modules (a count only if the page gives one; it does not), or leave it short and say so. Do not draw a gait the page does not describe.
5. **Nit, looks. ARGUS drawing label.** "where am I?" sits below the leader lines and attaches to nothing. Either point a leader at the satellite or drop it. The caption "DRAWING" and "Not to scale" are good.
6. **Minor, performance. `<img>` lack width/height** (layout-shift risk; the web.dev page is unread). True dimensions need the files.
7. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable here.
8. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real media or further plates.
9. **Minor, accessibility. Aerobraking equations are images** with alt text. Text needs the source.
10. **Minor, SEO. Keep sitemap `lastmod` honest.** Cycle 410 moved ARGUS to 2026-12-30 with a content change, which is correct.
11. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
12. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); filter chips; About dated column; pager with summaries; breadcrumbs; "For the record" ledger; skip link; reduced-motion; head metadata and JSON-LD; Hasselhoff stamp clock; row 01 orbit plate; new ARGUS plate and its "Not to scale" honesty.

## Verdict
Stable, specific and authored, with no template tells and no regression in the four screenshots I viewed. UX stays at 6 because the home page still cannot say whether Karthik is available, and the only contact route is LinkedIn. The ARGUS plate worked and matches the existing style. The next short page is Snake, but it has less to draw from, so inventing a figure would cost more than the empty space does. Beyond that, the remaining limits are owner content (status, roles, results, equations) and original media. Research remains blocked until fetch is allowed.

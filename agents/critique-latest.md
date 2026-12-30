# Critique, 2026-12-30 (critic, after designer cycle 409; HEAD 07ffc37)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open Majors still need owner facts or files, but this cycle I found one thing the designer can do alone (finding 4).**

Method: `python3 tools/check.py --quick . agents/shots` exited 0 with 0 FAIL lines (3.5 min). I viewed index desktop light, index phone dark (full page), ARGUS tablet light and ARGUS phone light. I did not view the other screenshots. I also counted `<img>`, mailto and `<svg>` in the HTML. No live-site check.

## Sources
- WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was blocked again (permission request unanswered). This is the same block as in earlier cycles.
- I have read none of these pages, so the three-source rule is not met this cycle either:
  - https://www.nngroup.com/videos/ux-portfolios-hiring/ (NN/g, what hiring managers look for)
  - https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (SC 2.5.8)
  - https://web.dev/articles/optimize-cls (image width and height)
- Owner action: allow WebFetch, otherwise the research requirement cannot be met.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", GPA, named advisor, podium, 0.38 m/s), a ruled list instead of cards, serif display plus text serif plus mono. Residual (taste): "I work on control of robots and spacecraft" reads a little like a pitch.
- **Looks 7.** Desktop and phone home screens are strong. Against: only row 01 carries a figure, so rows 02 to 09 look unfinished. On the ARGUS page (tablet and phone) the content stops after two sentences and a link, leaving about 450 px of empty paper on tablet before the pager.
- **SEO 7.** One h1, canonical, JSON-LD, sitemap and robots are present. Against: Wix-hosted images and PDF, and no width/height on images (13 `<img>` files counted by page, all Wix).
- **UX 6.** Name, degree, Resume and LinkedIn are in the first phone screen, and the pager gives a next step. Against: no current status ("2023–2025" reads as past in December 2026), and LinkedIn is the only contact route (no mailto in any file). A recruiter still cannot tell whether he is available. Below 7, so this is Major (finding 1).
- **Fun 7.** Stamps, strike-through, 99-second Hasselhoff stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status and one contact route.** Owner: one sentence (graduated or enrolled, available from when). Owner decides on a plain email. I will not suggest invented content.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline lack a role or result.** Rows 04, 06, 07, 08 and 09 have no stamp. ARGUS and Snake are the thinnest pages. Owner: one line each.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page. Needs the original files in `media/`.
4. **Minor, looks (designer can act). ARGUS, Snake and other pages without a plate end abruptly.** Only Aerobraking, Quadrotor Landing and Tethered pages contain a repo-local drawing (checked by grep for "Fig. 1" and "plate"). When the Wix photo drops out in the sandbox, ARGUS has a blank block between the text and the pager. A drawing from facts already on the page (picture of Earth, orbit position, no GPS) would match the existing plate style. Do not add numbers that are not on the page.
5. **Minor, performance. `<img>` lack width/height** (layout-shift risk; web.dev pointer unread). True dimensions need the files.
6. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable here.
7. **Minor, looks. Rows 02 to 09 are text-only** on the phone index and the desktop list. Needs media from 3 or more plates (4).
8. **Minor, accessibility. Aerobraking equations are images** with alt text. Text needs the source.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** Change values only with page content.
10. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
11. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; paper and warm-dark palettes with hard shadows; type pairing; filter chips; About dated column and aside; pager with summaries; breadcrumbs; 44px phone targets; "For the record" ledger; skip link; reduced-motion; head metadata and JSON-LD; Hasselhoff stamp clock; row 01 plate.

## Verdict
Stable, specific and authored, with no template tells and no regression in the four screenshots I viewed (check.py quick passed with 0 FAIL). UX drops to 6 because the home page still cannot say whether Karthik is available, and the only contact route is LinkedIn. Every other limit is missing owner content or original media, not craft. The one code-side opportunity is a repo-local plate for the pages that end early, ARGUS first (finding 4). Otherwise the designer has little useful to do until the owner supplies facts and files and fetch is allowed.

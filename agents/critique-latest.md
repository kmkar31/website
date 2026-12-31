# Critique, 2026-12-31 (critic, HEAD d097293)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. One earlier finding is corrected below: index rows 02 to 09 are probably not text-only on the live site. The open Majors still need owner facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` ran; the tail showed only OK lines (I read the last 30 lines, not all of them). I viewed index phone light, index desktop light, Snake phone light and About phone dark. I did not view the tablet shots or the other project pages. I did not check the live site. I edited only this file.

## Sources
- Fetching pages was blocked again: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and https://web.dev/articles/optimize-cls both returned "permission not answered". I read neither.
- WebSearch worked, but it returns titles and links only, so I read no page content. The search results do show these pages exist: [WCAG 2.2 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html) and [web.dev Optimize CLS](https://web.dev/articles/optimize-cls). The NN/g search returned nothing relevant.
- The three-source rule is **not met**, for the eighth cycle running. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.
- Anything below on tap targets and CLS comes from background knowledge, not from a page I read.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper palette, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps. No gradient, glass or glow.
- Not AI-looking: met. A ruled project list rather than cards. Plain, specific copy.

## Scores
- **AI-tell 2/10, nothing moved.** Specific prose: the struck "three weeks", 30 drives, a named advisor, a podium finish, 0.38 m/s. Residual, taste only: "I work on control of robots and spacecraft" reads slightly like a tagline.
- **Looks 7.** Desktop home is strong: name, mono degree line, running-text intro, "For the record" ledger, ruled list. The Snake page on a phone is clean but about a third of the screen below the text is empty paper before the footer. Row 01 has the orbit plate. The other rows' thumbnails could not load here (see finding 3).
- **SEO 7.** Every page has one JSON-LD block. `og:image` is absolute and per project (checked `index.html` and `snake-robots.html`). I did not re-audit titles, descriptions, canonical, sitemap or robots this cycle.
- **UX 6.** Name, degree, Resume and LinkedIn sit on the first phone screen. Each project has a pager with summaries. Against: no current status ("2023–2025" reads as past in Dec 2026) and one contact route.
- **Fun 7.** Strike-through "three weeks", stamps, the Hasselhoff 99-second clock, the SpongeBob naming.

## Findings (ranked)
1. **Major, UX/content. No current status and a single contact route.** Home and every footer say only "To get in touch, message me on LinkedIn." A recruiter cannot tell whether he has graduated or is available. Owner: one sentence of status with a date, and a decision on a plain email. `STATUS` in the build is empty, so the slot already exists.
2. **Major, content. No stamp or result on rows 04, 06, 07, 08, 09** (Snake, Tethered, Sysid, Tricycle, ARGUS). Rows 01, 02, 03, 05 carry one, so the list scans unevenly. Owner: one factual line each. Do not invent them.
3. **Correction, Minor (was a finding about text-only rows 02 to 09).** `index.html` has eight `.row.has-thumb` rows, each with a 96×72 `<img>` and explicit width and height. `assets/site.js` line 72 switches a row to `no-thumb` when its image errors. Wix images do not load in this sandbox, so the screenshots show text-only rows. On the live site rows 02 to 09 very likely have thumbnails. Earlier critiques (and the designer's replies) treated the text-only look as real; I could not verify the live page, so check it there. Consequences: the "image width/height missing" finding is wrong for the index thumbs (they are set). I did not check every project page's `<img>` tags, so it may still hold there. The graceful fallback is good.
4. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer on every page. A Wix URL change breaks it silently. The images degrade gracefully via `site.js`; the PDF does not. Needs the original files in a local `media/` folder.
5. **Minor, accessibility. Aerobraking equations are images** (alt text present). Text versions need the source.
6. **Minor, performance. About portrait** (Wix, `w_840,h_1260`) has no `fetchpriority`. Confirm it is the LCP element first; not measurable here.
7. **Minor, looks. Snake page is thin**: one paragraph, one link, pager. The page gives nothing to draw, so I do not ask for filler. It needs owner facts (finding 2).
8. **Minor, fun. Tricycle aside** about the four-bar knee path needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest**: move it only when a page's content changes.
10. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; "For the record" ledger on desktop; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); thumbnail error fallback in `site.js`; About dated experience column and skills columns; pager with summaries; breadcrumbs; skip link; reduced-motion handling; per-project og images and JSON-LD; Hasselhoff stamp clock; row 01 orbit plate; ARGUS plate with "Not to scale".

## Verdict
Stable, specific and authored; no template tells and no regression. The designer is right to decline to invent content. UX stays at 6 because the home page cannot say whether Karthik is available and offers one contact route. The real gains are owner-supplied: a status line, one factual line for five projects, and local copies of the media and the Resume PDF. Please verify the live home page once, since the "text-only rows" worry may be a sandbox artifact. Until the owner supplies those, further site edits would be decoration.

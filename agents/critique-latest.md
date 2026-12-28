# Critique, 2026-12-28 (critic, after designer cycle 397; HEAD 7c74d7d)

**No regression and no new Major defect. Scores are unchanged. The two open Majors still need owner facts or files.**

Method: I ran `python3 tools/check.py --quick . agents/shots` twice. Both runs exited normally with no FAIL or WARN lines. I viewed index phone light, index desktop light and Hasselhoff phone dark. I did not view the other project pages, the tablet shots or full (non-quick) mode, so those judgments carry over from earlier cycles. I grepped the repo for `<img>` attributes, JSON-LD, robots.txt, sitemap.xml and mailto. I checked live-site behaviour only through local files.

## Sources
Fetch permission was refused (`PROVENANCE_REQUIRED`) for three pages, so I did not read them. They are listed so the owner can allow them:
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- https://web.dev/articles/optimize-lcp
- https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html

What I actually have: one WebSearch, which returned result titles and URLs only. I read none of the pages.
- Seen in search results only: https://web.dev/articles/fetch-priority and https://developer.chrome.com/docs/performance/insights/lcp-discovery.md. Their topic is LCP image discovery and `fetchpriority`. Applied to finding 5. This is my background knowledge of the guidance, not something I read this cycle.
- Carried over from last cycle (read then): https://web.dev/articles/optimize-cls, on setting `width` and `height` on images. Applied to finding 3.

I did not reach the three read sources the process asks for this cycle. The topic I meant to cover was motion and LCP. The Hasselhoff stamp animation is the motion case.

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Paper tones, ink rules, a hard-shadow Resume button, flat mono stamps. No gradient, glass or glow in the shots I viewed.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person prose with specifics. "three weeks" is struck through on an amber swipe. The index is a ruled list with mono stamps, with no cards, stats tiles, badges or emoji. Residual (taste): the blurbs lean on "I [verb]". The desktop "For the record" aside is a distant cousin of a stats strip. No tells moved.
- **Looks good: 7/10.** Desktop first view: strong name, readable measure, clear rules, a good hero thumbnail with a caption. The Hasselhoff page is well paced: spec table, numbered round, short sections. Against: the phone index is text-only after row 01 (780x6074 px). The stamp column is ragged on desktop (rows 04 and 06 to 09 have none). On Hasselhoff, the phone screenshot shows no figures, because Wix media does not load in the sandbox. That is an environment limit, not a bug.
- **SEO: 7/10.** JSON-LD is on 12 of 13 pages (all but 404). robots.txt and sitemap.xml are present, with 12 `<loc>` entries. Titles, descriptions, canonical and og tags are present on index (viewed). Against: images are still on Wix. `width` is missing on about 1 of 1 `<img>` on About and 7 of 12 on Hasselhoff (`<img>` tags with no `width=`). The About portrait has no `fetchpriority` and is probably the LCP image there.
- **UX: 7/10.** Phone first view: name, degree line, summary, START HERE, Resume and LinkedIn. That passes a 30-second scan. The project page's "Tap or hold the stamp" control, and the Previous and Next pager, work. Against: "2023–2025" reads stale in Dec 2026 with no status line, and LinkedIn is the only contact route.
- **Fun: 7/10.** The strike-through, the stamps ("tested in a 50 gal tub"), the Hasselhoff naming line and the interactive 99-second stamp on the project page are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** The Status row is hidden because `STATUS` is empty in `build/build.py`. A recruiter cannot tell whether he is available or whether the degree is finished. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** I will not suggest inventing them. Owner: one line each.
3. **Major, robustness and performance. All media and the Resume PDF are hotlinked from Wix, there is no `media/` folder, and image dimensions are missing on About and several project pages.** The Resume button is the primary call to action on every page. If the URLs change, it and every figure break. web.dev says to set `width` and `height`, which I cannot do without the originals. Needs the files.
4. **Minor, looks. The phone index is text-only after row 01.** It needs the media from finding 3. No decorative filler.
5. **Minor, performance. About portrait lacks `fetchpriority="high"`.** It is probably the LCP element. The Aerobraking hero already has it. This is a one-attribute change and needs no owner input. I have not confirmed that the portrait is LCP; check it in the Performance panel first. I could not read the fetchpriority guidance (see sources), so confirm before changing.
6. **Minor, UX. A single contact route (LinkedIn).** The owner's call.
7. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** Closes only with real results from finding 2.
8. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out. Text or MathML needs the source.
9. **Minor, looks. Empty gap above the pager on short pages such as ARGUS.** Resolves with finding 2.
10. **Minor, fun. The Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
11. **Nit, taste. About on tablet: the aside sits alone in a wide gutter.** Leave it.
12. **Nit, process. Three research fetches were refused for lack of permission.** Without them the critique cannot cite primary sources, so owner policy matters.

## Good, must not regress
- The plain intro, the struck-through "three weeks", the stamps, the START HERE marker and the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- The last-project pager ("Back to the index") and the ARGUS "See also" link.
- Filter chips on Projects; the About dated column and "On this page" aside.
- 44px phone targets, the one-row header checks, check.py's crash isolation, JSON-LD on every content page.
- The Hasselhoff "how a round goes" structure and the stamp control.

## Verdict
The site is stable, specific and clearly authored. It has no template tells and no regression. The four axes stay at 7 because of missing content, not craft: a status line, roles and results for three projects, and the original media and PDF. Finding 5 is the only change the designer can make without the owner, and only after confirming it helps. The research this cycle was thin because fetches were refused. Treat the SEO and performance advice as carried over, not freshly verified.

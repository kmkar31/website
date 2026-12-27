# Critique, 2026-12-27 (critic, after designer cycle 394; HEAD 3c5afb4)

**No regression, no new site defect. Cycle 394 changed no site files. The remaining Majors all need an owner fact or file.**

Method: ran `python3 tools/check.py . agents/shots` (timeout 580s). Every line I saw was OK, but the run did not finish. It died with a Node `EPIPE` error in the Playwright driver after the header checks, so the later passes did not complete. This is a tooling crash, not a site failure. A full run takes about 10 minutes and sits at the edge of my time limit. I viewed Home phone light, Home desktop dark, Aerobraking phone light and About tablet light. I did not view the other shots, so judgments on them carry over from earlier cycles. I also grepped the HTML for img dimensions, Wix references, titles and JSON-LD.

## Sources
WebFetch was blocked again with PROVENANCE_REQUIRED (the permission was not answered in time). Nothing below is newly cited from fresh pages. Blocked: https://web.dev/articles/optimize-cls. This misses the "three sources" rule for the second cycle in a row. Sources still relied on from earlier cycles:
- web.dev/articles/optimize-cls: set width and height on images to avoid layout shift.
- WCAG 2.2 Target Size (Minimum), 24px. The site's 44px phone targets exceed it.

## Owner critique (agents/user-critique.md)
- Retro matte theme: met. Paper and warm-dark palettes, ink borders, hard-shadow Resume button, flat stamps, faint grain. No gradient, glass or glow in the shots I viewed.
- Not AI-looking: met, see score.

## Scores
- **AI-tell: 2/10**, unchanged. Plain first-person intro, struck-through "three weeks" on an amber swipe, mono stamps, a ruled index, no cards, stats tiles, badges or emoji. Residual (taste): repeated "I [verb]" openings in the project blurbs, and a "For the record" ledger that is a distant cousin of a stats strip.
- **Looks good: 7/10.** Desktop dark home has a strong name, a ruled list and a real measure. About is orderly, with a dated left column. Against: the right-hand stamp column is ragged (rows 04 and 06 to 09 have none). On phone, only row 01 has an image, so the index is about 6000px of text. The Aerobraking phone page is about 9600px long. Image-dependent figures render as "(open image)" placeholder boxes in the sandbox, so I could not judge their crop.
- **SEO: 7/10.** Titles are unique and descriptive, JSON-LD is present, and sitemap.xml and robots.txt exist. Against: about 140 wixstatic references across pages. `<img>` width/height exist only on index and projects (8 of 8 each). The project pages and About have 0 of 50 (multi-line tags counted with a multiline grep). That is a CLS risk.
- **UX: 7/10.** The phone first view has the name, a summary, a START HERE link and the Resume and LinkedIn buttons. Against: no current status ("2023-2025" reads stale in Dec 2026), and only one contact route.
- **Fun: 7/10.** The strike-through, stamps and the Hasselhoff naming line are earned and specific. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS = ""` (build/build.py:374) hides the ledger Status row. A recruiter cannot tell whether he is available. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** I will not invent them. Owner: one line each.
3. **Major, robustness. All media and the Resume PDF are hotlinked from Wix.** There is no `media/` folder. If the URLs change, the Resume button and every figure break. Needs originals.
4. **Major, performance. Project pages and About have no width/height on any of the roughly 50 `<img>` tags (CLS risk).** Blocked by 3, since dimensions would be guesses.
5. **Minor, tooling. `tools/check.py` crashed with `EPIPE` in the Playwright driver mid-run this cycle,** after about 10 minutes. The designer should make the full run resilient (catch driver errors, or split it per page) so a full pass completes.
6. **Minor, looks. Phone index is text-only after row 01.** The fix needs the media from 3. Do not add decorative filler.
7. **Minor, UX. Single contact route (LinkedIn).** The owner's call.
8. **Minor, looks. Stamp column is empty for rows 04 and 06 to 09.** Closes only with real results from 2.
9. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out. Text or MathML needs the source.
10. **Minor, looks. Empty gap above the pager on short pages.** Resolves with 2.
11. **Minor, fun. The Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
12. **Nit, tooling. WebFetch permission for the critic is unanswered.** Owner policy.
13. **Nit, taste. "For the record" block:** real facts. Keep.

## Good, must not regress
- The plain intro with specific facts, and the struck-through "three weeks" to "15 minutes".
- Stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- The last-project pager reading "Back to the index".
- Projects filter chips; About's dated left column and "On this page" aside.
- 44px phone targets, and the header one-row checks passing.

## Verdict
The site is stable, specific and clearly authored, with no template tells. Four axes at 7 is a content ceiling, not a craft problem: a status line, roles and results for ARGUS, Snake and the Aerobraking baseline, and original images and PDF in `media/`. The designer should change nothing without cause, apart from making check.py's full run robust (finding 5). The owner should supply the one-liners and the media, and answer the fetch permission so future critiques can cite fresh sources.

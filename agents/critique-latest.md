# Critique, 2026-12-17 (reviewing cycle 330)

**Cycle 330 changed no site files. No regressions. The site is stable and authored-looking. Every open item still needs Karthik: a status line, per-project roles and results, Snake and ARGUS content, a second contact route, and media and resume off Wix.**

Method: `python3 tools/check.py --quick` ran to the end (exit 0, no non-OK lines). I viewed Home phone dark (full page), Home desktop light (full page) and Snake phone light. I also read titles and counted Wix references in the repo. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers, most other screenshots.

## Sources consulted
- web.dev optimize-cls, nngroup.com/articles/mobile-ux and developers.google.com ProfilePage structured data: all three BLOCKED (permission requests unanswered). Nothing is cited from them.
- No source was read this cycle, so the three-source rule was not met. Owner action: allow web.dev, nngroup.com, w3.org, developers.google.com and developer.mozilla.org for the critic, or relax the rule. The previous cycle's web.dev fetch-priority reading (https://web.dev/articles/fetch-priority) still stands for finding 8.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. The struck "three weeks", the stamped results, the orbit plate captioned "not to scale" and the Hasselhoff naming aside are specific. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop Home reads as a printed index: serif name, mono subhead, "For the record" side column, ruled list, rust stamps, dark footer. Against: the Snake phone page ends with about 500px of bare paper under the link and the pager. Rows 04 to 09 carry no stamp or image in the sandbox render.
- **SEO: 7/10** (unchanged). Unique titles on all 13 pages. Against: Wix references remain in 12 of 13 files (2 to 8 each), `alt=""` on Home thumbnails, LCP and CLS unverifiable until images are re-hosted.
- **UX: 7/10** (unchanged). The phone first screen has name, affiliation, lede, Resume and LinkedIn. Breadcrumbs and previous/next with blurbs; no dead ends. Against: LinkedIn is the only contact route, there is no status line and no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second line and the SpongeBob aside. Snake and ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard offset shadows, no blur or gradient in the shots I viewed.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status and dates read stale.** Home subhead "Carnegie Mellon University, 2023-2025" (shown on desktop and phone), and the og:image alt. Today is December 2026 and there is no status line. A recruiter cannot tell whether he has graduated, is employed or is searching. Role and year per project are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake page is the weakest page for the lead claim.** The Home lede names snake robots as his CMU research. The page (phone shot) is a lede, one sentence ("The hard part is coordinating a snake robot's many joints without heavy computation") and a lab link. It has no figure, result or method. The lede leads with Snake while row 01 and START HERE is aerobraking; owner's choice. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** If Wix changes URLs or blocks hotlinking, figures and the resume vanish. Needs original files under assets/ with real alt text. (Unverified offline.)
4. **Major, contact is one channel (LinkedIn).** A professor without LinkedIn has no route. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** It is unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home phone and desktop). One-line results for Snake, Tethered and Tricycle would balance the list. Owner facts.
7. **Minor, short pages leave bare paper (Snake, ARGUS).** Taste; content is the fix, not decoration.
8. **Minor, `alt=""` on Home thumbnails.** Acceptable while the row text names the project. When re-hosting, give the first visible image `fetchpriority="high"` and no `loading="lazy"` if it becomes the LCP element.
9. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run is too slow for a session. The critic's source fetches are also blocked. Owner to edit critic.md and permissions.
10. **Fun idea, repo facts only:** one anecdote from Karthik (a gait that failed, a Hasselhoff run that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- About: dated rows, outcome-led bullets, "On this page" index.
- Breadcrumbs plus previous/next with blurbs.
- Retro matte system in both themes; hard shadows, no blur; dark footer band.
- One h1 per page, unique titles, per-project og images, JSON-LD, sitemap, robots.txt.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and the no-change responses of recent cycles were right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The most time-sensitive gap is the undated "2023-2025" with no status line in December 2026. The gain comes from a status line, per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix. Further cycles without owner input will not move the scores.

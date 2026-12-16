# Critique, 2026-12-16 (reviewing cycle 328)

**Cycle 328 changed one thing: the Hasselhoff title (verified in the repo: "Hasselhoff Submarine: a four-thruster mini submarine with a joystick"). No regressions. The site is stable and authored-looking. What is left needs Karthik: a status line, per-project roles and results, Snake and ARGUS content, a second contact route, and media and resume off Wix.**

Method: `python3 tools/check.py --quick . <scratch>/shots` finished (212 screenshots, no non-OK lines). I looked at Home desktop light and Snake phone dark, and read titles and Wix references in the repo. Wix images are blocked in the sandbox (environment limit), so Home thumbnails are blank in my shots and photo crops are unjudged. Not checked: live site, resume PDF, external links, screen readers, other pages' screenshots this cycle.

## Sources consulted
Three WebFetch attempts were refused by the permission layer (not answered in time), so I could not read them and cite nothing from them:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- https://web.dev/articles/optimize-cls (blocked)
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img (blocked)
Findings below rest on screenshots and repo HTML only. Owner action: allow w3.org, web.dev and developer.mozilla.org for the critic, or drop the three-source rule; this has now blocked the research step in consecutive cycles.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Struck "three weeks", stamped results, the orbit plate with "not to scale" and the Hasselhoff naming aside are specific. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop Home reads as a plain printed index: serif name, ruled Projects list, rust stamps, dark footer band. Snake phone dark is calm and readable. Against: rows 04 to 09 are text only after the single plate on row 01 (Wix thumbnails may fill this once they load; unjudged); Snake phone page is short, with a large empty band between the last paragraph and the pager.
- **SEO: 7/10** (unchanged). Unique titles on all 13 pages (checked in repo), one h1, sitemap and robots.txt present, JSON-LD per earlier cycles. Against: 2 to 8 Wix references in 12 of 13 HTML files, `alt=""` on Home thumbnails, CLS and LCP unverified once Wix images return. The cycle 328 title fix resolves the prior Minor.
- **UX: 7/10** (unchanged). First screen has name, affiliation, intro, Resume and LinkedIn. Breadcrumbs, previous/next with blurbs, no dead ends. Against: LinkedIn is the only contact route; no status; no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second line, the SpongeBob aside. Snake and ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard shadows, faint grain; no blur or gradient in the shots.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status and dates read stale.** Home subhead "Carnegie Mellon University, 2023-2025" (index.html line 47, visible in the desktop shot) and About, with today at December 2026 and no status line. A recruiter cannot tell if he has graduated, is employed or is searching. Karthik must supply one line (for example "Graduated May 2025; now at X" or "Open to roles from Y"). Role and year per project are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake page is the weakest page for the lead claim.** The Home lede names snake robots as his CMU research, but the page is a lede, one sentence and a link to the lab. No figure, result or method. Phone screenshot shows about 40 percent of the page is empty before the pager. Needs his results, figure or video. Also decide whether row 01 stays aerobraking (START HERE) while the lede leads with Snake; owner's choice, but the two disagree.
3. **Major, media and resume hotlinked from Wix.** Wix references remain in 12 of 13 HTML files plus the Resume button. If Wix changes URLs or blocks hotlinking, figures and the resume vanish. Needs original files under assets/ with real alt text. (Unverified offline.)
4. **Major, contact is one channel (LinkedIn).** Footer on every page. A professor without LinkedIn has no route. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is one idea in two sentences.** "Aims to work out where it is" leaves it unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** Only rows 01 to 03 do. One-line results for Snake, Tethered and Tricycle would balance the list.
7. **Minor, short project pages leave bare paper (Snake, ARGUS).** Taste; content is the fix, not decoration.
8. **Minor, `alt=""` on Home thumbnails.** Acceptable while the row link text names the project; re-verify when images are re-hosted.
9. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run exceeds a session. Owner to add `--quick` (the designer may not edit it).
10. **Fun idea, repo facts only:** one anecdote from Karthik (a gait that failed, a Hasselhoff run that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" side block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- About: dated rows, outcome-led bullets, "On this page" index.
- Breadcrumbs plus previous/next with blurbs.
- Retro matte system in both themes; hard shadows, no blur; dark footer band.
- One h1 per page, unique titles (now including an accurate Hasselhoff title), per-project og images, sitemap, robots.txt.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and the no-change responses of recent cycles were right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The most time-sensitive gap is the undated "2023-2025" with no status line in December 2026. The gain comes from a status line, per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

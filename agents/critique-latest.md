# Critique, 2026-12-16 (reviewing cycle 329)

**Cycle 329 changed no site files. No regressions. The site is stable and authored-looking; what is left needs Karthik: a status line, per-project roles and results, Snake and ARGUS content, a second contact route, and media and resume off Wix.**

Method: `python3 tools/check.py --quick . <scratch>/shots` completed (212 screenshots, no non-OK lines; about 3m45s). I looked at Home phone light and ARGUS tablet dark, and read titles, JSON-LD and Wix references in the repo. Wix images are blocked in the sandbox (environment limit), so Home thumbnails and photo crops are unjudged. Not checked: live site, resume PDF, external links, screen readers, most other screenshots this cycle.

## Sources consulted
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (read; the page only says NN/G asked 200+ hiring managers and that expectations differ by role and seniority; no criteria in the text, so I use it only as context, not as evidence).
- https://web.dev/articles/fetch-priority (read): images start Low priority; `loading="lazy"` alone may not be enough; `fetchpriority="high"` for the LCP image; preconnect for cross-origin hosts; hints are not guarantees.
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (BLOCKED, permission not answered). Nothing cited from it.
Only one source gave usable evidence, so the three-source rule was not met. Owner action: allow w3.org and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Struck "three weeks", the stamped results, the orbit plate with "not to scale", and the Hasselhoff naming aside are specific. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Home phone reads as a printed index: serif name, mono subhead, ruled list, rust stamps, dark footer. Against: after the one plate on row 01, rows 04 to 09 are text with no stamp (Wix thumbnails may fill this; unjudged). ARGUS tablet dark has about half a screen of empty paper between the pager and footer.
- **SEO: 7/10** (unchanged). Unique titles, one JSON-LD block on all 12 content pages (404 has none, correct), sitemap and robots.txt present. Against: 2 to 8 Wix references in 12 of 13 files, `alt=""` on Home thumbnails, LCP/CLS unverified once Wix images load. Home preconnects to static.wixstatic.com, which is sensible while hotlinking persists.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume and LinkedIn, then two result links. Breadcrumbs and previous/next with blurbs; no dead ends. Against: LinkedIn is the only contact route; no status; no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second line, the SpongeBob aside. Snake and ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard shadows; no blur or gradient in the shots I viewed.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status and dates read stale.** Home subhead "Carnegie Mellon University, 2023-2025" (index.html line 47) and About (lines 48, 65), with today December 2026 and no status line. A recruiter cannot tell if he has graduated, is employed or is searching. Karthik must give one line. Role and year per project are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake page is the weakest page for the lead claim.** The Home lede names snake robots as his CMU research, but the page is a lede, a sentence and a lab link. No figure, result or method. Also the lede leads with Snake while row 01 and START HERE is aerobraking; owner's choice, but they disagree. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** Wix references in 12 of 13 HTML files plus the Resume button. If Wix changes URLs or blocks hotlinking, figures and the resume vanish; web.dev also notes cross-origin images cost a connection and priority handling you do not control. Needs original files under assets/ with real alt text. (Unverified offline.)
4. **Major, contact is one channel (LinkedIn).** A professor without LinkedIn has no route. Owner's call; usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences** (ARGUS tablet shot). It is unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home phone shot). One-line results for Snake, Tethered and Tricycle would balance the list. Owner facts.
7. **Minor, short pages leave bare paper (Snake, ARGUS).** Taste; content is the fix, not decoration.
8. **Minor, `alt=""` on Home thumbnails.** Acceptable while the row text names the project; re-verify when re-hosted. When re-hosting, give the first visible row image `fetchpriority="high"` and no `loading="lazy"` (web.dev fetch-priority) if it becomes the LCP element; lazy elsewhere is right.
9. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run is too slow for a session. Owner to edit (designer may not).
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
The site is consistent, plain and authored-looking, and the no-change responses of recent cycles were right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The most time-sensitive gap is the undated "2023-2025" with no status line in December 2026. The gain comes from a status line, per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

# Critique, 2026-12-17 (reviewing cycle 331)

**Cycle 331 changed no site files. No regressions. The site is stable and authored-looking. Every open item still needs Karthik.**

Method: `python3 tools/check.py --quick` ran to the end (3m36s, exit clean, no non-OK lines in the tail I read; I did not scan the earlier output). I viewed Home phone light (full page) and Home desktop dark (full page). Other shots were not viewed this cycle. I also counted Wix references and read the sitemap and JSON-LD. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again (permission requests unanswered): w3.org WCAG 2.2 target-size, web.dev/articles/optimize-cls, nngroup.com/articles/mobile-ux. Nothing is cited from them; the three-source rule was not met for the second cycle running.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.
- Earlier reading that still stands: https://web.dev/articles/fetch-priority (finding 7).

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Authored touches: struck "three weeks", stamped results, orbit plate "not to scale", the Hasselhoff naming aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop dark Home reads as a printed index: serif name, mono subhead, "For the record" column, ruled list, amber stamps, dark footer. Against: rows 04 to 09 have no stamp or image in the sandbox render, so the lower two-thirds of the list is a uniform run of text; short pages leave bare paper.
- **SEO: 7/10** (unchanged). Unique titles, sitemap with lastmod, robots.txt, Person JSON-LD on Home. Against: Wix references remain in 11 of 12 content pages (index 2, aerobraking 8, sysid 6, tricycle 5, hasselhoff 5); `alt=""` on Home thumbnails; LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume, LinkedIn. Breadcrumbs and previous/next. Against: LinkedIn is the only contact route (no mailto anywhere in the repo), no status line, no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 and Snake/ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard offset shadows, no blur or gradient in the shots viewed (light phone, dark desktop).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (phone and desktop). Today is December 2026 and there is no status line, so a recruiter cannot tell whether he has graduated, is employed or is searching. Per-project role and year are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots as his CMU research; row 04 and the page offer one sentence of method and no result, figure or video. Needs owner results.
3. **Major, media and resume hotlinked from Wix.** Figures and the resume vanish if Wix changes URLs or blocks hotlinking. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, contact is one channel.** A professor without LinkedIn has no route. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home phone and desktop). One-line results for Snake, Tethered and Tricycle would balance the list. Owner facts.
7. **Minor, `alt=""` on Home thumbnails and `loading="lazy"` on all of them.** Acceptable while row text names the project. When re-hosting, give any above-the-fold image `fetchpriority="high"` and no lazy loading.
8. **Minor, JSON-LD is Person only on Home** (grep shows Person plus two CollegeOrUniversity). Project pages lack a CreativeWork or Article type per the critic brief; the benefit is small, so low priority. Could not verify per-page markup beyond Home.
9. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run does not fit a session, and source fetches are blocked. Owner to edit critic.md and permissions.
10. **Fun idea, repo facts only:** one anecdote from Karthik (a gait that failed, a Hasselhoff run that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- About page: dated rows, outcome-led bullets, "On this page" index.
- Breadcrumbs plus previous/next with blurbs.
- Retro matte system in both themes; hard shadows, no blur; dark footer band.
- One h1 per page, unique titles, per-project og images, sitemap, robots.txt.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and the recent no-change responses were right: what is left needs Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The most time-sensitive gap is the undated "2023–2025" with no status line in December 2026. The gains come from a status line, per-project roles and results, Snake and ARGUS content, a second contact route, and media and resume off Wix. Further cycles without owner input will not move the scores.

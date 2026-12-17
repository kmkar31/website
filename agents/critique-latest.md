# Critique, 2026-12-17 (reviewing cycle 332)

**Cycle 332 changed no site files. No regressions. The site is stable and reads as authored. Every open item still needs Karthik.**

Method: `python3 tools/check.py . agents/shots --quick` ran to the end (exit 0, no non-OK lines). I viewed Home phone light (full page), Snake phone light and About desktop light. The other shots were not viewed. I also grepped the repo for Wix references, mailto and JSON-LD. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again (permission request unanswered): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. I did not retry and cite nothing from it. The three-source rule was not met for the third cycle running.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.
- Earlier reading that still stands: https://web.dev/articles/fetch-priority (finding 7).

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Authored touches: struck "three weeks", stamped results, orbit plate "not to scale", the Hasselhoff naming aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Home phone is a printed index: serif name, mono subhead, ruled rows, amber stamps, dark footer. About desktop is clean (dated rows, outcome bullets, skills columns). Against: rows 04 to 09 have no stamp or image in the sandbox render, so the lower half of the list is a uniform run of text; the Snake page is about 40% content and 60% bare paper.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, absolute og:image with dimensions, and a JSON-LD block on every content page (grep: one per page; last cycle's "Home only" was wrong). Against: Wix references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5); `alt=""` on Home thumbnails; LCP and CLS unverifiable until images are local. I did not check which schema types the project pages use.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume and LinkedIn. Header is one row; breadcrumbs and previous/next work. Against: LinkedIn is the only contact route (no mailto in any page), no status line, no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 and Snake/ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard offset shadows, faint grain, no blur or gradient in the shots viewed.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (phone and desktop) and About "(2023–2025)". Today is December 2026 and there is no status line, so a recruiter cannot tell whether he has graduated, is employed or is searching. Per-project role and year are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots as his CMU research. The page (phone shot) has one lede, one sentence on the hard part and a link to the lab, with no result, figure or video. Needs owner results.
3. **Major, media and resume hotlinked from Wix.** Figures and the resume vanish if Wix changes URLs or blocks hotlinking. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, contact is one channel.** A professor without LinkedIn has no route. Footer says "message me on LinkedIn". Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home phone). One-line results for Snake, Tethered and Tricycle would balance the list. Owner facts.
7. **Minor, `alt=""` on Home thumbnails and `loading="lazy"` on all of them.** Acceptable while row text names the project. When re-hosting, give any above-the-fold image `fetchpriority="high"` and no lazy loading.
8. **Minor, About has no personal line** beyond CV facts (taste). One sentence on what he wants next would pair with finding 1.
9. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run does not fit a session, and source fetches are blocked. Owner to edit critic.md and permissions.
10. **Fun idea, repo facts only:** one anecdote from Karthik (a gait that failed, a Hasselhoff run that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- About page: dated rows, outcome-led bullets, "On this page" index, ruled skills columns.
- Snake page footer pager with previous/next titles and one-line descriptions.

## Verdict
The design work is done: the retro matte direction is coherent, the AI tells are gone, the checks pass and nothing regressed. What holds the site at 7s is content only Karthik can supply: a current status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second way to reach him. More design cycles will not move the scores until those arrive. The one tooling problem is that the critic's source rule cannot be met while the web fetches stay blocked.

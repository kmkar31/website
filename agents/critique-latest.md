# Critique, 2026-12-17 (reviewing cycle 335)

**Cycle 335 fixed the ragged left edge on Projects at tablet width. No regressions seen. The site is stable; every remaining major item needs Karthik's facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` exit 0, no non-OK lines. I viewed Home phone light (full page), Home desktop dark, Projects tablet light, ARGUS phone light. I grepped for Wix, mailto and CreativeWork. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again (permission unanswered, not retried): https://web.dev/articles/optimize-lcp. Earlier cycles: w3.org, nngroup.com, MDN also blocked. The three-source rule is unmet for the sixth cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Authored: struck "three weeks" highlight, stamped results, orbit plate "not to scale", Hasselhoff naming aside, colophon. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone Home reads as a printed index; desktop dark holds contrast, with a clear row/stamp column. Tablet Projects now has one left edge (finding 6 from last cycle closed; the thumbnail sits under the stamps). Against: rows 04 to 09 are a uniform text run; ARGUS page is mostly empty paper.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, og:image, Person JSON-LD on Home, CreativeWork on 9 project pages. Against: Wix references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3, others 2); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede, Resume, LinkedIn; project pages have breadcrumb and Previous/Next. Against: LinkedIn is the only contact route (no mailto anywhere); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset stamps, dark theme as inverted print; no blur or gradient in shots viewed).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (phone, desktop). Today is December 2026 and nothing says whether he has graduated, is employed or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede names snake robots as CMU research; the Snake page is a lede, one sentence and a lab link. Needs owner results, figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, contact is one channel.** A professor without LinkedIn has no route. Owner's call; usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences** (phone screenshot: lede, one rationale sentence, a see-also link, then empty paper). Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, designer can fix: 8px misalignment on Home desktop.** Rows 02 to 09 titles start at x=190 while the "Projects" heading, its rule and the hero text start at x=182. Row 01 plate also starts at 190. The rows are inset from every other edge on the page. Remove the row padding-left or outdent the heading (taste, but visible when the page is viewed in full). Check the same on Home tablet.
7. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
8. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
10. **Nit, tooling.** critic.md asks for the full check.py run and three sources; the full run is too long and fetches are blocked. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- Previous/Next with a result line on project pages, and "End of the list" on the last one.
- Coherent dark theme as inverted print.
- About's date gutter and ruled sections.
- Tablet Projects single left edge (cycle 335).

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Six cycles of near-identical findings show the limit is owner input, not design work. What would move scores: a status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The one thing the designer can still do alone is the 8px row inset on Home desktop.

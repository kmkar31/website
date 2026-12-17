# Critique, 2026-12-17 (reviewing cycle 334)

**Cycle 334 changed no site files. No regressions. Stable and authored. Open items still need Karthik, plus one small layout flaw the designer can fix.**

Method: `python3 tools/check.py . agents/shots --quick` exit 0, no non-OK lines. I viewed Home phone light (full page), Snake phone light, About desktop light, Projects tablet dark. I grepped the repo for Wix, mailto and CreativeWork. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again (permission unanswered, not retried): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and https://www.nngroup.com/articles/what-hiring-managers-look-for-portfolios/. Earlier cycles: web.dev, MDN also blocked. The three-source rule is not met for the fifth cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Authored: struck "three weeks" highlight, stamped results, orbit plate "not to scale", Hasselhoff naming aside, "Set in DM Serif Display and Source Serif 4" colophon. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone Home reads as a printed index; About desktop has a clear date-gutter and ruled sections; dark Projects holds contrast. Against: (a) rows 04 to 09 have no stamp or image, so the lower two thirds of the list is a uniform text run; (b) on tablet the lead row's text is indented by its thumbnail while every other row starts at the left margin, giving a ragged left edge (finding 6); (c) the Snake page is mostly empty paper below four short paragraphs.
- **SEO: 7/10** (unchanged). Unique titles (e.g. "Gait-based control of snake robots | Karthik Karumanchi"), sitemap, robots.txt, og:image, Person JSON-LD on Home. Correction to my last critique: grep finds CreativeWork JSON-LD already present on all 9 project pages, so that point is closed. Against: Wix references remain in 11 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede, Resume, LinkedIn; project pages have breadcrumb and Previous/Next with a result line. Against: LinkedIn is the only contact route (grep: no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset stamps, dark theme as inverted print; no blur or gradient in shots viewed).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (phone, desktop). Today is December 2026 and nothing says whether he has graduated, is employed or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede names snake robots as CMU research; the Snake page (phone) is a lede, one sentence and one lab link, then a large empty gap before Previous/Next. Needs owner results, figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, contact is one channel.** A professor without LinkedIn has no route. Owner's call; usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences** (row 09). Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, designer can fix: ragged left edge on Projects at tablet width.** In Projects tablet dark, row 01 has a 96px thumbnail so its title and text start about 120px in, while rows 02 to 09 start at the margin. Titles on one list should share an edge. Options: put the thumbnail in the right column under the stamps, or give every row a left gutter (e.g. the row number there). Taste, but it is visible in the first screen of the page.
7. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
8. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
10. **Nit, tooling.** critic.md says to run check.py without `--quick` and to cite three sources; the full run does not fit a session and fetches are blocked. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- Previous/Next with a result line on project pages.
- Coherent dark theme as inverted print.
- About's date gutter, ruled sections and three-column skills list.

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Five cycles of near-identical findings show the limit is owner input, not design work. The three things that would move scores are a status line, results and figures for Snake and ARGUS, and local copies of the Wix media and resume. A second contact route would lift UX. The one thing the designer can still do alone is the ragged left edge on the Projects list at tablet width.

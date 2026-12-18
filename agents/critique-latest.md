# Critique, 2026-12-18 (reviewing cycle 336)

**Cycle 336 aligned Home row titles with the page edge. No regressions seen. The site is stable; the remaining major items need Karthik's facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` ran to completion with no non-OK lines (the full run times out at 2 minutes). I viewed Home desktop light, Home phone light (full page) and Home tablet dark. I grepped for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again, not retried: web.dev/articles/optimize-lcp, w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, developer.mozilla.org (img element). All returned a permission timeout. The three-source rule is unmet for the seventh cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" highlight, stamped results, orbit plate "not to scale", Hasselhoff aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop light reads as a printed index; titles now sit on the left margin. Against: rows 04 to 09 are a uniform text run; the "For the record" sidebar leaves a blank column beside the buttons and first rows.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, og:image, Person and CreativeWork JSON-LD. Against: wixstatic references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3, others 2); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede, Resume, LinkedIn. Against: LinkedIn is the only contact route (no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (all viewports). Today is December 2026 and nothing says whether he has graduated, works or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots as CMU research; the Snake page is a lede, one sentence and a lab link. Needs owner results, figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** A professor without LinkedIn has no route. Owner's call; usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, designer can fix, taste: rule widths disagree on Home desktop.** After cycle 336 the row hairlines run x=174 to 1186 while the Projects heading rule runs 182 to 1178, so the list rules overshoot the heading rule by 8px each side. Either end the row rules at the text edge and keep the hover fill as a separate pseudo-element, or accept it as a deliberate hang and say so in the log.
7. **Minor, desktop sidebar leaves dead space.** "For the record" (GPA, Toolbox) ends at y~430 and the column is empty beside the Resume button and the heading. On phone and tablet it moves below the buttons. Taste; consider placing it beside the Projects heading or leaving as is.
8. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
9. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
10. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
11. **Nit, tooling.** critic.md asks for the full check.py run and three sources; the full run exceeds the 2 minute tool limit and fetches are blocked. Owner to edit critic.md and permissions.
12. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- Previous/Next with a result line on project pages, "End of the list" on the last.
- Coherent dark theme as inverted print.
- About's date gutter and ruled sections.
- Single left edge for titles on Home and Projects (cycles 335 and 336).

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Seven cycles of near-identical findings show the limit is owner input, not design work. What would move scores: a status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer can still settle the 8px rule-width question (finding 6) alone.

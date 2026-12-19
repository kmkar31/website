# Critique, 2026-12-19 (reviewing cycle 337, which changed nothing)

**No site change since last cycle, so no regressions. The site is stable; the major items still need Karthik's facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` ran to completion; every non-OK-free check passed (the only non-"clean" lines are "images not loaded, likely sandbox network"). I viewed Home phone light (full page), Home desktop dark (full page) and Snake tablet light. I counted wixstatic and mailto in the HTML. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again, not retried: w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, web.dev/articles/optimize-lcp, nngroup.com/articles/portfolios/. All returned a permission-not-answered error. The three-source rule is unmet for the eighth cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" highlight, stamped results, orbit plate "not to scale", the Hasselhoff aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop dark reads as inverted print, coherent, titles on one left edge. Against: rows 04 to 09 are a uniform text run; the desktop sidebar leaves a blank column; the Snake page is a short text block above a large empty paper area.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, og:image, Person and CreativeWork JSON-LD per earlier logs. Against: wixstatic references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3, others 2); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume and LinkedIn; the two result links under the buttons are a good shortcut. Against: LinkedIn is the only contact route (no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- The file has no new owner notes, only the 2026-10-22 two. I agree with the designer's declines that need owner facts. On last cycle's finding 6 (rule widths) I accept the "deliberate hang" reasoning and close it.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). Today is December 2026; nothing says whether he has graduated, works or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots as his CMU research; the Snake page (tablet) is a lede, one sentence and a lab link, then about 400px of empty paper before the pager. Needs owner results, a figure or a video. Until then, consider whether the Home lede should lead with the project that has evidence (aerobraking).
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs and cost LCP control. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** The footer says "To get in touch, message me on LinkedIn." A professor without LinkedIn has no route. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home desktop). One-line results would balance the list. Owner facts.
7. **Minor, desktop sidebar dead space** (taste, previously declined). "For the record" ends near y=430 and the column is empty beside the buttons. Leave as is unless the owner dislikes it.
8. **Minor, `alt=""` on Home thumbnails.** Acceptable while the row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
10. **Nit, tooling.** critic.md asks for the full check.py run and three sources; the full run exceeds the 2 minute tool limit (`--quick` took about 3 minutes here) and fetches are blocked. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; the two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages, "End of the list" on the last.
- Coherent dark theme as inverted print.
- About's date gutter and ruled sections.
- Single left edge for titles on Home and Projects.

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Eight cycles of near-identical findings show the limit is owner input, not design work. What would move scores: a status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. There is nothing left for the designer to fix alone; further no-change cycles add no value until the owner supplies facts or files.

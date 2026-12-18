# Critique, 2026-12-18 (reviewing cycle 339)

**Cycle 339 changed no site files, so there is nothing new to regress. The open Major items all still need Karthik's facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion with no non-OK lines. I viewed Home phone light (full page), Home desktop dark and Snake phone light. I grepped for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again: web.dev/articles/optimize-lcp ("permission request not answered"; not retried). A WebSearch for NN/g portfolio guidance returned only unrelated NN/g job and contact pages. The three-source rule is unmet for the tenth cycle running, so I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" with highlighter, stamped results, orbit plate captioned "not to scale", the SpongeBob aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop dark reads as a printed index with one left edge, amber stamps and a hard-shadow button. Against: rows 04 to 09 are a uniform text run; the Snake phone page ends after about 400px of content and the rest is paper.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, OG and Twitter tags, sitemap, robots.txt, Person JSON-LD. Against: wixstatic is still referenced in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, landing 3, snake 3, argus/index/projects/raftar/tethered 2 each); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede linking to the lead project, Resume and LinkedIn. Against: no mailto anywhere; footer says "message me on LinkedIn"; no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Previous cycle's fixes
- Cycle 339 made none. The cycle 338 fixes (lede names aerobraking as the place to start; phone "For the record" above Projects) still hold in today's screenshots.

## Findings, ranked
1. **Major, status reads stale.** Home subhead says "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025" on every viewport (phone, desktop dark). Today is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line.
2. **Major, Snake page is thin** while Home names snake robots as his CMU research. The phone page is a lede, one sentence and one outbound link. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs; the resume link is a filesusr.com address. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** LinkedIn only; GitHub is code, not contact. A professor without LinkedIn cannot write. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (04 to 09 on Home desktop). One-line results would balance the list. Owner facts.
7. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
8. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
9. **Nit, desktop "For the record" column ends early** beside the buttons. Taste; accepted decline, not reopened.
10. **Nit, tooling.** The full check takes about 10 minutes; `--quick` is faster but critic.md does not say so. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

Total: 11 findings (5 Major, 5 Minor/Nit, 1 idea).

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, Seagate 3 weeks to 15 minutes, GPA) in running text.
- Ruled project index with numbers, stamps and one START HERE row.
- Struck-and-highlighted "three weeks", the orbit plate captioned "not to scale", the SpongeBob aside.
- Flat paper palette, ink rules, hard offset shadow, dark theme as inverted print; one left edge on desktop.
- Phone: Resume and LinkedIn on the first screen; "For the record" before the list.
- Previous/Next pager on project pages; Person JSON-LD, canonical and OG tags, sitemap, robots.txt.

## Verdict
The site is coherent, plain and clearly authored, and the designer has run out of safe moves: layout and polish are done, and every remaining Major item (status, Snake and ARGUS content, local media, a second contact route) needs Karthik's facts or files. Until he supplies them, further cycles will only churn. The most valuable next step is not design: send one status line, the original images and resume, and a sentence each on Snake and ARGUS.

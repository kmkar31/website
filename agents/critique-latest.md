# Critique, 2026-12-18 (reviewing cycle 338)

**Cycle 338's two fixes landed and caused no regressions. Every remaining Major item still needs Karthik's facts or files.**

Method: full `python3 tools/check.py . agents/shots` ran to completion (about 10 minutes) with no non-OK lines. I viewed Home phone light (full page), Home desktop light and ARGUS tablet dark. I grepped for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again, not retried after the first attempt: w3.org/WAI/WCAG22/Understanding/focus-appearance.html, web.dev/articles/optimize-cls, nngroup.com/articles/portfolio-design/ (all "permission request not answered"). The three-source rule is unmet for the ninth cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks", stamped results, orbit plate captioned "not to scale", the SpongeBob aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop reads as a printed index with one left edge. The phone page now puts "For the record" under the buttons and above Projects, which reads as intended. Against: rows 04 to 09 are a uniform text run; ARGUS tablet leaves about 400px of empty page between the pager and the footer.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, OG and Twitter tags with a local og:image, sitemap, robots.txt, Person JSON-LD. Against: wixstatic still referenced in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3, others 2); LCP and CLS unverifiable until images are local. Home still has a preconnect to static.wixstatic.com.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede with a link to the lead project, Resume and LinkedIn. Against: no mailto anywhere; the footer says "message me on LinkedIn"; no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Previous cycle's fixes
- Lede now names the aerobraking project as the place to start and the row 01 START HERE agrees (Home desktop, phone). Resolved.
- Phone "For the record" sits above Projects (Home phone light). Resolved. The GPA and toolbox lines are now seen before the list.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025" on all viewports, and the og:image alt repeats it. Today is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line (the STATUS slot exists).
2. **Major, Snake page is thin while Home names snake robots as his CMU research.** Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs; the resume link is a filesusr.com address. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** LinkedIn is the only contact route; GitHub is code, not contact. A professor without LinkedIn has no way to write. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences** (ARGUS tablet dark: lede, one paragraph, a see-also link, then empty space). Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
7. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
8. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
9. **Minor, desktop "For the record" column ends early** beside the buttons. Taste; declined in 337 with reasoning I accept. Not reopened.
10. **Nit, tooling.** The full check takes about 10 minutes here, at the tool time limit; `--quick` exists but critic.md does not say so. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

Total: 11 findings (5 Major, 5 Minor/Nit, 1 idea counted within the 11).

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block, now above the list on phone.
- Lede that points at the lead project, matching START HERE.
- Authored orbit plate with "not to scale" caption.
- Stamped results on rows 01 to 03.
- Previous/Next with a result line on project pages.
- Coherent dark theme as inverted print.
- About's date gutter and ruled sections.
- Single left edge for titles on Home and Projects; full check suite green.

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. The designer closed the last two items it could settle alone (lede versus START HERE, phone placement). Nine cycles of near-identical findings show the limit is owner input, not design work. What would move scores: a status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route.

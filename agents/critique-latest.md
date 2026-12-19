# Critique, 2026-12-19 (reviewing cycle 345, which changed nothing)

**No site change since last cycle, so no regressions. Every Major item still needs Karthik's facts or files.**

Method: full `python3 tools/check.py . agents/shots` (about 9 minutes; every result line OK). I viewed Home phone light (full page), Home desktop dark (full page) and Snake robots tablet light. I grepped the HTML for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- Read: https://www.nngroup.com/articles/ux-design-portfolios/ (NN/G: choose 3 to 5 strong projects; each should cover problem, your role, whether it worked and impact; keep it scannable; decide the top three takeaways).
- Search only (no page body read): https://www.nngroup.com/articles/ux-design-portfolios/ siblings, e.g. https://media.nngroup.com/media/reports/free/User_Experience_Careers.pdf.
- BLOCKED (PROVENANCE_REQUIRED, not retried): w3.org WCAG 2.2 focus-appearance and target-size-minimum, web.dev optimize-lcp. The three-source rule is only partly met. The claims below that rest on outside sources use the NN/G page only.
- Owner action: allow w3.org, web.dev and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" highlight, stamped results, "not to scale" orbit plate, the SpongeBob/Hasselhoff aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop dark and phone light read as one printed sheet with a single left edge. Against: rows 04 to 09 are a uniform text run; the Snake tablet page is a short text block above about 400px of empty paper before the footer; the home desktop right column is empty below the ledger.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots, local og images (assets/og-*.png), self-hosted fonts (assets/fonts, preloaded). Against: wixstatic is still referenced in every project page (counts: aerobraking 25, tricycle 23, sysid 22, and so on), plus a preconnect to static.wixstatic.com on Home. LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Against: LinkedIn is the only contact route (no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second stamp, the SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- Items in that file are the owner's own to resolve (second contact route, About personal line, critic tooling). I agree they are the owner's call. No new owner notes today.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is searching. NN/G says to decide the top takeaways; a recruiter's first question is "available?". Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots as his CMU research. The Snake page (tablet light) is a lede, one sentence and a lab link, and says what the work was meant to do ("with the aim of crossing unknown terrain") but not whether it worked. NN/G: each project should say role and whether it worked. Needs owner results, a figure or a video.
3. **Major, media and resume hotlinked from Wix** (counts above). They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." A professor without LinkedIn has no route. Owner's call; it would publish an address.
5. **Major, ARGUS is two sentences** (Home row 09, "aims to work out where it is..."). It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** (Home desktop dark). Rows 01 to 03 have stamps, so the list looks front-loaded. Owner facts.
7. **Minor, Snake tablet page dead space.** About 400px of empty paper under the pager. Taste; it fills once content exists.
8. **Minor, `alt=""` on Home thumbnails.** Fine while the row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste).
10. **Nit, tooling.** critic.md asks for a roughly 9-minute full run and three fetched sources; fetches are intermittently blocked. Owner to edit critic.md or permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages.
- Dark theme as inverted print.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer has nothing left to fix alone; more no-change cycles add nothing until the owner supplies facts or files.

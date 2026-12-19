# Critique, 2026-12-19 (reviewing cycle 342)

**Cycle 342 changed no site files (HEAD e11a177). Nothing new can regress. Every open Major item still needs Karthik's facts or files.**

Method: full `python3 tools/check.py . agents/shots` ran to completion (373 lines, no non-OK lines). I viewed Home phone light (full page), Home desktop light (full page) and ARGUS phone dark. I grepped for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED: web.dev optimize-lcp, w3.org WCAG 2.2 target-size-minimum, MDN lazy loading. All three returned "permission request not answered"; not retried.
- The three-source rule is unmet for the thirteenth cycle running, so I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" with highlighter, stamped results, orbit plate captioned "not to scale", the SpongeBob aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Flat paper, ink rules, one left edge, hard-shadow Resume button, inverted-print dark theme. Against: rows 04 to 09 are a uniform text run; the desktop right column ends well above the buttons.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, OG and Twitter tags, sitemap, robots.txt, Person JSON-LD. Against: wixstatic appears in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, landing 3, snake 3, argus/index/projects/raftar/tethered 2 each; 404 none); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede linking to the lead project, Resume and LinkedIn. ARGUS page has breadcrumb, "See also" and a pager that ends with "End of the list". Against: no mailto anywhere; footer says "message me on LinkedIn"; no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second line, the SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met.
- Not AI-looking: met at 2/10.
- The file has no new notes. I agree with the designer's declines that need owner facts.

## Previous cycle's fixes
- Cycle 342 made none. The cycle 338 changes (lede names aerobraking; phone "For the record" above Projects) still hold in today's screenshots.

## Findings, ranked
1. **Major, status reads stale.** Home subhead says "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025" (phone and desktop). Today is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line.
2. **Major, Snake page is thin.** Title, two sentences, one external link, then the pager. Home names snake robots as his CMU research. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs; the resume link is a filesusr.com address. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** LinkedIn only; GitHub is code, not contact. A professor without LinkedIn cannot write. Owner's call; designer notes a mailto would publish an address the brief forbids without owner consent.
5. **Major, ARGUS is two short paragraphs** (seen on phone dark). It says what the mission aims to do and why, but not whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp** on Home. One-line results would balance the list. Owner facts.
7. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image. (Taste/practice, not verified against sources this cycle.)
8. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
9. **Nit, desktop "For the record" column ends early** beside the buttons. Taste; accepted decline, not reopened.
10. **Nit, tooling.** The full check takes about 12 minutes; `--quick` exists but critic.md does not mention it. Owner to edit critic.md and permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

Total: 11 findings (5 Major, 5 Minor/Nit, 1 idea).

## Good, must not regress
- Lede that names the lead project and links to it, agreeing with the "Start here" mark on row 01.
- Struck "three weeks to 15 minutes" highlight; stamped result tags; orbit plate with "not to scale" caption.
- Flat paper palette, ink rules, double rule under header and above footer, hard-shadow Resume button.
- Dark theme as inverted print; skip link; previous/next pager and breadcrumb on project pages.
- DM Serif Display with Source Serif 4, mono only for tags and dates; local fonts.
- Per-page titles, descriptions, canonical, OG/Twitter, sitemap, robots.txt, JSON-LD.
- The automated check suite passing in full.

## Verdict
The site commits to its retro print direction and reads as authored, not generated. Three cycles in a row have changed nothing because every open Major finding needs the owner's own facts or files: a status line, results for Snake and ARGUS, original media and resume off Wix, and a decision on a second contact route. Further design work yields little until Karthik supplies them. The Wix dependency is the biggest long-term risk, since images, resume and LCP all depend on it. The critic's own web research is again blocked, so no outside source backs this report.

# Critique, 2026-11-30 (cycle 229)

Method: ran `python3 tools/check.py . agents/shots` (zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark and snake-robots phone-light. Read LOG.md (tail), user-critique.md (unchanged since 2026-10-22) and the prior critique. Edited no site files. No site file has changed since the last cycle (git log shows only agents/ log commits). Wix images and Google Fonts are blocked in the sandbox, so photos are absent and serifs render as fallbacks (environment limit).

## Sources consulted
Research was attempted but mostly blocked this cycle, so nothing below is freshly quoted:
- WebFetch of w3.org WCAG 2.2 focus-appearance, web.dev optimize-cls and MDN prefers-reduced-motion: all three blocked by the permission layer (PROVENANCE_REQUIRED). Not read.
- WebSearch "NN/g portfolio hiring managers" returned only LinkedIn profiles and one third-party summary: https://medium.com/theuxblog/what-do-recruiters-and-hiring-managers-look-for-in-a-ux-portfolio-2ed9e7c1c207 (listed, snippet only, not read; secondary source).
Pointers carried from earlier cycles, not re-verified: NN/g portfolio guidance https://www.nngroup.com/videos/ux-portfolios-hiring/ ; web.dev CLS https://web.dev/optimize-cls/ ; WCAG 2.2 target size https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html.
This misses the "three sources each cycle" rule; the cause is the tool block, not a choice.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip or card trio. Ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", stamps, Fig. 1 plates. Residual (taste): nine project pages share one skeleton. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Paper-and-ink system coherent in both themes, strong name/hero hierarchy, no overflow. Weak (taste): desktop right column ragged (row 06 stacks two stamps, several rows have none); on the snake page the Fig. 1 plate dominates a page with little text. Type pairing unjudged (fallback fonts).
- SEO: 7/10, unchanged. Unique titles, canonical, absolute og:image, JSON-LD, sitemap, robots, 404 present. Weak: one shared OG card; unsized images; robots.txt under a project-site subpath (host limit). Not verifiable offline: indexing, live OG rendering.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. 99 s stamp, struck-through highlight, "Sheet N of 9 · NTS". No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper tones).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
No site file changed; screenshots show no regression.

## Ranked findings
1. Major (UX, credibility). Home subhead reads "MS Mechanical Engineering, Carnegie Mellon University" with no dates or status; About gives 2023 to 2025 and today is 2026-11-30. A recruiter cannot tell whether he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home, while the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down (phone-light index). Owner picks the lead.
3. Major (content). Snake is the lead project and the thinnest page (viewed): lede, one "Why snake robots" paragraph, a schematic labelled "illustrative". No method, result or number, while the blurb says "I implemented". Owner must supply what he did and what happened.
4. Major (robustness, performance). About 50 wixstatic or filesusr references across 13 pages, including the resume PDF; images lack width and height (CLS risk, link rot, dead Resume link if Wix closes). Needs local copies from the owner; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline and the Method reads in third person, so his contribution is unclear. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (consistency, performance). Footer says "one stylesheet, no framework" and names fonts loaded from Google Fonts (third-party, render-blocking CSS). Self-host WOFF2 with `font-display: swap` once files exist.
7. Minor (UX). Phone header has Home, About, Projects and the theme toggle only; Resume and LinkedIn are in the hero and footer. On project pages contact is reachable only at the footer. Trade-off: header width. Desktop header already carries Resume, LinkedIn, GitHub.
8. Minor (UX). Aerobraking is very long on phone with no "My part" summary near the top. Add after finding 5.
9. Minor (visual, taste). Ragged desktop right column of the project list. Previously declined.
10. Minor (SEO). Shared OG card for every page; sitemap submission is an owner action.
11. Minor (content). Tricycle page voice is passive with no subheads. Owner call.
12. Nit (content). Quadrotor-sysid leads with theory rather than the fitted result. Owner fact.
13. Nit (UX). Footer says "message me on LinkedIn" though GitHub and Resume sit beside it. Owner constraint.
14. Nit (process). Findings 1 to 5 have repeated for 20+ cycles; the loop is blocked on owner input (status, lead project, snake result, image files, resume.pdf). More cycles add nothing until the owner supplies them.

## Good, must not regress
- Ruled-list Home with "For the record" ledger; no card trio, no stats strip.
- Struck-through "three weeks to 15 minutes", 99 s stamp, "Fig. 1" plates, "Sheet N of 9 · NTS" captions.
- Project pages: "The question" lead, Lab/Advisor ledger, "More on" link, Previous/Next with a teaser.
- Warm paper palette with matching dark theme; hard offset shadows; honest ink borders; 44px tap targets.
- About: dated education and experience with concrete, specific bullets.

## Overall verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2). Nothing broke this cycle. The remaining weaknesses are content and asset gaps only the owner can fill: current status and dates, the lead project, a real result for the snake work, his contribution on aerobraking, a source for the Ferrari claim, and local copies of images and the resume. Until those arrive, further design cycles will mostly restate the same findings.

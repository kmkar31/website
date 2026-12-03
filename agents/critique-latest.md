# Critique, 2026-12-03 (cycle 247)

Method: ran `python3 tools/check.py . agents/shots` (78 screenshots, rc=0, zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-light, snake-robots phone-dark and about tablet-dark. Read critic.md, LOG.md (through cycle 246), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
- web.dev, Fetch Priority API (fetched): https://web.dev/articles/fetch-priority. fetchpriority="high" on the LCP image is the right call (their test: LCP 2.6 s to 1.9 s). The site does this on the quadrotor-landing hero and already preconnects to static.wixstatic.com there. No regression.
- W3C, WCAG 2.2 Focus Not Obscured (2.4.11): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html. Search results only; page fetch was blocked (PROVENANCE_REQUIRED, not retried). Relevant to the sticky header; build.py sets scroll-padding-top:80px, which is the usual mitigation. tools/focus_check.py exists. No finding.
- NN/g, UX Portfolios: What Hiring Managers Look For: https://www.nngroup.com/videos/ux-portfolios-hiring/. Search listing only, page not fetched. It supports findings 1 to 3: reviewers want the candidate's own role and outcome stated per project.
Two of three sources were not read in full, so they inform framing only; no finding depends on them.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbers, "FOR THE RECORD" ledger. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Paper, ink and hard-shadow system holds in light and dark at all widths; phone index is clean and uncramped.
- SEO: 7/10, unchanged. Unique titles and descriptions, canonical, OG with absolute og:image and dimensions, JSON-LD, sitemap, robots, 404. Weak: one shared OG card, hotlinked images without width/height, 10 of 11 sitemap lastmod values identical (2026-11-30). Not verifiable offline: live og:image, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment since cycle 1x.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met.
2. Must not look AI-generated: met (score 2). No new owner notes.

## Regression check
Site is visually identical to last cycle. No overflow, contrast or layout regression in the screens viewed.

## Process note
Findings 1 to 4 have been declined as owner-only facts for 25+ cycles and rebuilds produce no diff. The loop will not converge until the owner answers the questions at the end. Recommend pausing it.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) has no dates or status; About says 2023 to 2025 and today is 2026-12-03, so a reader cannot tell whether he has graduated, is working or is available. The About page's dates now make the Home line look stale. Owner fact needed (build.py has a STATUS hook).
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads; the "Start here" tag sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light, y roughly 1300 of 2000 in the shot). Owner picks one.
3. Major (content). Snake page (row 01; snake-robots phone-dark) has a question, a schematic marked "Module count is illustrative" and one paragraph, with no method, result or number. The blurb says "I implemented" but nothing shows what. The thinnest page leads the list. Owner must supply a method or result.
4. Major (robustness, performance). All project images (for example the quadrotor-landing hero) and the Resume PDF load from static.wixstatic.com without width/height. LCP, CLS and the Resume link depend on a third party. Needs owner-supplied local files; do not guess dimensions.
5. Minor (content). Aerobraking "46 orbits to target" has no baseline, and the page credits "Falcone et al." so his own contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (content). ARGUS (row 02) reads as a placeholder: "we", no result, no stated role. Add his contribution or demote.
7. Minor (UX). Phone header has no contact link (Home, About, Projects, toggle); contact is footer-only, while desktop shows Resume, LinkedIn and GitHub in the header. The hero carries Resume and LinkedIn on the first phone screen, which softens this.
8. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
9. Minor (visual, taste). Stamps on rows 04 to 07 only; row 06 stacks plate, stamp and "Start here" and dominates the list (index desktop-light). Rows 01 to 03, 08 and 09 look bare beside them.
10. Minor (SEO). Shared OG card for all pages; sitemap lastmod is nearly uniform (rebuild date, not content date); no metric-matched fallback for Google Fonts.
11. Nit (visual, taste). Index desktop: the Home "For the record" ledger is narrower than the hero text and ends well above the buttons, leaving a loose right column; harmless.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honoring prefers-reduced-motion.
- A second 404 line citing the submarine's 99 s limit.
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language (about tablet-dark reads well).
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight (consistent on Home and About).
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" links and Next/Previous with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About's dated entries; 44px targets.
- Honest figure caption ("Module count is illustrative"); Fig. 1 and the pad ledger on quadrotor-landing.
- fetchpriority and preconnect on the LCP image.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). Nothing designer-doable of substance remains. UX stays at 6 for content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, pages that hide his own contribution, and media and resume hosted on Wix without dimensions. Source research was partly blocked, so citations are thinner than the brief asks.

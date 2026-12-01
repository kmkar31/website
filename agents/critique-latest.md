# Critique, 2026-12-01 (cycle 237)

Method: ran `python3 tools/check.py . agents/shots` to completion (all pages OK, only sandbox image-not-loaded notes; it needs more than 2 minutes). Viewed index phone-dark, projects desktop-light, aerobraking phone-light, quadrotor-sysid tablet-dark, 404 phone-light (new this cycle; last cycle viewed other shots). Measured the 404 footer position with Playwright at 390x844. Checked head tags, robots.txt, og:image and alt text in the repo HTML. Read LOG.md (tail), user-critique.md (unchanged since 2026-10-22), previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit).

## Sources consulted
Web access was blocked again: WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html returned PROVENANCE_REQUIRED (permission unanswered); not retried, per the tool's instruction. The earlier web.dev CLS fetch was blocked the same way. Zero of the three required sources were read this cycle, a shortfall against the brief. The only outside claim relied on is from memory and unverified here: WCAG 2.2 SC 2.5.8 exempts inline links (https://www.w3.org/TR/WCAG22/#target-size-minimum). The new finding below (footer position) is measured, not source-dependent.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: "For the record" ledger, struck-through "three weeks" to "15 minutes", rotated stamps with real facts, sheet numbering ("SHEET 6 OF 9 . NTS"), a 404 that says "This page failed to land on the target." Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Paper/ink system is coherent in both themes. Sysid tablet-dark (new view) holds: large figure plate, clear headings. One new unfinished area: the 404 footer (finding 6).
- SEO: 7/10, unchanged. Every page has title, og:image (absolute), canonical-style tags (4 og/twitter matches per page), 404 has noindex, robots.txt points to the sitemap. Still one shared OG card; project images lack width/height; not re-audited for JSON-LD per project.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. The 404 line is a genuine touch. No new moment elsewhere.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat paper, hard shadows, no blur).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycles 233 to 236 changed a footer sentence and a preconnect only. No regressions in the five shots viewed. The footer finding below is not a regression; it predates this cycle.

## Process note
Findings 1 to 5 have been declined as owner facts for about 13 cycles. The designer cannot lift UX above 6 alone; the loop should pause on the owner questions at the end rather than rebuild with no diff. Finding 6 is the only new, designer-fixable item.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status (index phone-dark, first screen). About gives 2023 to 2025 and today is 2026-12-01, so a visitor cannot tell whether he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home and Projects, while "Start here" sits on row 06 (aerobraking), about three phone screens down (index phone-dark). Owner picks one.
3. Major (content). Snake, the row-01 project, is the thinnest page: a question, a generic "Why snake robots" paragraph, no method, result or number, yet the blurb says "I implemented". Its Fig. 1 plate is a schematic marked illustrative. Owner must supply method, result, or a real photo or plot.
4. Major (robustness, performance). Media and the Resume PDF are still hotlinked from Wix on every project page (e.g. snake-robots first image, fetchpriority=high, no width/height, so LCP and CLS depend on a third party). If Wix breaks, figures and the Resume link die. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" (stamp, home blurb) has no baseline. The page body (phone-light) speaks as "Falcone et al. simulated..." so his contribution is invisible, while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (visual polish, designer-fixable). The 404 page on a 390x844 phone ends its footer at y=569, leaving about 275px of bare paper below the dark footer band (404-phone-light screenshot; measured body height 569 vs 844 viewport). Reads as unfinished and breaks the footer-as-anchor pattern. Fix: make `body` a flex column with `min-height:100dvh` and `main{flex:1}` so the footer sits at the bottom. Short pages elsewhere should be checked for the same thing.
7. Minor (readability). Aerobraking is the longest page, with long prose runs and few figures (phone-light); taste.
8. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs measured metrics with network access.
9. Minor (UX). Phone header has no contact link (Home, About, Projects, theme toggle only). Contact is footer-only, at the bottom of a long page, while desktop gets Resume, LinkedIn and GitHub in the header. A short LinkedIn icon would be one tap.
10. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
11. Minor (visual, taste). Projects desktop-light: stamps appear only on rows 04 to 07, and row 06 stacks two stamps plus "Start here" so it dominates a list that is otherwise flat. Either every row gets a plate or stamps stay rare.
12. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
13. Nit (content). Tricycle page has no subheads; sysid leads with theory ("Background") over the fitted result, and its "Question" line ("How do we build accurate yet lightweight mathematical models for our system?") is generic and uses "we".

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honouring prefers-reduced-motion (the project page already has a countdown).
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.
- 404 already jokes about missing the target; a second line citing the submarine's 99 s limit would extend the bit using an existing fact.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" and Previous/Next navigation with a fact per neighbour; skip link; 404 copy and noindex; sitemap, JSON-LD, OG tags; trimmed footer; About page's dated, scannable education and experience; 44px header, button and filter targets.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project with a schematic and no result, two competing best-project signals, and an aerobraking page that borrows a paper's voice. Media and the resume still depend on Wix. Nothing regressed. The one new, fixable defect is the 404 footer floating mid-screen on tall phones. Research was blocked again, so no new best-practice citations were gathered; treat the sourcing as incomplete.

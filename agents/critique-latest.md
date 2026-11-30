# Critique, 2026-11-30 (cycle 230)

Method: ran `python3 tools/check.py . agents/shots` (needed a long timeout; zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-light and desktop-light, aerobraking phone-dark, about tablet-light. Read LOG.md (tail), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. `git status` is clean and no site file has changed since the last cycle. Wix images and Google Fonts do not load in the sandbox, so photos are absent and serifs render as fallbacks (environment limit, not a design bug).

## Sources consulted
Read this cycle:
- web.dev, Optimize Cumulative Layout Shift: set `width` and `height` on images and video so the browser reserves space; CSS `aspect-ratio` is the alternative. https://web.dev/articles/optimize-cls
- NN/g, 5 Steps to Creating a UX-Design Portfolio: reviewers want the problem, your role, constraints, how you reached the solution, whether it solved the problem, abandoned concepts and concrete outcomes; they very rarely read word for word, so keep it scannable. Written for UX designers, so applying it to an engineering portfolio is an analogy. https://www.nngroup.com/articles/ux-design-portfolios/
- web.dev search results listing (titles only, not read): serve images with correct dimensions https://web.dev/articles/serve-images-with-correct-dimensions ; top Core Web Vitals fixes https://web.dev/articles/top-cwv
Blocked: WebFetch of https://web.dev/articles/font-best-practices (PROVENANCE_REQUIRED). Finding 6 on fonts therefore rests on the repo's HTML, not on a freshly read source.
Carried from earlier cycles, not re-verified: WCAG 2.2 target size https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip, card trio or glow. Specific, uneven details: ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", stamps, Fig. 1 plate. Residual (taste): nine project pages share one skeleton. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Coherent paper-and-ink system, strong name hierarchy, no overflow at phone, tablet or desktop. Weak (taste): the desktop right column is ragged (row 06 stacks two stamps, rows 01, 02, 03, 08 have none, row 04's stamp is wider than the column rhythm), and only row 06 carries a thumbnail, so the list has one orphan picture. Type pairing unjudged (fallback fonts).
- SEO: 7/10, unchanged. Unique titles, canonical, absolute og:image (assets/og.png), JSON-LD, sitemap, robots, 404 all present. Weak: one shared OG card; images unsized; robots.txt under a project-site subpath (host limit). Not verifiable offline: indexing, live OG rendering.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. 99 s stamp, struck-through highlight, "Sheet N of 9 · NTS". No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper tones, same system in dark theme).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
No site file changed; screenshots show no regression.

## Ranked findings
1. Major (UX, credibility). Home subhead reads "MS Mechanical Engineering, Carnegie Mellon University" with no dates or status; About gives 2023 to 2025 and today is 2026-11-30. A recruiter cannot tell whether he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home, while the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down. Owner picks the lead.
3. Major (content). Snake is the lead project and the thinnest page: lede, one "Why snake robots" paragraph, a schematic labelled "illustrative". No method, result or number, while the blurb says "I implemented". NN/g's case-study list (role, how you reached it, whether it solved the problem) is exactly what is missing. Owner must supply it.
4. Major (robustness, performance). Roughly 60 wixstatic or filesusr references across 13 pages (grep counts per file: aerobraking 9, sysid 7, tricycle 6, hasselhoff 6, tether 6, others 2 to 4), including the resume PDF. Images carry no `width`/`height` (e.g. snake-robots first `<img>`, which is also the `fetchpriority="high"` LCP candidate), so layout shift is likely per web.dev. Link rot and a dead Resume link if Wix closes. Needs local copies from the owner; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline and the Method reads in third person ("Falcone et al. simulated..."), so his contribution is unclear (aerobraking phone-dark screenshot). Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (performance). Footer says "one stylesheet, no framework" and the head loads Google Fonts CSS (third-party, render-blocking, though `display=swap` is set). Self-host WOFF2 once files exist. Source not re-read this cycle (blocked).
7. Minor (UX). Phone header has Home, About, Projects and the theme toggle only; Resume and LinkedIn are in the hero and footer. On project pages contact is reachable only at the footer, after the long aerobraking page (about 9000 px tall on phone). Trade-off: header width. Desktop header already carries Resume, LinkedIn, GitHub.
8. Minor (UX). Aerobraking has no "My part" summary near the top; the phone reader meets a dense Problem section before anything about him. Add after finding 5.
9. Minor (visual, taste). Ragged desktop right column and the single thumbnail on row 06. Either give every row a plate or none; previously declined as a single focal mark. I still read it as inconsistent, but it is taste.
10. Minor (SEO). Shared OG card for every page; sitemap submission is an owner action.
11. Minor (content). Tricycle page voice is passive with no subheads. Owner call.
12. Nit (content). Quadrotor-sysid leads with theory rather than the fitted result. Owner fact.
13. Nit (UX). Footer says "message me on LinkedIn" though GitHub and Resume sit beside it. Owner constraint.
14. Nit (process). Findings 1 to 5 have repeated for 20+ cycles; the loop is blocked on owner input (status and dates, lead project, snake result, image files, resume.pdf). More cycles add nothing until the owner supplies them.

## Good, must not regress
- Ruled-list Home with "For the record" ledger; no card trio, no stats strip.
- Struck-through "three weeks to 15 minutes", 99 s stamp, "Fig. 1" plates, "Sheet N of 9 · NTS" captions.
- Project pages: "The question" lead, Lab/Advisor ledger, "More on" link, Previous/Next with a teaser.
- Warm paper palette with matching dark theme; hard offset shadows; honest ink borders; 44px tap targets.
- About: dated education and experience with concrete, specific bullets (Seagate, York, Tube Investments).

## Overall verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2). Nothing broke this cycle and nothing changed. The remaining weaknesses are content and asset gaps only the owner can fill: current status and dates, the lead project, a real result for the snake work, his contribution on aerobraking, a source for the Ferrari claim, and local copies of images and the resume. Until those arrive, further design cycles will mostly restate the same findings.

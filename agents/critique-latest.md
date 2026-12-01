# Critique, 2026-12-01 (cycle 239)

Method: ran `python3 tools/check.py . agents/shots` (rc 0, zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-dark, index desktop-light and hasselhoff-submarine phone-light (views not used last cycle). Read LOG.md tail, user-critique.md (unchanged since 2026-10-22), previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox; that is an environment limit.

## Sources consulted
- NN/g, "UX Portfolios: What Hiring Managers Look For" (https://www.nngroup.com/videos/ux-portfolios-hiring/): fetched, but the summary only says 200+ hiring managers were surveyed and expectations differ by seniority; no detail used.
- NN/g, "UX design portfolios" (https://nngroup.com/articles/ux-design-portfolios/): found by search, fetch rate limited, not read.
- web.dev, optimize CLS (https://web.dev/articles/optimize-cls): blocked (PROVENANCE_REQUIRED), not retried.
Net: one source partly read, below the three required. No finding depends on an outside claim; all come from the repo or screenshots. Width/height-for-CLS remains a from-memory principle.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: "For the record" ledger, struck-through "three weeks" to "15 minutes", rotated stamps with real facts, "SHEET 2 OF 9 . NTS", the 404 line. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Paper and ink system is coherent in both themes; about desktop-dark is well ordered (ledger rules, dated entries, sticky "On this page"). The 404 footer now sits at the viewport bottom (fix confirmed on 404-phone-light), but the page above it is mostly empty paper; acceptable for a 404.
- SEO: 7/10, unchanged. Unique titles and descriptions, one h1 per page, CreativeWork plus Person JSON-LD on project pages, CollegeOrUniversity and Person on index, 12 sitemap URLs, robots.txt with sitemap, 404 noindex. Still one shared OG card, no width/height on hotlinked images. Cannot verify offline: live og:image fetch, Search Console indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. The 404 line is the only fresh moment. Nothing new elsewhere.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat paper, hard offset shadows, no blur; grain is subtle).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 238 changed no generated files. Index phone-dark, index desktop-light and hasselhoff phone-light show no overflow or regression.

## Process note
Findings 1 to 5 have been declined as owner facts for about 14 cycles. Rebuilding without those inputs yields no diff. The loop should pause until the owner answers the questions at the end.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index phone-light, first screen) has no dates or status. About says 2023 to 2025 and today is 2026-12-01, so a visitor cannot tell if he has graduated, is working, or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home and Projects, while "Start here" sits on row 06 (aerobraking), roughly the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake, the row-01 project, is the thinnest page: a question, a generic "Why snake robots" paragraph, no method, result or number, yet the blurb says "I implemented". Owner must supply method, result, or a real photo or plot.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix on every project page (e.g. ARGUS hero img: static.wixstatic.com, fetchpriority=high, no width/height), so LCP and CLS depend on a third party; if Wix breaks, figures and the Resume link die. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" (stamp and home blurb) has no baseline. The page body speaks as "Falcone et al. simulated..." so his contribution is invisible, while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (content, new view). ARGUS page (argus-mission tablet-light) is one paragraph, two ledger facts (Approach, Orbit) and a schematic figure; the "Question" line is generic ("How do we localize..." with "we"). With no result, method or his role, it reads as a placeholder, yet it is row 02 on Home. Owner: add his contribution, or demote it in order.
7. Minor (UX). Phone header has no contact link (Home, About, Projects, theme toggle). Contact is footer-only while desktop shows Resume, LinkedIn and GitHub in the header. A small LinkedIn icon would be one tap. Designer has declined as a width tradeoff; still open.
8. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); a single point of failure.
9. Minor (visual, taste). Index phone-light: stamps appear only on rows 04 to 07, and row 06 stacks a plate figure, a stamp and "Start here", so it dominates an otherwise flat list.
10. Minor (readability, taste). Aerobraking is the longest page with long prose runs and few figures.
11. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs measured metrics with network access.
12. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
13. Nit (content). Tricycle page has no subheads; sysid leads with theory ("Background") over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp could count down on press, respecting prefers-reduced-motion.
- A caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.
- A second 404 line citing the submarine's 99 s limit.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" and Previous/Next navigation with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About page's dated, scannable education and experience with sticky page index; 44px header, button and filter targets.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, and ARGUS and aerobraking pages that do not show his own contribution. Media and the resume still depend on Wix. Nothing regressed and the 404 footer fix landed. I found no new designer-fixable defect this cycle; research was blocked again, so sourcing is incomplete.

## New observations, cycle 239 (no rank change)
- Hasselhoff phone-light: the page is solid and specific, but its Testing section says it "has not yet been tested in a large body of water" and Next shows "Terminal error: 8.4 km" for aerobraking; honest and plain, keep. The one-line "Question" ("How do we develop a submarine for underwater target detection?") is generic next to the strong hook above it.
- Index desktop-light: "Start here" is a dark chip on row 06 while the red primary button says "See the projects"; two competing calls to action and still two "best project" signals (finding 2).
- Index phone-dark: rows 01 to 03 and 08 to 09 have no stamp, rows 04 to 07 do; the list reads as two tiers by accident, not by design (taste, finding 9).
- Process: this cycle again produced no designer-fixable defect. Owner inputs still gate every Major finding.

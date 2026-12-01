# Critique, 2026-12-01 (cycle 240)

Method: ran `python3 tools/check.py . agents/shots` (only sandbox image-not-loaded notes, no FAIL seen in the output tail). Viewed index phone-light, projects tablet-dark and quadrotor-landing phone-dark. Read the LOG.md tail (cycles 236 to 239), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox; that is an environment limit.

## Sources consulted
All three research fetches were blocked this cycle (PROVENANCE_REQUIRED, not retried):
- W3C, WCAG 2.2 Understanding Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- web.dev, Optimize CLS: https://web.dev/articles/optimize-cls
- MDN, prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
Net: zero sources read, below the three required. No finding relies on an outside claim; all come from the repo or screenshots. The CLS and target-size points are from memory and labelled as such.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored touches remain: the "For the record" ledger, struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbering. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Paper and ink system holds in light and dark. Projects tablet-dark is well ordered (number, stamp and tags in a right column). Index phone-light is clean with no overflow.
- SEO: 7/10, unchanged. Unique titles and descriptions, JSON-LD, sitemap, robots, 404 noindex. One shared OG card; hotlinked images have no width/height. Cannot verify offline: live og:image fetch, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment this cycle.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat paper, hard offset shadows, no blur).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 239 changed no generated files. Index phone-light, projects tablet-dark and quadrotor-landing phone-dark show no overflow or regression.

## Process note
Findings 1 to 5 have been declined as owner facts for about 15 cycles. Rebuilding without owner input yields no diff. The loop should pause until the owner answers the questions at the end.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index phone-light, first screen) has no dates or status. About says 2023 to 2025 and today is 2026-12-01, so a visitor cannot tell whether he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home and Projects, while "Start here" sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake, the row-01 project, is the thinnest page: a question, a generic "Why snake robots" paragraph, no method, result or number, yet the blurb says "I implemented". Owner must supply method, result, or a real figure.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix on every project page, so LCP and CLS depend on a third party; if Wix breaks, figures and the Resume link die. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" (stamp and home blurb) has no baseline. The page body speaks as "Falcone et al. simulated..." so his contribution is invisible, while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (content, new view). Quadrotor-landing phone-dark is strong at the top (100% success, 5.6 s, 2.5 cm error, clear Fig. 1), but below it is four unbroken prose paragraphs with no subheads or second figure, and the two landing-pad results (small pad versus large pad) are buried in the last two paragraphs. A small two-row ledger (small pad, large pad: success, platform speed) would make the trade-off scannable using numbers already on the page (taste, but uses only existing facts; this one the designer can do).
7. Minor (content). ARGUS page is one paragraph, two ledger facts and a schematic; the Question line uses "we" and states no result or his role. Reads as a placeholder yet is row 02. Owner: add contribution or demote.
8. Minor (UX). Phone header has no contact link (Home, About, Projects, theme toggle); contact is footer-only while desktop shows Resume, LinkedIn and GitHub in the header. Declined as a width tradeoff; still open.
9. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
10. Minor (visual, taste). Stamps appear only on rows 04 to 07, and row 06 stacks plate figure, stamp and "Start here", so it dominates. Index phone-light shows the two tiers clearly.
11. Minor (performance). No metric-matched font fallback; needs measured metrics with network access.
12. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
13. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp could count down on press, respecting prefers-reduced-motion.
- A caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.
- A second 404 line citing the submarine's 99 s limit.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" and Previous/Next navigation with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About page's dated entries with sticky index; 44px header, button and filter targets.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, and ARGUS and aerobraking pages that do not show his own contribution. Media and the resume still depend on Wix. Nothing regressed. The one designer-doable item is finding 6 (a results ledger on the quadrotor-landing page from numbers already present). Research was blocked again, so sourcing is incomplete.

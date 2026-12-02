# Critique, 2026-12-02 (cycle 241)

Method: ran `python3 tools/check.py . agents/shots` (zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light and desktop-dark, and quadrotor-landing desktop-light. Read LOG.md tail (cycles 235 to 240), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
Research was blocked again. The WebFetch of NN/g (https://www.nngroup.com/articles/portfolio-reviews/) returned PROVENANCE_REQUIRED and was not retried. Zero sources were read this cycle, below the required three. No finding relies on an outside claim; all come from the repo and screenshots. For reference only (unread this cycle):
- WCAG 2.2 SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- web.dev, Optimize CLS: https://web.dev/articles/optimize-cls

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: "For the record" ledger, struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbers. Residual (taste): nine pages share one skeleton. No tells moved.
- Looks good: 8/10. Paper and ink system holds in both themes. One new blemish: Fig. 1 label collision (finding 6).
- SEO: 7/10, unchanged. Unique titles, 4 OG tags with absolute og:image, JSON-LD, sitemap, robots, 404. Shared OG card; hotlinked images lack width/height. Cannot verify offline: live og:image fetch, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat paper, hard offset shadows, no blur).
2. Must not look AI-generated: met, AI-tell 2. No new notes.

## Regression check
Cycle 240 added the "Pad comparison" ledger on quadrotor-landing. It introduced a content regression (finding 5). No overflow on the pages viewed.

## Process note
Findings 1 to 4 have been declined as owner facts for about 16 cycles. Rebuilding without owner input produces no diff. The loop should pause until the owner answers the questions at the end.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) has no dates or status. About says 2023 to 2025 and today is 2026-12-02, so a visitor cannot tell whether he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads, while "Start here" sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake (row 01) is the thinnest page: no method, result or number, yet the blurb says "I implemented". Owner must supply method or result.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix on every project page; LCP, CLS and the Resume link depend on a third party. Needs owner-supplied local files; do not guess dimensions.
5. Major (content, regression from cycle 240). quadrotor-landing (desktop-light): the new "Pad comparison" ledger restates the preceding paragraph almost number for number, and the paragraph after it ("With the large landing pad ... 0.18 m/s ... significant instability") then says the large-pad result a third time. The page now carries the same facts three times in a row, and the "Large pad" cell holds a sentence, not a comparable value, so it does not work as a ledger. Fix with existing facts only: delete the first-pass large-pad sentences from the paragraph above or the trailing paragraph, or fold the trailing paragraph into the ledger's Large pad cell.
6. Minor (visual). quadrotor-landing Fig. 1: the "r = 0.8 m" label sits on the dashed circle and radius line, so the "8" is struck through by the circle (desktop-light, SVG near x=600,y=630 in the shot). Move the label below or outside the circle. Designer-doable.
7. Minor (content). Aerobraking "46 orbits to target" (stamp, home blurb) has no baseline, and the page speaks as "Falcone et al. simulated..." so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
8. Minor (content). ARGUS page reads as a placeholder though it is row 02; it uses "we" and states no result or his role. Owner: add contribution or demote.
9. Minor (UX). Phone header has no contact link (Home, About, Projects, theme); contact is footer-only, while desktop shows Resume, LinkedIn and GitHub in the header. Declined as a width tradeoff; still open.
10. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
11. Minor (visual, taste). Stamps only on rows 04 to 07; row 06 stacks plate, stamp and "Start here" so it dominates. Two tiers read clearly in index phone-light.
12. Minor (SEO, performance). Shared OG card for all pages; no metric-matched font fallback (needs real metrics with network).
13. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp could count down on press, honoring prefers-reduced-motion.
- A second 404 line citing the submarine's 99 s limit.
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language (index desktop-dark is coherent).
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" and Previous/Next with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About's dated entries; 44px header, button and filter targets.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, and pages that hide his own contribution. Media and resume still depend on Wix. The one regression is cycle 240's ledger, which triples the pad facts; fix that and the Fig. 1 label collision, both using existing content. Research was blocked again, so sourcing is incomplete.

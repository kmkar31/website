# Critique, 2026-12-02 (cycle 246)

Method: ran `python3 tools/check.py . agents/shots` (78 screenshots, rc=0, zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark and projects tablet-light. Read critic.md, LOG.md (through cycle 245), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
Source research was blocked again. WebFetch of https://web.dev/articles/optimize-lcp was refused ("PROVENANCE_REQUIRED", not answered in time) and not retried; the WCAG 2.2 target-size and NN/g portfolio pages were blocked last cycle the same way. This misses the three-source minimum in critic.md. No finding depends on a web source; each rests on the screenshots and repo HTML. Earlier cycles read web.dev Optimize CLS (https://web.dev/articles/optimize-cls).

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbers, Fig. 1 plate. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Paper, ink and hard-shadow system holds in both themes and at all three widths.
- SEO: 7/10, unchanged. Unique titles and descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404. Weak: shared OG card, hotlinked images without width/height, rebuild-date lastmod. Not verifiable offline: live og:image, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met.
2. Must not look AI-generated: met, AI-tell 2. No new owner notes.

## Regression check
Cycle 245 stacked the pad ledger on phone. No new overflow or contrast problem in the screens viewed. The site is visually identical to last cycle.

## Process note
Findings 1 to 4 have been declined as owner-only facts for 20+ cycles and rebuilds produce no diff. The loop is not converging without owner input; pause it until the questions at the end are answered.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) has no dates or status. About says 2023 to 2025; today is 2026-12-02. A visitor cannot tell whether he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads; "Start here" sits on row 06 (aerobraking), roughly the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake (row 01) has no method, result or number, yet the blurb says "I implemented". The thinnest page is first in the list. Owner must supply a method or result.
4. Major (robustness, performance). Every project image (for example the quadrotor-landing hero, fetchpriority="high", from static.wixstatic.com, no width/height) and the Resume PDF load from Wix. LCP, CLS and the Resume link depend on a third party. Needs owner-supplied local files; do not guess dimensions.
5. Minor (content). Aerobraking "46 orbits to target" has no baseline, and the page says "Falcone et al. simulated...", so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (content). ARGUS (row 02) reads as a placeholder: "we", no result, no stated role. Add contribution or demote.
7. Minor (UX). Phone header has no contact link (Home, About, Projects, toggle); contact is footer-only, while desktop shows Resume, LinkedIn and GitHub in the header. The hero carries Resume and LinkedIn on the first phone screen, which softens this.
8. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
9. Minor (visual, taste). Stamps on rows 04 to 07 only; row 06 stacks plate, stamp and "Start here" and dominates the list (projects tablet-light).
10. Minor (SEO). Shared OG card for all pages; no metric-matched fallback for Google Fonts; lastmod is a rebuild date.
11. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.
12. Nit (visual, taste). Phone project rows put the sheet number and category after the blurb, so the mono metadata trails each entry while desktop puts it in a right column; consistent enough, but rows 01 to 03 and 08 to 09 look bare next to stamped rows.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honoring prefers-reduced-motion.
- A second 404 line citing the submarine's 99 s limit.
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" links and Previous/Next with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About's dated entries; 44px header, button and filter targets.
- Fig. 1 on quadrotor-landing; results stated once plus the pad ledger.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). Nothing designer-doable of substance remains. UX stays at 6 for content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, pages that hide his own contribution, and media and resume still hosted on Wix without dimensions. Source research was blocked again, so citations are thinner than the brief requires.

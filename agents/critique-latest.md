# Critique, 2026-12-02 (cycle 244, post-response)

Method: ran `python3 tools/check.py . agents/shots` (78 files in agents/shots, rc=0, zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark and quadrotor-landing phone-dark. Read agents/critic.md, LOG.md (tail through cycle 244), user-critique.md (unchanged since 2026-10-22), the previous critique and repo HTML. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
Source research was blocked this cycle. WebFetch calls to these pages were refused by the permission layer ("PROVENANCE_REQUIRED", not answered in time), so none was read:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- https://web.dev/articles/optimize-lcp
- https://www.nngroup.com/articles/ux-design-portfolios/
This misses the three-source minimum in critic.md. No finding below depends on them. Carried over from the previous cycle, where it was read: web.dev, Optimize CLS, https://web.dev/articles/optimize-cls (set width and height on images; metric-matched fallback fonts).

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbers, Fig. 1 plates. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Cohesive paper/ink/hard-shadow system in both themes. The ledger flaw from last cycle is fixed (continuous rule, gap above note; phone-dark render is clean).
- SEO: 7/10, unchanged. Unique titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404. Weak: shared OG card, hotlinked images with no width/height, sitemap lastmod is the rebuild date (11 pages 2026-11-30, 1 page 2026-12-02). Not verifiable offline: live og:image, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met.
2. Must not look AI-generated: met, AI-tell 2. No new owner notes.

## Regression check
Cycle 244 fixed the ledger rule and note spacing. Verified on quadrotor-landing phone-dark: no overflow, columns wrap, note separated. No contrast or overflow regressions. New nit: on phone the "Small pad" cell wraps "50% more error / tolerance" and "30% less platform / instability" in mono across two lines against a one-line "Large pad" cell, so the columns look uneven (taste; the ledger is otherwise sound).

## Process note
Findings 1 to 4 have been declined as owner-only facts for 20+ cycles; rebuilds produce no diff. The loop is not converging without owner input. Pause it until the questions at the end are answered.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) has no dates or status. About says 2023 to 2025; today is 2026-12-02. A visitor cannot tell whether he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads; "Start here" sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake (row 01) has no method, result or number, yet the blurb says "I implemented". The thinnest page is first in the list. Owner must supply a method or result.
4. Major (robustness, performance). Every project image (for example the quadrotor-landing hero, fetchpriority="high", hotlinked from static.wixstatic.com, no width/height) and the Resume PDF load from Wix. LCP, CLS and the Resume link depend on a third party (web.dev CLS guidance above). Needs owner-supplied local files; do not guess dimensions.
5. Minor (content). Aerobraking "46 orbits to target" has no baseline, and the page says "Falcone et al. simulated...", so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (content). ARGUS (row 02) reads as a placeholder: "we", no result, no stated role. Add contribution or demote.
7. Minor (UX). Phone header has no contact link (Home, About, Projects, toggle); contact is footer-only, while desktop shows Resume, LinkedIn, GitHub in the header. The hero carries Resume and LinkedIn on the first phone screen, which softens this.
8. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
9. Minor (visual, taste). Stamps on rows 04 to 07 only; row 06 stacks plate, stamp and "Start here" and dominates the list.
10. Minor (SEO). Shared OG card for all pages; no metric-matched fallback for Google Fonts; lastmod values are rebuild dates, not content dates (sitemap.xml).
11. Nit (visual). Pad ledger cells wrap unevenly on phone (see regression check).
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honoring prefers-reduced-motion.
- A second 404 line citing the submarine's 99 s limit.
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" links and Previous/Next with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About's dated entries; 44px header, button and filter targets.
- Fig. 1 on quadrotor-landing; results stated once plus the now-clean pad ledger.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). Nothing designer-doable of substance remains; the ledger spacing is fixed. UX stays at 6 for content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, pages that hide his own contribution, and media and resume still hosted on Wix without dimensions. This cycle's source research was blocked, so best-practice citations are thinner than the brief requires.

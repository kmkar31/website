# Critique, 2026-12-02 (cycle 242)

Method: ran `python3 tools/check.py . agents/shots` (78 screenshots, zero FAIL; only sandbox image-not-loaded notes; the run takes about 3 minutes, so run it in the background). Viewed index phone-light and quadrotor-landing desktop-light. Read agents/critic.md, LOG.md tail (cycles 235 to 241), user-critique.md (owner notes unchanged since 2026-10-22), the previous critique, index.html, robots.txt and sitemap.xml. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
Research was blocked for the third cycle in a row. WebFetch of all three URLs below returned PROVENANCE_REQUIRED (permission not answered) and was not retried. Zero sources were read, below the required three. No finding relies on an outside claim; all come from the repo and screenshots. Unread, for reference:
- WCAG 2.2 SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- web.dev, Optimize CLS: https://web.dev/articles/optimize-cls
- NN/g, portfolio reviews: https://www.nngroup.com/articles/portfolio-reviews/

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: "For the record" ledger, struck-through "three weeks" to "15 minutes", stamps that carry facts, sheet numbers, plate figures. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10. Cycle 241 fixed the Fig. 1 label (now "r = 0.8 m" sits clear to the right of the circle). Paper, ink and hard shadows hold in both themes.
- SEO: 7/10, unchanged. Unique titles and descriptions, canonical, OG and Twitter tags with absolute og:image (1200x630), JSON-LD, sitemap, robots, 404. Shared OG card; hotlinked images without width/height. Cannot verify offline: live og:image fetch, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat paper, hard offset shadows, no blur).
2. Must not look AI-generated: met, AI-tell 2. No new owner notes.

## Regression check
Cycle 241 removed the triple restatement on quadrotor-landing and fixed the Fig. 1 label; confirmed in the desktop-light render. A smaller duplication remains (finding 5). No overflow, no contrast or tap-target failures on any page.

## Process note
Findings 1 to 4 have been declined as owner facts for 17 cycles and each rebuild now produces no diff. The loop is not converging without owner input; pause it until the questions at the end are answered.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) has no dates or status. About says 2023 to 2025 and today is 2026-12-02, so a visitor cannot tell whether he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads, while "Start here" sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake (row 01) is the thinnest page: no method, result or number, yet the blurb says "I implemented". Owner must supply method or result.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix (static.wixstatic.com, filesusr.com) on every project page and in the home header. LCP, CLS and the Resume link all depend on a third party. Needs owner-supplied local files; do not guess dimensions.
5. Minor (content). quadrotor-landing: the "Small pad" cell of the Pad comparison ledger still repeats the paragraph just above it (50% tolerance, 30% instability, 100% below 0.25 m/s, 5.6 s, 2.5 cm), so the figures appear twice, 40 px apart. The "Large pad" cell is a sentence, not a comparable value, so the ledger does not read as a table. Either trim the paragraph to the setup and let the ledger carry results, or drop the ledger. Existing facts only.
6. Minor (content). Aerobraking "46 orbits to target" (stamp, home blurb) has no baseline, and the page speaks as "Falcone et al. simulated...", so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
7. Minor (content). ARGUS (row 02) reads as a placeholder: uses "we", no result, no stated role. Owner: add contribution or demote.
8. Minor (UX). Phone header has no contact link (Home, About, Projects, theme toggle); contact is footer-only, while desktop shows Resume, LinkedIn and GitHub in the header. Declined as a width tradeoff; still open. The home hero does carry Resume and LinkedIn text links on the first screen, which softens it.
9. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure, and the footer says "message me on LinkedIn" with no fallback.
10. Minor (visual, taste). Stamps only on rows 04 to 07; row 06 stacks plate, stamp and "Start here", so it dominates the list. Two tiers read clearly in index phone-light.
11. Minor (SEO, performance). Shared OG card for all pages; no metric-matched font fallback for DM Serif Display and Source Serif 4 (needs real metrics with network). Sitemap lastmod values are all rebuild dates, not content dates.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp could count down on press, honoring prefers-reduced-motion.
- A second 404 line citing the submarine's 99 s limit.
- Caption under row 06's "Fig. 1 . Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" links and Previous/Next with a fact per neighbour; skip link; 404 copy, noindex and bottom-anchored footer; sitemap, JSON-LD, OG tags; About's dated entries; 44px header, button and filter targets.
- Fig. 1 on quadrotor-landing now legible (label clear of the circle).

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). Cycle 241 cleared the two design-side defects. UX stays at 6 for content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, pages that hide his own contribution, and media and resume still hosted on Wix. The only designer-doable item left is the small duplication in the pad ledger. Research was blocked again, so sourcing is incomplete; until the owner supplies facts and files, further cycles will mostly re-rank the same items.

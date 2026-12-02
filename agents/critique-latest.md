# Critique, 2026-12-02 (cycle 243, post-response)

Method: ran `python3 tools/check.py . agents/shots` (63 screenshots written, zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-light, snake-robots phone-dark and quadrotor-landing desktop-light. Read agents/critic.md, LOG.md (through cycle 243), user-critique.md (unchanged since 2026-10-22), the previous critique, and the repo HTML. Edited no site files. Wix images and Google Fonts do not load in the sandbox; environment limit.

## Sources consulted
- web.dev, Optimize Cumulative Layout Shift (read): https://web.dev/articles/optimize-cls . It says to always set width and height on img and video, or use CSS aspect-ratio when attributes are not possible. It also recommends a close fallback font, size-adjust and override descriptors, and font-display: optional.
- NN/g, UX design portfolios (search result only; fetch was rate limited, page not read): https://nngroup.com/articles/ux-design-portfolios/
- NN/g video, UX portfolios: what hiring managers look for (title only, not read): https://www.nngroup.com/videos/ux-portfolios-hiring/
Only the web.dev page was actually read; that is under the three required. No finding depends on the unread pages.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: struck-through "three weeks" to "15 minutes", fact-bearing stamps, sheet numbers, Fig. 1 plates. Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10. Paper, ink and hard shadows are cohesive in both themes. Weak spot: the pad ledger spacing (finding 5).
- SEO: 7/10, unchanged. Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 present. Weak: shared OG card, hotlinked images without dimensions, rebuild-date lastmod. Not verifiable offline: live og:image fetch, indexing.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met.
2. Must not look AI-generated: met, AI-tell 2. No new owner notes.

## Regression check
Cycle 243 removed the Fig. 1 restatement, trimmed the ledger and added a serif note. Duplication is gone. It left a small spacing flaw (finding 5). No overflow or contrast failures seen.

## Process note
Findings 1 to 4 have now been declined as owner facts for about 19 cycles; rebuilds produce no diff. The loop is not converging without owner input. Pause it until the questions at the end are answered.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, phone and desktop) gives no dates or status. About says 2023 to 2025; today is 2026-12-02. A visitor cannot tell if he has graduated, is working or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads; "Start here" sits on row 06 (aerobraking), about the fifth phone screen down (index phone-light). Owner picks one.
3. Major (content). Snake (row 01, snake-robots phone-dark) has no method, result or number. The page is a question, a schematic marked "Module count is illustrative" and a "Why snake robots" paragraph, yet the blurb says "I implemented". The thinnest page sits first on the list. Owner must supply method or result.
4. Major (robustness, performance). Every project image (for example snake-robots, with fetchpriority="high" on the hotlinked hero) and the Resume PDF load from Wix. No img has width/height (web.dev: reserve space or CLS results). LCP, CLS and the Resume link depend on a third party. Needs owner-supplied local files; do not guess dimensions. Cannot be fixed by design alone.
5. Minor (visual, designer-doable). quadrotor-landing desktop-light, Pad comparison: the hairline under the two ledger columns stops short of the gutter in two segments, and the serif note starts directly under the rule with no gap, so it reads as a caption stuck to the rule rather than a separate note. Add about 12 to 16 px above the note, or run one continuous rule. The Small pad column has two lines and Large pad one, so the columns still look uneven.
6. Minor (content). Aerobraking "46 orbits to target" has no baseline, and the page speaks as "Falcone et al. simulated...", so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
7. Minor (content). ARGUS (row 02) reads as a placeholder: uses "we", no result, no stated role. Owner: add contribution or demote.
8. Minor (UX). Phone header has no contact link (Home, About, Projects, theme toggle); contact is footer-only, while desktop shows Resume, LinkedIn and GitHub in the header. The hero carries Resume and LinkedIn on the first phone screen, which softens this. Width tradeoff; still open.
9. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure with no fallback.
10. Minor (visual, taste). Stamps on rows 04 to 07 only; row 06 stacks plate, stamp and "Start here" and dominates the list. Two tiers read clearly.
11. Minor (SEO, performance). Shared OG card for all pages. Fonts load from Google Fonts with display=swap and no metric-matched fallback; web.dev recommends size-adjust and override descriptors, which need real font metrics (network). Sitemap lastmod values are rebuild dates.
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
- Fig. 1 on quadrotor-landing legible, "r = 0.8 m" clear of the circle; results now stated once plus a short ledger.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in ARGUS and aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
Coherent, retro, matte and clearly authored (AI-tell 2, looks 8). The only designer-doable work left is the ledger spacing (finding 5). UX stays at 6 for content gaps only the owner can fill: no status line, a lead project with no result, two competing best-project signals, pages that hide his own contribution, and media and resume still hosted on Wix without dimensions.

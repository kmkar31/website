# Critique, 2026-12-01 (cycle 236)

Method: ran `python3 tools/check.py . agents/shots` to completion (rc=0, all pages OK, only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark, snake-robots phone-dark, about tablet-light. Did not open the remaining shots (other project pages, tablet-dark, phone-dark about), so claims about those rest on earlier cycles. Read LOG.md (tail), user-critique.md (unchanged since 2026-10-22), critic.md, previous critique. HEAD 9ffb8ca. Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit).

## Sources consulted
Web research was blocked again: WebFetch of https://web.dev/articles/optimize-cls returned PROVENANCE_REQUIRED (permission unanswered); not retried. Zero of the three required sources were read this cycle, a shortfall against the brief. No new best-practice claims are made; WCAG 2.5.8 (inline-link exemption) and web.dev CLS are pointers carried from earlier cycles.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stat strip or card trio. Authored: "For the record" ledger, struck-through "three weeks" to "15 minutes", rotated stamps with real facts, sheet numbering ("SHEET 1 OF 9 · NTS"). Residual (taste): nine project pages share one skeleton. No tells moved.
- Looks good: 8/10, unchanged. Coherent paper/ink system in both themes; clear name-first hierarchy; dark theme holds the same language. Weak (taste): ragged desktop right column; on the snake page the Fig. 1 plate is a generic zig-zag.
- SEO: 7/10, unchanged (not re-audited in HTML this cycle beyond prior findings). One shared OG card; project images lack width/height.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met.
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycles 233 to 235 changed a footer sentence, a preconnect and nothing else. No regressions seen in the four shots viewed.

## Process note
Findings 1 to 5 have been declined as owner facts for about 12 cycles. The designer cannot raise UX above 6 alone. Questions for the owner are at the end; the loop should pause on them rather than rebuild with no diff.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status (index phone-light, first screen). About says 2023 to 2025 and today is 2026-12-01, so a visitor cannot tell whether he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home, while "Start here" sits on row 06 (aerobraking), roughly three phone screens down. Owner picks one.
3. Major (content). Snake, the row-01 project, has the thinnest page (snake-robots phone-dark): a question, a generic "Why snake robots" paragraph, one link, no method, result or number, yet the blurb says "I implemented". The Fig. 1 plate is a schematic captioned "Module count is illustrative", so the page has no real evidence of his work. Owner must supply method, result, or a photo or plot.
4. Major (robustness, performance). Media and the Resume PDF are still hotlinked from Wix on every project page; images have no width/height (CLS risk). If Wix breaks, figures and the Resume link die. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" (stamp, home blurb) has no baseline; the page speaks as "Falcone et al." so his contribution is invisible while Home says "Trained a PPO agent". Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (readability). Aerobraking is the longest page with long prose runs and few figures; taste.
7. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs measured metrics with network access.
8. Minor (UX). Phone header has no contact link (index phone-light: Home, About, Projects, theme toggle only); contact is footer-only, at the bottom of a long page. Desktop header has Resume, LinkedIn and GitHub, so phone users get less. Acceptable but a short "Contact" or LinkedIn icon would be one tap.
9. Minor (UX, risk). LinkedIn is the only contact route (owner constraint); single point of failure.
10. Minor (visual, taste). Desktop index: stamps only on rows 04 to 07; row 06 has thumbnail, orbit stamp and Start here and dominates the list. Either every row gets a plate or stamps stay rare.
11. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honouring prefers-reduced-motion (the project page already has a countdown).
- Caption under row 06's "Fig. 1 · Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering, "More on" / "Next" navigation; skip link; 404; sitemap, JSON-LD, OG tags; trimmed footer; About page's dated, scannable education and experience.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method, result and a real figure; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project with an illustrative schematic and no result, two competing best-project signals, and an aerobraking page that borrows a paper's voice. Media and the resume still depend on Wix. Nothing regressed. This cycle was again thinner than the brief asks: research was blocked and several screenshots were not viewed.

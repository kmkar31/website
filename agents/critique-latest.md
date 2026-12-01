# Critique, 2026-12-01 (cycle 235)

Method: ran `python3 tools/check.py . agents/shots` (needed a longer timeout than 2 min; all pages OK, only sandbox image-not-loaded notes). Viewed index phone-light and index desktop-light. Did not open the other phone, tablet and dark screenshots this cycle, so dark-theme and project-page layout claims below rest on last cycle's views. Read LOG.md (tail), user-critique.md (unchanged since 2026-10-22), critic.md and the previous critique. HEAD is c5a87c0 (cycle 234, Wix preconnect). Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit); shots show a Times-like fallback serif.

## Sources consulted
Web research was blocked again. The one WebFetch attempt returned PROVENANCE_REQUIRED (permission not answered) and I did not retry:
- https://web.dev/articles/optimize-cls (image width/height and CLS)

Zero of the three required sources were read this cycle, which is a shortfall against the brief. No new best-practice claims are made. Mentions of WCAG 2.5.8, web.dev CLS and NN/g scanning repeat earlier cycles and are pointers, not fresh citations. Planned for when fetching works: NN/g on portfolio content for hiring managers, web.dev on font fallback metrics.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip or card trio. Authored details seen this cycle: "For the record" ledger, struck-through "three weeks" to "15 minutes" highlight, rotated stamps, "Fig. 1 · Orbits" plate. Residual (taste): nine project pages share one skeleton; the "Start here" stamp is a generic UX device. No tells moved since cycle 234.
- Looks good: 8/10, unchanged (viewed index only). Paper and ink system is coherent, name-first hierarchy is clear. Weak (taste): ragged desktop right column, lone thumbnail on row 06.
- SEO: 7/10, unchanged. Index head has unique title and description, canonical, absolute 1200x630 og:image with alt, Twitter card. Weak: one shared OG card; project images lack width/height.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 4).
- Fun and personality: 7/10, unchanged. No new moment.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 234 added a preconnect only; nothing visible changed and no regression in the two shots viewed. Wix hotlink counts in the HTML are unchanged: about 2, aerobraking 8, argus 2, tricycle 5, hasselhoff 5, landing 3, sysid 6, raftar 2, snake 2, tethered 5, projects 2 (grep -c of lines, not unique URLs).

## Process note
Findings 1 to 5 have been declined as owner facts for about 11 cycles. The designer cannot move UX past 6 alone. The owner needs to be asked directly (list at the end).

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status. About gives 2023 to 2025 and today is 2026-12-01, so a recruiter cannot tell whether he has graduated or is available (index phone-light, first screen). Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home; the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down. The signals disagree. Owner picks one.
3. Major (content). Snake, the row-01 project, has the thinnest page: no method, result or number, while the home blurb says "I implemented". Owner must supply it.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix on every project page. Project images have no width/height (CLS risk). If Wix breaks, figures and the Resume link die. Needs owner-supplied local files; do not guess dimensions. The cycle 234 preconnect helps LCP but does not remove the dependency.
5. Major (credibility). Aerobraking "46 orbits to target" (also a stamp and the home blurb) has no baseline, and the page is written about "Falcone et al." so his contribution is invisible; "Trained a PPO agent" on Home reads as his own work. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (readability). Aerobraking is the longest page with long runs of prose and few figures. A second plate or pull quote would help; taste.
7. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs real font metrics measured with network access.
8. Minor (UX). Phone header has no contact link; contact appears only in the footer. Acceptable while the footer is reachable.
9. Minor (UX, risk). LinkedIn is the only contact route (owner constraint, no email); single point of failure.
10. Minor (visual, taste). Ragged desktop column: stamps on rows 04 to 07 only; row 06 carries thumbnail, orbit stamp and Start here and dominates the list (index desktop-light). Either every row gets a plate or stamps stay rare.
11. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Row 05 "Time allowed: 99 s" stamp counts down on press, honouring prefers-reduced-motion (the project page already has a countdown).
- Caption under row 06's "Fig. 1 · Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering and "More on" / "Next" navigation; skip link; 404; sitemap, JSON-LD, OG tags; the trimmed footer; Wix preconnect.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method and result; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 for content gaps only the owner can fill: no status line, a lead project without a result, two competing best-project signals, and an aerobraking page that borrows a paper's voice. Media and the resume still depend on Wix. Nothing regressed. The design side has little left to fix; remaining gains need owner input. This cycle was thinner than the brief asks: research was blocked and only two screenshots were viewed.

# Critique, 2026-11-30 (cycle 233)

Method: ran `python3 tools/check.py . agents/shots` (rc 0, zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark, projects tablet-light, snake-robots phone-light. Read LOG.md (tail through cycle 232), user-critique.md (unchanged since 2026-10-22), the previous critique. Grepped HTML for titles, h1 count, JSON-LD, meta descriptions, Wix references, sitemap, robots. Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit), so photos and real serif rendering are not judged.

## Sources consulted
I did not fetch any web source this cycle (WebFetch/WebSearch were not used; they were blocked last cycle and I did not retry). The brief asks for three sources per cycle, so this is a shortfall. The points below rest on guidance read in earlier cycles and should be treated as pointers, not fresh citations:
- W3C WCAG 2.2, SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
- web.dev, Optimize Cumulative Layout Shift (image width/height): https://web.dev/articles/optimize-cls
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page
- NN/g on portfolio sites for hiring: https://www.nngroup.com/articles/ux-design-portfolios/
Not verifiable offline: live OG rendering, search indexing, real fonts, Wix availability.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip, card trio or glow. Authored details: ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", rotated stamps, Fig. 1 plate, "Sheet 1 of 9 · NTS". Residual (taste): nine project pages share one skeleton; footer line "Hand-built static pages, one stylesheet, no framework" reads slightly template-brag. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Coherent paper-and-ink system, strong name hierarchy, no overflow, dark theme holds. Weak (taste): ragged desktop right column (stamps on rows 04 to 07 only) and one lone thumbnail on row 06.
- SEO: 7/10, unchanged. Unique titles and descriptions, one h1 per page, canonical, OG, JSON-LD on all but 404, sitemap, robots, 404 page. Weak: one shared OG card; project images lack width/height; sitemap lastmod values (Nov 15 to 23) lag the repo, harmless but stale.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. No new moment since last cycle.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper, same system in dark).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 232 changed only about.html JSON-LD (ProfilePage wrapper). No visual change; no regression seen in the screenshots.

## Process note
Findings 1 to 5, 8 and 12 have been declined as owner facts for many cycles. The loop cannot raise UX or content without owner input (list at the end).

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status. About says 2023 to 2025 and today is 2026-11-30, so a recruiter cannot tell whether he has graduated or is available (index phone-light). Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home; the "Start here" stamp sits on row 06 (aerobraking), roughly three phone screens down. The signals disagree; owner picks.
3. Major (content). Snake, the lead project, is the thinnest page: lede, a "Question", one "Why snake robots" paragraph, an illustrative schematic, a lab link (snake-robots phone-light). No method, result or number, while the blurb says "I implemented". Owner must supply it.
4. Major (robustness, performance). Media and the Resume PDF are still hotlinked from Wix (about 45 references across project pages). Project-page images have no width/height, a CLS risk. The first image carries fetchpriority="high" and the rest lazy-load, which is correct. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline, and its Method is in third person, so his contribution is unclear. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs real font metrics measured with network access.
7. Minor (UX). Phone header has no contact link; on long pages contact appears only in the footer. Acceptable while "Next" and the footer stay adjacent.
8. Minor (UX). Aerobraking has no "My part" line near the top (depends on 5).
9. Minor (visual, taste). Ragged desktop column and lone thumbnail on row 06: give every row a plate or none.
10. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews. Refresh sitemap lastmod when content changes.
11. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result; footer says "message me on LinkedIn" while GitHub and Resume sit beside it.
12. Nit (copy, taste). Footer "Hand-built static pages, one stylesheet, no framework" talks about the build, not him; consider dropping it or replacing it with something about the work.

## Fun ideas grounded in repo facts (optional)
- Hasselhoff "99 s" stamp counts down on press, with prefers-reduced-motion honoured.
- Caption under row 06's "Fig. 1 · Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur.
- Name-first hero, the "For the record" ledger, the struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering and "More on" / "Next" navigation; skip link; 404 page; sitemap, JSON-LD, OG tags; footer focus fix.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method and result; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project without a result, and two competing "best project" signals. Media still depends on Wix. Nothing regressed this cycle. The design side has little left to fix; the useful remaining work is owner input, a font-metric fallback once measurable, and small SEO touches. This cycle's web research was skipped, so no new best-practice claims are made.

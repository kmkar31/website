# Critique, 2026-11-30 (cycle 231)

Method: ran `python3 tools/check.py . agents/shots` (zero FAIL; only sandbox image-not-loaded notes). Viewed index phone-light, index desktop-dark, projects tablet-light, snake-robots phone-light. Read LOG.md (tail, cycles 225 to 230), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files. `git status` was clean before my run and no site file has changed since cycle 230. Wix images and Google Fonts do not load in the sandbox, so photos are absent and serifs render as fallbacks (environment limit, not a design bug).

## Sources consulted
Read this cycle:
- web.dev, Font best practices: self-hosting removes a third-party connection but the speed gain is unclear (Web Almanac data showed some third-party fonts rendering faster); needs CDN, subsetting, WOFF2; `font-display: swap` risks a visible shift, and `size-adjust` on the fallback reduces the CLS from that swap. https://web.dev/articles/font-best-practices
- W3C, Understanding SC 2.4.13 Focus Appearance (Level AAA): indicator must cover at least a 2 CSS px perimeter and change contrast by 3:1. https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance
- Carried from last cycle (read then): web.dev, Optimize CLS (width/height or aspect-ratio on images) https://web.dev/articles/optimize-cls ; NN/g, 5 Steps to Creating a UX-Design Portfolio (role, process, outcome; scannable) https://www.nngroup.com/articles/ux-design-portfolios/
- Search results only, not read: WCAG 2.2 overview lists, Sara Soueidan on focus indicators https://sarasoueidan.com/blog/focus-indicators/
Not verifiable offline: live OG rendering, search indexing, real font rendering.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip, card trio or glow. Authored details: ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", rotated stamps, Fig. 1 plate, "Sheet 1 of 9 · NTS". Residual (taste): nine project pages share one skeleton; the "work on / I research / I built" opening paragraphs are plain and fine. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Coherent paper-and-ink system, strong name hierarchy, no overflow at phone or tablet or desktop, dark theme keeps the system. Weak (taste): desktop right column is ragged (stamps on rows 04 to 07 only, row 04's double-border stamp is the widest, rows 01 to 03, 08, 09 have none) and only row 06 has a thumbnail. Type pairing unjudged (fallbacks).
- SEO: 7/10, unchanged. Unique titles, canonical, absolute og:image with width/height/alt, JSON-LD, sitemap, robots, 404. Weak: one shared OG card; images unsized; sitemap lastmod dates are 2026-11-15 to 22 although later cycles ran (harmless); robots.txt under a project subpath (host limit).
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. No new moment this cycle.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met. Flat fills, hard offset shadows, ink rules, warm paper tones, same system in dark.
2. Must not look AI-generated: met, AI-tell 2. File has no new notes.

## Regression check
No site file changed since last cycle; screenshots show no regression.

## Process note (read first)
Findings 1 to 5 and 7 to 12 have now been reported for several cycles and each was declined as an owner-blocked fact. The loop cannot improve the score on UX or content without owner input (see "Owner inputs needed" at the end). Repeating them every cycle adds no information, so I keep them short.

## Ranked findings
1. Major (UX, credibility). Home subhead is "MS Mechanical Engineering, Carnegie Mellon University" with no dates or status. About gives 2023 to 2025 and today is 2026-11-30, so a recruiter cannot tell if he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home; the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down (index phone-light). Owner picks the lead; the two signals should agree.
3. Major (content). Snake, the lead project, is the thinnest page: lede, one "Why snake robots" paragraph, an "illustrative" schematic and a lab link (snake-robots phone-light). No method, result or number, while the blurb says "I implemented". NN/g's case-study list (role, how you reached it, outcome) is what is missing. Owner must supply it.
4. Major (robustness, performance). About 60 wixstatic or filesusr references across 13 pages (aerobraking 9, sysid 7, tricycle 6, hasselhoff 6, tether 6, others 2 to 4), including the Resume PDF linked from header, hero and footer. Images have no `width`/`height`, so CLS risk per web.dev. Link rot and a dead Resume link if Wix lapses. Needs local copies from the owner; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline and the Method is in third person, so his contribution is unclear. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (performance, new angle; corrects last cycle). Preconnect for both Google Fonts origins and `display=swap` are already present, so my earlier "render-blocking third party" framing was too harsh. What is still missing: web.dev says swap causes a visible shift unless the fallback is metric-matched. Add `size-adjust`/`ascent-override` on a local fallback `@font-face` for DM Serif Display and Source Serif 4. That needs no owner files. Also the footer claims "one stylesheet, no framework" but omits the font dependency (accurate for the repo's code, so Nit). Self-hosting is not clearly faster per the same article, so do not treat it as a must.
7. Minor (UX). Phone header has only Home, About, Projects and the theme toggle; Resume and LinkedIn are in hero and footer. On project pages contact is reachable only at the footer after a long page (aerobraking about 9000 px on phone). Trade-off is header width; a footer-only link is acceptable if the footer stays one tap from "Next".
8. Minor (UX). Aerobraking has no "My part" summary near the top; depends on finding 5.
9. Minor (visual, taste). Ragged desktop right column and the lone thumbnail on row 06. Either give every row a plate or none. Previously declined as a single focal mark; I still read it as inconsistent but it is taste.
10. Minor (SEO). Shared OG card for every page. Per-project cards would help link previews; sitemap submission is an owner action.
11. Minor (a11y, new). Focus style is a 3px outline with 3px offset (style.css line 37), which meets the area part of SC 2.4.13 (AAA). Not verified: that the accent colour keeps 3:1 against both paper and the dark footer, where the same rule applies. Run `tools/focus_check.py` against footer links in both themes and say so in the log.
12. Nit (content). Tricycle page is passive with no subheads; quadrotor-sysid leads with theory rather than the fitted result; footer says "message me on LinkedIn" though GitHub and Resume sit beside it. Owner calls.

## Fun ideas grounded in repo facts (optional)
- Make the Hasselhoff "99 s" stamp count down on hover or press, with `prefers-reduced-motion` honoured.
- Give the "Fig. 1 · Orbits" thumbnail on row 06 a real caption linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system, with no gradients or blur anywhere.
- Name-first hero, the "For the record" ledger, the struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering and "More on" / "Next" navigation at the end of project pages; 404 page; sitemap, JSON-LD and OG tags.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method and result; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The design is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). What holds the site at 6 on UX is content, not styling: a lead project with no result, no status line, and two competing "best project" signals. Media still depends on Wix. The one design-side item left is a metric-matched font fallback to cut swap shift, plus a focus-contrast check on the dark footer. Everything else needs the owner.

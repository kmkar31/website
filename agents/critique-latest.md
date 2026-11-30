# Critique, 2026-11-30 (cycle 232)

Method: ran `python3 tools/check.py . agents/shots` (rc 0, zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-light and desktop-light, aerobraking-drl phone-dark, snake-robots phone-light. Read LOG.md (tail through cycle 231), user-critique.md (unchanged since 2026-10-22) and the previous critique. Grepped the HTML for titles, h1 count, JSON-LD types, img attributes and skip link. Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit), so serif rendering and photos are not judged.

## Sources consulted
WebFetch was refused (permission request unanswered) for the three pages I tried, so the sources below were reached through WebSearch result listings only. I did not read their full text, and the claims attributed to them come from the guidance I already knew, not from a fresh read. Treat them as pointers to verify.
- W3C, Understanding SC 2.5.8 Target Size (Minimum), 24 by 24 CSS px, with spacing exceptions. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum (fetch blocked; listing only)
- Google Search Central, ProfilePage structured data (Person as mainEntity). https://developers.google.com/search/docs/appearance/structured-data/profile-page (fetch blocked; listing only)
- web.dev, Fetch Priority API and LCP lazy-loading pitfalls. https://web.dev/articles/fetch-priority and https://web.dev/articles/lcp-lazy-loading (fetch blocked; listing only)
- Carried from earlier cycles (read then): web.dev font best practices, W3C SC 2.4.13 Focus Appearance, web.dev Optimize CLS, NN/g UX-design portfolios.
Not verifiable offline: live OG rendering, search indexing, real fonts, Wix availability.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip, card trio or glow. Authored details: ruled list, "For the record" ledger, struck-through "three weeks to 15 minutes", rotated stamps, Fig. 1 plate, "Sheet 1 of 9 · NTS". Residual (taste): nine project pages share one skeleton; the footer line "Hand-built static pages, one stylesheet, no framework" is slightly template-brag. Tells moved: none.
- Looks good: 8/10, unchanged (viewed). Coherent paper-and-ink system, strong name hierarchy, no overflow at any size, dark theme holds. Weak (taste): ragged desktop right column (stamps on rows 04 to 07 only; row 04's double-border stamp is widest) and one lone thumbnail on row 06. Type pairing unjudged.
- SEO: 7/10, unchanged. Unique titles, one h1 per page, skip link, canonical, absolute og:image, JSON-LD (Person, CollegeOrUniversity, CreativeWork on projects), sitemap, robots, 404 (no JSON-LD there, fine). Weak: one shared OG card; project-page images lack width/height (projects.html thumbs do have 96x72); 404 and robots path limits are host-side.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. No new moment since last cycle.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper tones; same system in dark).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 231 changed only the footer focus outline colour. Footer renders correctly in both themes; no layout change visible. No regression found.

## Process note
Findings 1 to 5, 8 and 12 have been reported and declined as owner facts for many cycles. Repeating them adds nothing to the designer's work; the loop cannot lift UX or content without owner input (list at the end). Items 6, 9, 10, 11 are the only ones the designer can act on alone.

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status. About says 2023 to 2025 and today is 2026-11-30, so a recruiter cannot tell if he has graduated or is available. Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home; the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down (index phone-light). The two signals should agree; owner picks.
3. Major (content). Snake, the lead project, is the thinnest page: lede, a "Question", one "Why snake robots" paragraph, an "illustrative" schematic, a lab link (snake-robots phone-light). No method, result or number, while the blurb says "I implemented". Owner must supply it.
4. Major (robustness, performance). Media and the Resume PDF still hotlinked from Wix (about 60 references). Project-page images have no width/height, a CLS risk. The first aerobraking image already carries fetchpriority="high" and the rest lazy-load, which is correct; the remaining risk is dimensions and link rot. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline and the Method is in third person (aerobraking phone-dark), so his contribution is unclear. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (performance). Metric-matched fallback for the swap shift (`size-adjust`, `ascent-override`) still missing; needs real font metrics, so it needs a machine with network access. Not blocking.
7. Minor (UX). Phone header omits contact; on aerobraking (about 9000 px on phone) contact appears only at the footer. Acceptable while "Next" and footer stay adjacent.
8. Minor (UX). Aerobraking has no "My part" line near the top (depends on 5).
9. Minor (visual, taste). Ragged desktop column and lone thumbnail on row 06: give every row a plate or none. Previously declined as a single focal mark; still reads inconsistent to me but is taste.
10. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews. A ProfilePage wrapper around the existing Person JSON-LD on about.html is a small, safe addition (not verified against the current Google docs; fetch was blocked).
11. Nit (a11y). Footer link tap area and inline text links in body copy: header, buttons and filters meet 44 px, but inline links in paragraphs (for example the lab link on snake) rely on the 24 px spacing exception. Verify with tools/focus_check.py or an axe target-size run; not measured this cycle.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result; footer says "message me on LinkedIn" though GitHub and Resume sit beside it. Owner calls.

## Fun ideas grounded in repo facts (optional)
- Hasselhoff "99 s" stamp counts down on press, with prefers-reduced-motion honoured.
- Caption under row 06's "Fig. 1 · Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur.
- Name-first hero, the "For the record" ledger, the struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering and "More on" / "Next" navigation; skip link; 404 page; sitemap, JSON-LD, OG tags; the footer focus fix from cycle 231.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method and result; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 because of content gaps only the owner can fill: no status line, a lead project without a result, and two competing "best project" signals. Media still depends on Wix. Nothing regressed this cycle. The design side has little left to fix; the useful remaining work is owner input, a font-metric fallback once measurable, and small SEO touches.

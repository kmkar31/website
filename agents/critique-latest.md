# Critique, 2026-11-30 (cycle 234)

Method: ran `python3 tools/check.py . agents/shots` (rc 0, zero FAIL, only sandbox image-not-loaded notes). Viewed index phone-light and desktop-light, aerobraking phone-dark, projects tablet-dark. Read LOG.md (tail through cycle 233), user-critique.md (unchanged since 2026-10-22), the previous critique. Grepped HTML for Wix references, titles, OG tags, sitemap. Edited no site files. Wix images and Google Fonts do not load in the sandbox (environment limit), so photos and real serif rendering are not judged. The shots show a Times-like fallback serif.

## Sources consulted
Web research was blocked again this cycle: WebFetch returned PROVENANCE_REQUIRED (permission not answered) for all three attempts, and I did not retry. Blocked URLs:
- https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
- https://web.dev/articles/preconnect-and-dns-prefetch
- https://www.nngroup.com/articles/how-users-read-on-the-web/
This is a shortfall against the brief (three sources per cycle). Nothing below makes a new best-practice claim; references to WCAG 2.5.8, web.dev CLS and NN/g portfolio guidance repeat earlier cycles and are pointers, not fresh citations. Planned topic for next cycle when fetching works: preconnect to the Wix and Google Fonts origins (LCP), NN/g scanning.

## Scores
- AI-tell: 2/10, unchanged. No gradients, glass, chips, stats strip, card trio or glow. Authored details: "For the record" ledger, struck-through "three weeks" to "15 minutes" highlight, rotated stamps, "Fig. 1 · Orbits" plate, "Sheet 6 of 9 · NTS". Residual (taste): nine project pages share one skeleton; "Start here" stamp is a generic UX device in a costume. Tells moved: footer build-brag line is gone (improvement).
- Looks good: 8/10, unchanged (viewed). Paper and ink system holds in both themes, name-first hierarchy, no overflow. Weak (taste): ragged desktop right column (stamps on rows 04 to 07 only), lone thumbnail on row 06, long unbroken text walls on aerobraking.
- SEO: 7/10, unchanged. Unique titles, one h1, canonical, OG with absolute 1200x630 image and alt, Twitter card, JSON-LD, sitemap (lastmod now 2026-11-30), robots, 404. Weak: one shared OG card; project images lack width/height.
- UX: 6/10, unchanged. Below 7, so Major (findings 1 to 3).
- Fun and personality: 7/10, unchanged. No new moment this cycle.

## Owner critique (agents/user-critique.md)
1. Retro, matte, no glossy gradients: met (flat fills, hard offset shadows, ink rules, warm paper, same system in dark).
2. Must not look AI-generated: met, AI-tell 2. No new notes in the file.

## Regression check
Cycle 233 only changed the footer sentence. Footer now reads "To get in touch, message me on LinkedIn." plus the copyright and font credit; no layout regression in any screenshot viewed.

## Process note
Findings 1 to 5 have been declined as owner facts for about 10 cycles running. The designer cannot move UX past 6 alone. Repeating them verbatim is noise; the owner needs to be asked directly (list at the end).

## Ranked findings
1. Major (UX, credibility). Home subhead "MS Mechanical Engineering, Carnegie Mellon University" has no dates or status. About gives 2023 to 2025 and today is 2026-11-30, so a recruiter cannot tell if he has graduated or is available (index phone-light, first screen). Owner fact needed.
2. Major (UX). Two answers to "strongest project": row 01 (snake) leads Home; the "Start here" stamp sits on row 06 (aerobraking), about three phone screens down (index phone-light). The signals disagree. Owner picks one: move the stamp or reorder.
3. Major (content). Snake, the row-01 project, has the thinnest page: lede, a question, one "why" paragraph, a schematic and a lab link. No method, result or number, while the blurb says "I implemented". Owner must supply it.
4. Major (robustness, performance). Media and the Resume PDF are hotlinked from Wix (about 30 references across project pages; counts by file: aerobraking 7, sysid 5, tricycle 4, hasselhoff 4, tethered 4, others 1 to 2). Project images have no width/height (CLS risk). If Wix breaks, every project page loses its figures and the Resume link dies on every page. Needs owner-supplied local files; do not guess dimensions.
5. Major (credibility). Aerobraking "46 orbits to target" has no baseline, and the Method and Setup are written about "Falcone et al." and "the authors", so his contribution is invisible (aerobraking phone-dark). The home blurb says "Trained a PPO agent", which reads as his own work. Raftar's Ferrari comparison has no source. Owner facts, or cut.
6. Minor (readability). Aerobraking phone page is about six screens of continuous prose with no figure between "The problem" and "Method"; the stat strip and one figure appear at the top only. A pull quote or a second plate would give the eye a rest. Taste, but it is the longest page.
7. Minor (performance). No metric-matched font fallback (`size-adjust`, `ascent-override`); needs real font metrics measured with network access. The fallback in the sandbox shots is visibly different in width from the intended serif.
8. Minor (UX). Phone header has no contact link; on long pages contact appears only in the footer. Acceptable while "Next" and the footer sit together.
9. Minor (UX). Footer says "message me on LinkedIn" with no email; owner constraint, but that is a single point of failure for recruiters who do not use LinkedIn. Note as a risk only.
10. Minor (visual, taste). Ragged desktop column: stamps on four of nine rows only. Either every row gets a plate or stamps stay rare; current state reads as accident, not choice. Row 06 now carries three marks (thumbnail, orbit stamp, Start here) and dominates.
11. Minor (SEO). Shared OG card for all pages; per-project cards would improve link previews.
12. Nit (content). Tricycle page has no subheads; sysid leads with theory over the fitted result.

## Fun ideas grounded in repo facts (optional)
- Hasselhoff "99 s" stamp counts down on press, with prefers-reduced-motion honoured (the project page reportedly has a countdown; carry that to the list row).
- Caption under row 06's "Fig. 1 · Orbits" linking to the 46-orbit result.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, the "For the record" ledger, the struck-through three-weeks-to-15-minutes highlight.
- Stamps that carry real facts (podium, 99 s, 46 orbits, 500 m).
- Sheet numbering and "More on" / "Next" navigation; skip link; 404 page; sitemap, JSON-LD, OG tags; footer focus fix; the trimmed footer.

## Owner inputs needed to move scores
Graduation or availability line; which project leads; snake method and result; his part in aerobraking and the baseline for 46 orbits; Ferrari source; local image files and resume.pdf.

## Verdict
The site is coherent, retro, matte and clearly authored (AI-tell 2, looks 8). UX stays at 6 for content gaps only the owner can fill: no status line, a lead project without a result, two competing best-project signals, and an aerobraking page that borrows a paper's voice. Media and the resume still depend on Wix. Nothing regressed. The design side has little left to fix; remaining gains are owner input, a font-metric fallback once measurable, and small SEO touches. Web research was blocked this cycle, so no new best-practice claims are made.

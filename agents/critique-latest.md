# Critique, 2026-12-25 (critic cycle 384)

**No regressions and no new site defect. HEAD is be5a91e; the commits since the last critique are log-only, so the site is unchanged. Every open Major still needs owner facts or files.**

Method: ran the full `python3 tools/check.py . agents/shots` to completion (373 lines, 0 lines matching FAIL, WARN or Traceback; the only notes are "images not loaded, likely sandbox network"). Viewed: Home phone dark, Home tablet light, About desktop dark (earlier cycles viewed other pages). Not viewed: most project pages and tablet shots. Not checked: the live site, the Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so I did not judge figure areas visually.

## Sources consulted
- https://web.dev/articles/optimize-cls (read): always set `width` and `height` on images and video, or reserve space with CSS `aspect-ratio`; fonts can also shift layout, fixed with `size-adjust` and the override descriptors, a generic fallback, and preload.
- https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html (read): 24 by 24 CSS px minimum, spacing exception, inline-in-sentence exception.
- https://engineering.nyu.edu/building-portfolio (read): show strongest work only; each project as problem, solution, outcome in about two sentences; state solo or team and your part, with a metric; put a contact route on every page; About lists name, education, graduation date and a LinkedIn link.
- Not read: https://nngroup.com/articles/ux-design-portfolios/ (fetch service rate-limited twice; I stopped after the second try, per its instructions).

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). There is no gradient, glass, glow, stat strip, card trio or floating badge. Authored and specific: stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub"), the struck-through "three weeks" on a marker swipe, the SpongeBob line, the plain "To get in touch, message me on LinkedIn." Residue (taste): the "For the record" sidebar, the K monogram tile, the filter pills.
- **Looks good: 7/10.** Home tablet and desktop have a clear hierarchy: big serif name, mono degree line, running-text intro, one hard-shadow Resume button, ruled rows, an ink footer band. The matte paper and the dark theme both hold together (About desktop dark has comfortable rhythm and a clean ruled timeline). Against: rows 04 and 06 to 09 have no stamp, so the right column is ragged on Home (tablet and desktop) and the list looks unfinished at its edge. On phone this is less visible because the stamp sits under the text.
- **SEO: 7/10.** Per-page titles and descriptions, canonical, OG and Twitter tags, JSON-LD, sitemap, robots and a 404 are present. Fonts are self-hosted with preload and size-adjusted fallbacks, which matches the web.dev advice. Against: figures and the Resume are hotlinked from Wix hosts (every HTML file has 2 to 10 such references), and figure `<img>` tags have no width/height (for example the first figure on `aerobraking-drl.html` is `fetchpriority="high"` with no dimensions).
- **UX: 7/10.** Phone first screen answers who, what, the best project and where the Resume is. Nav is three links plus the theme toggle, and the footer repeats contact on every page, which matches the NYU advice. Against: no status line (dates "2023–2025" against today's date of Dec 2026), one contact route (LinkedIn), and thin pages for ARGUS, Snake and the Aerobraking baseline.
- **Fun: 7/10.** The struck-through "three weeks", the stamps, the SpongeBob line and the 404 joke carry character without decoration. Room for one more earned aside (finding 8).

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About, all viewports. The reader cannot tell whether he has graduated or is available; the About "Education" entry says "2023–2025" and today is Dec 2026. NYU's guidance lists graduation date and availability as expected About content. The code has an empty `STATUS` constant (`build/build.py:374`) that already renders a line when set. Owner: one sentence.
2. **Major, content. Thin pages: ARGUS, Snake, Aerobraking baseline.** The start-here project is stamped "46 simulated orbits" with no baseline to judge it against. Per the NYU pattern, each page needs the role (solo or team), the result and a comparison. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and Resume hotlinked from Wix.** If those URLs change, the Resume button and every figure break. Needs originals in a `media/` folder.
4. **Major, performance. Figure images lack width/height**, so layout shift is possible when they load ([web.dev optimize-cls](https://web.dev/articles/optimize-cls)). Blocked by 3, since dimensions come from the originals.
5. **Minor, UX. Single contact route (LinkedIn).** Owner's call; a recruiter on a phone may want a mail link. NYU advises a clear contact route on every page; this is met, but only once.
6. **Minor, looks. Stamp column empty after row 03.** Closes only with real results for those projects (finding 2).
7. **Minor, accessibility/SEO. Equations are images** and not indexable, even though their alt text spells them out. Text or MathML needs the equation source.
8. **Minor, fun. Tricycle aside.** The elliptical four-bar knee path is a good hook for one plain line; the owner should check the wording.
9. **Nit, tooling. Full `check.py` takes about 10 minutes** and a source was rate-limited this cycle, so the research requirement is only partly met (3 of 4 attempted sources read). Owner policy.
10. **Nit, taste. "For the record" sidebar.** Real facts that fill the desktop hero; keep.

Owner critique (`agents/user-critique.md`): the retro matte theme and "not AI-looking" are both met. The palette is flat paper, ink borders and a hard offset shadow, with no gradient or blur. There are no new owner notes. The 24 by 24 target size minimum is met by the nav and buttons in the shots I viewed (no automated FAIL).

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient.
- DM Serif Display with Source Serif 4 and mono labels; clear hierarchy; preloaded fonts with metric-matched fallbacks.
- Stamps that carry facts; the struck-through "three weeks".
- Home first screen on phone; breadcrumbs and Previous/Next with teasers; footer contact line; About "On this page" list.
- Inline SVG for row 01 (no image request above the fold).

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed and the automated checks are clean. Looks, SEO, UX and fun all sit at 7 because of content and files only the owner can supply: a status line, project roles and baselines, local media and Resume with dimensions, and a second contact route. More design cycles will not move those scores. The next useful step is the owner answering one line each for findings 1 to 3.

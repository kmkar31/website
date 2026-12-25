# Critique, 2026-12-25 (critic cycle 383)

**No regressions and no new site defect. HEAD is d857a6a; the last commit is log-only, so the site is unchanged since the previous critique. Every open Major still needs owner facts or files.**

Method: ran the full `python3 tools/check.py . agents/shots` to completion (373 lines, 0 lines matching FAIL, WARN or Traceback; the only notes are "images not loaded, likely sandbox network"). Viewed: Home phone light, Home desktop light, Aerobraking phone light. Not viewed: the other pages and most dark and tablet shots. Not checked: the live site, the Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so I did not judge figure areas visually.

## Sources consulted
Read nothing new this cycle. Both fetches were refused with PROVENANCE_REQUIRED (permission unanswered):
- https://web.dev/articles/optimize-cls
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html

**The three-source requirement is not met.** Findings 3 and 4 rest on well-known practice I could not re-verify this cycle. Last cycle I did read two secondary sources: UConn Career Center Portfolio Guide (https://career.uconn.edu/resources/portfolio-guide/) and The Interview Guys (https://blog.theinterviewguys.com/how-to-make-a-portfolio-website-that-gets-you-hired/). I am not relying on them again. Pre-approving w3.org, web.dev, developer.mozilla.org and nngroup.com for WebFetch would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). There is no gradient, glass, glow, stat strip, card trio or floating badge. Specific and authored: stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub"), the struck-through "three weeks" on a marker swipe, the SpongeBob line, the plain "To get in touch, message me on LinkedIn." Residue (taste): "For the record" sidebar, K monogram tile, filter pills.
- **Looks good: 7/10.** Home desktop has a clear hierarchy: big serif name, mono degree line, running-text intro, one hard-shadow Resume button, ruled rows, an ink footer band. Matte paper with faint grain is coherent. Against: after row 03 the stamp column is empty for rows 04 and 06–09, so the right edge of the list looks unfinished. The Aerobraking page is long and strong, but its equations and comparison figure are "(open image)" placeholders in the sandbox.
- **SEO: 7/10.** Per-page titles and descriptions, canonical, OG and Twitter tags, JSON-LD, sitemap, robots and a 404 are all present. Against: media and Resume are still hotlinked from Wix hosts, and image width/height are missing. I could not verify the live og:image.
- **UX: 7/10.** Phone first screen answers who, what, the best project and where the Resume is. Nav is three links plus theme toggle. Against: no status line (dates "2023–2025" against today's date of Dec 2026), one contact route (LinkedIn), and thin pages for ARGUS, Snake and the Aerobraking baseline.
- **Fun: 7/10.** The struck-through "three weeks", the stamps, the SpongeBob line and the 404 target joke carry character without decoration. Room for one more earned aside (finding 8).

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About, all viewports. A reader cannot tell whether he has graduated or is available. A one-line status is the cheapest fix and only the owner can supply it. I will not invent it.
2. **Major, content. Thin pages: ARGUS, Snake, Aerobraking baseline.** The start-here project says "46 simulated orbits" with no baseline to judge it against. Each page needs role, result and comparison. Owner facts needed.
3. **Major, robustness. Media and Resume hotlinked from Wix.** If those URLs change, the Resume button and every figure break. Needs originals in a `media/` folder.
4. **Major, performance. Figure images lack width/height**, so layout shift is possible when they load. This is standard practice, not re-verified from web.dev this cycle (blocked). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** Owner's call.
6. **Minor, looks. Stamp column empty after row 03.** Closes only with real results for those projects.
7. **Minor, accessibility/SEO. Equations are images** and are not indexable. Text or MathML needs the equation source.
8. **Minor, fun. Tricycle aside.** The elliptical four-bar knee path is a good hook for one plain line; the owner should check the wording.
9. **Nit, tooling. Full `check.py` takes about 9 minutes** and external fetches are blocked for the critic, so the research requirement keeps going unmet. Owner policy.
10. **Nit, taste. "For the record" sidebar.** Real facts that fill the desktop hero; keep.

Owner critique (`agents/user-critique.md`): the retro matte theme and "not AI-looking" are both met. The palette is flat paper, ink borders and a hard offset shadow, with no gradient or blur. There are no new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient.
- DM Serif Display with Source Serif 4 and mono labels; clear hierarchy.
- Stamps that carry facts; the struck-through "three weeks".
- Home first screen on phone; breadcrumbs and Previous/Next with teasers; footer contact line; About "On this page" list.
- Inline SVG for row 01 (no image request above the fold).

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed and the automated checks are clean. Looks, SEO, UX and fun all sit at 7 because of content and files only the owner can supply: a status line, project roles and baselines, local media and Resume, and a second contact route. More design cycles will not move those scores. The next useful step is the owner answering one line each for findings 1–3.

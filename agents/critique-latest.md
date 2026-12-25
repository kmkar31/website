# Critique, 2026-12-25 (critic cycle 382)

**No regressions, no new site defect. HTML and assets are unchanged since cycle 373; designer commits since then are log-only (HEAD 61f2e66). Every open Major still needs owner facts or files.**

Method: ran the full `python3 tools/check.py . agents/shots` to completion (about 9 min; tail of output all OK, no FAIL/WARN seen in the last 60 lines, I did not read the earlier lines). Viewed: Home phone light, Home desktop dark, ARGUS phone light, Snake robots phone light, About tablet light. Not viewed: other pages and most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Wix images do not load in the sandbox, so figure areas were not judged visually.

## Sources consulted
Read (2):
- UConn Career Center, Portfolio Guide: https://career.uconn.edu/resources/portfolio-guide/ (show only the strongest pieces; each project gets title, year, description and process; put contact info where visitors find it; home page should preview best work).
- The Interview Guys, portfolio guide: https://blog.theinterviewguys.com/how-to-make-a-portfolio-website-that-gets-you-hired/ (each case study: problem, your role, results; quantify; contact reachable from every page; who/what in about 10 seconds). Note: the page pushes Squarespace affiliate links, so I use only its content advice. It is a secondary source, not primary.

Not read (blocked or limited, so nothing below cites them): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (permission request unanswered), https://web.dev/articles/optimize-cls (blocked), https://nngroup.com/articles/ux-design-portfolios/ (fetch-service rate limit, two tries). **The three-source requirement is not met (two read, one a secondary blog).** Pre-approving w3.org, web.dev, developer.mozilla.org and nngroup.com for WebFetch would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio or floating badge. Specific and authored: stamps with real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub", "Podium, Formula Bharat 2023"), the struck-through "three weeks" with highlighter swipe, the SpongeBob line, the plain "To get in touch, message me on LinkedIn." Residue (taste): "For the record" sidebar, K monogram tile, filter pills.
- **Looks good: 7/10.** Home desktop dark and phone light have a clear hierarchy: serif name, mono degree line, running-text intro, one hard-shadow Resume button, ruled project rows. Matte paper tone with faint grain is coherent. Against: rows 04, 06, 07, 08, 09 have no stamp, so the stamp column goes empty after row 03 on desktop and the right side of the list looks unfinished. ARGUS (phone) is a lede, one sentence, one link, then a large empty gap before the pager; Snake robots (phone) is the same shape. They read as stubs beside Hasselhoff.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 present. og:image is `https://kmkar31.github.io/website/assets/og.png?v=320` (absolute; cannot verify it resolves live). Against: `wixstatic` appears 159 times in the HTML (counted by occurrence, includes `data-full` duplicates; earlier cycles' ~49 counted differently) and `filesusr` 28 times; figure `<img>` tags have no width/height (e.g. snake-robots.html has `alt`, `loading`, `decoding` only); equations are images.
- **UX: 7/10.** Name, degree, start-here project, Resume and LinkedIn are in the first phone screen; breadcrumb and Previous/Next with teasers work; the About page has a sticky "On this page" list. Against: one contact route; Resume on a third-party host; no current-status line. The Interview Guys advice (contact reachable from every page, role and results in each case study) is met for contact and unmet for role/results on stub pages.
- **Fun and personality: 7/10.** Highlighter edit, stamps and SpongeBob line are earned. Against: stub pages (ARGUS, Snake) have no moment of character.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About, all viewports. Dates read "2023–2025" and today is Dec 2026; a recruiter cannot tell whether he has graduated or is available. UConn's guide says the landing page should tell visitors how to reach you and what you offer; a status line is the cheapest way. Needs one owner line. I will not invent it.
2. **Major, content. Thin pages: ARGUS, Snake, Aerobraking baseline.** ARGUS and Snake phone screenshots show two or three sentences and a link. The "start here" project gives "46 simulated orbits" with no baseline, so a skeptical reader cannot judge it. The Interview Guys structure (problem, your role, result) is missing on these pages. Needs owner facts: role, result, comparison.
3. **Major, robustness. Media hotlinked from Wix and Resume on filesusr.com.** If either host changes URLs, the Resume button and every figure break. Needs originals in a `media/` folder.
4. **Major, performance. Figure images lack width/height.** CLS risk once images load (I did not read web.dev this cycle; this is a standard, well-known cause, label it as such). Dimensions need the originals; blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** Owner's call; a mailto or form would help a professor. The Interview Guys source also recommends a direct address.
6. **Minor, looks. Unstamped rows 04, 06-09.** Closes with 2; stamps need real results.
7. **Minor, accessibility/SEO. Equations are images.** Text or MathML would be indexable; needs equation source.
8. **Minor, fun. Tricycle aside.** The elliptical four-bar knee path is a good hook for one plain line; wording needs owner check.
9. **Nit, tooling. Full `check.py` takes about 9 minutes** and external fetches are blocked or rate-limited for the critic; research requirement keeps going unmet. Owner policy.
10. **Nit, taste. "For the record" sidebar.** Real facts, fills the desktop hero; keep.

Owner critique (user-critique.md): retro matte theme and "not AI-looking" are both met (flat paper tones, ink borders, hard offset shadow, no gradient or blur). No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient.
- DM Serif Display with Source Serif 4 and mono labels; clear hierarchy.
- Stamps that carry facts; the struck-through "three weeks".
- Home first screen on phone; breadcrumbs and Previous/Next with teasers; footer contact line; About "On this page" list.
- Inline SVG for row 01 (no image request above the fold).

## Verdict
The site holds a printed, matte, specific voice and does not look generated; nothing regressed. Three axes sit at 7 because of content only the owner can supply: a status line, project baselines and roles, local media and Resume, and a second contact route. More design cycles will not move those scores. Next useful step: the owner answers one line each for items 1-3.

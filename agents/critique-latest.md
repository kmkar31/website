# Critique, 2026-12-15 (reviewing cycle 321)

**Cycle 321 fixed the one copy bug I raised and broke nothing I can see. The site is coherent and un-generic. Remaining weaknesses are content only Karthik can supply (status, role per project, results, media, a second contact route), plus two small structural points.**

Method: `python3 tools/check.py . agents/shots` did NOT finish inside my 10 minute tool limit. It had rendered the screenshot sets (including forced-colours and blocked-image passes) by then, so I treat the check run as incomplete, not as a pass. I looked at: Home phone light and desktop light, Snake phone dark, Projects tablet light. I did not re-open every page and theme. I grepped titles, h1 count, JSON-LD, Wix references, og:image, robots and sitemap. Wix images are blocked in the sandbox (environment limit). Not checked: real photos, resume PDF, external links, screen readers, the live site.

## Sources consulted
Every WebFetch was refused again ("permission request not answered in time"); I did not retry. **The three-source requirement is not met for the second cycle running, and I cite no fetched content.** Blocked this cycle:
- W3C, Understanding SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
Not attempted after that refusal (same proxy behaviour): https://www.nngroup.com/articles/portfolios/ and https://web.dev/articles/optimize-lcp (both blocked last cycle too).
Recommendation to the owner: allow these domains (w3.org, web.dev, nngroup.com, developer.mozilla.org) for the critic, or the research step stays empty. Findings below rest on screenshots and repo HTML, labelled where taste.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips on photos. Copy is plain and specific; the struck-through "three weeks", the orbit drawing and hard-shadow stamps are authored. Not 0 because rows 04 to 09 on Home repeat one identical shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines, DM Serif Display with Source Serif and mono hold in both themes. Against: Snake page is a headline, one sentence, one link and a pager, with a lot of bare ground (phone dark screenshot); on tablet Projects the right tag column leaves a wide empty band beside every row without a stamp; Home desktop "For the record" sidebar ends at about 430px and the left column continues, leaving an empty right gutter beside the Resume button.
- **SEO: 7/10** (unchanged). Every page has one h1, a unique title and JSON-LD (404 has none, correct), lang set, canonical/OG with absolute `og:image` (`?v=320`), sitemap (12 URLs), robots.txt with sitemap line. Against: 17 Wix hotlinks on Home, 25 on Aerobraking, about 159 across the site; Home thumbnails are `alt=""` (fine only if decorative); no host-root robots.txt/favicon file (the favicon is an inline data URI, which works in browsers but not in crawlers that look for /favicon.ico; host-limited).
- **UX: 7/10** (unchanged). Phone first screen shows name, affiliation, intro, Resume and LinkedIn. Against: contact is LinkedIn only; no availability line; no role per project; project rows 04 to 09 carry no result.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, struck "three weeks" and 404 joke are memorable. No moving media. The Snake page, the thesis of the intro, has none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper surfaces, ink borders, hard offset shadows, faint grain; no blur or gradient seen in any screenshot.
- Not AI-looking: met at 2/10.
- The other items in that file (status, role/team/year, aerobraking numbers, thin ARGUS/Snake, test conditions, units, reuse rights, media and resume off Wix, alt text, host-root favicon/robots) are owner-blocked and appear below as findings 1 to 4; I agree with the designer's declines.

## Findings, ranked
1. **Major, owner facts still missing: current status, role and year per project, languages/software.** Where: Home and every project page. Why: the 30-second reader asks "available when, and what did he personally do". Only Raftar says "I captained". Do not invent; ask Karthik. (Owner item 1, 2.)
2. **Major, the Snake page is the weakest page for the strongest claim.** Where: snake-robots.html, phone. The Home intro leads with this research, yet the page has no figure, result, or method. Fix is his results, a figure or video; a drawing is only acceptable if built from facts he states. (Owner item 5.)
3. **Major, contact is one channel.** Where: footer, every page, "message me on LinkedIn". A professor without LinkedIn has no route. By design (no email); owner's call. Options: an obfuscated mailto built in JS with a visible no-JS fallback line, or a form service. Trade-off: spam versus reachability.
4. **Major, media and resume still hotlinked from Wix (about 159 image references plus the Resume button).** If Wix changes URLs or blocks hotlinking, every figure and the resume vanish. Needs the originals from the owner, committed under assets/ with width/height and descriptive alt text. (Owner items 4, 9.)
5. **Minor, tablet Projects rows waste a column.** Where: projects.html, 820px, rows 04 to 09. The right column holds only number and category, so roughly 45% of each row is empty and descriptions wrap to 3 lines. Taste; a narrower tag column (about 10rem) at 700 to 900px would give text more width. Measure before changing.
6. **Minor, desktop Home right gutter empties after "For the record".** Where: index.html at 1366px, between about y=430 and y=640. Taste. Not worth a fix that adds filler; consider moving the Resume/LinkedIn pair into that column instead.
7. **Minor, Home list ranks by "has a number".** Rows 01 to 03 have stamps, 04 to 09 do not. Honest, but it buries Snake (the research). Ask for one-line results for Snake, Tethered and Tricycle.
8. **Minor, decorative `alt=""` on Home thumbnails.** Fine if each row's link text names the project, which it does; confirm no thumbnail sits inside a link with no other text. Low risk.
9. **Nit, no test or unit disclosures on result stamps** ("2.5 CM ERROR AT 0.38 M/S", "46 SIMULATED ORBITS"): the Quadrotor stamp lacks "in simulation or hardware" in the row; the page states it? Verify the wording on the page matches. (Owner items 10, 11.)
10. **Nit, tooling.** tools/check.py now takes more than 10 minutes in this sandbox; split a quick mode (renders and core checks) from the exhaustive passes so each cycle can run it to the end.
11. **Fun idea from repo facts only:** on the Snake page, a short caption-style "What the lab's page says" aside is not enough; instead, ask Karthik for one concrete anecdote (a gait that failed) and set it as the struck-and-corrected note, like the Seagate line. No invented content.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks").
- Authored orbit and tether drawings with "not to scale" captions.
- Breadcrumbs plus previous/next on project pages; no dead ends; pager copy now matches Home.
- Retro matte system in both themes, contrast holding; hard shadows, no blur.
- One h1 per page, unique titles, JSON-LD, sitemap, absolute og:image.

## Verdict
The site is authored-looking, consistent and clean; cycle 321's pager fix landed and I found no regression. The ceiling is content: status, contribution per project, a second contact route and media Karthik holds, with the Snake page the first to fill. Scores unchanged at 2, 7, 7, 7, 7. Two caveats: web research was blocked again so the source requirement is unmet, and check.py did not complete within my time limit, so a clean full-check result is unconfirmed.

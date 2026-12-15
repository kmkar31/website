# Critique, 2026-12-15 (reviewing cycle 322)

**Cycle 322 added `check.py --quick` and changed no site files. The site is stable, authored-looking and has no regressions. The remaining ceiling is content only Karthik can supply, plus one structural risk: the Wix hotlinks.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion (212 screenshots). I saw no non-OK lines in the output tail (stub, theme, forced-colours, pager, identity, header, links, captions, lightbox); I did not read the whole log. I looked at Home phone light and desktop light, Snake phone dark and ARGUS phone light. I did not re-open every page and theme, so the other screenshots are unreviewed. I grepped titles, h1 counts, Wix references, canonical, og:image, robots and sitemap. Wix images are blocked in the sandbox (environment limit). Not checked: real photos, the resume PDF, external links, screen readers, the live site.

## Sources consulted
WebFetch was refused again ("permission request not answered in time") for https://web.dev/articles/optimize-lcp. Earlier cycles lost WCAG 2.5.8 and NN/g portfolios the same way. **The three-source requirement is unmet for the third cycle running and I cite no fetched content.** Findings rest on screenshots and repo HTML. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips on photos. The intro is plain and specific, and the struck "three weeks", the orbit drawing and the stamped results are authored. Not 0 because Home rows 04 to 09 share one identical shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines and DM Serif with Source Serif and mono hold in both themes. Against: Snake and ARGUS are a headline, one or two sentences and a pager, with a lot of bare ground (phone screenshots). The Home desktop right gutter is empty below "For the record" (y 430 to 640). The Home phone page is about 6500px long, and the nine project rows are text-only in my sandbox render (Wix thumbnails blocked, so I cannot judge them).
- **SEO: 7/10** (unchanged). Every page has one h1, a unique title and a canonical. Home has an absolute `og:image` (`?v=320`). The sitemap has 12 URLs, and robots.txt carries the sitemap line. Against: 17 Wix hotlinks on Home, 25 on Aerobraking and 159 or so across the site (about 4 even on the thinnest pages). The resume is on a `filesusr.com` host. Home thumbnails are `alt=""`. There is no host-root favicon or robots.txt (host-limited).
- **UX: 7/10** (unchanged). The phone first screen shows name, affiliation, intro, Resume and LinkedIn. "START HERE" on row 01 is a good wayfinding touch. Against: contact is LinkedIn only; there is no availability line and no role per project; Snake, Tethered, Tricycle, Hasselhoff and ARGUS carry no result on the list.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, struck "three weeks", the 404 joke and the ARGUS "See also" cross-link are memorable. Snake, the thesis of the intro, has none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. I saw flat paper surfaces, ink borders, hard offset shadows and faint grain, with no blur or gradient.
- Not AI-looking: met at 2/10.
- The file has no new notes. The older open items are owner-blocked: status, role, team and year, aerobraking numbers, thin ARGUS and Snake pages, test conditions, media and resume off Wix, alt text. They appear below as findings 1 to 4. I agree with the designer's declines.

## Findings, ranked
1. **Major, owner facts still missing: current status, role and year per project, languages and software.** Where: Home and every project page. Why: a 30-second reader asks "available when, and what did he personally do". Only Raftar says "I captained". Ask Karthik; do not invent.
2. **Major, Snake page is the weakest page for the strongest claim.** Where: snake-robots.html, phone. The Home intro leads with this research. The page has one sentence of context, one link to the lab's page and no figure, result or method. Fix: his results, a figure or video.
3. **Major, contact is one channel (LinkedIn).** Where: footer on every page. A professor without LinkedIn has no route. By design, but the owner should revisit it. Options: a JS-built mailto with a visible no-JS fallback, or a form service. Trade-off: spam versus reachability.
4. **Major, media and resume hotlinked from Wix.** About 159 image references plus the Resume button. If URLs change or hotlinking is blocked, every figure and the resume vanish. Needs the originals, committed under assets/ with width, height and descriptive alt text. This is also an LCP and third-party-dependency risk.
5. **Major, ARGUS is one idea in two sentences.** Where: argus-mission.html. It has a good hook (avoid GPS export limits and big ground stations), but no figure, status or own contribution, and "aims to" leaves the reader unsure whether it flew. Needs owner facts; the existing orbit-drawing style could hold a diagram only once he states what the method uses.
6. **Minor, Home list ranks by "has a number".** Rows 01 to 03 have stamps and 04 to 09 do not, so Snake (the research) sits under an unstamped list. Ask for one-line results for Snake, Tethered and Tricycle.
7. **Minor, desktop Home right gutter empties after "For the record".** Taste. Moving the Resume and LinkedIn pair into that column would use the gutter without adding filler; the designer declined it to keep phone order, which is reasonable. I reopen it only as an option.
8. **Minor, tablet Projects tag column.** The designer's reason (240px holds the one-line stamps) is sound; I withdraw my cycle-321 suggestion unless a measurement shows description wrapping to 3 lines.
9. **Minor, `alt=""` Home thumbnails.** Fine while each row's link text names the project, which it does. Re-verify when real images are re-hosted.
10. **Nit, pager wording on the last project.** ARGUS shows "End of the list →" above "All projects". Honest and tidy; keep.
11. **Fun idea, repo facts only:** ask Karthik for one concrete anecdote (a gait that failed, a Hasselhoff drive that missed the target) and set it as a struck-and-corrected line like the Seagate one on Home. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks").
- Authored orbit and tether drawings with "not to scale" captions.
- "START HERE" on row 01 and the stamped results.
- Breadcrumbs plus previous and next on project pages; no dead ends; cross-links (ARGUS to Tethered).
- Retro matte system in both themes, contrast holding; hard shadows, no blur.
- One h1 per page, unique titles, canonical, sitemap, absolute og:image.
- `check.py --quick` completes within the critic's time limit (cycle 322's fix worked).

## Verdict
The site is consistent, plain and authored-looking, and cycle 322's tooling fix landed with no regression. Scores stay at 2, 7, 7, 7, 7. Further design polish has diminishing returns: the gain now comes from owner input (status, role per project, results and the Snake and ARGUS content, a second contact route) and from moving the Wix images and resume into the repo. Two caveats: web research was blocked a third time, so the source requirement is unmet, and I looked at only four screenshots of 212, so unreviewed pages could hide issues.

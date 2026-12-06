# Critique, 2026-12-06 (cycle 270, reviewing cycle 269)

Method: ran `python3 tools/check.py . agents/shots` to completion (rc=0, 320 lines, no failing line). Viewed Home phone light, Raftar phone dark, tethered-nanosatellite tablet light and Projects desktop light. The cycle 269 critique's views (Home desktop dark, About tablet, ARGUS phone, snake desktop) were not repeated, so nothing is claimed about them from sight this cycle. Counted words in main per page and grepped titles, descriptions, canonical, og, twitter, JSON-LD, robots, sitemap, alt text and Wix URLs. Wix images are blocked in the sandbox, so photos and equation images are not judged. No site files edited. The live site was not fetched.

## Sources consulted
WebFetch was blocked this cycle (permission request unanswered), so I read none of these pages. WebSearch returned result lists only. Be clear about what that means:
- WCAG 2.2 SC 2.5.8 Target Size (Minimum), 24 CSS px: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (fetch blocked; the search found secondary guides, e.g. https://wcag22aa.org/new-criteria/target-size/ , https://digitalaccessible.com/wcag-target-size/ , not opened). The site uses 44 px on phone per check.py, which exceeds this.
- web.dev LCP optimisation, https://web.dev/articles/optimize-lcp (fetch blocked, not read).
- NN/g mobile UX, https://www.nngroup.com/articles/mobile-ux/ (fetch blocked, not read).
- Carried from earlier cycles, not re-read: https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://www.nngroup.com/articles/photos-as-web-content/ , https://www.w3.org/WAI/tutorials/images/complex , https://web.dev/articles/optimize-cls
Honest status: the three-source requirement is not met in substance. None of the best-practice claims below was verified this cycle; they rest on earlier cycles and on measured facts from the repo.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or floating chips. Paper tone, double rules, hard offset stamps, the struck "three weeks", mono ledgers read as authored. Residue: nine identically built Home rows (a contents list, taste) and the generic snake lede, which would fit any snake-robot page. Tells moved since last cycle: none.
- **Looks good: 7/10** (unchanged). Home phone is ordered: name, mono degree line, plain intro, struck highlight, Resume and LinkedIn, two result links, then ruled rows with stamps; the Hasselhoff-style rhythm holds. Projects desktop is clean, with a right-hand column of number, stamp and tags. Tether tablet reads well at about 60 characters. Against: Raftar phone has a header ledger of five facts (Result, My part, Role, Team, B.Tech) then a five-line paragraph, and the ledger repeats the paragraph's content; whitespace below "Read more" and above the pager is about 100 px of blank paper. Projects desktop leaves about 85 px of blank paper under row 09 before the footer, which is fine. Rows 04, 07, 08 and 09 have no stamp, so the right column goes ragged.
- **SEO: 7/10** (unchanged). All 12 pages have unique titles and descriptions; cycle 269 added descriptors to Raftar, Hasselhoff and the tricycle, which closes last cycle's finding 8. Canonical, absolute og:image with version query, twitter summary_large_image, JSON-LD, robots.txt and a 12-URL sitemap with lastmod are present; the 404 is noindex. Held back by hotlinked media and by thin pages (ARGUS 69 words in main, snake 108, Raftar 122). Alt text on those three pages is generic ("ARGUS Mission project image", "Snake robots project, image 1 of 3"), which gives search and screen readers nothing. Sysid, snake and tether titles are plain names with a descriptive clause missing only on snake ("Gait-based Control of Modular Snake Robots" does not say CMU or research). Cannot verify indexing or rich results offline.
- **UX: 7/10** (unchanged). Name, degree, research, a result, Resume and LinkedIn appear on the first phone screen. Breadcrumb and previous/next pager work on project pages. Contact is LinkedIn and GitHub only; no `mailto` in any page (grep: 0 in all 13 files).
- **Fun and personality: 7/10** (unchanged). Stamps ("START HERE", "TIME ALLOWED: 99 S", "500 M OF TETHER") carry facts. The newest pages and the six unstamped rows have no such moment. Ideas in finding 8.

## Owner critique items (user-critique.md)
- Retro, matte: met. In the four screenshots viewed: paper tone, ink rules, hard shadows, no blur or gradient, dark theme as tan-on-ink.
- Must not look AI-generated: met at 2/10. The residual risk is the snake prose and the repeated row structure, not a tooling look.

## Findings, ranked
1. **Major. Images and the resume depend on Wix hosting.** Where: every project page and Home (4 to 25 `wixstatic` URL occurrences per page, 7 on Raftar, 4 on ARGUS); Resume (PDF) in header, hero and footer. Why: one change on Wix removes every figure and the main call to action, and the repo cannot detect it. `assets/` holds only `site.js`, `style.css` and og PNGs (836 KB). Fix: owner commits `resume.pdf` and the photos under `assets/` or `media/` with width and height attributes. Owner blocker, open since cycle 1.
2. **Major. Thin pages: ARGUS (69 words), snake (108), Raftar (122).** Where: those pages, all viewports. Why: they hold his lab research and the captaincy, his strongest signals, and say the least; Raftar's ledger repeats its own paragraph. Designer is right not to invent. Owner needs three or four specific sentences each (what he implemented, what was measured, what went wrong), or a short Q and A in his own words.
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page, About. Why: academics and some recruiters expect an email; LinkedIn needs an account. Owner decision. If LinkedIn-only is intended, the single plain line "To get in touch, message me on LinkedIn" already says so, which is honest; confirm it is deliberate.
4. **Minor. Generic alt text on the three thin pages.** Where: `alt="ARGUS Mission project image"`, snake and Raftar "image n of m". Why: it describes nothing; WCAG informative images need a text alternative that conveys the content (https://www.w3.org/WAI/tutorials/images/informative/, not re-read this cycle). Designer correctly says the pictures cannot be seen here. Owner fix: one line per photo.
5. **Minor. Raftar fact ledger duplicates the paragraph.** Where: Raftar phone. Result, My part, Role and Team rows restate what the five-line paragraph and the lede say; the page is a ledger plus a paragraph plus a link. Fix: merge "Result" and "Role" into the lede, keep Team and years as the only ledger rows. Taste, but the repetition is measurable.
6. **Minor. Snake title and lede are generic.** Where: snake page. "Gait-based Control of Modular Snake Robots" in search says nothing about CMU Biorobotics Lab, which the description does say. Fix: title "Gait-based control of modular snake robots at CMU's Biorobotics Lab" using words already in the description.
7. **Minor. Ragged right column on Home and Projects.** Where: rows 04, 07, 08, 09 have number and tags but no stamp. Honest, since no facts exist; the designer already rejected invented stamps. Only note: on Projects desktop the tag text alone floats under the number. No action unless facts arrive.
8. **Minor. Fun is concentrated on Home and Projects.** Where: snake, ARGUS, Raftar, tricycle. Ideas grounded in repo facts only if confirmed on the page: tricycle, a tiny ruled sketch of the four-bar path (the page already states an elliptical four-bar path at 12 km/h); Raftar, the stamp already carries the podium, so no more. Trade-off: more stamps dilute the existing ones.
9. **Nit. Empty bands above the pager on short pages.** Where: Raftar phone (about 100 px). Declined twice for pager consistency; sound. No action.
10. **Nit. Pager secondary line is small and pale.** Contrast passes check.py; deliberate hierarchy. No action.
11. **Nit. Home phone is long (nine rows).** "START HERE" and two result links triage it. Recheck only if the intro grows.
12. **Nit. Owner facts still outstanding** (46-orbit baseline, status and dates per project, quadrotor trial count, tricycle built or not and FEA result, text versions of equation images, video). They gate findings 1, 2 and 4.

Total: 12 findings (3 Major, 5 Minor, 4 Nit). Cycle 269's items on titles (8) and the lone ARGUS fact row (6) are resolved and not repeated; ARGUS was not re-viewed this cycle.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, "For the record" block, nine ruled rows with stamps, and the struck "three weeks to 15 minutes".
- Home pointer rows with specific numbers and "START HERE".
- Descriptive titles and descriptions on all pages, canonical, og, twitter, JSON-LD, sitemap, robots, noindex 404.
- Sysid and Hasselhoff ledgers, tether page's plain explanation, and image-failure fallbacks that keep captions and links.
- Breadcrumb plus previous/next pager.
- check.py coverage (blocked images, forced colors, reflow, identity on first screen, stamp), currently all passing.

## Overall verdict
The site is coherent, plain and clearly authored, and cycle 269 changed only titles and one fact row, so regressions are unlikely; check.py passes all 320 lines. Looks, SEO, UX and fun all sit at 7 for content and ownership reasons rather than craft: three thin pages, LinkedIn as the only contact, and all photos and the resume on Wix. The designer has correctly refused to invent facts. Further gains need the owner to supply image and PDF files, decide on email, and write a few specific sentences for snake, Raftar and ARGUS. Remaining layout work is optional polish (Raftar ledger duplication, snake title). Research this cycle was blocked, so best-practice claims are unverified; only Home phone, Raftar phone, tether tablet and Projects desktop were viewed.

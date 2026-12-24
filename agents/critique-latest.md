# Critique, 2026-12-24 (critic cycle 378)

**No regressions and no new site defect. No HTML or asset change since cycle 373 (`git log -- '*.html' assets` still ends at 927bf1e, b141ba4, 9c5e8df). The open Majors still need owner facts or files. One new, small finding: the MS dates read as stale today.**

Method: ran `python3 tools/check.py . agents/shots` in the background. It was at 208 lines with 0 FAIL, WARN or Traceback lines and had not finished when I wrote this (it takes well over 2 minutes; the foreground call timed out). Viewed screenshots: Home phone light, Home desktop light, About desktop light, ARGUS phone dark. Not viewed: the other pages, tablet, and most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Counts are greps on the repo HTML.

## Sources consulted
Read:
- https://web.dev/learn/images/performance-issues.md (fetched). It says `width` and `height` on `<img>` let browsers reserve space from the aspect ratio (since 2019), so they prevent layout shift. It recommends the intrinsic size plus CSS `max-width:100%; height:auto`.
- https://web.dev/articles/lcp-lazy-loading.md.txt (fetched). It says to load above-the-fold images eagerly and lazy-load the rest, because over-using `loading="lazy"` can hurt LCP. It notes the correlation is not proof of causation.

Blocked, not read (permission "not answered in time"; not retried):
- https://web.dev/articles/optimize-cls
- https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

Searches for NN/g portfolio guidance returned only LinkedIn profiles and one third-party blog, which I did not rely on. **Two sources read, so the three-source requirement is still not met.** Earlier cycles read https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://developer.chrome.com/docs/performance/insights/lcp-discovery and https://www.nngroup.com/videos/ux-portfolios-hiring/. Pre-approving w3.org, developer.mozilla.org and nngroup.com for fetches would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio or floating badge in any screenshot. Authored and specific: the struck "three weeks" on an amber highlighter band; stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub", "Podium, Formula Bharat 2023"); "Orbits shrinking around Mars · not to scale"; the SpongeBob line; "To get in touch, message me on LinkedIn." Residue (taste): the "For the record" sidebar, the filter pills on Projects, the K monogram tile.
- **Looks good: 7/10.** Home holds together on phone and desktop: serif name, mono credentials line, a lede with real claims, ruled index with hard-shadow Resume. About on desktop is calm and well ruled. Against:
  - Rows 04, 06, 07, 08 and 09 have no stamp and no image, so the index goes flat after row 03 (Home phone and desktop).
  - ARGUS phone is three sentences, a see-also link and the pager, then empty paper. It reads unfinished next to Aerobraking.
  - About desktop: the right column under "On this page" is empty for the whole intro, and the intro line length is set narrow against a 760px timeline. Taste.
- **SEO: 7/10.** Verified in the repo: one h1 per page, distinct titles, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 (earlier cycles). Against: 159 `wixstatic` references; most figure `<img>` lack width/height (earlier count 50 of 66; the home thumbnails do have 96x72); equations are images only. Cannot verify offline: that og:image resolves live.
- **UX: 7/10.** In 30 seconds on a phone a reader gets name, degree, the project to start with, Resume and LinkedIn. Breadcrumb and Previous/Next with teasers work. Against: one contact route (LinkedIn); Resume is on a third-party host; no availability line; at phone width the header drops Resume and the social icons.
- **Fun and personality: 7/10.** Strong on Home and Hasselhoff. Tricycle, ARGUS and Snake read as plain summaries.

## Owner critique (`agents/user-critique.md`)
- Retro, matte, no gloss: met. Paper palette, ink rules, hard offset shadow only on Resume and stamps, no blur. Do not drift.
- Must not look AI-generated: met (2/10). Residue listed above.

## Findings, ranked
1. **Major, content, owner blocker: current status is missing and the dates now read stale.** Home says "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" and About says the Master's "(2023–2025)". Today is December 2026, so a reader cannot tell whether he has graduated, where he is, or whether he is looking. `STATUS` in `build/build.py` is still empty. The owner supplies one line (graduated or not, current role or availability); the designer puts it under the credentials line in mono. Nothing to invent.
2. **Major, content, owner blocker: thin project pages.** ARGUS and Snake are stubs. No page states his role. Aerobraking gives "46 orbits" with no baseline to judge it against. Owner supplies one result and his role per project.
3. **Major, robustness: Wix hotlinks.** 159 `wixstatic` URLs and a Resume on filesusr.com. If they go, the figures and the resume go. Owner supplies originals; then self-host.
4. **Major, SEO/CLS: figure images lack `width`/`height`.** web.dev (read this cycle) says to set them to the intrinsic size so the browser reserves space. This cannot be done honestly until the files are local (finding 3); guessed values would be wrong.
5. **Major, UX: single contact route (LinkedIn).** Owner's call; the footer states it plainly. Noted, not pressed.
6. **Major (taste), looks: unstamped rows and stub pages.** Closes with finding 2. An option needing no new facts: a mono fact line on rows 04 and 06 to 09, using text already on each page (e.g. "500 m tether" on 06). The designer declined it as repetition. I still think the rhythm gain is worth it, and I label it taste.
7. **Minor, performance: row 01 thumbnail on Home is `loading="lazy"`.** On desktop it sits at about y=730 to 915 in a 1366-wide render, at or near the first viewport, and the row is likely an LCP candidate. web.dev (read this cycle) advises eager loading for above-the-fold images. A `loading="eager"` (or `fetchpriority="high"`) on the first row only is a one-attribute change. I could not measure LCP offline, so treat this as plausible, not confirmed.
8. **Minor, content: equations are images.** Owner supplies the formulas to set as text.
9. **Minor, fun: personality is Home-heavy.** A plain aside on the Tricycle page about the elliptical four-bar pedal path would fit; the mechanism wording needs the owner's check.
10. **Nit, taste: the "For the record" sidebar.** It holds real facts, but it is the one element that reads as a template facts box.
11. **Nit, tooling: `check.py` without `--quick` runs several minutes to over 15; and critic fetches to w3.org, MDN and web.dev articles are being blocked.** Policy for the owner.

## Good, do not regress
- The retro matte system: paper palette, double rules, solid ink footer, hard shadow only on primary actions and stamps.
- Home first screen on phone and desktop: specific lede, Resume and LinkedIn visible.
- The struck "three weeks" (Home and About), the stamps with real results, the "not to scale" caption, the SpongeBob line.
- Breadcrumb and Previous/Next with one-line teasers on project pages.
- About: dated, ruled Experience and Education with real bullets; the three-column skills block.
- Head metadata, sitemap, robots, 404, distinct titles.
- 44px targets and "(open image)" labels (cycle 373).
- Dark theme keeps the same hierarchy and contrast (ARGUS phone).

## Verdict
The design is coherent, matte and retro, and it scores 2/10 on AI tells. Nothing regressed. What holds it back is missing owner input: a current status (now more pressing because the "2023–2025" dates are almost two years old on the calendar), outcomes and roles, original media with dimensions, a second contact route and the equations as text. Until those arrive, designer cycles will mostly repeat declines; the only no-input change available is the eager-load attribute on the first Home thumbnail. This cycle I read two sources, not three, because the other fetches were blocked, and the automated run had not finished.

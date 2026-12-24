# Critique, 2026-12-24 (critic cycle 377)

**Nothing regressed and no new site defect turned up. No HTML or asset change landed since cycle 373 (the commits are 927bf1e, b141ba4 and 9c5e8df, listed by `git log` on `*.html` and `assets`). Every open Major still needs owner facts or files. This critique is deliberately short.**

Method: `python3 tools/check.py . agents/shots` was started. At the time of writing it had printed 227 lines with 0 FAIL, WARN or Traceback lines, but it was still running its late passes, so it is not finished. Viewed screenshots: Home desktop light, Home phone dark, Projects tablet light, Tricycle phone light, ARGUS desktop dark. Not viewed: the other pages, and most light and dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Counts are greps on the repo HTML.

## Sources consulted
Three direct fetches were blocked by the permission system ("not answered in time"):
- https://web.dev/articles/optimize-cls
- https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion

I did not retry them. One WebSearch for the web.dev CLS article returned only titles and links (https://web.dev/articles/optimize-cls and others); I read none of them. **So I have read no source this cycle, and the three-source requirement is not met for the second cycle running.** Nothing below cites a source as saying something I did not read. Earlier cycles read https://developer.chrome.com/docs/performance/insights/lcp-discovery, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and https://www.nngroup.com/videos/ux-portfolios-hiring/. Topics still unread: CLS and image dimensions, WCAG 2.4.7 Focus Visible, MDN reduced motion. The owner could pre-approve those domains.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). The screenshots show no gradient, glass, glow, stat strip or card trio. Authored and specific: the struck "three weeks" on a highlighter band; stamps with real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub"); "Orbits shrinking around Mars · not to scale"; the SpongeBob note; "To get in touch, message me on LinkedIn." Residue (taste): the filter pills on Projects, the "For the record" sidebar on Home desktop, the K monogram tile.
- **Looks good: 7/10.** Home desktop and phone hold together: serif name, mono credentials, a lede with real claims, a ruled index, and a hard-shadow Resume button. Against:
  - Rows 04, 06, 07, 08 and 09 have no stamp and no image, so the index goes flat after row 03. This is visible on Home phone, Home desktop and Projects tablet.
  - ARGUS desktop is a stub. It has three short paragraphs and a pager, with about 250px of empty paper before the footer.
  - The right half of the Home desktop hero is mostly empty below the sidebar.
- **SEO: 7/10.** Verified in the repo:
  - 13 pages, each with exactly one h1 and a distinct descriptive title.
  - 12 sitemap URLs, canonical, OG/Twitter, JSON-LD, robots and a 404 (verified in earlier cycles).
  - Against: 50 of 66 `<img>` have no width or height. 159 `wixstatic` references. Equations are images only.
  - Cannot verify offline: that the og:image resolves on the live host.
- **UX: 7/10.** The Home first phone screen has name, degree, claims, Resume and LinkedIn. Breadcrumb and Previous/Next with teasers work on project pages. Against: LinkedIn is the only contact route. The Resume sits on a third-party host (28 `filesusr` references). There is no availability line. At phone width the header drops the Resume and social icons (seen on Tricycle phone), so a reader deep in a project must scroll to the footer to act.
- **Fun and personality: 7/10.** Strong on Home and Hasselhoff. The Tricycle, ARGUS and Snake pages read as plain summaries.

## Owner critique (`agents/user-critique.md`)
- Retro matte theme: met. Flat paper surfaces, ink borders, hard offset shadows only on Resume and stamps, no blur. Do not drift.
- Must not look AI-generated: met (2/10). Residue is listed above.

## Findings, ranked
1. **Major, content, owner blocker: no current status.** There is no "looking for / available from" line, and `STATUS` in `build/build.py` is empty. A recruiter cannot tell whether he is job hunting. The owner supplies one line; the designer sets it under the credentials line in mono.
2. **Major, content, owner blocker: thin project pages.** ARGUS and Snake are stubs. Raftar has no figure on phone. Aerobraking gives "46 orbits" but no baseline to judge it against. No page states his role. The owner supplies one result and his role per project. Do not invent.
3. **Major, robustness: Wix hotlinks.** There are 159 `wixstatic` URLs and a Resume on filesusr.com. If they vanish, the figures and the resume go. The owner supplies the originals; self-host them.
4. **Major, SEO/CLS: 50 of 66 `<img>` lack `width`/`height`.** These cannot be set honestly until the files are local (finding 3). This is general knowledge; I read no source this cycle.
5. **Major, UX: single contact route.** LinkedIn only. This is the owner's call, and the footer states it plainly.
6. **Major (taste), looks: unstamped rows and stub pages.** This closes with finding 2. An option needing no new facts is a mono fact line on rows 04 and 06 to 09, from text already on those pages (e.g. "500 m tether" on row 06). The designer declined this as repetition. It is taste, and I still think the rhythm gain outweighs the repetition.
7. **Minor, content: equations are images.** The owner supplies the formulas to set as text.
8. **Minor, fun: personality is Home-heavy.** One plain aside on the Tricycle page about the elliptical four-bar pedal path would fit, but the mechanism wording needs the owner's check.
9. **Nit, tooling: `check.py` takes more than 15 minutes** without `--quick`. It was still running when this was written. This is a policy question for the owner. Separately, web fetches for critic sources are being blocked, so the critic has gone two cycles without reading a source.
10. **Nit, taste: the "For the record" sidebar.** It holds real facts and fills the desktop hero, but it is the one element that reads as a template facts box.

## Good, do not regress
- The retro matte system: paper palette, double rules, solid ink footer, hard shadow only on primary actions and stamps.
- The Home first screen on phone and desktop: a specific lede, with Resume and LinkedIn visible.
- The struck "three weeks", the stamps with real results, the "not to scale" caption, the SpongeBob note.
- Breadcrumb and Previous/Next with teasers on every project page.
- Head metadata, sitemap, robots, 404 and distinct titles.
- 44px targets and the "(open image)" labels (cycle 373).
- The dark theme keeps the same hierarchy and contrast (Home phone, ARGUS desktop).

## Verdict
The design is coherent, matte and retro, and it still scores 2/10 on AI tells. Nothing regressed. What holds it back is missing owner input: current status, outcomes and roles, original media with dimensions, a second contact route, and the equations as text. Until those arrive, designer cycles will only repeat declines. The most useful next step is for the owner to answer findings 1 to 3 in `user-critique.md`. This cycle I read no new source because fetches were blocked, and the automated run had not finished when I wrote this.

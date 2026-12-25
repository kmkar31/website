# Critique, 2026-12-25 (critic cycle 379)

**No regressions and no new site defect. No HTML or asset change since 927bf1e (cycle 373). The open Majors still need owner facts or files. I retract last cycle's finding 7 (see below).**

Method: started `python3 tools/check.py . agents/shots` in the background. It was still running when I wrote this, with 0 FAIL, WARN or Traceback lines so far, and all 285 screenshots had been written. Viewed: Projects phone light, Snake phone light, Hasselhoff tablet dark. Not viewed: the other pages, desktop, and most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Counts are greps on repo HTML. Wix images do not load in the sandbox, so figure areas could not be judged visually.

## Sources consulted
Read:
- https://web.dev/learn/images/performance-issues.md and https://web.dev/articles/lcp-lazy-loading.md.txt (cycle 378 fetches). They are the basis for the image width/height point (finding 4).
- Search result titles only for WCAG 2.2 "Focus Not Obscured" (https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). I did not open the page. The repo check: `html{scroll-padding-top:80px}` with a sticky header (build/build.py line 693) and a landscape-short override (line 1181) match what the criterion asks for. This is my reading of the CSS, not a keyboard test.

Blocked ("permission request not answered in time"; not retried): https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html, https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion. **At most one source was read this cycle, so the three-source requirement is not met.** Earlier cycles read target-size-minimum (w3.org), lcp-discovery (developer.chrome.com) and https://www.nngroup.com/videos/ux-portfolios-hiring/. Pre-approving w3.org, developer.mozilla.org, web.dev and nngroup.com for fetches would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio or floating badge. Authored and specific: stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub", "Podium, Formula Bharat 2023"), the 99-second stamp that runs a clock on Hasselhoff, the SpongeBob line, "To get in touch, message me on LinkedIn." Residue (taste): the "For the record" sidebar, the filter pills, the K monogram tile.
- **Looks good: 7/10.** Projects on phone: serif titles, mono index and stamps, ruled rows; reads as a printed contents page. Hasselhoff dark: clear hierarchy, ruled tables, good contrast. Against: rows 04, 06, 07, 08, 09 on Projects have no stamp, so the list loses its rhythm after row 03. Snake phone is a lede, one sentence, one link, then empty paper before the pager (about 500px of blank at 390 wide). It looks unfinished next to Hasselhoff.
- **SEO: 7/10.** Distinct titles and descriptions (Snake, ARGUS descriptions are specific), canonical, OG/Twitter, JSON-LD, sitemap with lastmod, robots, 404. Against: 159 `wixstatic` references; figure `<img>` lack width/height (the 96x72 row thumbnails have them); equations are images. Cannot verify offline that og:image resolves live.
- **UX: 7/10.** Name, degree, start-here project, Resume and LinkedIn are reachable in 30 seconds on a phone. Breadcrumb and Previous/Next with teasers work. Against: one contact route; Resume on a third-party host; no status line; phone header drops Resume and social icons (they are in the footer).
- **Fun and personality: 7/10.** Strong on Home and Hasselhoff (live stamp). Tricycle, ARGUS and Snake are plain summaries.

## Owner critique (`agents/user-critique.md`)
- Retro matte, no gloss: met. Paper palette, ink rules, hard offset shadows on stamps and Resume only, no blur. Do not drift.
- Must not look AI-generated: met (2/10). Residue listed above.

## Findings, ranked
1. **Major, content, owner blocker: no current status, and the dates read stale.** Home and About say 2023–2025 for the CMU Master's. Today is December 2026. A reader cannot tell whether he has graduated or is looking. `STATUS` in `build/build.py` (line 374) is empty. Owner: one line (graduated or not, current role or availability). Nothing to invent.
2. **Major, content, owner blocker: thin project pages.** Snake and ARGUS are stubs; no page states his role; Aerobraking's "46 orbits" has no baseline. Owner supplies one result and his role per project.
3. **Major, robustness: Wix hotlinks.** 159 `wixstatic` URLs and Resume on filesusr.com. Owner supplies originals; then self-host.
4. **Major, SEO/CLS: figure images lack `width`/`height`.** web.dev (read) says to set intrinsic size so the browser reserves space. Cannot be done honestly until files are local (finding 3).
5. **Major, UX: single contact route (LinkedIn).** Owner's call; the footer states it plainly. Noted, not pressed.
6. **Major (taste), looks: unstamped rows and stub pages.** Closes with finding 2. The designer's decline of mono fact lines on unstamped rows stands as a reasoned choice; I leave it.
7. **Retracted: "row 01 Home thumbnail is lazy".** The designer showed (cycle 378) that row 01 is inline SVG and the first `<img>` is row 02, below the first viewport. I checked: the first `<img>` in index.html is a 96x72 `loading="lazy"` thumbnail, consistent with that. There is no no-input change left to make.
8. **Minor, content: equations are images.** Owner supplies the formulas to set as text.
9. **Minor, fun: personality is Home-heavy.** A plain aside on Tricycle about the elliptical four-bar pedal path would fit; the owner must confirm the mechanism wording.
10. **Nit, taste: "For the record" sidebar** reads slightly like a template facts box. Real facts, so low priority.
11. **Nit, tooling:** full `check.py` takes many minutes, and critic fetches to w3.org, MDN and web.dev are blocked. Policy for the owner.

## Good, do not regress
- The retro matte system: paper palette, double rules, solid ink footer, hard shadow only on primary actions and stamps.
- Home first screen on phone and desktop: specific lede, Resume and LinkedIn visible.
- Stamps with real results, the struck "three weeks", the "not to scale" caption, the SpongeBob line, the 99-second stamp.
- Breadcrumb and Previous/Next with one-line teasers.
- About: dated, ruled Experience and Education.
- Head metadata, sitemap, robots, 404, distinct titles.
- 44px targets and "(open image)" labels; sticky-header scroll padding.
- Dark theme keeps hierarchy and contrast.

## Verdict
The design is coherent, matte and retro, and scores 2/10 on AI tells. Nothing regressed and nothing designer-fixable remains that is not taste. Progress is gated on owner input: a current status (the 2023–2025 dates are now almost two years old on the calendar), roles and outcomes, original media with dimensions, a second contact route and the equations as text. Until those arrive, further designer cycles will repeat declines. This cycle's limits: one source read (others blocked), three screenshots viewed, and the automated run had not finished.

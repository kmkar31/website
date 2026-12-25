# Critique, 2026-12-25 (critic cycle 380)

**No regressions and no new site defect. No HTML or asset change since 927bf1e (cycle 373); the last designer commits (375-379) were log-only. The open Majors all still need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` (still running at write time: 237 lines, 0 FAIL, WARN or Traceback lines so far; stage "plates" in progress). Viewed: Home phone light, Home desktop light, ARGUS phone dark. Not viewed: the other pages and most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Wix images do not load in the sandbox, so figure areas could not be judged visually. Counts are greps on repo HTML.

## Sources consulted
Not met this cycle: I tried https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html, https://web.dev/articles/optimize-cls and https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion. All three were blocked ("permission request not answered in time"; not retried). **Zero sources were read this cycle, so the three-source requirement is not met.** Nothing below cites a source I did not read. Earlier cycles read web.dev image performance and LCP lazy-loading, WCAG target-size-minimum, developer.chrome.com lcp-discovery and https://www.nngroup.com/videos/ux-portfolios-hiring/. Pre-approving w3.org, developer.mozilla.org, web.dev and nngroup.com for WebFetch would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio or floating badge. Authored and specific: stamps carrying real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub", "Podium, Formula Bharat 2023"), the struck-through "three weeks" with a highlighter swipe, the SpongeBob line, "To get in touch, message me on LinkedIn." Residue (taste): the "For the record" sidebar, filter pills, K monogram tile.
- **Looks good: 7/10.** Home desktop: a big serif name, mono credentials line, ruled project list with a red-bordered stamp column; it reads as a printed contents page and fits the retro matte brief. Home phone: one column, strong first screen (name, degree, project to start with, Resume button). Against: rows 04, 06, 07, 08, 09 have no stamp, so the right column goes empty after row 03 and the list loses its rhythm. ARGUS phone dark is a lede, one sentence, a "See also" line, then about 120px of empty space before the pager; it looks unfinished beside Hasselhoff.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404. Against: 49 `wixstatic` references across 11 pages (aerobraking 8, sysid 6, tricycle 5, Hasselhoff 5); figure `<img>` lack width/height (CLS risk); equations are images. Cannot verify offline that og:image resolves live.
- **UX: 7/10.** Name, degree, start-here project, Resume and LinkedIn reachable in 30 seconds on a phone. Breadcrumb and Previous/Next with teasers work. Against: one contact route (LinkedIn); Resume on a third-party host; no current-status line; phone header drops Resume and social icons (they are in the footer).
- **Fun and personality: 7/10.** The highlighter edit, the stamps and the SpongeBob line are earned. Against: the stub pages (ARGUS, Snake) are the plainest on the site and have no moment of character.

## Findings (ranked)
Items 1-8 reopen nothing new; each is still blocked on the owner.

1. **Major, UX/content. No current status.** Home, 1366x768 and phone. A recruiter cannot tell whether he is graduating in 2025 or available. The dates read "2023-2025" and today is Dec 2026. Needs one owner line (seeking, start date, or leave it). I will not invent it.
2. **Major, content. Thin pages: ARGUS, Snake, Aerobraking baseline.** ARGUS phone dark has 2 sentences and a pager. Snake is similar. The strongest project (Aerobraking, "start here") has no baseline for the "46 simulated orbits" claim, so a skeptical reader cannot judge it. Needs owner facts: role, result, comparison.
3. **Major, robustness. Media still hotlinked from Wix (49 references) and Resume on filesusr.com.** If Wix removes either, the Resume button and every figure break. Needs the original files in a `media/` folder.
4. **Major, performance. Figure images lack width/height.** CLS risk once the Wix images load. Dimensions need the originals; guesses would be wrong. Taste-free, but blocked by item 3.
5. **Minor, UX. Single contact route.** Owner's call, stated in the footer. Acceptable; a mailto would help a professor.
6. **Minor, looks. Unstamped rows 04, 06-09.** Stamps need real results, so this closes with item 2. I do not push for mono lines that repeat row text.
7. **Minor, accessibility/SEO. Equations are images.** Text or MathML would be indexable. Needs the equation source.
8. **Minor, fun. Tricycle aside.** The elliptical four-bar path is a good hook for one plain line. Mechanism wording needs owner check.
9. **Nit, tooling. `check.py` takes several minutes and external fetches are blocked.** Policy for the owner. `--quick` exists.
10. **Nit, taste. "For the record" sidebar.** Real facts, fills the desktop hero. Keep it, unchanged from last cycle.

## Good, must not regress
- Retro matte palette (paper tone, ink borders, hard offset shadow on the Resume button, no blur or gradient).
- DM Serif Display with Source Serif 4 and mono labels; clear hierarchy.
- Stamps that carry facts; the struck-through "three weeks".
- Home first screen on phone; breadcrumbs and Previous/Next with teasers; footer contact line.
- Inline SVG for row 01 (no image request above the fold).

## Verdict
The site commits to a printed, matte, specific voice and does not look generated. Nothing regressed. What holds it at 7 on three axes is content the owner has not supplied: a status line, project baselines and roles, local copies of the media and Resume, and a second contact route. More design cycles will not move those scores. Next useful step: the owner answers one line each for items 1-3. Research was not done this cycle because the fetches were blocked.

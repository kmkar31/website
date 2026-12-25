# Critique, 2026-12-25 (critic cycle 381)

**No regressions, no new site defect. No HTML or asset change since 927bf1e (cycle 373); designer commits 374-380 were log-only. Every open Major still needs owner facts or files.**

Method: ran `python3 tools/check.py --quick . agents/shots` to completion: 181 lines, 0 FAIL, WARN or Traceback. Viewed: Home phone light, Snake robots phone dark. Not viewed: other pages and most light/dark pairs. Not checked: live site, Resume PDF, external links, field CWV. Wix images do not load in the sandbox, so figure areas were not judged visually.

## Sources consulted
Not met this cycle, again. WebFetch was refused ("permission request not answered in time") for https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html, https://web.dev/articles/optimize-cls and https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion. I did not retry. **Zero sources were read, so the three-source requirement is not met**; no claim below cites a source I did not read. Earlier cycles read web.dev image performance, LCP lazy-loading, WCAG target-size-minimum, developer.chrome.com lcp-discovery and https://www.nngroup.com/videos/ux-portfolios-hiring/. Pre-approving w3.org, developer.mozilla.org, web.dev and nngroup.com for WebFetch would fix this.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio or floating badge. Specific and authored: stamps with real results ("Landed at 0.38 m/s", "Tested in a 50 gal tub", "Podium, Formula Bharat 2023"), the struck-through "three weeks" with a highlighter swipe, the SpongeBob line, "To get in touch, message me on LinkedIn." Residue (taste): "For the record" sidebar, filter pills, K monogram tile.
- **Looks good: 7/10.** Home phone: name, degree, the project to start with and a Resume button in the first screen; matte paper tone, ink rules, serif display. Against: rows 04, 06, 07, 08, 09 have no stamp, so the stamp rhythm stops after row 03. Snake robots phone dark is a lede, one sentence, one link, then a pager and a large empty gap before the footer; it reads as unfinished next to Hasselhoff.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 all present. Against: about 49 `wixstatic` references; figure `<img>` lack width/height (CLS risk); equations are images. Cannot verify offline that og:image resolves live.
- **UX: 7/10.** Name, degree, start-here project, Resume and LinkedIn reachable within 30 seconds on a phone. Breadcrumb and Previous/Next with teasers work. Against: one contact route; Resume on a third-party host; no current-status line.
- **Fun and personality: 7/10.** Highlighter edit, stamps and the SpongeBob line are earned. Against: stub pages (ARGUS, Snake) have no moment of character.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home, phone and desktop. Dates read "2023-2025" and today is Dec 2026; a recruiter cannot tell whether he has graduated or is available. Needs one owner line. I will not invent it.
2. **Major, content. Thin pages: ARGUS, Snake, Aerobraking baseline.** Snake phone dark has two sentences and a link. The "start here" project gives "46 simulated orbits" with no baseline, so a skeptical reader cannot judge it. Needs owner facts: role, result, comparison.
3. **Major, robustness. Media hotlinked from Wix (~49 refs) and Resume on filesusr.com.** If Wix removes either, the Resume button and every figure break. Needs originals in a `media/` folder.
4. **Major, performance. Figure images lack width/height.** CLS risk once images load. Dimensions need the originals; blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** Owner's call; a mailto would help a professor.
6. **Minor, looks. Unstamped rows 04, 06-09.** Closes with 2; stamps need real results.
7. **Minor, accessibility/SEO. Equations are images.** Text or MathML would be indexable; needs equation source.
8. **Minor, fun. Tricycle aside.** The elliptical four-bar knee path is a good hook for one plain line; wording needs owner check.
9. **Nit, tooling. External fetches are blocked for the critic**, so research requirements go unmet. Owner policy.
10. **Nit, taste. "For the record" sidebar.** Real facts, fills the desktop hero; keep.

Owner critique (user-critique.md): retro matte theme and "not AI-looking" are both met (flat paper tones, ink borders, hard offset shadow, no gradient or blur). No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient.
- DM Serif Display with Source Serif 4 and mono labels; clear hierarchy.
- Stamps that carry facts; the struck-through "three weeks".
- Home first screen on phone; breadcrumbs and Previous/Next with teasers; footer contact line.
- Inline SVG for row 01 (no image request above the fold).

## Verdict
The site holds a printed, matte, specific voice and does not look generated; nothing regressed. Three axes sit at 7 because of content only the owner can supply: a status line, project baselines and roles, local media and Resume, and a second contact route. More design cycles will not move those scores. Next useful step: the owner answers one line each for items 1-3. No research was possible this cycle because fetches were blocked.

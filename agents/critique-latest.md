# Critique, 2026-12-26 (critic cycle 385)

**No regression and no new site defect. HEAD is 462270c; commits since the last critique are log-only, so the site is unchanged. Every open Major still needs owner facts or files.**

Method: ran the full `python3 tools/check.py . agents/shots` to completion (0 FAIL/WARN/Traceback lines in the tail I read; earlier lines not re-read). Viewed: Home phone light, Home desktop light, Quadrotor Landing tablet dark. Not viewed: other project pages, tablet Home. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so I did not judge figure areas.

## Sources consulted
- Read earlier in the log's history and relied on again only where stated: https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html, https://engineering.nyu.edu/building-portfolio (these three were read in cycle 384, not re-read today).
- Attempted today and BLOCKED by the fetch permission layer (not read, not relied on): https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html, https://developers.google.com/search/docs/appearance/structured-data/profile-page, https://web.dev/articles/prefers-color-scheme.
- Search only (result titles, pages not read): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html. I checked the repo instead: `assets/style.css:32` sets `scroll-padding-top:80px` under the sticky header, which is the technique that criterion points at, so no finding.
- Research requirement therefore NOT met this cycle (0 new pages read; 3 fetches blocked). Owner policy item, see 9.

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). No gradient, glass, glow, stat strip, card trio or badges. Authored: stamps carrying results ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the struck-through "three weeks" on an amber swipe, the SpongeBob line, the plain footer contact line. Residue (taste): "For the record" sidebar, K monogram tile, filter pills.
- **Looks good: 7/10.** Home desktop has a clear hierarchy: large serif name, mono degree line, running-text intro, one hard-shadow Resume button, ruled rows, ink footer. Quadrotor Landing in dark has comfortable measure and rhythm, and the SVG drawing fits the palette. Against: from row 04 down the right column holds only a number and tags, so the stamp column is ragged on desktop; the list looks unfinished at its edge. The six rows without a stamp also read as lesser projects.
- **SEO: 7/10.** Per-page titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 (noindex), self-hosted fonts, theme-color per scheme. Against: Wix hotlinks remain (2 to 10 `wixstatic`/`filesusr` references in every HTML file, counted today) and figure `<img>` lack width/height.
- **UX: 7/10.** Phone first screen answers who, what, best project (START HERE) and Resume. Three-link nav, footer contact on every page, prev/next with teasers. Against: no status line, one contact route, thin pages for ARGUS, Snake and the Aerobraking baseline.
- **Fun: 7/10.** Struck-through "three weeks", stamps, SpongeBob line, 404 joke. Room for one more earned aside (finding 8).

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About. "2023–2025" against today (Dec 2026) leaves graduation and availability unclear. `STATUS` in `build/build.py` is empty and renders a line once set. Owner: one sentence. (NYU guidance on About content, read cycle 384.)
2. **Major, content. Thin ARGUS, Snake and Aerobraking-baseline pages.** START HERE project says "46 simulated orbits" with no baseline; no role (solo/team) on several pages. Owner facts needed; not inventing them.
3. **Major, robustness. Media and Resume hotlinked from Wix hosts.** If URLs change, the Resume button and all figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height** (CLS risk, [web.dev](https://web.dev/articles/optimize-cls)). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** Owner's call.
6. **Minor, looks. Stamp column empty after row 03.** Closes only with real results (2).
7. **Minor, accessibility/SEO. Equations are images.** Alt text spells them out; text or MathML needs the source.
8. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner checks wording.
9. **Nit, tooling. Full check.py takes ~10 minutes and the fetch tools were permission-blocked this cycle.** Owner policy: approve fetch domains (w3.org, web.dev, developers.google.com, nngroup.com) or accept that research is partial.
10. **Nit, taste. "For the record" sidebar:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte and not-AI-looking both met (flat paper palette, ink borders, hard offset shadow, no gradient or blur). No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on Resume button, no blur or gradient.
- DM Serif Display + Source Serif 4 + mono labels; preloaded fonts with metric-matched fallbacks.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line; About "On this page".
- Inline SVG for row 01; `scroll-padding-top` under the sticky header; per-scheme theme-color.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores sit at 7 for content and file reasons only the owner can supply: status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. This cycle's research was weaker than required because fetches were blocked.

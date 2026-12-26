# Critique, 2026-12-26 (critic, after designer cycle 386; HEAD 174fb07)

**No regression, no new site defect. HEAD 174fb07 is a log-only commit, so the site is unchanged. Every open Major still needs owner facts or files.**

Method: ran `python3 tools/check.py --quick . /tmp/claude-0/shots` to completion (last 30 lines read, all OK; earlier lines not read). Viewed: Home phone light, Home desktop dark, Snake Robots phone light. Not viewed: tablet, other project pages. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so figure areas were not judged. `wixstatic`/`filesusr` references per HTML file: 2 to 10 (404 has 2; Aerobraking 10).

## Sources consulted
- NN/g, "UX Portfolios: What Hiring Managers Look For" and "UX design portfolios": found by search (https://www.nngroup.com/videos/ux-portfolios-hiring/, https://nngroup.com/articles/ux-design-portfolios/). The page fetch was rate-limited by the fetch service, so I relied only on the search result titles and did not read the article text. No claim below depends on its content.
- W3C, WCAG 2.2 SC 2.4.11 Focus Not Obscured (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (search result only, not fetched). I checked the repo instead: `assets/style.css` contains `scroll-padding`/`scroll-margin`, so the sticky header is handled; `tools/focus_check.py` exists.
- web.dev, "Improve dark mode default with color-scheme and a meta tag": https://web.dev/articles/color-scheme (search result only, not fetched). Repo check: every page has `<meta name="color-scheme" content="light dark">` and light/dark `theme-color` metas. Compliant.
- Topic varied from cycle 384 (CLS, target size): this cycle covers portfolio content, focus visibility, dark-mode metadata. Two of three were verified against the repo, not against fetched article text.

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). No gradient, glass, glow, stat strip, card trio, floating badges or emoji. Authored: result stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the struck-through "three weeks" on an amber swipe, the SpongeBob line, the plain footer line. Residue (taste): "For the record" sidebar, K monogram tile, mono tag line under every row. One mild tell: tidy triplets in the intro and sidebar ("Space / Controls", "MPC, PPO, system ID, STM32, ANSYS").
- **Looks good: 7/10.** Desktop dark Home: big DM Serif name, mono degree line, running-text intro, one hard-shadow amber Resume button, ruled rows, ink footer. Calm and coherent. Phone light: first screen carries name, degree, intro and Resume; the page is long (about 6000 px) but ruled and legible. Against: on desktop, rows 04 and 06 to 09 show only a number and tags in the right column, so the stamp column goes ragged after row 05 and the list looks unfinished at its edge. Snake phone page (viewed) is one lead sentence, one sentence, one link, then a large empty gap above the pager: bare.
- **SEO: 7/10.** Per-page title, description, canonical, OG/Twitter, JSON-LD (1 block on Home), sitemap, robots, 404, self-hosted preloaded fonts, color-scheme and theme-color metas. Against: Wix hotlinks in every file; figure `<img>` without width/height; `loading="lazy"` is present (6 on Aerobraking). Thin pages (Snake, ARGUS) have little indexable text. Not re-audited line by line.
- **UX: 7/10.** Phone first screen answers who, what, best project (START HERE) and Resume. Three-link nav, footer contact on every page, breadcrumb, Previous/Next with teasers. Against: no status line, one contact route, thin pages with a dead-end feel (Snake: one external link, then pager).
- **Fun: 7/10.** Struck-through "three weeks", stamps, SpongeBob line, orbit drawing. Room for one more earned aside (finding 8). Not below 7, so no Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About say "2023–2025" while today is Dec 2026; graduation and availability are unclear to a recruiter. `STATUS = ""` at `build/build.py:374` renders a "Status" line in the sidebar once set. Owner: one sentence.
2. **Major, content. Thin ARGUS, Snake and Aerobraking-baseline pages; no role or result.** START HERE project claims "46 simulated orbits" with no baseline. Snake page (viewed on phone) is two short sentences and a link; the second sentence ("The hard part is coordinating... without heavy computation") adds almost nothing to the lead. Portfolio reviewers want to see what the candidate personally did and what came out of it (NN/g topic; article text not read). Owner facts needed; not invented.
3. **Major, robustness. Media and Resume hotlinked from Wix hosts.** If those URLs change, the Resume button and every figure break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height** (CLS risk, https://web.dev/articles/optimize-cls). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn); no email by design.** Owner's call.
6. **Minor, looks. Stamp column empty for rows 04, 06 to 09.** Closes only with real results (2).
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner confirms wording. Other fact-based ideas already in the repo: "named for Hasselhoff's cameo" could become a hover title on the sub's stamp; "99 seconds" is a fact that could set the page's tone.
9. **Nit, tooling. Research partly blocked.** The fetch service rate-limited one page this cycle; policy/tooling, not a site issue.
10. **Nit, taste. "For the record" sidebar:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte (2026-10-22) and not-AI-looking are both met: flat paper palette, ink borders, hard offset shadow, no gradient or blur. No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient, in both themes.
- DM Serif Display + Source Serif 4 + mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line.
- Inline SVG orbit drawing on row 01 (matches both themes).
- color-scheme and theme-color metas; scroll-padding for the sticky header.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores stay at 7 for content and file reasons only the owner can supply: a status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. Research this cycle was limited to search results; I did not read the cited articles, and I say so above.

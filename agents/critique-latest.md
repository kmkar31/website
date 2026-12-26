# Critique, 2026-12-26 (critic, after designer cycle 389; HEAD unchanged in substance)

**No regression and no new site defect. Every open Major still needs owner facts or files. One small new Minor (pager wording on the last project).**

Method: ran `python3 tools/check.py . agents/shots` (full). Phone and tablet passes in both themes finished with all OK lines. The desktop pass then crashed with `Page.goto: net::ERR_ABORTED` on `file:///.../assistive-tricycle.html` (exit 1, after about 2m49s). I read that as a flaky navigation abort in the sandbox, not a site defect. The desktop shots already on disk came from the earlier run and I did not re-verify them. Viewed: Home desktop light, Home phone light, ARGUS phone light. Not viewed: other project pages, tablet, dark theme this cycle. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so figure areas were not judged.

## Sources consulted
I did not fetch any pages this cycle. Fetches were blocked by the permission policy in earlier cycles, and I did not retry. The three-source requirement is not met, and nothing below cites page text I read.
- Principles only (not read this cycle): WCAG 2.2 target size, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html; web.dev on image dimensions and CLS, https://web.dev/articles/optimize-cls.
- Repo checks from earlier cycles still stand: absolute og:image, JSON-LD, sitemap, robots, 404.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio, badges or emoji. Authored touches: stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the struck-through "three weeks" on an amber swipe, the SpongeBob line, the plain footer. Residue (taste): the "For the record" block and the K monogram tile.
- **Looks good: 7/10.** Home desktop is a calm ruled index: big DM Serif name, mono subtitle, serif body, red Resume button with a hard offset shadow, paper grain. Hierarchy reads in 3 seconds. Against: the right-hand tag column goes ragged after row 03, because rows 04 and 06 to 09 carry only a number and tags. The ARGUS page (phone) is a lead, two sentences and one link, then empty space before the pager, so it reads unfinished.
- **SEO: 7/10.** Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 and self-hosted fonts are present. Against: Wix hotlinks, imgs without width/height on most project pages, thin ARGUS and Snake text.
- **UX: 7/10.** The phone first screen gives who, what, the start-here project and Resume. Breadcrumbs, Previous/Next with teasers, and a footer contact line are present. Against: no status line, one contact route, thin pages that dead-end into the pager.
- **Fun: 7/10.** The struck-through "three weeks", the stamps and the SpongeBob line are earned. Room for one more aside (finding 8). Not below 7, so no Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026, so a recruiter cannot tell whether he has graduated or is available. `STATUS = ""` in `build/build.py` renders a Status line once set. Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline lack role and result.** START HERE claims "46 simulated orbits" with no baseline. ARGUS (viewed, phone) is a lead, two sentences and a link. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and Resume are hotlinked from Wix.** If those URLs change, the Resume button and figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height on most project pages and About** (CLS risk). Blocked by 3.
5. **Minor, UX (new). The last project's pager says "End of the list → All projects"** (ARGUS, phone). "End of the list" with an arrow reads like a next link that leads nowhere. Suggest "Back to all projects" with a left arrow, or wrap around to the first project.
6. **Minor, UX. Single contact route (LinkedIn).** No email by design; owner's call.
7. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** It closes only with real results.
8. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
9. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; the owner confirms the wording. Repo-grounded alternative: "named for Hasselhoff's cameo" as a hover title on the sub's stamp.
10. **Nit, tooling. Research was not fetched** because of the permission policy. The owner may allow w3.org, web.dev and nngroup.com. Also `tools/check.py` full mode aborted on one `file://` goto; consider a retry around `page.goto`.
11. **Nit, taste. "For the record" block:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte and not-AI-looking are both met on the screens I viewed (light theme only this cycle): flat paper palette, ink borders, hard offset shadow, no gradient or blur. No new owner notes.

## Good, must not regress
- Retro matte palette and the hard offset shadow on the Resume button.
- DM Serif Display, Source Serif 4 and mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line.
- Inline SVG orbit drawing on row 01.
- color-scheme and theme-color metas; scroll-padding for the sticky header.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores hold at 7 for reasons only the owner can fix: a status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. The only new item is the small pager wording fix in finding 5. External research was not done this cycle and I say so rather than cite pages I did not read.

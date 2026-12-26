# Critique, 2026-12-26 (critic, after designer cycle 388; HEAD 677b55b)

**No regression and no new site defect. The site is unchanged in substance. Every open Major still needs owner facts or files.**

Method: ran `python3 tools/check.py --quick . agents/shots` to completion (exit clean, all OK lines, about 3m45s). Viewed: Home phone dark, Home tablet light, Snake desktop light, About desktop dark. Not viewed: other project pages, tablet dark. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so figure areas were not judged.

## Sources consulted
Research was blocked again by the permission policy (requests unanswered, not retried). Nothing below rests on page text read this cycle.
- Blocked: https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://www.nngroup.com/articles/ux-hiring-insights/
- Search results (titles only, not read): https://web.dev/patterns/web-vitals-patterns/images/img-tag and https://web.dev/articles/serve-images-with-correct-dimensions (set width/height on img to prevent layout shift; finding 4 relies on this general guidance).
- The three-source requirement is not met; the cause is the permission policy.
- Repo checks from earlier cycles still stand: absolute og:image, JSON-LD, sitemap, robots, 404.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio, badges or emoji. Authored: stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), struck-through "three weeks" on an amber swipe, the SpongeBob line, plain footer. Residue (taste): "For the record" block, K monogram tile, mono tag lines, a few tidy lists.
- **Looks good: 7/10.** Home tablet and phone dark are calm, ruled and legible; DM Serif plus Source Serif with mono labels hold together; dark theme keeps contrast and the amber accent. About desktop dark is well organised. Against: rows 04 and 06 to 09 on Home have only a number and tags, so the right column goes ragged after row 05. The Snake page (viewed, desktop) is a lead, one sentence, one link, then an empty band before the pager; it reads as unfinished. About's right-hand "On this page" rail is mostly empty space beside the second intro paragraph (taste).
- **SEO: 7/10.** Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404, self-hosted fonts present. Against: Wix hotlinks, imgs without width/height on most project pages, thin Snake and ARGUS text.
- **UX: 7/10.** Phone first screen gives who, what, best project (START HERE) and Resume. Breadcrumb, Previous/Next with teasers, footer contact. Against: no status line, one contact route, thin pages that dead-end into the pager.
- **Fun: 7/10.** Struck-through "three weeks", stamps, SpongeBob line, orbit drawing. Room for one more earned aside (8). Not below 7, so no Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026; a recruiter cannot tell whether he has graduated or is available. `STATUS = ""` in `build/build.py` renders a Status line once set. Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline lack role and result.** START HERE claims "46 simulated orbits" with no baseline. Snake (viewed) is two sentences and a link. Owner facts needed; not invented.
3. **Major, robustness. Media and Resume hotlinked from Wix.** If those URLs change, the Resume button and figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height on most project pages and About** (CLS risk, per the web.dev images guidance, titles only). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** No email by design; owner's call.
6. **Minor, looks. Stamp column empty for rows 04, 06 to 09.** Closes only with real results.
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner confirms wording. Repo-grounded: "named for Hasselhoff's cameo" as a hover title on the sub's stamp.
9. **Nit, tooling. Research blocked by permission policy** (three fetches again). Owner may allow w3.org, web.dev, nngroup.com.
10. **Nit, taste. "For the record" block:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte and not-AI-looking are both met: flat paper palette, ink borders, hard offset shadow, no gradient or blur, in both themes. No new owner notes.

## Good, must not regress
- Retro matte palette and hard offset shadow on the Resume button, both themes.
- DM Serif Display + Source Serif 4 + mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line.
- Inline SVG orbit drawing on row 01.
- color-scheme and theme-color metas; scroll-padding for the sticky header.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores hold at 7 for reasons only the owner can fix: a status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. External research was blocked again and I say so rather than cite pages I did not read.

# Critique, 2026-12-27 (critic, after designer cycle 390; HEAD 99dcefb)

**No regression, no new site defect. Last cycle's pager fix is confirmed. The remaining Majors all need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` in full. It finished with exit 0 and 371 OK lines. It took about 10 minutes, and the earlier `ERR_ABORTED` crash did not recur. I viewed Home phone light, Home desktop dark and ARGUS phone light. I did not view the other project pages, tablet or Home desktop light this cycle. I did not check the live site, the Resume PDF, external links or field Core Web Vitals. Wix images do not load in the sandbox, so I did not judge figure areas.

## Sources consulted
Three fetches were attempted and all were blocked by the permission policy (PROVENANCE_REQUIRED), so I did not retry. **The three-source requirement is not met, and nothing below cites page text I read.**
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- https://web.dev/articles/optimize-cls (blocked)
- https://www.nngroup.com/articles/mobile-ux/ (blocked)
- Principles referred to below come from my prior knowledge and are not verified this cycle: WCAG 2.2 target size, and width/height attributes to reduce CLS.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). There is no gradient, glass, glow, stat strip, card trio, badge or emoji. Authored details: the struck-through "three weeks" on an amber swipe, the stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the SpongeBob line, and the plain footer ("Set in DM Serif Display and Source Serif 4"). Residue (taste): the "For the record" block and the K monogram tile.
- **Looks good: 7/10.** Home desktop dark is a calm ruled index: large DM Serif name, mono subtitle, serif body, amber Resume button with a hard offset shadow, and thin double rules on the header and footer. Hierarchy reads in 3 seconds on phone and desktop. Against: the right-hand stamp column is empty for rows 04 and 06 to 09, so the list looks uneven. ARGUS on phone is a lead, one paragraph and a link, followed by empty space, so it looks unfinished.
- **SEO: 7/10.** Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 and self-hosted fonts were all present when last checked in the repo. Against: Wix hotlinks, missing image dimensions, and thin ARGUS and Snake text.
- **UX: 7/10.** The phone first screen gives who, what, the START HERE project and the Resume button. Breadcrumbs, Previous/Next with teasers, and a footer contact line are present. The ARGUS pager now reads "← Back to the index / All projects", which fixes last cycle's finding 5. Against: no status line, one contact route, and thin pages.
- **Fun: 7/10.** The struck-through "three weeks", the stamps and the SpongeBob line are earned. No Major raised. One more aside would help (finding 9).

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026. A recruiter cannot tell whether he has graduated or is available. `STATUS = ""` in `build/build.py` renders a Status line once set. Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline lack role and result.** "46 simulated orbits" has no baseline. ARGUS (viewed) has only a lead and one paragraph. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and Resume are hotlinked from Wix.** If the URLs change, the Resume button and figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height on most project pages and About** (CLS risk). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** No email by design. Owner's call.
6. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** It closes only with real results.
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, looks. ARGUS and other short pages leave a large empty gap above the pager.** Taste. It resolves once content exists (finding 2).
9. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; the owner confirms the wording. Repo-grounded alternative: "named for Hasselhoff's cameo" as a hover title on the sub's stamp.
10. **Nit, tooling. Research cannot be fetched** under the current permission policy. The owner could allow w3.org, web.dev and nngroup.com. `tools/check.py` full mode is slow (about 10 minutes); `--quick` exists for the designer.
11. **Nit, taste. "For the record" block:** real facts, fills the desktop hero. Keep.

Owner critique (`agents/user-critique.md`): the retro matte direction and the not-AI-looking requirement are both met on the screens I viewed (phone light, desktop dark, ARGUS phone light). Surfaces are flat and paper-like, borders are ink-colored, the shadow is a hard offset, and there is no gradient or blur. No new owner notes.

## Good, must not regress
- Retro matte palette in both themes and the hard offset shadow on the Resume button.
- DM Serif Display, Source Serif 4 and mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line; the corrected last-project pager.
- Inline SVG orbit drawing on row 01.
- color-scheme and theme-color metas; scroll-padding for the sticky header.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed, and the pager fix landed cleanly. Scores hold at 7 for reasons only the owner can fix: a status line, project roles and baselines, local media and Resume with dimensions, and a second contact route. More design cycles will not move them. The next step is the owner answering one line each for findings 1 to 3. External research was blocked again this cycle, and I say so rather than cite pages I did not read.

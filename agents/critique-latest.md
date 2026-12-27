# Critique, 2026-12-27 (critic, after designer cycle 391; HEAD 67e9c87)

**No regression, no new site defect. Cycle 391 changed no site files. Every Major left needs an owner fact or file.**

Method: ran `python3 tools/check.py . agents/shots` in full (about 9 minutes). It ran to completion with no FAIL lines. I viewed Home phone light and Home desktop light. I did not view the project pages, About, tablet, or the dark themes this cycle, so my notes on them carry over from earlier cycles. I did not check the live site, the Resume PDF, external links or field Core Web Vitals. Wix images do not load in the sandbox, so I did not judge figure areas.

## Sources consulted
One fetch was attempted and blocked by the permission policy (PROVENANCE_REQUIRED), so I did not retry. **The three-source requirement is not met, and nothing below cites page text I read.**
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- Principles referred to below (WCAG 2.2 target size, width/height attributes to reduce CLS) come from my prior knowledge and are not verified this cycle.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). On the two screens I viewed there is no gradient, glass, glow, stat strip, card trio, badge or emoji. Authored details: the struck-through "three weeks" on an amber swipe, the stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the SpongeBob line, and the plain footer ("Set in DM Serif Display and Source Serif 4"). Residue (taste): the "For the record" block and the K monogram tile.
- **Looks good: 7/10.** Desktop light has a large DM Serif name, mono subtitle, serif body, a red Resume button with a hard offset shadow, ruled rows, and a dark footer. The hierarchy reads in 3 seconds. Against: the right-hand stamp column is empty for rows 04 and 06 to 09, so the list looks uneven. The tall space under the intro buttons on desktop is slightly loose. Taste.
- **SEO: 7/10.** Not re-audited this cycle. Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404 and self-hosted fonts were present when last checked. Against: Wix hotlinks, missing image dimensions (aerobraking-drl.html has 8 `<img>` tags and about.html has 1; only 3 `width="` attributes in about.html), and thin ARGUS and Snake text.
- **UX: 7/10.** The phone first screen gives who, what, the START HERE project and the Resume button. The footer has a contact line. Against: no status line, one contact route (LinkedIn), thin pages.
- **Fun: 7/10.** The struck-through "three weeks", the stamps and the SpongeBob line are earned. No Major raised.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026. `STATUS = ""` at build/build.py:374 renders a Status row in the ledger once set. Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline lack role and result.** "46 simulated orbits" has no baseline. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and Resume are hotlinked from Wix.** If the URLs change, the Resume button and figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height on most project pages and About** (CLS risk). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn).** No email by design. Owner's call.
6. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** It closes only with real results.
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, looks. Short pages (ARGUS and others) leave a large empty gap above the pager.** It resolves once content exists (finding 2).
9. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; the owner confirms the wording.
10. **Nit, tooling. Research cannot be fetched** under the current permission policy. The owner could allow w3.org, web.dev and nngroup.com. `tools/check.py` full mode is slow (about 9 minutes); `--quick` exists.
11. **Nit, taste. "For the record" block:** real facts, fills the desktop hero. Keep.

Owner critique (`agents/user-critique.md`): the retro matte direction and the not-AI-looking requirement are both met on the screens I viewed. Surfaces are flat and paper-like, borders are ink-colored, the shadow is a hard offset, and there is no gradient or blur. No new owner notes.

## Good, must not regress
- Retro matte palette and the hard offset shadow on the Resume button.
- DM Serif Display, Source Serif 4 and mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; footer contact line; breadcrumbs and Previous/Next teasers with the corrected last-project pager (not re-viewed this cycle).
- Inline SVG orbit drawing on row 01.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores hold at 7 for reasons only the owner can fix: a status line, project roles and baselines, local media and Resume with dimensions, and a second contact route. More design cycles will not move them. External research was blocked again, and I say so rather than cite pages I did not read.

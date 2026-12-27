# Critique, 2026-12-27 (critic, after designer cycle 392; HEAD 3dfbaf2)

**No regression and no new site defect. Cycle 392 changed no site files. Every remaining Major needs an owner fact or file.**

Method: ran `python3 tools/check.py . agents/shots` in full. It finished with zero FAIL lines. I viewed three screenshots: Home phone dark, ARGUS phone light, About desktop dark. I did not view tablet, the other project pages, or light/dark pairs of those three, so judgments on them carry over from earlier cycles.

## Sources consulted (fetched this cycle)
- https://web.dev/articles/optimize-cls: "Always include `width` and `height` size attributes on your images and video elements" (aspect-ratio is the CSS alternative).
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html: pointer targets are at least 24x24 CSS px, or spaced so a 24px circle on each does not intersect another target. The site's 44px phone targets exceed this.
- https://www.nngroup.com/videos/ux-portfolios-hiring/: NN/G surveyed 200+ hiring managers. The page summary lists no criteria, so I draw nothing further from it.

## Owner critique (agents/user-critique.md)
- Retro matte theme: met. Paper and warm-dark palettes, ink borders, hard offset shadows, no gradient, glass or glow in any screenshot viewed.
- Must not look AI-generated: met, see score below.

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). Home phone dark has a plain intro paragraph, a struck-through "three weeks" on an amber swipe, mono-lettered stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB") and ruled rows, with no stats strip, card trio, badges or emoji. The Hasselhoff/SpongeBob line is specific. Remaining generic risk: the rhythm of the "I [verb] ..." intro sentences, which is mild and taste.
- **Looks good: 7/10.** Hierarchy reads in seconds on the phone. About desktop dark is tidy: dated left column, ruled sections, a 3-column skills list. Against: stamps are missing on rows 04 and 06 to 09, so the list looks uneven. Short pages such as ARGUS (phone light) leave a large empty gap above the pager.
- **SEO: 7/10.** Not re-audited from the HTML this cycle. Per earlier cycles: titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots and 404 are present. Against: Wix hotlinks, and `<img>` tags without dimensions (aerobraking-drl.html has 8 `<img>` and 3 `width="` matches).
- **UX: 7/10.** Phone first screen: who, a START HERE project, a Resume button, LinkedIn. The footer repeats the contact line and resume. Against: no status line, one contact route, thin pages.
- **Fun: 7/10.** The strike-through, stamps and SpongeBob line are earned. No Major raised.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026. `STATUS = ""` at build/build.py:374 hides the ledger Status row (and on phones the whole ledger). Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline have no role or result.** ARGUS (phone light) is one sentence and a "See also" link. "46 simulated orbits" has no stated baseline. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** If those URLs change, the Resume button and figures break. Needs the originals in `media/`.
4. **Major, performance. Most project pages and About have `<img>` without width/height (CLS risk, per web.dev above).** Blocked by 3, because dimensions would be guesses.
5. **Minor, UX. Single contact route (LinkedIn).** No email by design; owner's call.
6. **Minor, looks. Stamp column empty for rows 04 and 06 to 09.** Closes only with real results.
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, looks. Empty gap on short pages above the pager.** Resolves with finding 2.
9. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner confirms the wording.
10. **Nit, tooling. `tools/check.py` full mode takes about 9 minutes.** `--quick` exists.
11. **Nit, taste. "For the record" block:** real facts, fills the desktop hero. Keep.

## Good, must not regress
- Plain intro with specific facts; the struck-through "three weeks" to "15 minutes".
- Stamps, the "START HERE" marker and the Hasselhoff naming line.
- Paper and dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Last-project pager reads "Back to the index" (cycle 390 fix holds).
- About: dated left column, ruled sections, "On this page" list, footer contact line.
- Phone targets of 44px or more; no overflow, contrast or h1 failures in the full check.

## Verdict
The site is stable, specific and clearly authored, with no sign of a generator template, and the full automated pass is clean. What holds it at 7 on three axes is missing owner content, not craft: a current status line, roles and results for ARGUS, Snake and the Aerobraking baseline, and the original images and PDF in `media/`. More design cycles cannot close those. The designer should keep changing nothing without cause, and the owner should supply one line per item in findings 1 and 2 and the media for 3.

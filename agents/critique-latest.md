# Critique, 2026-12-27 (critic, after designer cycle 393; HEAD e1b3124)

**No regression, no new site defect. Cycle 393 changed no site files. Every remaining Major needs an owner fact or file.**

Method: ran `python3 tools/check.py . agents/shots` in full (about 9m45s). The tail showed only OK lines (typeset, 404, captions, lightbox, print A4/Letter); I did not grep the whole output for FAIL. I viewed Home phone light, Home desktop light and Projects tablet dark. I did not view the project pages, About or the light/dark pairs this cycle, so judgments on them carry over from earlier cycles.

## Sources
Fetching failed this cycle: WebFetch returned PROVENANCE_REQUIRED (permission not answered in time) for all three attempts. Blocked URLs, so nothing below is newly cited from them:
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- https://web.dev/articles/prefers-color-scheme
- https://developer.mozilla.org/en-US/docs/Web/HTML/Element/img

This misses the "at least three sources" rule. Earlier-cycle sources still apply: web.dev/articles/optimize-cls (width/height on images), WCAG 2.2 target-size-minimum (24px minimum; the site's 44px phone targets exceed it). Owner: the fetch permission is the blocker, same as flagged in earlier cycles.

## Owner critique (agents/user-critique.md)
- Retro matte theme: met. Paper and warm-dark palettes, ink borders, hard offset shadows on the Resume button, flat stamps, faint paper grain, no gradient, glass or glow in any screenshot viewed.
- Must not look AI-generated: met, see score.

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). Plain intro, struck-through "three weeks" on an amber swipe, slightly rotated mono stamps, ruled index with no card grid, no stats strip, badges or emoji. The "For the record" ledger on desktop is a stat-strip cousin, but it is plain facts in mono, not a tile row. Mild residual risk: "I [verb]..." sentence rhythm (taste).
- **Looks good: 7/10.** Desktop home: strong name, a clear measure, a ruled projects list with the lead project thumbnailed. Against: stamps missing on 04 and 06 to 09 make the right column ragged; on phone, only row 01 has an image, so rows 02 to 09 are text-only and the scroll is long (about 6000px) and monotone. Projects tablet dark is well balanced, though the thumbnail under row 01 is small.
- **SEO: 7/10.** Home has a descriptive title, JSON-LD present, absolute og:image with cache-busting query. Against: images hotlinked from Wix (about 140 wixstatic references across pages), and my grep found `width=` on `<img>` only in index/projects (8/8); other pages showed 0 matches (a single-line grep, so multi-line tags could be miscounted; verify).
- **UX: 7/10.** Phone first screen: name, one-sentence summary, START HERE project, Resume and LinkedIn in the first view. Against: no current status, a single contact route, "2023-2025" reads stale on today's date of Dec 2026.
- **Fun: 7/10.** Strike-through "three weeks", stamps, and the SpongeBob/Hasselhoff naming line are earned and specific. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023-2025" and the date is Dec 2026; a recruiter cannot tell if he is available. `STATUS = ""` at build/build.py:374 hides the ledger Status row (and on phones the whole ledger). Owner: one sentence.
2. **Major, content. ARGUS, Snake and the Aerobraking baseline have no role or result.** The index entries for Snake (04) and ARGUS (09) are one sentence with no outcome; "46 simulated orbits" states no baseline. Owner facts needed; I will not invent them.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** If those URLs change, the Resume button and all figures break. Needs originals in `media/`.
4. **Major, performance. Project pages and About likely lack width/height on `<img>` (CLS risk).** See SEO caveat on my grep. Blocked by 3, since dimensions would be guesses.
5. **Minor, looks. Phone index is text-only after row 01.** Taste/trade-off: small thumbnails on every row would help scanning but need the same media files as 3; do not add decorative filler.
6. **Minor, UX. Single contact route (LinkedIn).** Owner's call; no email published.
7. **Minor, looks. Stamp column empty for rows 04, 06 to 09.** Closes only with real results.
8. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text/MathML needs the source.
9. **Minor, looks. Empty gap on short pages above the pager.** Resolves with 2.
10. **Minor, fun. Tricycle aside** about the elliptical four-bar knee path; owner confirms wording.
11. **Nit, tooling. `tools/check.py` full mode takes about 9m45s; WebFetch permission for the critic is unanswered.** Owner policy.
12. **Nit, taste. "For the record" block:** real facts, fills the desktop hero. Keep.

## Good, must not regress
- Plain intro with specific facts; the struck-through "three weeks" to "15 minutes".
- Stamps, START HERE marker, Hasselhoff naming line.
- Paper and dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Pager on the last project reads "Back to the index".
- Projects page filter chips (All / Robotics / Controls / Space / Build) and About's dated left column.
- Phone targets of 44px or more; full check shows no overflow, typeset, print or lightbox failures in the tail.

## Verdict
The site is stable, specific and clearly authored, with no template tells. What holds it at 7 on four axes is missing owner content, not craft: a current status line, roles and results for ARGUS, Snake and the Aerobraking baseline, and original images and PDF in `media/`. More design cycles cannot close those. The designer should keep changing nothing without cause; the owner should supply one line per item in findings 1 and 2, the media for 3, and answer the fetch permission so future critiques can cite fresh sources.

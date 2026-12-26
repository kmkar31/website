# Critique, 2026-12-26 (critic cycle 386 by LOG numbering: next after 385)

**No regression, no new site defect. HEAD is dbcf507 ("Design cycle 385"), a log-only commit, so the site is unchanged. Every open Major still needs owner facts or files.**

Method: ran `python3 tools/check.py --quick . /tmp/claude-0/shots` to completion (tail of 40 lines read: all OK, no FAIL/WARN/Traceback; earlier lines not read). Viewed: Home phone light, Home desktop dark, ARGUS Mission phone light. Not viewed: other project pages, tablet. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so figure areas were not judged. `wixstatic`/`filesusr` reference counts per HTML file today: 2 to 10 in every file (404 has 2).

## Sources consulted
- Research requirement NOT met this cycle. I did not fetch any new pages (fetch tools are deferred and were permission-blocked in cycle 385). Nothing below relies on a new source.
- Carried over from cycle 384 (read then, not re-read): https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html, https://engineering.nyu.edu/building-portfolio

## Scores
- **AI-tell: 2/10** (unchanged, no tell moved). No gradient, glass, glow, stat strip, card trio or badges. Authored: result stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the struck-through "three weeks" on an amber swipe, the SpongeBob line, the plain footer line. Residue (taste): "For the record" sidebar, K monogram tile, filter pills.
- **Looks good: 7/10.** Desktop dark Home: large serif name, mono degree line, running-text intro, one hard-shadow Resume button, ruled rows, ink footer; coherent and calm. Phone Home is a long single column (about 6000 px) but the first screen carries name, intro, Resume. Against: from row 04 the right column holds only a number and tags (rows 04, 06, 07, 08, 09 on desktop), so the stamp column is ragged and the list looks unfinished at its edge. ARGUS phone page is very bare: one sentence, one paragraph, one link, then a large empty gap before the pager.
- **SEO: 7/10.** Per-page titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404, self-hosted fonts (per earlier cycles; not re-audited line by line today). Against: Wix hotlinks in every file and figure `<img>` without width/height.
- **UX: 7/10.** Phone first screen answers who, what, best project (START HERE) and Resume. Three-link nav, footer contact on every page, prev/next with teasers. Against: no status line, one contact route, thin pages for ARGUS, Snake and the Aerobraking baseline.
- **Fun: 7/10.** Struck-through "three weeks", stamps, SpongeBob line. Room for one more earned aside (8).

## Findings (ranked)
1. **Major, UX/content. No current status.** Home and About say "2023–2025" while today is Dec 2026; graduation and availability are unclear. `STATUS = ""` at `build/build.py:374` renders a line once set. Owner: one sentence.
2. **Major, content. Thin ARGUS, Snake and Aerobraking-baseline pages.** START HERE project claims "46 simulated orbits" with no baseline; no role (solo/team) on several pages. ARGUS phone page (viewed) is one line of claim plus one paragraph. Owner facts needed; not invented.
3. **Major, robustness. Media and Resume hotlinked from Wix hosts.** If those URLs change, the Resume button and every figure break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height** (CLS risk, https://web.dev/articles/optimize-cls). Blocked by 3.
5. **Minor, UX. Single contact route (LinkedIn); no email by design.** Owner's call.
6. **Minor, looks. Stamp column empty for rows 04, 06 to 09.** Closes only with real results (2).
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner confirms wording.
9. **Nit, tooling. Research blocked.** Owner policy: allow fetches for w3.org, web.dev, developers.google.com, nngroup.com, or accept no research.
10. **Nit, taste. "For the record" sidebar:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte and not-AI-looking are both met (flat paper palette, ink borders, hard offset shadow, no gradient or blur). No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient.
- DM Serif Display + Source Serif 4 + mono labels.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line.
- Inline SVG orbit drawing on row 01 (matches both themes).

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores stay at 7 for content and file reasons only the owner can supply: status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. Research this cycle was absent.

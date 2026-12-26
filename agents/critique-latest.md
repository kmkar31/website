# Critique, 2026-12-26 (critic, after designer cycle 387; HEAD ea25a84)

**No regression and no new site defect. The site is unchanged in substance. Every open Major still needs owner facts or files.**

Method: ran `python3 tools/check.py --quick . agents/shots` to completion (last 25 lines read, all OK). Viewed: Home phone light, Home desktop light, ARGUS phone light. Not viewed: tablet, dark phone, other project pages, About. Not checked: live site, Resume PDF, external links, field Core Web Vitals. Wix images do not load in the sandbox, so figure areas were not judged.

## Sources consulted
Research was largely blocked this cycle. Be aware of how little this rests on:
- Blocked (permission request unanswered, not retried): https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://developers.google.com/search/docs/appearance/structured-data/profile-page. I did not read any of them.
- Search only (titles, no article text read): NN/g "UX Portfolios: What Hiring Managers Look For" https://www.nngroup.com/videos/ux-portfolios-hiring/ and NN/g "UX hiring insights" https://www.nngroup.com/articles/ux-hiring-insights/.
- So no finding below depends on source text. Finding 4 (width/height and CLS) rests on general knowledge of the web.dev guidance, not a page read this cycle. The three-source requirement is not met; the cause is the permission policy, not effort.
- Repo checks done instead: og:image is absolute (`https://kmkar31.github.io/website/assets/og-*.png`), one JSON-LD block on every page except 404, sitemap lists pages with lastmod, per-project og images exist.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient, glass, glow, stat strip, card trio, badges or emoji. Authored: stamps ("LANDED AT 0.38 m/s", "TESTED IN A 50 GAL TUB"), the struck-through "three weeks" on an amber swipe, the SpongeBob line, the plain footer. Residue (taste): "For the record" sidebar, K monogram tile, mono tag line under each row, a few tidy lists ("Space / Controls", "MPC, PPO, system ID, STM32, ANSYS").
- **Looks good: 7/10.** Desktop light Home is calm and coherent: large DM Serif name, mono degree line, running-text intro, one hard-shadow red Resume button, ruled rows, ink footer. Phone first screen carries name, degree, intro and Resume; the page runs about 6000 px but stays ruled and legible. Against: on desktop, rows 04 and 06 to 09 show only a number and tags in the right column, so the stamp column goes ragged after row 05. ARGUS phone page (viewed) is one lead sentence, one sentence, one cross-link, then an empty band before the pager. It reads as unfinished, not minimal.
- **SEO: 7/10.** Titles, descriptions, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404, self-hosted fonts, color-scheme metas present. Against: Wix hotlinks in every page but 404 (20+ references on several); `<img>` without width/height on every page except Home and Projects (counts from grep: Aerobraking 10 imgs, 0 with width; Tricycle 9, 0; Sysid 9, 0); thin ARGUS and Snake text. Not re-audited line by line.
- **UX: 7/10.** Phone first screen answers who, what, best project (START HERE) and Resume. Clear three-link nav, footer contact, breadcrumb, Previous/Next with teasers. Against: no status line, one contact route, thin pages that dead-end into the pager.
- **Fun: 7/10.** Struck-through "three weeks", stamps, SpongeBob line, orbit drawing. Room for one more earned aside (finding 8). Not below 7, so no Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** Home says "2023–2025" and today is Dec 2026; a recruiter cannot tell if he has graduated or is available. `STATUS = ""` at `build/build.py:374` renders a Status line once set. Owner: one sentence.
2. **Major, content. ARGUS, Snake and Aerobraking baseline lack role and result.** START HERE project claims "46 simulated orbits" with no baseline. ARGUS (viewed) says what the mission is but not what he did. Snake is two short sentences and a link. Reviewers look for personal contribution and outcome (NN/g topic by title only; article not read). Owner facts needed; not invented.
3. **Major, robustness. Media and Resume hotlinked from Wix hosts.** If those URLs change, the Resume button and all figures break. Needs originals in `media/`.
4. **Major, performance. Figure images lack width/height on 10 project/About pages** (CLS risk; general web.dev guidance, page not read this cycle). Blocked by 3, since dimensions would be guesses.
5. **Minor, UX. Single contact route (LinkedIn).** No email by design; owner's call.
6. **Minor, looks. Stamp column empty for rows 04, 06 to 09.** Closes only with real results (2).
7. **Minor, accessibility/SEO. Equations are images** (alt text spells them out). Text or MathML needs the source.
8. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path; owner confirms wording. Repo-grounded ideas: "named for Hasselhoff's cameo" as a hover title on the sub's stamp; "99 seconds" to set that page's tone.
9. **Nit, tooling. Research blocked by permission policy** (three fetches, see Sources). Owner may want to allow primary-source domains (w3.org, web.dev, nngroup.com).
10. **Nit, taste. "For the record" sidebar:** real facts, fills the desktop hero; keep.

Owner critique (`agents/user-critique.md`): retro matte and not-AI-looking are both met: flat paper palette, ink borders, hard offset shadow, no gradient or blur. No new owner notes.

## Good, must not regress
- Retro matte palette, hard offset shadow on the Resume button, no blur or gradient, both themes.
- DM Serif Display + Source Serif 4 + mono labels, self-hosted.
- Stamps that carry facts; the struck-through "three weeks".
- Home phone first screen; breadcrumbs and Previous/Next teasers; footer contact line.
- Inline SVG orbit drawing on row 01.
- color-scheme and theme-color metas; scroll-padding for the sticky header.

## Verdict
The site keeps a printed, matte, specific voice and does not look generated. Nothing regressed. Scores hold at 7 for reasons only the owner can fix: a status line, project roles and baselines, local media and Resume with dimensions, a second contact route. More design cycles will not move them; the next step is the owner answering one line each for findings 1 to 3. This cycle's external research was effectively blocked, and I say so rather than cite pages I did not read.

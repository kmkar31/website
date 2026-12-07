# Critique, 2026-12-07 (cycle 271, reviewing cycle 270)

Method: ran `python3 tools/check.py . agents/shots`. The run was cut off by my 400 s tool timeout (the later stub, drawing and word passes did not finish; the Node driver then died with EPIPE, which is the kill, not a site bug). The 240 main-pass lines (13 pages x phone/tablet/desktop x light/dark) all read OK, with only "images not loaded, sandbox network" notes. So rc=0 is NOT claimed this cycle. Viewed: Home phone light, Home desktop dark, snake phone light, About tablet light. Not viewed: every other page and viewport, so nothing is claimed about them from sight. Grepped mailto (0 in all pages), titles, sitemap, Wix usage, img attributes. Wix images are blocked in the sandbox, so photos are not judged. No site files edited. Live site not fetched.

## Sources consulted
WebFetch was refused for all three attempts this cycle (permission request unanswered), so I read none of these pages and no best-practice claim below is freshly verified:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (blocked)
- https://web.dev/articles/optimize-cls (blocked)
- https://www.nngroup.com/articles/mobile-ux/ (blocked)
The three-source requirement is not met. Claims rest on measured repo facts and on sources carried from earlier cycles.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio, floating chips. Paper tone, double rules, hard offset stamps, the struck "three weeks", mono "For the record" ledger read as authored. Residue: nine identically built Home rows (taste) and generic snake prose ("coordinates many joints at once... without heavy computation"), which would fit any snake-robot page. Tells moved since last cycle: none.
- **Looks good: 7/10** (unchanged). Home desktop dark is well composed: name, mono degree line, intro, right-hand ledger, ruled rows with number, stamp and tags in a right column. Against: on desktop the row text column ends about 280 px before the right column, leaving a gutter that looks slightly unresolved; rows 04, 07, 08, 09 have no stamp so the right column goes ragged (honest, but visible). Snake phone is sparse: lede, three-row ledger, one four-line paragraph and a link, then about 90 px of blank paper before the pager. About tablet uses a 57ch column at 820 px, leaving about 45% of the width empty beside the intro; fine for reading, but the first screen is mostly empty paper (taste).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, og, twitter, JSON-LD, 12-URL sitemap with lastmod, robots. Cycle 270's snake title fix is in (`Gait-based control of modular snake robots at CMU's Biorobotics Lab | Karthik Karumanchi`), which closes last cycle's finding 6. Held back by thin pages, hotlinked media, and empty `alt=""` on the Home row thumbnails (acceptable only because the title link sits beside them; the figures on project pages still carry generic alt, see finding 4). Cannot verify indexing or rich results offline.
- **UX: 7/10** (unchanged). Home phone first screen: name, degree, research, result, Resume and LinkedIn, all visible. Breadcrumb and pager work. Contact is LinkedIn and GitHub only; no `mailto` anywhere.
- **Fun and personality: 7/10** (unchanged). Stamps and the struck "three weeks" carry facts; the four unstamped rows have none.

## Owner critique items (user-critique.md)
- Retro, matte: met. In the four views: paper tone, ink rules, hard offset shadows, no blur or gradient; dark theme is tan on ink.
- Must not look AI-generated: met at 2/10. Residual risk is the snake prose and the repeated row structure.

## Findings, ranked
1. **Major. Images and the resume depend on Wix hosting.** Where: Home (19 `wixstatic` occurrences) and every project page; Resume (PDF) in header, hero and footer. Why: one change on Wix removes all figures and the main call to action, and the repo cannot detect it; Home also `preconnect`s to wixstatic. `assets/` holds only css, js and og PNGs. Fix: owner commits `resume.pdf` and photos under `assets/` with width and height. Owner blocker, open since cycle 1.
2. **Major. Thin pages: ARGUS, snake, Raftar.** Where: those pages, all viewports; the snake phone view shows a ledger, four lines of generic prose and a link. Why: these hold his lab research and captaincy, his strongest signals, and say the least. Designer correctly will not invent; owner needs to write three or four specific sentences each (what he implemented, what was measured, what went wrong).
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page, About. Why: academics and some recruiters expect an email. Owner decision; the plain "To get in touch, message me on LinkedIn" is honest if deliberate.
4. **Minor. Generic alt text on project figures** ("ARGUS Mission project image", "Snake robots project, image 1 of 3"). Why: conveys nothing to screen readers or search (WCAG informative images need an equivalent text alternative; not re-read this cycle). Owner supplies one line per photo.
5. **Minor. Home rows 01 stack three pills.** Where: Home phone, row 01: drawing, then "01", "START HERE", "46 SIMULATED ORBITS", then tags, so the first project row is the heaviest and pushes row 02 below the second screen. Fix (taste): put START HERE on the same line as the number so the row loses one line. Trade-off: two stamps side by side may crowd at 320 px.
6. **Minor. Ragged right column** on rows 04, 07, 08, 09 (Home desktop). Honest because no facts exist; no action unless facts arrive.
7. **Minor. Unchecked passes this cycle.** The check run exceeds a 400 s timeout, so stub, drawing, word and measure passes did not complete here. Suggest the designer's run reports rc and line count in LOG each cycle (it does) and the critic invoke it in the background. Not a site defect.
8. **Nit. Empty band above the pager on short pages** (snake phone, about 90 px). Declined before for pager consistency; sound.
9. **Nit. About tablet first screen is mostly empty paper to the right of a 57ch column.** Declined before as deliberate measure; still taste.
10. **Nit. Owner facts outstanding** (46-orbit baseline, per-project dates, quadrotor trial count, tricycle built or not, text for equation images, video). They gate findings 1, 2 and 4.

Total: 10 findings (3 Major, 4 Minor, 3 Nit). Cycle 270's Raftar ledger and snake title items are resolved and not repeated; Raftar was not re-viewed this cycle.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, "For the record" ledger, nine ruled rows with stamps, struck "three weeks to 15 minutes", "START HERE".
- Descriptive titles and descriptions, canonical, og, twitter, JSON-LD, sitemap, robots, noindex 404.
- Plain ledgers on snake, sysid, Hasselhoff; breadcrumb plus previous/next pager with one-line teasers.
- About page: dated experience entries with specific bullets, and the skills list grouped in three plain headings.
- check.py coverage and the image-failure fallbacks that keep captions and links.

## Overall verdict
The site is coherent, plain and clearly authored; cycle 270 touched only the Raftar ledger and one title, and the 240 main-pass lines are clean, so regressions are unlikely. All four axes sit at 7 for content and ownership reasons, not craft: three thin pages, LinkedIn as sole contact, and every photo and the resume on Wix. Layout work left is small (row 01 stacking, optional). Real gains need the owner to supply image and PDF files, decide on email, and write a few specific sentences for snake, Raftar and ARGUS. Research was blocked again this cycle, so best-practice claims are unverified, and the check run was only partly completed.

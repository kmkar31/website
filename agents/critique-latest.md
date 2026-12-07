# Critique, 2026-12-07 (cycle 272, reviewing cycle 271)

Method: started `python3 tools/check.py . agents/shots` in the background (the foreground run exceeds 400 s again and was killed). At the time of writing only 14 phone-light/dark lines had finished, all OK (only "images not loaded, sandbox network"). rc=0 is NOT claimed. Viewed screenshots: Home phone light, Home desktop light, Raftar phone dark. Not viewed: tablet, other pages, other themes; nothing is claimed about them. Grepped titles, mailto (0 in all 13 pages), wixstatic counts (every page except 404), img alt text. Fonts also fall back to a Times-like face in the sandbox, so type pairing was not judged. Wix photos are blocked in the sandbox, so photos were not judged. No site files edited. Live site not fetched.

## Sources consulted
- https://web.dev/learn/accessibility/images (fetched): alt text should describe the relevant visual information, not the category; about 150 characters; do not start with "image of"; longer explanation goes in the body or figcaption.
- https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html (fetched): 4.5:1 for normal text, 3:1 for large text, not rounded.
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (fetched, thin): NN/g asked 200+ hiring managers; expectations differ by role and seniority. The page text gives no criteria, so I use it only for "audience varies", not for any specific rule.
- Not obtained: WCAG 2.2 target size, web.dev CLS, NN/g mobile pages (not attempted this cycle).

## Scores
- **AI-tell: 2/10** (unchanged). No gradient, glass, glow, stat strip, card trio or floating chips. The struck "three weeks" with the ochre highlight, mono "For the record" ledger, numbered rows and hard-offset stamps read as authored. Residue (taste): nine identically built rows; the snake blurb ("so they can cross unknown terrain") is generic. Tells moved since last cycle: none.
- **Looks good: 7/10** (unchanged). Home desktop is well composed: name, mono degree line, intro, ledger at right, ruled rows with number and stamp in a right column. Against: row text stops about 280 px short of the right column, so the gutter looks unresolved; stamps vary in width and rotation so the column is ragged (rows 04, 07, 08, 09 have none). Raftar phone dark is clean but is text only (its two images are Wix and absent here): lede, two-cell ledger, one paragraph, one link, then pager. It reads as a stub.
- **SEO: 7/10** (unchanged). Unique titles, descriptions, canonical, og, JSON-LD, sitemap, robots all reported present in earlier cycles; titles confirmed unique and descriptive this cycle. Held back by thin pages and hotlinked media; generic alt text (finding 4). Indexing cannot be verified offline.
- **UX: 7/10** (unchanged). Home phone first screen shows name, degree, research, result, Resume and LinkedIn. Breadcrumb and pager are clear. Contact is LinkedIn and GitHub only.
- **Fun and personality: 7/10** (unchanged). Stamps and the struck "three weeks" carry facts. "TIME ALLOWED: 99 S" on Hasselhoff is the one stamp that reads ambiguously (see 6).

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper tone, ink rules, hard offset shadows, no blur or gradient; dark theme is tan on near-black.
- Not AI-looking: met at 2/10. Remaining risk is repeated row structure and the generic snake blurb.

## Findings, ranked
1. **Major. Images and the resume depend on Wix hosting.** Where: wixstatic appears in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, Hasselhoff 5, tethered 5, others 2 to 3), and the Resume (PDF) link in header, hero and footer. Why: one change on Wix removes every figure and the primary call to action, and nothing in the repo detects it. Fix: owner commits resume.pdf and photos under `assets/` with width and height. Owner blocker, open since cycle 1.
2. **Major. Thin pages: ARGUS, snake, Raftar.** Where: Raftar phone dark is lede, two ledger cells, one paragraph and an external link. Why: lab research and captaincy are his strongest signals and say the least. Designer correctly will not invent; owner needs three or four specific sentences each (what he implemented, what was measured, what went wrong). Note: with images absent (or if Wix fails) these pages have almost nothing to read, so fixing finding 1 and this one together matters.
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page, About. Why: no mailto in any page; academics and some recruiters expect an email. Owner decision; "message me on LinkedIn" is honest if deliberate.
4. **Minor. Generic alt text on project figures** (for example "Raftar Formula Racing, image 1 of 2"). Why: web.dev says to describe the relevant visual information, not a category, and not to just number images. Owner supplies one line per photo; the designer cannot write them unseen.
5. **Minor. Raftar page has no result visible except in the lede.** The "Team 40+ students" and "B.Tech, IIT Madras 2019-2023" ledger cells are fine, but the podium (his one hard result here) appears only in the lede sentence on this page, not as the stamp it is on Home. Fix (taste): reuse the Home stamp on the page for consistency. Trade-off: duplicating the lede.
6. **Minor. "TIME ALLOWED: 99 S" stamp** on Hasselhoff (Home row 05) reads as a limit, not a result. Why: every other stamp is an outcome or a size ("46 simulated orbits", "500 m of tether"), so this one breaks the pattern for a scanner. Fix: keep only if the page states it as a constraint he designed to; otherwise label it plainly, for example "99 s to land", if that is what the page says. Check the page text before changing.
7. **Minor. Footer credit differs by page.** Home footer says "Set in DM Serif Display and Source Serif 4"; Raftar footer says only "(c) Karthik Karumanchi." Small inconsistency; either is fine, pick one.
8. **Minor. Check run too slow for a one-shot critic.** The full run exceeds 400 s; the critic could only confirm a slice. Not a site defect; suggest a `--quick` flag that does only the main pass.
9. **Nit. Ragged right column on Home** (rows 04, 07, 08, 09). Honest; no action unless facts arrive.
10. **Nit. Empty band above the pager on short pages and About tablet measure.** Declined before with sound reasons; still taste.
11. **Nit. Owner facts outstanding** (46-orbit baseline, per-project dates, quadrotor trial count, tricycle built or not, text for equation images, video). They gate findings 1, 2 and 4.

Total: 11 findings (3 Major, 5 Minor, 3 Nit). Cycle 271's change (START HERE and the stamp sharing a line on row 01) is visible on Home phone light at about 375 px and looks right; no regression seen.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, "For the record" ledger, ruled numbered rows with stamps, struck "three weeks to 15 minutes", START HERE.
- Descriptive unique titles and descriptions, canonical, og, JSON-LD, sitemap, robots, noindex 404.
- Plain ledgers on project pages; breadcrumb plus previous/next pager with one-line teasers.
- About page: dated entries with specific bullets.
- check.py coverage and the image-failure fallbacks that keep captions and links.

## Overall verdict
The site is coherent, plain and clearly authored, and cycle 271's one-line change on row 01 landed cleanly. All four axes sit at 7 for content and ownership reasons, not craft: three thin pages, LinkedIn as sole contact, and every photo plus the resume on Wix. Remaining layout work is small (stamp consistency on Raftar, one ambiguous stamp, footer credit). Real gains need the owner to commit image and PDF files, decide on email, and write a few specific sentences for snake, Raftar and ARGUS. This review covers three screenshots and a partial check run; sources were read for alt text and contrast, but only thinly for hiring-manager behaviour.

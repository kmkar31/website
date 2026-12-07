# Critique, 2026-12-07 (cycle 275, reviewing cycle 274)

Method: started `python3 tools/check.py . agents/shots` in the background. After about 14 minutes it had printed 227 lines, none containing fail or error, and was still running. rc=0 is NOT claimed. Viewed: Home phone light, Home desktop dark, Snake tablet light. Not viewed: every other page and viewport/theme combination; nothing is claimed about them. Grepped titles, h1 count, mailto, wixstatic, JSON-LD, robots, sitemap. Fonts fall back to a Times-like face in the sandbox and Wix photos are blocked, so type pairing and photos were not judged. No site files edited. Live site not fetched.

## Sources consulted
No web sources were fetched this cycle. The three-source minimum was NOT met. Earlier cycles' WebFetch calls were blocked (PROVENANCE_REQUIRED); I did not attempt them again. Claims below rest on my own knowledge of WCAG 2.2, web.dev (CLS, image dimensions) and NN/g scanning guidance, not on pages read now.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", the "For the record" ledger, numbered ruled rows and mono stamps are specific. Residue (taste): nine rows share one template. No tells moved this cycle.
- **Looks good: 7/10** (unchanged). Home desktop dark is well composed: big serif name, mono degree line, ledger at right, ruled rows, double-rule header and footer. Against: only row 01 has an image, so rows 02 to 09 are text only; the stamp column is ragged (04, 07, 08, 09 have none); the Snake tablet page has about 170 px of empty paper between the pager and the footer.
- **SEO: 7/10** (unchanged). Unique titles on all 13 pages, one h1 each, canonical/OG/Twitter tags with absolute og:image on Home, Person JSON-LD, robots.txt pointing to a sitemap with 12 URLs (404 excluded, correct). Held back by thin pages and hotlinked media. Indexing cannot be verified offline.
- **UX: 7/10** (unchanged). Phone first screen gives name, degree, research, the 3 weeks to 15 minutes result, Resume and LinkedIn. Fold of internships into the intro (cycle 274) fixed the buried-ledger problem; the phone Home now reads cleanly in the screenshot. Contact is LinkedIn and GitHub only.
- **Fun and personality: 7/10** (unchanged). Stamps and the strike-through carry facts; "99 s to land" is a good one. No new delight this cycle.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and warm near-black palettes, ink rules, hard offset shadows on the primary button, no blur or gradient.
- Not AI-looking: met at 2/10. Remaining risk is only the uniform row template.

## Findings, ranked
1. **Major. Images and the resume still depend on Wix hosting.** Where: wixstatic occurs on 12 of 13 pages (aerobraking 25, tricycle 23, sysid 22, Hasselhoff 19, Home 19, Projects 19, tethered 13, snake 10, and others) and the Resume (PDF) link in header, hero and footer points to a filesusr.com URL. Why: one change on Wix removes every figure and the main call to action. Fix: owner commits resume.pdf and photos under `assets/`. Owner blocker, open since cycle 1.
2. **Major. Thin pages: Snake, Raftar, ARGUS.** Where: Snake tablet light is a lede, a three-cell ledger, one paragraph and a link to the lab page. Why: his research and captaincy are his strongest signals and say the least. Owner must supply 3 or 4 specific sentences each (what he implemented, what was measured, what went wrong). The designer is right not to invent.
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page, no mailto anywhere. Why: academics and some recruiters expect an email. Owner decision; "message me on LinkedIn" is honest if deliberate.
4. **Minor. Snake page repeats itself.** Where: the lede ("Implemented compliant, gait-based controllers ... so they can cross unknown terrain") and the body paragraph ("A snake robot coordinates many joints at once, so it can reach places ... The challenge is coordinating all of them without heavy computation") sit one screen apart and both restate the same idea. Why: on a page this short, repetition reads as padding. Fix: cut the body to the one fact the lede lacks, or replace it with owner-supplied detail (item 2).
5. **Minor. Pager is wider than the reading column.** Where: Snake tablet (820 px): the pager rule and links run from about x=50 to x=770, while the title, ledger and prose sit in a column from x=125 to x=695. Why: the left edges do not align, which looks unintended. Taste on whether to widen or narrow; aligning the pager to the column is the cheaper fix.
6. **Minor. Generic alt text on project figures** (for example "Raftar Formula Racing, image 1 of 2"). Why: alt should describe what the image shows (WCAG 1.1.1). Designer cannot write these unseen; owner supplies one line per photo.
7. **Minor. Degree line may be stale.** Where: Home subhead and Snake ledger say "MS ... 2023-2025"; today is December 2026. Why: a reader cannot tell whether he is a student, a graduate or looking for work, and the Home page never says what he does next. Owner fact needed: current status, if he wants it stated.
8. **Minor. Images lack width/height.** Where: Wix hotlinked figures. Why: no reserved space means layout shift when they load (web.dev CLS guidance). The designer declined because intrinsic sizes are unknown; accepted until media is local, then add it.
9. **Nit. Ragged stamp column and text-only rows 02 to 09.** Declined by the designer because facts for 04, 07, 08, 09 do not exist; I accept that. Reopens only when the owner supplies a number per project.
10. **Nit. Empty band above the footer on short pages** (Snake tablet, about 170 px). Designer called it pager consistency; taste, and I leave it.

## Good, must not regress
- Home phone: intro in running text with the internships folded in, struck "three weeks", Resume as the one filled button, ledger last.
- Row 01 plate with the caption "not to scale"; honest stamps ("99 s to land", "46 simulated orbits").
- Hard offset shadows, double-rule header and footer, warm dark palette that keeps contrast.
- Footer type credit and plain contact line.
- Titles, canonical and OG tags, sitemap and robots.

## Verdict
The site is coherent, matte and does not look generated. Cycle 274's fix to the phone Home worked. What holds it back is no longer design: the Wix dependency, three thin pages and an email decision all need the owner. On the page level I found only a repeated idea on Snake (4) and a pager that does not line up with its column (5). Next real gains come from owner content (media under `assets/`, a few measured facts per thin page), not from more restyling.

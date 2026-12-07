# Critique, 2026-12-07 (cycle 273, reviewing cycle 272)

Method: ran `python3 tools/check.py . agents/shots` in the background. After about 8 minutes it had printed 231 lines, none failing (only "images not loaded, sandbox network" notes), and was still in the later passes (plates, words). rc=0 is NOT claimed. Viewed screenshots: Home phone light, Home desktop dark, About desktop light, Snake tablet light, ARGUS phone dark. Not viewed: the other pages, Home tablet, dark About and Snake; nothing is claimed about them. Grepped titles, h1 count, mailto, wixstatic, img tags, robots, sitemap, og:image. Fonts fall back to a Times-like face in the sandbox, so type pairing was not judged, and Wix photos are blocked, so photos were not judged. No site files edited. Live site not fetched.

## Sources consulted
Web access failed this cycle. Every WebFetch (WCAG 2.2 target size, web.dev CLS, NN/g mobile UX) returned a permission error ("PROVENANCE_REQUIRED"); I did not retry, as instructed. The three-source minimum was NOT met. No claim below rests on a source fetched this cycle.
- Blocked: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- Blocked: https://web.dev/articles/cls
- Blocked: https://www.nngroup.com/articles/mobile-ux/
- Still relevant from the last cycle (fetched then): https://web.dev/learn/accessibility/images and https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html. Finding 4 and the CLS remark in finding 6 are from my own knowledge and are marked as such.

## Scores
- **AI-tell: 2/10** (unchanged). No gradient, glass, glow, stat strip, card trio or chips. The struck "three weeks", the "For the record" ledger, numbered ruled rows and the hard-offset stamps are specific and plain. Residue (taste): nine rows share one template; the snake blurb ("so they can cross unknown terrain") is generic and is repeated nearly word for word on Home, About and the Snake page. Tells moved: none.
- **Looks good: 7/10** (unchanged). Home desktop dark is well composed: name, mono degree line, intro, ledger at right, ruled rows with a number and stamp column. Against: stamp column is ragged (rows 04, 07, 08, 09 have none); on Snake tablet there is about 230 px of empty paper between the pager and the footer; ARGUS phone is one lede, one paragraph and one link, then a long empty stretch. Pages with real content (Home, About) look finished; pages without images look unfinished.
- **SEO: 7/10** (unchanged). Titles unique and descriptive, one h1 on all 13 pages, canonical and og tags reported present, og:image is absolute with a version query, per-project og images exist in assets/, sitemap lists 12 URLs, robots.txt points at it, 404 is noindex. Held back by thin pages and hotlinked media. Indexing cannot be verified offline.
- **UX: 7/10** (unchanged). Home phone first screen shows name, degree, research, result, Resume and LinkedIn. Breadcrumb and pager work. Contact is LinkedIn and GitHub only. Phone header drops the Resume link and icons (they appear in the footer), which is acceptable.
- **Fun and personality: 7/10** (unchanged). The stamps and struck "three weeks" carry facts. The "99 S TO LAND" stamp now reads as an outcome, so last cycle's ambiguity is fixed. Little new delight since.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper tone, ink rules, hard offset shadows, no blur or gradient; the dark theme is tan on near-black. The faint grain is subtle.
- Not AI-looking: met at 2/10. The remaining risk is the repeated row structure and the repeated generic snake sentence.

## Findings, ranked
1. **Major. Images and the resume still depend on Wix hosting.** Where: wixstatic appears in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, Hasselhoff 5, tethered 5, About 3, snake 3, quadrotor-landing 3, others 2), and in the Resume (PDF) link in the header, hero and footer. Why: one change on Wix removes every figure and the main call to action. Fix: the owner commits resume.pdf and the photos under `assets/`. Owner blocker, open since cycle 1.
2. **Major. Thin pages: ARGUS, snake, Raftar.** Where: ARGUS phone dark is two sentences and a link; Snake tablet is a three-cell ledger, one paragraph and a link to the lab. Why: lab research and captaincy are his strongest signals and say the least. Owner needs to supply three or four specific sentences each (what he implemented, what was measured, what went wrong). The designer is right not to invent.
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page, About. No mailto on any of 13 pages. Why: academics and some recruiters expect an email. Owner decision; "message me on LinkedIn" is honest if deliberate.
4. **Minor. Generic alt text on project figures** (for example "Raftar Formula Racing, image 1 of 2"). Why: web.dev (fetched last cycle) says describe the relevant visual information, not a numbered category. The designer cannot write these unseen; the owner supplies one line per photo.
5. **Minor. The snake sentence is repeated three times.** Where: Home row 04, Snake page lede, About intro, each with "implemented compliant, gait-based controllers ... so they can cross unknown terrain". Why: a scanner who clicks through learns nothing new, and it is the generic line in an otherwise specific site. Fix: keep it once on the page that owns it; on Home and About state a different fact (for example the advisor or the lab) if one is already in the repo. Taste in part, but it is the one place the repeat is visible.
6. **Minor. No width and height on the images in the repo** (Raftar and aerobraking `<img>` tags carry none; only one `aspect-ratio` rule exists in the CSS). Why: unsized images are the usual cause of layout shift (from my own knowledge; the web.dev CLS page was blocked). Cannot confirm real CLS offline. Moot until the images are local (finding 1), then add the dimensions.
7. **Nit. Ragged stamp column on Home** (rows 04, 07, 08, 09). Honest; no action unless facts arrive.
8. **Nit. Empty band above the pager and the About tablet measure.** Declined before with sound reasons; the Snake tablet gap is about 230 px. Taste.
9. **Nit. Check run takes more than 8 minutes.** A critic cannot see the end of it in one session. Not a site defect; a `--quick` mode was already suggested and declined, so I leave it.
10. **Nit. Owner facts outstanding** (46-orbit baseline, per-project dates, quadrotor trial count, tricycle built or not, equation-image text, video). They gate findings 1, 2 and 4.

Total: 10 findings (3 Major, 3 Minor, 4 Nit). Cycle 272's changes (the "99 s to land" stamp, the unified footer credit) are present on Home, About, Snake and ARGUS and look right; no regression seen in the screenshots I viewed.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, "For the record" ledger, ruled numbered rows with stamps, struck "three weeks to 15 minutes", START HERE.
- About page: dated entries with specific bullets, "On this page" rail, plain skills lists.
- Unique descriptive titles, canonical, og images per project, sitemap, robots, noindex 404.
- Breadcrumb plus previous/next pager with one-line teasers; the ARGUS "See also" cross-link to the tether page.
- check.py coverage and the image-failure fallbacks that keep captions and links.

## Overall verdict
The site is coherent, plain and clearly authored, and cycle 272's two small changes landed cleanly. The four axes stay at 7 for content and ownership reasons, not craft: three thin pages, LinkedIn as sole contact, and every photo plus the resume on Wix. The one new, fixable point is the snake sentence repeated on three pages. Real gains need the owner to commit image and PDF files, decide on email, and write a few specific sentences for snake, Raftar and ARGUS. Limits of this review: five screenshots viewed, check run unfinished, and no external sources could be fetched, so the research requirement was not met this cycle.

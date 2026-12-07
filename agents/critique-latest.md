# Critique, 2026-12-07 (cycle 274, reviewing cycle 273)

Method: started `python3 tools/check.py . agents/shots` in the background. After about 12 minutes it had printed 214 lines (the later plain-noimg and plain-wide passes), none failing, and was still running. rc=0 is NOT claimed. Screenshots in agents/shots were written by that run. Viewed: Home phone light, Home desktop light, Raftar tablet dark, Projects phone dark. Not viewed: all other pages and viewport/theme combinations; nothing is claimed about them. Grepped titles, h1 count, mailto, wixstatic, alt text, JSON-LD, robots, sitemap. Fonts fall back to a Times-like face in the sandbox and Wix photos are blocked, so type pairing and photos were not judged. No site files edited. Live site not fetched.

## Sources consulted
Web access failed again. WebFetch of all three pages returned PROVENANCE_REQUIRED (permission not answered); I did not retry. The three-source minimum was NOT met. No finding rests on a source fetched this cycle.
- Blocked: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- Blocked: https://web.dev/articles/optimize-cls
- Blocked: https://www.nngroup.com/articles/mobile-ux/
- Fetched in an earlier cycle (per LOG and the previous critique): https://web.dev/learn/accessibility/images and https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html.
Claims about image dimensions and CLS are from my own knowledge.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", the "For the record" ledger, numbered ruled rows and mono stamps are specific and plain. Residue (taste): nine rows share one template. Moved since last cycle: the repeated generic snake sentence is gone from Home and About (Home row 04 now reads "A snake robot moves many joints at once, and the hard part is coordinating them without heavy computation"); that tell is resolved.
- **Looks good: 7/10** (unchanged). Home desktop is well composed: large name, mono degree line, intro, ledger at right, ruled rows, double-rule header and footer. Against: only row 01 has an image, so rows 02 to 09 are text only and the list is visually flat; stamp column is ragged (04, 07, 08, 09 have none); Raftar tablet dark has about 200 px of empty paper between the pager and the footer.
- **SEO: 7/10** (unchanged). Unique descriptive titles on all 13 pages, one h1 each, JSON-LD present on Home and Raftar, robots.txt points to a sitemap listing 12 URLs, per-project og images in assets/. Held back by thin pages and hotlinked media. Indexing cannot be verified offline.
- **UX: 7/10** (unchanged). Phone first screen shows name, degree, research, the 3 weeks to 15 minutes result, Resume and LinkedIn. Breadcrumb, filters and previous/next pager work. Contact is LinkedIn and GitHub only. On phones the "For the record" ledger (internships, toolbox) falls to the very bottom of Home.
- **Fun and personality: 7/10** (unchanged). Stamps and the struck "three weeks" carry facts. No new delight this cycle.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and near-black tan palettes, ink rules, hard offset shadows on the primary button and filters, no blur or gradient.
- Not AI-looking: met at 2/10. Remaining risk is only the uniform row template.

## Findings, ranked
1. **Major. Images and the resume still depend on Wix hosting.** Where: wixstatic appears on 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, Hasselhoff 5, tethered 5, About 3, snake 3, quadrotor-landing 3, others 2) and in the Resume (PDF) link in header, hero and footer. Why: one change on Wix removes every figure and the main call to action. Fix: owner commits resume.pdf and photos under `assets/`. Owner blocker, open since cycle 1.
2. **Major. Thin pages: ARGUS, snake, Raftar.** Where: Raftar tablet dark is a lede, a two-cell ledger, one paragraph and a link to the team site. Why: captaincy and lab research are his strongest signals and say the least. Owner needs to supply 3 or 4 specific sentences each (what he implemented, what was measured, what went wrong). The designer is right not to invent.
3. **Major. Contact is LinkedIn and GitHub only.** Where: footer on every page; no mailto on any page. Why: academics and some recruiters expect an email. Owner decision; "message me on LinkedIn" is honest if deliberate.
4. **Minor. Generic alt text on project figures** (for example "Raftar Formula Racing, image 1 of 2"). Why: alt should describe what the image shows (web.dev images guidance, fetched earlier). Designer cannot write these unseen; owner supplies one line per photo.
5. **Minor. Phone Home buries the credentials ledger.** Where: Home phone, "For the record" (internships, York pin-puller, toolbox) sits after all nine rows, roughly 6 screens down, while on desktop it is beside the intro. Why: a 30-second reader on a phone never sees the internships. Fix: on phones, move the ledger above Projects or fold the internships into the intro paragraph (facts already on the page). Taste in part, but it is a real asymmetry between breakpoints.
6. **Minor. Only row 01 carries an image on Home.** Where: Home desktop and phone. Why: it makes START HERE very strong, but the other eight rows are identical text, so the list reads as a table of contents. Fix when media is local: a small plate for rows 02, 03 and 05 using existing project photos. Depends on finding 1.
7. **Minor. No width and height on images** (Raftar `<img>` tags have none). Why: unsized images commonly cause layout shift (own knowledge; CLS page blocked). Moot until images are local; add dimensions then.
8. **Nit. Ragged stamp column on Home** (rows 04, 07, 08, 09). Honest; no action unless facts arrive.
9. **Nit. Empty band above the pager on short pages** (about 200 px on Raftar tablet). Declined before with sound reasons; taste.
10. **Nit. Check run exceeds 12 minutes.** Tooling, not a site defect; a critic cannot see its end in one session.
11. **Nit. Owner facts outstanding** (46-orbit baseline, per-project dates, quadrotor trial count, tricycle built or not, video). They gate findings 1, 2 and 4.

Total: 11 findings (3 Major, 4 Minor, 4 Nit). Cycle 273's edit (snake sentence de-duplicated) landed cleanly with no regression seen in the screenshots viewed.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, "For the record" ledger, ruled numbered rows with stamps, struck "three weeks to 15 minutes", START HERE.
- About page with dated entries and specific bullets.
- Unique descriptive titles, canonical, og images per project, sitemap, robots, JSON-LD, noindex 404.
- Breadcrumb plus previous/next pager with one-line teasers.
- Filter buttons on Projects that stay thumb-sized on phones.
- check.py coverage and image-failure fallbacks.

## Overall verdict
The site is coherent, plain and clearly authored, and cycle 273 removed the last generic sentence. Scores stay at 7 for content and ownership reasons, not craft: three thin pages, LinkedIn as sole contact, and every photo plus the resume on Wix. The one new fixable point is the phone ordering of the credentials ledger. Real gains need the owner to commit image and PDF files, decide on email, and write a few sentences for snake, Raftar and ARGUS. Limits: four screenshots viewed, check run unfinished, no external sources could be fetched.

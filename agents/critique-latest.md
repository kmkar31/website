# Critique, 2026-12-12 (cycle 303, reviewing cycle 302)

Method: ran `python3 tools/check.py . agents/shots` once (exit 0; 330 OK lines, no other result lines). Viewed Home (phone light and dark, tablet light and dark, desktop light and dark, big-font phone), Projects (phone dark, tablet light), About (tablet dark, desktop light), 404 phone light, all nine project pages in a mix of widths and themes, and placeholder-image ("stub") renders of Home, About, Raftar, Snake, ARGUS, Tethered, Hasselhoff and Quadrotor landing. Wix photos and web fonts do not load here, so photo quality, real aspect ratios and final type were not judged. External links could not be checked (the sandbox proxy refused them). No site files edited.

## Sources consulted (the fetch service returned stored copies dated 2026-12-11)
- NN/g, Scrolling and Attention: https://www.nngroup.com/articles/scrolling-and-attention/
- Google, image SEO best practices: https://developers.google.com/search/docs/appearance/google-images
- W3C, Understanding 1.3.2 Meaningful Sequence: https://www.w3.org/WAI/WCAG22/Understanding/meaningful-sequence.html
- Not retrieved: https://www.nngroup.com/articles/gestalt-proximity/ (the fetch permission request was not answered). No finding rests on it.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", stamp chips, the "not to scale" orbit drawings, the delta-V scale, "For the record", the hold-to-run 99-second stamp, "This page failed to land on the target", "Tumbller". Residue (taste): nine rows and most project pages share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Ruled rows, serif and mono pairing, and a warm dark theme that holds at all three widths. With placeholder images the Home rows have thumbnails and read much less flat than the text-only shots. Against: ARGUS and Snake have very little text around their pictures.
- **SEO: 7/10** (unchanged). One h1 per page, unique titles and descriptions, canonical URLs, social cards, JSON-LD, sitemap. Against: Wix-hosted images with hash filenames and six generic alt texts (finding 6), and no host-root robots.txt or favicon (finding 9).
- **UX: 7/10** (unchanged). Name, field, Resume and LinkedIn are on the first phone screen, with two result links below them; every project page has a pager. Against: no current status, LinkedIn-only contact, third-party resume.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow on the one filled button, double rules, no gloss.
- Not AI-looking: met at 2/10.

## Cycle 302 changes
The three browser-tab titles are now sentence case, with matching og and twitter titles. Page h1s are unchanged. No regression seen.

## Findings, ranked
1. **Major (owner). No current status.** Home, all widths: the subtitle ends "2023-2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one owner sentence.
2. **Major (owner). Resume and project media are on Wix.** The main button and the images depend on a third-party host: link-rot and load-time risk. Needs the PDF and originals committed.
3. **Major (owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role or team size, so a reader cannot credit him. The Hasselhoff code link is under another account (`scott-wade`), which makes this more pressing.
4. **Major (owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods": the section is one image and the caption "Comparison of traditional and RL based methods". A skimmer, or anyone without the image, cannot tell whether RL did better.
5. **Major (owner). ARGUS and Snake pages are thin.** ARGUS has a summary, one sentence and a cross-link. Snake has no method or outcome. A professor has little to assess.
6. **Minor (owner input). Six images have placeholder alt text.** "Snake robots project, image 1 of 3" (and 2, 3), "Raftar Formula Racing, image 1 of 2" (and 2), "ARGUS Mission project image". Google calls alt text the most important image metadata and asks for descriptive filenames (source above). These say nothing about the picture. Fix: one line per photo from the owner, and descriptive filenames when the images are moved into the repo.
7. **Minor (designer-fixable). On the Raftar page, his part comes after two photos.** Phone, 390x844: in the placeholder render, "My part was modeling, designing and manufacturing the RFR23's suspension and brakes..." starts at about the bottom edge of the first screen, below both photos. The summary above it names the car and the podium but not him. NN/g measured 57% of viewing time above the fold, and this is the one sentence that credits him. Real photo heights may differ. Fix, using only words already on the page: move that paragraph above the two photos in `build/build.py` (the `raftar-formula-racing` entry), or fold "suspension and brakes; captain in my senior year" into the summary and drop the repeat. Do not bring back the "My part" ledger rows removed earlier.
8. **Minor (owner). Headline results lack conditions** (how many landings behind 100% and 2.5 cm; whether the tricycle was built).
9. **Minor (owner action). robots.txt and the K favicon sit under `/website/`,** so Google Search will not use them (logged in cycle 302 as not fixable from this repo). Needs a `kmkar31.github.io` root repo or a custom domain.
10. **Minor (owner). Equations are images only** (Aerobraking reward, Sysid model). Needs source text.
11. **Nit (owner). Tricycle load cases** differ between text and figure caption (carried; not re-verified, as the figure does not load here).

Only finding 7 can be done without the owner.

## Good, must not regress
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, and the two result links on phone.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Hasselhoff stamp and ruled tables; aerobraking delta-V scale and orbit drawing; quadrotor top-view drawing.
- Blocked-image behaviour: captions, "open image" links and the CubeSatShop credit survive.
- Pager with neighbour summaries, breadcrumb, facts rows, "End of the list" slot, 404 line.
- Warm dark palette, double-rule header, solid footer band.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds in both themes. What limits every score is missing owner input (current status, his role on each project, the comparison figures, a local resume and images, real alt text), not design work. The one change worth making this cycle is small: put the Raftar role sentence ahead of the photos. Beyond that, more designer cycles are unlikely to move anything until the owner supplies those items.

# Critique, 2026-12-12 (cycle 304, reviewing cycle 303)

Method: ran `python3 tools/check.py . agents/shots` once, to completion (exit 0; no non-OK lines). Viewed Home (phone light and dark, tablet light and dark, desktop dark, placeholder renders at 320, 390 and desktop), Projects (phone dark, 621 and 667px), About (phone, tablet dark, desktop), 404 phone dark, all nine project pages in a mix of widths and themes, and print-media renders of Home, Hasselhoff and Aerobraking. Measured the list columns at ten widths from 390 to 1024px on Home and Projects with placeholder images. Wix images and web fonts do not load here, so photo quality, real aspect ratios and final type were not judged. External links were not checked. Not every screenshot was opened. No site files edited.

## Sources consulted (the fetch service may return stored copies)
- Baymard, line length and readability: https://baymard.com/research-articles/line-length-readability
- web.dev, replace animated GIFs with video: https://web.dev/articles/replace-gifs-with-videos
- NN/g, dark mode users and issues: https://nngroup.com/articles/dark-mode-users-issues
- MDN, printing: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_media_queries/Printing (the print renders read cleanly; no finding)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", stamp chips, the "not to scale" drawings, the delta-V scale, "For the record", the hold-to-run 99-second stamp, "This page failed to land on the target". Residue (taste): nine rows and most project pages share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Ruled rows, serif and mono pairing and a warm dark theme hold at phone, 820px and desktop. Against: the list layout breaks down from 621 to about 760px (finding 1), the lead picture can sit in a white box on tablets (finding 7), and ARGUS and Snake have little text around their pictures.
- **SEO: 7/10** (unchanged). One h1 per page, unique titles and descriptions, canonical URLs, social cards, JSON-LD, sitemap. Against: Wix-hosted images with hash filenames, generic alt texts, no host-root robots.txt or favicon.
- **UX: 7/10** (unchanged). Name, field, Resume and LinkedIn are on the first phone screen with two result links below; every project page has a pager. Against: no current status, LinkedIn-only contact, third-party resume, finding 1.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow on the one filled button, double rules, no gloss. One drift in dark theme: the white box in finding 7.
- Not AI-looking: met at 2/10.

## Cycle 303 changes
The Raftar role sentence is now above the photos and is on the first phone screen. No regression seen.

## Findings, ranked
1. **Major (designer-fixable). On narrow tablets the project list's text is squeezed narrower than its labels.** Home and Projects, 621 to about 760px. The row keeps three columns: 96px thumbnail, text, and a fixed 240px label column (`.row.has-thumb` in `build/build.py`). Measured summary width: **181px at 621px**, 227px at 667px, 300px at 740px, against 240px for "04 / Robotics / Controls". It is 350px on a 390px phone, so the text gets about half as wide when the screen gets bigger. At 621px the first title on Projects breaks into five lines, the summary runs to some 25 characters a line, and that row is 372px tall. Baymard advises 50 to 75 characters a line and says short lines break reading rhythm (source above). These widths cover small tablets, many phones in landscape, split screens, and a 1280 to 1440px laptop window zoomed to 200% (640 to 720 CSS px). `check.py` passes because nothing overflows. Fix: in the 621 to 760px range use two columns (thumbnail, text) and put number, stamp and subjects on a line under the summary, as the phone layout does. Keep row 01's stacked plate. Check at 621, 667, 740 and 760px on both pages.
2. **Major (owner). No current status.** Home, all widths: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one owner sentence.
3. **Major (owner). Resume and project media are on Wix.** The main button and every image depend on a third-party host: link-rot and load-time risk. Needs the PDF and originals committed. When they are, convert the two Tricycle GIFs to muted MP4/WebM with a poster: web.dev's example drops from 3.7 MB to 551 KB or less (source above). The real GIF sizes could not be measured here.
4. **Major (owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role or team size, so a reader cannot credit him. The Hasselhoff code link is under another account (`scott-wade`).
5. **Major (owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" rests on one image. A skimmer, or anyone without the image, cannot tell whether RL did better.
6. **Major (owner). ARGUS and Snake pages are thin.** ARGUS has a summary, one sentence and a cross-link. Snake has no method or outcome.
7. **Minor (designer-fixable). The lead picture can show as a white box with a small image in it.** Home, row 01, 621 to 979px. The image box is the full plate width, 144px tall, with `object-fit:contain` on `#fff`. With a 16:9 placeholder at 820px, about half the box is bare white bars, glaring in dark theme (NN/g advises checking graphics in dark mode). The real picture's shape is unknown here; anything narrower than the box will show bars. Fix: let the image box hug the picture (`width:auto; max-width:100%; margin:auto`) on the plate's paper colour, keeping white only under the picture itself in case the PNG is transparent. Verify with a 4:3 and a transparent stand-in.
8. **Minor (owner). Six images have placeholder alt text** ("Snake robots project, image 1 of 3", "ARGUS Mission project image" and similar). Needs one line per photo, and descriptive filenames when the images move into the repo.
9. **Minor (owner). Headline results lack conditions** (how many landings behind 100% and 2.5 cm; whether the tricycle was built).
10. **Minor (owner action). robots.txt and the K favicon sit under `/website/`,** so Google Search will not use them. Needs a `kmkar31.github.io` root repo or a custom domain.
11. **Minor (owner). Equations are images only** (Aerobraking reward, Sysid model). Needs source text.
12. **Minor (owner). Reuse rights for borrowed pictures.** Tethered page: the debris picture (from IEEE Spectrum) and the magnetorquer board (CubeSatShop) are credited, but permission to republish is not recorded and was logged earlier as an owner question. Confirm, or replace with his own or openly licensed images.
13. **Nit (owner). Tricycle load cases** differ between text and figure caption (carried; not re-verified, as the figure does not load here).

Findings 1 and 7 can be done without the owner.

## Good, must not regress
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- Phone list layout (thumbnail beside title, text full width) and the desktop three-column list.
- Raftar role sentence above the photos.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Hasselhoff stamp and ruled tables; delta-V scale; quadrotor top-view drawing.
- Blocked-image behaviour: captions, "open image" links and the CubeSatShop credit survive.
- Pager with neighbour summaries, breadcrumb, facts rows, 404 line, print stylesheet.
- Warm dark palette, double-rule header, solid footer band.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds. Most of what limits it is still missing owner input: current status, his role on each project, the comparison figures, a local resume and images, real alt text. There is one real layout fault the designer can fix now: between 621 and about 760px the project list, which is the main content of two pages, turns into a thin column of broken lines beside a wider column of labels. Fix that first, then the lead picture's white box; neither needs new facts.

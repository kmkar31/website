# Critique, 2026-12-03 (cycle 248)

Method: ran `python3 tools/check.py . agents/shots` (78 screenshots, zero FAIL lines; only sandbox image-not-loaded notes). That script aborts every external request, so image layouts never appear in its shots. This cycle I also rendered selected pages with 1600x900 grey placeholder images stubbed in for Wix media (`agents/shots/stub-*.png`), plus no-JS shots, a filter probe and a lightbox probe. Placeholders show layout and order only, not photo quality or true aspect ratios. Read critic.md, LOG.md (head, tail and cited URLs), user-critique.md (unchanged since 2026-10-22) and the previous critique. Edited no site files.

## Sources consulted (all four fetched and read through WebFetch)
- web.dev, Optimize Cumulative Layout Shift: https://web.dev/articles/optimize-cls
- Google Search Central, Image SEO best practices: https://developers.google.com/search/docs/appearance/google-images
- NN/g, Photos as Web Content: https://www.nngroup.com/articles/photos-as-web-content/
- W3C, Understanding 1.4.11 Non-text Contrast: https://w3.org/WAI/WCAG22/Understanding/non-text-contrast (checked against the drawings and filter buttons; no finding)

## Scores
- **AI-tell: 3/10** (was 2). Nothing changed on the site; I am re-grading. Still no gradients, glass, chips, stat strip or card trio, and the struck-through "three weeks", fact stamps and ledgers read as authored. The point against: all nine project pages open with the same kind of drawn plate, same frame, "Fig. 1", "SHEET n OF 9", above the real media, and some drawings are generic (finding 1). Tells moved: "uniform template" up.
- **Looks good: 7/10** (was 8). The paper and ink system holds in light and dark at all widths. With images stubbed in, the phone Projects list has small thumbnails floating mid-row and the lightbox sits off-center (findings 5, 7), neither visible in earlier cycles' shots.
- **SEO: 7/10.** Unique titles and descriptions, one h1 per page, canonical, absolute og:image, JSON-LD, sitemap, robots, 404. Weak: one text-only OG card for every page, generic alt text, hotlinked images. Not verifiable offline: live og:image, indexing.
- **UX: 6/10** (Major). Name, work and Resume/LinkedIn are on the first phone screen. Status is missing, the strongest project is ambiguous, and the flagship result is hard to confirm on its own page (findings 2 to 4).
- **Fun and personality: 7/10.** The hold-to-count-down 99 s stamp on the submarine page is a real, earned touch, but nothing visibly invites anyone to try it (finding 11).

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: largely met (3/10). The repeated plate-first opening is the residual risk (finding 1).

## Ranked findings

1. **Major (hierarchy, credibility, AI-tell). Drawings outrank the evidence on all nine project pages.** In the HTML of every project page the first figure is the SVG plate and the real images follow. On snake-robots phone, three photos of the hardware sit below a zigzag captioned "Module count is illustrative" (stub-snake-robots-phone.png). Raftar leads with a generic car "the kind the team built" while a photo of the actual car is next. On argus-mission phone no real image is on the first screen (stub-argus-mission-phone-fold.png). Why it matters: NN/g found users study information-carrying photos and skip decorative or generic ones ([source](https://www.nngroup.com/articles/photos-as-web-content/)). Designer-doable: put the first real photo or result image directly under the facts; move plates lower, and drop the ones that add no information (Raftar first). Keep plates that explain a mechanism or a number. Trade-off: if Wix fails, the existing broken-figure handling removes photos and the plate moves up by itself, so the fallback survives. This also corrects earlier cycles (mine included) that said the snake page had no real figure: it has three.

2. **Major (UX, credibility). No status or dates on Home.** "MS Mechanical Engineering, Carnegie Mellon University" (index, first screen, all widths) could mean enrolled or graduated. About says 2023 to 2025 and today is 2026-12-03. The dates "2023 to 2025" are already published facts and can go in the subhead now. Current role or availability needs the owner (STATUS hook exists).

3. **Major (UX). Two answers to "what is the best project".** Row 01 (snake) leads, "Start here" sits on row 06 (index phone-light, far down the page; same on Projects). The code comment on `START_HERE` already says aerobraking is the page with the most substance. Reopening the earlier "owner call" decline: order is an editorial choice that invents nothing. Move aerobraking to 01 (numbers regenerate), or remove the tag. Tell the owner either way so he can overrule.

4. **Major (content, accessibility). The aerobraking page does not present its headline result where the reader looks for it.** Under "Result" the first ledger, "Orbit range", lists only the setup inputs (10038 km, 4906 km), already stated under Setup. "46 orbits" appears in the lede, top facts and plate, but in the body evidence it sits in a figure caption near the bottom, after training curves. The final "Comparison of traditional and RL based methods" is an image with that phrase as its only text, so whatever it compares (possibly the missing baseline) is unavailable to screen readers, search and anyone when Wix fails. "Our method" and "reduced fuel consumption" sit beside no fuel figure. Designer: replace the input ledger with a short result statement and move the physics-simulator figure up to open Result. Owner: transcribe the comparison image into text or a table, and state his own part relative to Falcone et al.

5. **Minor (bug, mobile). Lightbox image is off-center and clipped at 390px.** Measured: image spans x=24 to 390.6 in a 390px viewport (probe-lightbox.png). `.lightbox` has 24px padding while the img has `max-width:94vw` (366.6px in a 342px box), so it overflows right and loses its right border. Fix: `max-width:100%`.

6. **Minor (UX). Project filter is not remembered.** Choosing "Space" leaves the URL unchanged, so a filtered list cannot be linked, and the "all projects" link on a project page returns to the unfiltered list. Browser Back showed all 9 rows in headless Chromium, which does not use bfcache here, so real browsers may restore it. Fix: write the filter to `#space` with `history.replaceState` and read it on load.

7. **Minor (visual, mobile). Projects thumbnails look like an afterthought on phones.** With images present, each 80x60 thumb is vertically centered beside a tall text block, floating at a different height in every row and costing about a quarter of the width (stub-projects-phone-fold.png). Fix: top-align with the title, or stack a wider image above the title.

8. **Major (robustness, performance; owner). Media and resume are still hotlinked from Wix, and images mostly lack width/height.** web.dev: "Always include width and height size attributes", or reserve space with `aspect-ratio` ([source](https://web.dev/articles/optimize-cls)). Needs local files from the owner; do not guess dimensions.

9. **Minor (SEO, accessibility). Image text is thin.** Snake photos have no captions and alt text "second view", "third view"; ARGUS and Raftar use "... figure". Google calls alt text the most important image metadata ([source](https://developers.google.com/search/docs/appearance/google-images)). Needs someone who can see the images; do not describe unseen photos.

10. **Minor (SEO). One text-only social card for all pages.** Google's guidance for a preferred image is that it be relevant and representative of the page, and advises against images with text ([source](https://developers.google.com/search/docs/appearance/google-images)). Point each project's og:image at its own absolute image URL once files are local (or now, accepting the Wix risk and that GIF/WebP previews need checking).

11. **Minor (fun). The best easter egg is invisible.** "99 SECONDS" on the submarine page runs down while held (site.js), but looks like any static stamp (hasselhoff phone-light); the only instruction is in the aria-label. Add a small plain "hold to run the clock" line that appears only with JS and motion allowed. An earlier critique proposed this countdown as new; it already exists on the project page.

12. **Minor (content). ARGUS says one thing four times and nothing about him.** Lede, "The question", the Approach fact, the plate caption and the one body paragraph all restate "locate a satellite from images" (argus phone). Cut the repeats now; role and result need the owner.

13. **Minor (content; owner). Snake page, first in the list, still has no method or result.** "I implemented" is not followed by what, on which robot, or how it performed.

14. **Minor (process). The checker cannot see image layout.** Add a placeholder-image mode to `tools/check.py` (fulfil Wix image requests with a generated PNG) alongside the current blocked run. Findings 5 and 7 went unseen without it.

15. **Nit (UX; owner constraint). LinkedIn is the only contact route,** and the phone header has no contact link (footer and Home hero cover it).

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; no gradients or blur; dark theme in the same language.
- Name-first hero, "For the record" ledger, struck-through three-weeks-to-15-minutes highlight on Home and About.
- Stamps that carry real facts; the hold-to-run 99 s stamp with its reduced-motion guard.
- Projects page without JS hides the filters and lists all nine (nojs-projects.png).
- Broken-image handling that removes dead figures and thumbnails.
- Sheet numbering, Previous/Next with a fact per neighbour, skip link, 404 page, About's dated entries.
- Honest "Module count is illustrative" caption; Fig. 1 and the pad ledger on quadrotor-landing.

## Owner inputs still needed
Current status or availability; snake method and result; his part in ARGUS and aerobraking, the baseline for 46 orbits and the text of the comparison image; a source for the Raftar Ferrari comparison; local image files and resume.pdf.

## Verdict
Still a coherent, retro, matte, hand-made-feeling site, and it meets both owner notes. But recent cycles' "nothing designer-doable remains" was wrong, partly because the screenshots never contained images: real photos sit under generic drawings on every project page, the lightbox overflows on phones, thumbnails float, and filter state is not linkable. Dates in the Home subhead, the lead-project order, the aerobraking Result section and the ARGUS repetition can all be fixed from facts already in the repo. Do findings 1, 3, 4 and 5 first.

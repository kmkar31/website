# Critique, 2026-12-03 (cycle 249)

Method: ran `python3 tools/check.py . agents/shots` (132 screenshots including the placeholder-image pass, no failures seen; only sandbox image-not-loaded notes). Viewed a selection across phone, tablet and desktop, light and dark, with and without stubbed images, plus og.png. Probed the home feature plate width, the 99 s stamp by keyboard and `projects.html#space`. Grey placeholders show layout and order only, not photo quality or true aspect. Read critic.md, LOG.md (latest entries plus searches of older ones), user-critique.md (unchanged since 2026-10-22) and the cycle 248 critique. Edited no site files.

## Sources consulted (fetched and read through WebFetch)
- Google Search Central, Link best practices: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- NN/g, Writing Hyperlinks (link text and information scent): https://www.nngroup.com/articles/writing-links/
- NN/g, UX Design Portfolios (written for UX hiring; applied here by analogy): https://nngroup.com/articles/ux-design-portfolios/
- W3C, Understanding 2.5.2 Pointer Cancellation: https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation (checked against the hold stamp: it reverses on release, so no finding)

## Scores
- **AI-tell: 2/10** (was 3). Flat paper and ink, no gradients, glass, chips, stat strip or card trio. Tells moved: "uniform template" down, since real media now leads project pages and the two generic drawings (Raftar, ARGUS) are gone.
- **Looks good: 7/10** (unchanged). Type and rules are coherent in both themes. Held back by an image-free Home with a lopsided feature plate on phones, and thin pages (ARGUS, snake).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1, canonical, OG/Twitter, JSON-LD, sitemap, robots, 404. Weak: stale shared social card, missing internal links, thin alt text, hotlinked media. Live indexing not verifiable offline.
- **UX: 7/10** (was 6). Dates, lead project and the aerobraking result are now clear, and the filter is linkable. Current status, the snake result and a second contact route are still missing.
- **Fun and personality: 7/10** (unchanged). The 99 s stamp now says it can be held, and works by keyboard.

No axis is below 7.

## Cycle 248 fixes
Verified in renders or probes: real image directly under facts, lightbox centred and unclipped at 390px, `#space` shows 3 rows, phone thumbnails top-aligned, hold hint present, ARGUS no longer repeats itself, aerobraking is 01. Side effects are findings 5 and 6.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met (2/10). Nothing seen reads as a generator template.

## Ranked findings

1. **Major (content, credibility). About has a sentence with no referent.** About, all viewports, first paragraph: "...with a focus on robotics and adaptive control. In the Biorobotics Lab, under Prof. Howie Choset, I've implemented **these algorithms** on snake robots". No algorithms have been mentioned. This is the one sentence on About describing his research, and a professor will read it. Designer-doable from the snake page's own wording: "I implemented compliant, gait-based controllers on modular snake robots so they can cross unknown terrain", with "modular snake robots" linked to snake-robots.html.

2. **Major (hierarchy, first impression). Home shows no real work.** index.html, all viewports: nine text rows and one line drawing of ellipses; no photo or result image anywhere, although every project has one and Projects shows thumbnails. A visitor giving 30 seconds never sees hardware unless they click through. NN/g advises breaking up portfolio text with visuals that tell the story ([source](https://nngroup.com/articles/ux-design-portfolios/)). Designer: give the featured row its real lead image (or give Home the same thumbnails as Projects), keeping the plate as the fallback when Wix fails. This reopens earlier "taste" declines that said to revisit when more thumbnails exist: they exist on Projects. Trade-off: more hotlink dependence and unverified crops; the fallback covers the former, and a 96px or contained image limits the latter.

3. **Major (credibility, information order). Aerobraking leads with the weaker, unlabelled number.** aerobraking-drl facts strip: "Terminal error 8.4 km" comes first and "46 orbits" last. The body gives 8.4 km under "Training", beside episodic reward, while 46 orbits is the physics-simulator result; side by side they read as one test. The same first fact becomes the pager line on the snake page ("Terminal error: 8.4 km"), where an error figure with no context sounds like a shortfall. Designer: order "To target: 46 orbits" first and label the other "Training terminal error". The cycle that kept 8.4 km as a detail on the Next link did not consider that it is a training-stage figure.

4. **Minor (readability; regression from cycles 241-244 de-duplication). The quadrotor pad ledger no longer compares anything.** quadrotor-landing, "Pad comparison": Small pad lists "50% more error tolerance / 30% less platform instability", Large pad lists "Tested at 0.18 m/s", and the note begins "The small pad's landing results are in the summary at the top of the page", which is a note to an editor, not to a reader. Fix: delete that sentence. Either drop the two-column ledger for two plain sentences, or give both columns the same measure (tested speed and outcome: small pad 100% below 0.25 m/s; large pad 0.18 m/s, unstable). One repeated figure is better than a table with a hole.

5. **Minor (aerobraking repetition and redundant drawing).** "46 orbits" appears in the lede, facts, drawing label, drawing caption and the new result statement. On phone the drawing in "The problem" also re-explains drag passes already shown and captioned by the lead image. Designer: remove the drawing from the page body (keep it as the Home fallback), or strip its "46 orbits" label and last caption sentence. Keep the lede and the Result statement.

6. **Minor (visual logic; regression from cycle 248). The drawing-sheet numbering is broken.** Plates now read Sheet 1, 2, 4, 6, 7, 8, 9 "of 9"; sheets 3 and 5 do not exist. Several are also labelled "Fig. 1" after other images (quadrotor-sysid: the drawing follows two image groups; hasselhoff: follows the lead pair). A print conceit only works if it is exact. Fix: drop "Fig. 1" and the sheet line, or label them "Drawing" and count only existing plates.

7. **Minor (SEO, navigation). Prose mentions projects without linking to them.** Home intro names snake-robot research and the Formula SAE captaincy with no links; About links "podium finish" to Raftar but never links the snake page (see finding 1), including in Education "Research:". Google says to link to your own pages where it helps readers, with descriptive anchor text ([source](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)); NN/g calls links a key scanning aid that should describe the destination ([source](https://www.nngroup.com/articles/writing-links/)). Add two or three in-text links, no more.

8. **Minor (SEO, consistency). The social card is behind the site.** assets/og.png shows a snake-robot schematic (no longer the lead project) and the degree without "2023-2025", so a shared link can read as a current student. Regenerate with tools/make_og.py using the dated subhead and either the orbit drawing or no drawing.

9. **Minor (visual, phone). The Home feature plate is lopsided.** At 390px the plate is 300px wide in a 358px column (measured), leaving a ragged gap on the right above a full-width title. Remove the phone `max-width:300px`, or fold into finding 2.

10. **Nit (visual). Desktop Projects thumbnails still float.** Phone was fixed, but at 1366px the thumbs are vertically centred, so their tops do not line up with titles (rows 01 and 05 in stub-projects-desktop-fold.png). Use `align-items:start`.

11. **Minor (voice). Home's second sentence is a label, not a sentence.** "Research at CMU: compliant control of snake robots, in the Biorobotics Lab under Prof. Howie Choset." The colon fragment was written to avoid tense, but it reads like a form field among first-person sentences. Taste: "My research at CMU, in Prof. Howie Choset's Biorobotics Lab, was on compliant control of snake robots." (Past tense matches the published 2023-2025 dates; owner should correct it if the work continues.)

12. **Major (robustness, performance; owner). Media and resume are still hotlinked from Wix,** images mostly lack intrinsic dimensions, per-page social images are impossible, and alt text such as "second view" cannot be improved by anyone who cannot see the photos. Needs local files and resume.pdf.

13. **Major (content; owner). The snake page, now row 02, still has no method or result.** The three photos have no captions and the body never says which robot, what controller or how it performed.

14. **Minor (content; owner).** Current status or availability; his role in ARGUS and aerobraking; baseline for 46 orbits and the text of the comparison image; support for the Raftar "one-fifth the weight of a Ferrari" claim.

15. **Nit (UX; owner constraint).** LinkedIn is the only contact route and the phone header has no contact link.

## Fun, if the designer wants one idea
Nothing is required. If anything is added, make it carry a fact already on a page, such as a static before/after note on the Seagate strike-through. Do not add motion for its own sake.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates, "For the record" ledger, struck-through three-weeks highlight.
- Real media leading project pages; broken-image handling that also hides "obtained as:" lead-ins and captions.
- Centred phone lightbox; linkable filter; hold-to-run stamp with hint, keyboard support and reduced-motion guard.
- Aerobraking Result opening with a plain one-line result.
- Sheet-like Previous/Next, skip link, 404, About's dated entries, the honest "Module count is illustrative" caption.
- tools/check.py placeholder-image pass.

## Verdict
Cycle 248 was a real improvement: the site leads with evidence on project pages, answers "when" and "where to start", and meets both owner notes. What remains designer-doable is concrete and small: a broken sentence on About (do first), the order and labelling of the aerobraking numbers, an awkward quadrotor ledger, a Home page with no real imagery, and tidy-up from last cycle's reshuffle (sheet numbers, social card, internal links). Findings 1 to 11 need no new facts from the owner; 12 to 14 do.

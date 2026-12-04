# Critique, 2026-12-04 (cycle 258)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; "images not loaded" notes are the sandbox) and viewed a selection of screenshots: Home (phone light, phone stub and fold, tablet dark, desktop), Projects (phone stub, tablet light, desktop dark, 32px font phone), project pages at phone width (stub; long pages partly cropped), aerobraking desktop, ARGUS tablet, About desktop, 404 phone dark, paused GIF, og.png. Added probes: drawing close-ups at 320, 390 and 1366; paragraph line length; mid-word breaks in headings at default fonts 16 to 32px; titles, descriptions, canonical, JSON-LD and heading order; a no-JS render of Projects. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photo quality, crops, real GIFs and equation images are not judged. External links could not be checked (the proxy refused or blocked them) and the live site was not tested. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles in full, older ones by search). Edited no site files.

## Sources consulted
Topics this cycle: tether libration and current generation, scale of a real aerobraking campaign, line length, image priority.
- NASA, Tethers in Space Handbook (NTRS; first part read): https://ntrs.nasa.gov/api/citations/19880004741/downloads/19880004741.pdf
- Wikipedia, Electrodynamic tether (secondary): https://en.wikipedia.org/wiki/Electrodynamic_tether
- NASA NTRS paper on Mars Odyssey aerobraking: https://ntrs.nasa.gov/api/citations/20030005808/downloads/20030005808.pdf
- JPL, Mars Odyssey mission status: https://www.jpl.nasa.gov/news/mars-odyssey-mission-status-22/
- W3C, Understanding SC 1.4.8 Visual Presentation (AAA): https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation
- Chrome for Developers, LCP request discovery: https://developer.chrome.com/docs/performance/insights/lcp-discovery.md.txt
- Carried, not re-fetched: https://nu-msr.github.io/portfolios.html , https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/

## Scores
- **AI-tell: 2/10** (was 2). No gradients, glass, glow, stat strip, card trio or photo chips. Residue: nine evenly built rows, the "For the record" box, textbook phrasing on tethered, sysid and quadrotor ("The objective of this project is to...", "Kessler syndrome is a phenomenon where..."), and a snake drawing that would suit any snake-robot page. Moved since last cycle: the ARGUS rhetorical question is gone and the aerobraking and tether sentences are plainer.
- **Looks good: 7/10** (unchanged). Paper, ink rules, hard shadow and dark theme hold on every screen viewed. Held back by the long desktop text measure, an oversized snake drawing, a cluttered result orbit drawing, and the mostly blank ARGUS page at 820x1180. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonicals, one h1 per page, sitemap, robots.txt and JSON-LD are present. Held back by hotlinked media, thin ARGUS (72 words in main, counted from markup), snake (119) and Raftar (125) pages, one social image for every page, and equations as images. Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Name, degree, resume and LinkedIn are on the first phone screen; prev/next works. Held back by the lead project being absent from that screen and thin research pages.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", 404 line and the SpongeBob name story are earned. Nothing shows a robot moving apart from two knee GIFs not seen here.

No axis is below 7.

## Cycle 257 fixes
Holding: the aerobraking problem paragraph now has the insertion burn; the tether page no longer says drag slows the satellite; GIF captions sit under their images with Pause/Play after; phone Projects rows use the full width and the number sits beside the stamp. The new result drawing's two apoapsis distances are in proportion on screen (about 2.04 against 10038/4906 = 2.05) and its labels fit at 320. No new regression found; finding 8 is in the row layout but may predate it.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met visually. Finding 1 matters here too, because confident but loose technical prose reads as generated.

## Ranked findings

1. **Major (technical accuracy; designer can fix). The tether page explains libration and the current loosely enough to look wrong.** tethered-nanosatellite, all widths.
   (a) "Libration, power and heat": "variations in gravity set the pair swinging about its mean position". The gravity gradient is mainly what holds a long tether upright: it [forces the system toward a vertical orientation, and displacing it produces restoring forces](https://ntrs.nasa.gov/api/citations/19880004741/downloads/19880004741.pdf). The swing needs a disturbance, and on an electrodynamic tether the current's own sideways force is a well-known one that [keeps adding energy to libration](https://en.wikipedia.org/wiki/Electrodynamic_tether). The wording descends from the original site ("gravitational variations cause...").
   (b) "The tethered pair": "The circuit closes through the charged particles of the Earth's ionosphere, so a current flows." Closing a circuit does not by itself drive a current. The missing step is the key idea: [moving through the planet's magnetic field induces a voltage along the tether](https://en.wikipedia.org/wiki/Electrodynamic_tether).
   Fix (general physics, no new project claim): "As the tether moves through Earth's magnetic field, a voltage builds up along it. The 1U's Spindt array emits electrons and the ionosphere closes the circuit, so a current flows." and "Gravity pulls slightly harder on the lower satellite, which tends to hold the tether upright; when disturbed, it swings about that line (libration)." Do not state what excited the swing in this project, or how well B-dot damped it, without the owner.

2. **Major (UX, hierarchy; designer). The first phone screen never mentions the project marked "Start here", and the intro links lead to the weakest pages.** Home, 390x844: the intro names snake robots (119 words, no result), the Formula team (125 words) and Seagate. Aerobraking and quadrotor landing, the two pages with measured results, are not in it. With stub images the first screen ends inside the lead image; the title is below the fold (stub-index-phone-fold.png). A 30-second reader who taps a blue link lands on thin evidence. Fix: one plain sentence in the intro using facts already on the site, for example "The fullest write-ups here are [an aerobraking agent that reaches its target in 46 orbits in simulation] and [a CrazyFlie landing on a moving robot]." If that pushes Resume down, shorten the Formula or Seagate sentence, or cap the lead image height on phones so its title shows.

3. **Major (credibility; owner, with one designer part). "46 orbits" has no planet or scale where it is claimed.** aerobraking-drl lede, Home and Projects rows, result drawing: "Mars" first appears under Setup, and the drawing labels no planet. The setup refers to Mars Odyssey, whose real campaign took [332 drag passes starting from an 18.6 hour orbit](https://ntrs.nasa.gov/api/citations/20030005808/downloads/20030005808.pdf). The episodes here start at a 10038 km apoapsis radius, which by my own estimate (periapsis radius about 3500 km) is an orbit of roughly 4.7 hours, so only a later part of such a campaign. A space reader who knows Odyssey may read 46 against 332 as an inflated comparison. Designer: say "at Mars" in the lede and label the drawing's planet. Owner: say why episodes start at 10038 km, and what 46 should be compared with. Do not add the 332 figure or a "late phase" claim without the owner's confirmation.

4. **Major (content; owner, carried). The research Home leads with has almost no page.** snake-robots: no gait, hardware, terrain tested or outcome; three uncaptioned photos. argus-mission: a lede, two facts that restate it, one line of motivation, no status or role, and a third of an 820x1180 screen blank above the footer. [MIT CommLab](https://mitcommlab.mit.edu/meche/commkit/portfolio/) asks how the work performed. Owner: three or four sentences each.

5. **Major (credibility, delight; owner, carried). No video on a robotics portfolio.** The only motion is two knee GIFs. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video of each project working. Owner: quadrotor landing, snake, Hasselhoff first. No placeholder.

6. **Major (credibility; owner, carried). Role missing where a team is implied.** Hasselhoff (code under `scott-wade`, passive voice), quadrotor landing, tethered, ARGUS. Raftar's "I modeled, designed and manufactured" is the model.

7. **Major (performance, robustness; owner, carried). Photos and resume still live on Wix.** One lapsed URL breaks the only boxed button on Home and most of the evidence; project images have no width/height, so layout can shift. Owner: commit `media/` and `resume.pdf`.

8. **Minor (accessibility, mobile; designer). Larger text breaks long words mid-word in project titles.** Measured with the browser default font raised: at 320 wide "Reinforcement" already splits at 20px; at 390 wide it splits at 28px, and at 32px the lead title reads "Deep / Reinforcem / ent / Learning / for / Aerobrakin / g / Maneuvers" beside the thumbnail (bigfont-projects-phone.png). Home and the aerobraking h1 also split words at 28 to 32px. check.py passes this because nothing overflows. Readers who enlarge text are the ones [text presentation guidance](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation) protects. Fix: put the thumbnail on its own row (or hide it) under an em-based breakpoint such as `max-width:24em`, so it responds to font size; add `hyphens:auto` to row titles and h1 as a fallback; add a mid-word-break assertion to check.py.

9. **Minor (readability; designer). Desktop body lines are too long.** Project pages at 1366: 720 px column, 18 px text, about 84 to 98 characters per line on aerobraking, Hasselhoff, quadrotor and tethered (fallback serif; recheck with Source Serif 4). W3C's enhanced guidance is [no more than 80](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation). Fix: cap paragraphs and lists at about 66 to 70ch and leave figures at 720 px, which also gives the page a less uniform rhythm.

10. **Minor (SEO, social, personality; designer). Every page shares the same card, with an aerobraking drawing on it.** All 13 pages point at `assets/og.png`, so a shared Hasselhoff or tether link previews Karthik's name over "Aerobraking · not to scale". Earlier cycles declined per-project images because no art existed; build.py now has project drawings, so that reason no longer holds. Fix: have tools/make_og.py render a card per drawn project (title, drawing, name) and set matching og:image:alt. Also make the ARGUS title say what it is: "ARGUS: orbit determination from Earth images | Karthik Karumanchi".

11. **Minor (visual design; designer). Two drawings carry less than their size suggests.** (a) aerobraking "Result": the thick red target orbit is nearly circular and runs through the dashed atmosphere and past the planet, so three circles tangle on the left at 320 and 390; at 1366 the labels are larger than body text and about a third of the plate is empty. Thin the target stroke, separate periapsis, atmosphere and planet more, add a small "atmosphere" label, and scale label text down on desktop. (b) snake-robots at 1366: a roughly 300 px tall, unlabelled zigzag is the most prominent graphic below the photos and says only "serpentine". Cap it near half that height. (Taste for the sizes; the crowding is visible in the close-ups.)

12. **Minor (content, accessibility; owner or designer with images in view). Several evidence photos carry no caption.** Snake (three), Raftar (two), the tricycle image after the goal list, ARGUS, the first Hasselhoff photo. A scanner cannot tell what he built. Owner: one factual line each. Do not caption unseen.

13. **Minor (content; owner, carried). No programming language or robotics software named.** about#skills lists methods, FEA, CAD, STM32 and "TCP/IP tooling" ([Siemens](https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/), vendor advice).

14. **Minor (technical credibility; owner, carried).** Network-model training time against 1 week on 50 cores; CrazyFlie positioning system; what "30% less platform instability" measures and how many landings "100%" covers; sysid coefficient values and validation; tricycle FEA outcomes and which image is which load case; aerobraking action units; source for "98%"; which tethered satellite flies lower and emits electrons; whether B-dot damping of libration was simulated.

15. **Minor (accessibility, SEO; owner, carried). Equations and "Comparison of traditional and RL based methods" exist only as images.** Aerobraking ends on that table image with no sentence saying what it shows, a weak last impression on the lead page. Owner: source text and one concluding line.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; boxed "Resume (PDF)"; struck "three weeks"; "intern at Seagate" link.
- Aerobraking problem paragraph with the insertion burn; corrected orbit geometry on card, fallback and result.
- Honest "not to scale" and "illustrative" notes on drawings.
- Full-width phone row text with number beside stamp; GIF caption then Pause/Play, paused under reduced motion.
- Unfolded Hasselhoff with subheads and name story; hold-to-run stamp; 404 line.
- Lead images on most project pages carry fetchpriority and are not lazy-loaded, in line with [Chrome's LCP advice](https://developer.chrome.com/docs/performance/insights/lcp-discovery.md.txt); keep that.
- Automated passes clean, including 320 px and the 32px overflow check.

## Verdict
The visual direction is settled, matte and recognisably authored, nothing drifts toward a generated look, and last cycle's fixes hold. What remains that the designer can fix now is mostly about being read correctly: the tether page should say where the current comes from and stop implying gravity starts the swing, the Home intro should point a hurried reader at the two projects with results, the aerobraking claim needs to say it is at Mars, and large-text and desktop reading both need a layout adjustment. The larger ceiling is still the owner's: substance on the snake research and ARGUS, video, his role on team work, the meaning behind the headline numbers, and media and a resume that do not depend on Wix.

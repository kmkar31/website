# Critique, 2026-12-04 (cycle 257)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; "images not loaded" notes are the sandbox) and viewed a selection of screenshots: Home (phone light, desktop, tablet dark, 32px font phone), Projects phone (stub), project pages at phone width (stub; long pages only to about 2400 px, the tricycle page in full), aerobraking desktop, ARGUS tablet, About desktop, 404 phone dark, og.png. Added probes: titles, descriptions, canonical, JSON-LD parse and word counts on all pages; Projects row sizes at 320, 390, 820, 1366; the tricycle GIF row at 1366 with a synthetic GIF; git history for the aerobraking text. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photo quality, crops, real GIFs and equation images are not judged. The live site was not fetched. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles in full, older ones by heading and search). Edited no site files.

## Sources consulted
Topics this cycle: orbital mechanics wording, electrodynamic tether geometry, proximity of captions and controls.
- NASA Science, Basics of Space Flight ch. 16 (aerobraking follows insertion into an elliptical orbit): https://science.nasa.gov/learn/basics-of-space-flight/chapter16-1
- R. Fitzpatrick, UT Austin, effect of drag on satellite orbits (kinetic energy rises as the orbit decays): https://farside.ph.utexas.edu/teaching/celestial/Celestial/node94.html
- Wikipedia, Electrodynamic tether (secondary; which end collects and emits in deorbit): https://en.wikipedia.org/wiki/Electrodynamic_tether
- NN/g, Gestalt proximity: https://www.nngroup.com/articles/gestalt-proximity/
- Blocked, not used: https://en.wikipedia.org/wiki/Aerocapture (fetch permission request not answered).
- Carried, not re-fetched: https://nu-msr.github.io/portfolios.html , https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/

## Scores
- **AI-tell: 2/10** (was 2). No gradients, glass, glow, stat strip, card trio or photo chips. Residue: nine evenly built rows, the "For the record" box, textbook phrasing on tethered and aerobraking, and one rhetorical question left on ARGUS (finding 15). Moved since last cycle: the FEA positional caption and the dangling "that" are gone.
- **Looks good: 7/10** (unchanged). Paper, ink rules, hard shadow and dark theme hold. Held back by stacked, ragged metadata on Projects phone, captions crowding drawings, and the one-third-blank ARGUS page at 820x1180. Real photographs not seen.
- **SEO: 7/10** (unchanged). Every page has a unique title and description, a canonical, and JSON-LD that parses; checks pass for one h1. Held back by hotlinked media, thin ARGUS (about 74 words in main), snake (119) and Raftar (125) pages, and equations and a table as images. Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Name, degree, resume and LinkedIn are on the first phone screen. Held back by thin research pages and the tall, narrow Projects rows on phones.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", 404 line and the SpongeBob name story are earned. Nothing shows a robot moving apart from two knee GIFs not seen here.

No axis is below 7. The technical errors in findings 1 and 2 are what a space-controls reader would catch first.

## Cycle 256 fixes
Holding: the orbits in og.png and the Home fallback now share a periapsis with the planet off-centre at a focus; FEA caption has no positions; Raftar body reads on its own; tricycle opens on the goal list and the GIF pair sits beside the range-of-motion text; drawing labels pass the clip and overlap check. One regression: finding 3.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met. Findings 1 and 2 still bear on it, since confident but wrong technical prose is a generator's signature.

## Ranked findings

1. **Major (technical accuracy; regression from cycle 250, designer can fix). The aerobraking "problem" paragraph says the wrong thing.** aerobraking-drl, "The problem", all widths: "Aerobraking uses a planet's atmosphere to bring a spacecraft from a hyperbolic interplanetary path into a target elliptical orbit, one drag passage at a time". Drag passes do not do the capture. A propulsive insertion burn puts the craft into a large ellipse, and [aerobraking starts from that ellipse](https://science.nasa.gov/learn/basics-of-space-flight/chapter16-1). The lead caption directly above says "one insertion burn, then repeated drag passes", so the page contradicts itself on the "Start here" project. The earlier site text had it right (git commit ae249d8: "An initial propulsive maneuver moves the spacecraft from a hyperbolic interplanetary trajectory into a high-energy elliptical orbit ... Repeated passages through the atmosphere ... reduce the orbit's energy until a suitable apoapsis radius is reached. Then, additional propulsive mane[uvers]..."); the compression in 55d67bb dropped the burn. Fix: "An insertion burn first captures the spacecraft from its hyperbolic arrival path into a large ellipse. Aerobraking then shrinks that ellipse, one drag pass through periapsis (the orbit's near point) at a time, until the apoapsis reaches the target; further burns lift the periapsis back out." Also reread "pick the burns for an aerobraking orbit insertion" in the lede, Home row and meta description: "pick the burns during aerobraking" avoids implying the agent does the capture.

2. **Major (technical accuracy; original wording, designer can fix). The tether page gets drag backwards in a well-known way.** tethered-nanosatellite, "The tethered pair": the Lorentz drag is "reducing its orbital velocity. As its orbital velocity reduces, it moves closer and closer to the Earth". Drag removes orbital energy, but as the orbit decays [the kinetic energy, so the speed, goes up](https://farside.ph.utexas.edu/teaching/celestial/Celestial/node94.html). The sentence comes from the original site, so this is a correction of physics, not a new claim. Fix: "The current in the tether feels a Lorentz force that opposes the motion and takes energy out of the orbit, so the orbit keeps shrinking until the satellites burn up in the atmosphere."

3. **Major (layout, scanning; regression from cycle 256, designer). Projects rows on phones stack metadata into three ragged lines and squeeze titles.** projects.html at 390 (stub-projects-phone.png): rows 03, 05 and 06 show a number alone on a line, then the stamp, then the tags; row 01 shows number plus "Start here", stamp, tags. The 96 px thumbnail leaves an empty column down each row, titles get about 246 px (176 px at 320), the first title runs to four lines, and row 01 is 336 px tall at 390 (388 px at 320) against about 206 for a plain row. Number and the thing it numbers no longer read as one group ([proximity](https://www.nngroup.com/articles/gestalt-proximity/)). Fix: do at all phone widths what is already done below 360 px: put the number/stamp/subject block across the full row under thumbnail and text, so "03 [stamp]" fits one line and "Build" follows. Check 320 to 620.

4. **Major (content; owner, carried). The research Home leads with has almost no page.** snake-robots: no gait, hardware, terrain tested or outcome; three uncaptioned photos and an illustrative drawing. argus-mission: a lede, two facts that restate it, one line of motivation, no status or role. [MIT CommLab](https://mitcommlab.mit.edu/meche/commkit/portfolio/) asks how the work performed. Owner: three or four sentences each.

5. **Major (credibility, delight; owner, carried). No video on a robotics portfolio.** The only motion is two knee GIFs. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video of each project working. Owner: quadrotor landing, snake, Hasselhoff first. No placeholder.

6. **Major (credibility; owner, carried). Role missing where a team is implied.** Hasselhoff (code under `scott-wade`, passive voice), quadrotor landing, tethered, ARGUS. Raftar's "I modeled, designed and manufactured" is the model.

7. **Major (performance, robustness; owner, carried). Photos and resume still live on Wix.** One lapsed URL breaks the only boxed button on Home and most of the evidence; project images have no width/height. Owner: commit `media/` and `resume.pdf`.

8. **Minor (credibility; designer asks owner). The tether drawing may be upside down relative to its own text.** The drawing puts the 1U on top and the 3U nearer Earth; the text says the 1U carries the electron emitter. In the usual passive deorbit arrangement the [upper end collects electrons and the lower end emits them](https://en.wikipedia.org/wiki/Electrodynamic_tether). Which satellite flies lower in this design is not stated anywhere I found. Do not flip it on this critique alone. Owner: confirm the orientation and emitter end; then fix the drawing or add one clause saying why this design differs.

9. **Minor (layout; designer). The Pause button splits each GIF from its caption, and the caption then runs into the drawing below.** assistive-tricycle, "Pedaling mechanism", 390 and 1366: order is image, 44 px button, caption; the second caption ends only a few pixels above the drawing plate, closer to it than to its own image. [Proximity](https://www.nngroup.com/articles/gestalt-proximity/) then ties the caption to the wrong object. Fix: caption directly under the image, button after it (or right-aligned on the caption row), and give the figure row the normal figure bottom margin before the plate.

10. **Minor (content, accessibility; owner or designer with images in view). Several evidence photos carry no caption.** Snake (three), Raftar (two), the tricycle image after the goal list, ARGUS, the first Hasselhoff photo. A scanner cannot tell what he built from what is stock. Owner: one factual line each. Do not caption unseen.

11. **Minor (content; owner, carried). No programming language or robotics software named.** about#skills lists methods, FEA, CAD, STM32 and "TCP/IP tooling" ([Siemens](https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/), vendor advice).

12. **Minor (technical credibility; owner, carried).** Network-model training time against 1 week on 50 cores; CrazyFlie positioning system; what "30% less platform instability" measures and how many landings "100%" covers; sysid coefficient values and validation; tricycle FEA outcomes and which image is which load case; aerobraking action units and the red/green-only model plot; source for "98%".

13. **Minor (accessibility, SEO; owner, carried). Equations and "Comparison of traditional and RL based methods" exist only as images.** Aerobraking ends on that table image with no sentence saying what it shows. Needs source text.

14. **Minor (fun, legibility; designer). The new correct orbits are under-used and faint where small.** Home desktop shows them at 220 px with sub-pixel looking lines and a barely visible dashed atmosphere; nothing says which ellipse comes first. In og.png the drawing fills its frame almost edge to edge and sits close under the date line. Idea using only facts on the page: in aerobraking "Result", draw the same plate with the outer ellipse labelled "start: apoapsis 10038 km" and the inner "target: 4906 km, 46 orbits", caption "not to scale" (check the label geometry matches apoapsis radius). It adds information, so it does not reopen the cycle 250 removal of a decorative copy. Thicken small-size strokes (non-scaling stroke of about 1.5 px) and give the card drawing some inner margin.

15. **Nit (copy; designer). ARGUS keeps the formula removed elsewhere:** "Why not use GPS or the ground?" followed by "Another nanosatellite project here:". Same facts, plainer: "It avoids GPS, which has export restrictions, and large ground stations, which are expensive." and "See also two CubeSats on a 500 m tether."

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; boxed "Resume (PDF)"; struck "three weeks"; "intern at Seagate" link.
- Corrected orbit geometry on card and fallback.
- Unfolded Hasselhoff with subheads and name story; hold-to-run stamp; 404 line and footer anchored on short pages.
- Design-first tether page and honest not-to-scale note; aerobraking one-line result and two-across facts; Raftar first-person body.
- Fitted equation overlay with Actual size and Back; GIF Pause/Play with reduced motion.
- Automated passes clean, including 320 px and 32px default font.

## Verdict
The visual direction is settled, matte and recognisably authored, and nothing new drifts toward a generated look. The weak spot has moved to accuracy and one layout side effect: the lead project now misdescribes aerobraking because an earlier compression dropped the insertion burn, the tether page repeats the common "drag slows it down" error from the original text, and last cycle's stamp change left Projects phone rows tall and ragged. All three can be fixed now without any owner input. The larger ceiling remains the owner's: substance on the snake research and ARGUS, video, his role on team work, the tools he programs in, and media and a resume that do not depend on Wix.

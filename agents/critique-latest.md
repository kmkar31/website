# Critique, 2026-12-04 (cycle 256)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; the "images not loaded" notes are the sandbox) and viewed a selection of screenshots: Home (phone light and fold, tablet dark, desktop, 32px font), Projects phone, About (phone, desktop), snake, ARGUS (tablet), Hasselhoff (phone, desktop), tethered (phone dark, desktop), aerobraking (phone, 621), tricycle (phone, paused synthetic GIF), Raftar, quadrotor landing, sysid, 404 and og.png. Added probes: title/description/JSON-LD/internal-link check on all pages, SVG label sizes, and left/right captions against image stacking at 390, 621, 844 and 1366. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photo quality, crops, real GIFs and equation images are not judged. The live site was not fetched. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles plus searches). Edited no site files.

## Sources consulted
Topics this cycle: technical correctness of explanatory drawings, pronoun reference in short copy, text in diagrams.
- NASA GSFC, Kepler's first law: https://pwg.gsfc.nasa.gov/stargaze/Skepl1st.htm
- NASA Science, MAVEN aerobraking (periapsis and apoapsis changes): https://science.nasa.gov/missions/maven/nasas-maven-uses-red-planets-atmosphere-to-change-orbit
- Google developer style guide, ambiguous pronoun references: https://developers.google.com/style/pronouns
- W3C, Understanding 1.4.5 Images of Text (diagrams are largely outside it): https://www.w3.org/WAI/WCAG22/Understanding/images-of-text
- Carried, not re-fetched: https://nu-msr.github.io/portfolios.html , https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/

## Scores
- **AI-tell: 2/10** (was 2). No movement of note. No gradients, glass, glow, stat strip, card trio or photo chips. Mild residue: nine evenly built rows, the "For the record" box, textbook phrasing on the tethered and aerobraking pages.
- **Looks good: 7/10** (unchanged). Paper, ink rules, hard shadow and dark theme hold at all three widths. Held back by the near-empty ARGUS page (about a third blank at 820x1180), one-column fact strips on phones, and the stacked metadata under row 01 on Projects phone. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, sane heading order, JSON-LD parses, no broken internal page links (404's `/website/` paths are deployment paths). Held back by hotlinked media, thin ARGUS (about 73 words in main), snake and Raftar (about 119) pages, and equations and a table as images. Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Name, degree, resume and LinkedIn are on the first phone screen; Hasselhoff and tether now read in a useful order. Held back by findings 6 to 8 and the thin research pages.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", 404 line and the SpongeBob name story are earned. Nothing shows a robot moving. Finding 1 is also a chance: a correct set of shrinking orbits is a better, more particular mark than the target-like rings.

No axis is below 7. Findings 1 to 5 are Major on their own; 2 to 5 need the owner.

## Cycle 255 fixes
Seen and holding: Hasselhoff unfolded with a clear Design / State machine / Testing / Code run; tether page opens on the design and its "Why debris" is short; aerobraking facts sit two across on phones and the lead picture starts much higher; Pause/Play works on the synthetic GIF, paused under reduced motion (real GIFs unverified; whether their first frame is informative is unverified); tablet row 01 is tidy; Projects thumbnail change and Forward/Back covered by the passing checks and LOG. One small regression: finding 7.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met. Finding 1 matters here too: a decorative-looking but physically wrong drawing is what an unchecked generator produces.

## Ranked findings

1. **Major (technical credibility; new, designer can fix). The aerobraking orbit drawing is not an orbit.** assets/og.png (the card for every shared link), the Home first-row fallback when the Wix image fails ("Drawing · orbits", visible in index-desktop-light.png and index-phone-light.png), source `_orbits()` in build/build.py and `ORBITS` in tools/make_og.py. Four ellipses are concentric and centred on the planet, so it reads as a target. A bound orbit has the central body [at a focus](https://pwg.gsfc.nasa.gov/stargaze/Skepl1st.htm), and aerobraking [lowers the apoapsis through drag near periapsis](https://science.nasa.gov/missions/maven/nasas-maven-uses-red-planets-atmosphere-to-change-orbit). The page's own text says exactly that. A space-controls reader will notice on the "Start here" project. Fix: nested ellipses sharing one periapsis inside the dashed atmosphere ring, planet off-centre. In the 480x200 viewBox: planet at (140,100) r=30, atmosphere r=42, then (cx, rx, ry) = (241,139,95.5), (211,109,83), (183.5,81.5,69), (161,59,55), all cy=100; outer one in accent. All share periapsis x=102. Drop or re-aim the stray horizontal dashed line, check the label position, regenerate og.png, bump `?v=`, keep "drawing, not to scale".

2. **Major (credibility, delight; owner, carried). No video on a robotics portfolio.** All project pages; the baseline LOG entry says the Wix originals had videos. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) advises video of each project working. Owner: quadrotor landing, snake, Hasselhoff first. No placeholder.

3. **Major (content; owner, carried). The research Home leads with has almost no page.** snake-robots: no gait, hardware, terrain or outcome, and an illustrative drawing. argus-mission: lede, two facts restating it, one sentence of motivation, no status or role. [MIT CommLab](https://mitcommlab.mit.edu/meche/commkit/portfolio/) asks how the work performed. Owner: three or four sentences each.

4. **Major (credibility; owner, carried). Role missing where a team is implied.** Hasselhoff (code under `scott-wade`, passive voice), quadrotor landing, tethered, ARGUS. Raftar's "My part" is the model.

5. **Major (performance, robustness; owner, carried). Photos and resume still live on Wix.** One lapsed URL breaks the only boxed button on Home and most of the evidence; project images have no width/height. Owner: commit `media/` and `resume.pdf`.

6. **Minor (accuracy, accessibility; new, designer can fix part). FEA captions and alt text disagree, and positions are wrong on phones.** assistive-tricycle, "Strength checks": caption says "static (left), 3g bump (center), 2g torsional (right)", but the markup order and alt text are 3g bump, static, torsional. One of the two is wrong; I could not load the images to say which. At 390 and 621 the three also stack, so left/center/right means nothing; the same applies at 390 to aerobraking's "(left) ... (right)" training plots and Hasselhoff's "side by side". Fix: caption without positions ("Frame deformation in static, 3g bump and 2g torsional loading"; "Episode length and average episodic return over training steps"; "The submarine and its remote control"). Do not reorder or relabel the FEA images unseen; make the three alts non-specific or ask the owner which is which. Per-image captions once that is known.

7. **Minor (copy; regression from cycle 255, designer). Raftar body points at things it no longer introduces.** raftar-formula-racing: "for that first electric car" and "captained the team to that podium". The antecedents are now only in the lede and fact strip, so a reader who scans into the body, or a reader view, meets "that" with nothing before it ([Google style guide](https://developers.google.com/style/pronouns) on unclear references). Fix, same facts: "I modeled, designed and manufactured the suspension and brakes for the RFR23, the team's first electric car. In my senior year I captained the team to a podium at Formula Bharat 2023." A single repeat of the podium is cheaper than a dangling one.

8. **Minor (content order; designer). The tricycle page opens on two knee plots and two Pause buttons before saying what the problem is.** assistive-tricycle, phone: the first screen is facts, plot, button, plot (gif-paused-phone-reduce.png); the goal list comes after. The plots compare circular and elliptical mechanisms, which is the argument of "Pedaling mechanism". Fix: move the GIF pair there, beside the sentence about range of motion and the drawing; lead with the goal list, then the design mind map placed under the sentence that mentions the flowchart analysis (check that the image is that flowchart before wording a caption). If a whole-vehicle render exists it should lead (owner).

9. **Minor (content; owner, carried). No programming language or robotics software named.** about#skills: methods, FEA, CAD, STM32, "TCP/IP tooling". A control/robotics screener looks for these ([Siemens](https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/), vendor advice). Owner lists what was used; no guessing.

10. **Minor (technical credibility; owner, carried).** Network-model training time against the 1 week on 50 cores; CrazyFlie positioning system; what "30% less platform instability" measures and how many landings "100%" covers; sysid coefficient values and validation; tricycle FEA outcomes; aerobraking action units and red/green-only model plot; source for "98%"; which tether end collects charge.

11. **Minor (accessibility, SEO; owner, carried). Equations and "Comparison of traditional and RL based methods" exist only as images.** Aerobraking ends on that image with no sentence saying what it shows. Needs source text.

12. **Minor (readability; designer). Drawing labels shrink below body-caption size on phones.** Tether, Hasselhoff, quadrotor and tricycle plates: SVG labels render at 11.9 px at 390 wide and 9.5 px at 320, 19.4 px on desktop. Not a 1.4.5 failure ([diagrams are largely excluded](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text)), but "500 m tether" and "IR target" are the content. Fix: at 620 px and below raise `.plate svg` font-size to about 17 viewBox units and check label collisions at 320.

13. **Nit (copy rhythm; designer). Home row blurbs change voice.** "Trained...", "Landed...", "My part...", "Compliant, gait-based controllers I implemented..." (a fragment) and "A project that aims to show...". Mixed is human; the last two are just weaker. Suggest "Implemented compliant, gait-based controllers on modular snake robots at CMU's Biorobotics Lab." and "Two CubeSats on a 500 m tether, meant to drag debris out of orbit using Earth's magnetic field." Keep the stated aim, claim no result.

14. **Nit (polish; designer). The Raftar stamp breaks into a two-line double box on Projects at 390,** leaving "2023" alone and "Build" orphaned below (stub-projects-phone.png). Give the stamp its own line in thumbnail rows, so it fits unbroken.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; boxed "Resume (PDF)"; struck "three weeks"; "intern at Seagate" link.
- Unfolded Hasselhoff with subheads, honest testing limit and name story; hold-to-run stamp; 404 line.
- Design-first tether page and honest not-to-scale note; aerobraking one-line result and two-across facts.
- Fitted equation overlay with Actual size and Back; failed equation images as labelled links; GIF Pause/Play.
- Two hand-written cross-links; no repeated question line or "More on" formula.
- Automated passes clean, including 320 px and 32px default font.

## Verdict
The site is matte, coherent and recognisably authored, and last cycle's reordering and pause control hold in the tests available. The most important new problem is correctness: the aerobraking drawing, which also fronts every shared link, shows concentric rings instead of orbits around a planet at a focus. Behind it are small honesty-of-detail fixes the designer can make now (FEA captions against alt text, positional captions on stacked images, dangling "that" on Raftar, the tricycle's opening order). The larger ceiling is unchanged and belongs to the owner: video, substance on the snake research and ARGUS, his role on team work, the tools he programs in, and media and a resume that do not depend on Wix.

# Critique, 2026-12-04 (cycle 255)

Method: ran `python3 tools/check.py . agents/shots` (no failures seen in the output reviewed, including stub, 32px-font and equation passes) and viewed a selection of screenshots: Home (phone, tablet dark, desktop, with and without placeholder images), Projects at 320, About (phone dark), ARGUS, snake, Raftar, tricycle, tethered, Hasselhoff, quadrotor landing, sysid, aerobraking, 404, equation overlay (fitted and actual size) and og.png. Added probes: overlay Back and Forward, first-image position at 360x640 and 390x844, Hasselhoff without JS. Web fonts and Wix images are blocked, so type is judged in fallback fonts, and photo quality, crops, GIF animation and real equation sizes are not judged. A WebFetch of one Wix GIF was blocked (permission request not answered); I did not try another route. The live site was not fetched. Read critic.md, user-critique.md (unchanged since 2026-10-22) and LOG.md (recent cycles plus searches). Edited no site files.

## Sources consulted
Topics this cycle: moving content and animated GIFs, accordions, naming tools on an engineering profile.
- W3C, Understanding 2.2.2 Pause, Stop, Hide: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
- web.dev, Replace animated GIFs with video: https://web.dev/articles/replace-gifs-with-videos
- NN/g, Accordions on desktop: https://www.nngroup.com/articles/accordions-on-desktop/
- Siemens academic blog, engineering student resume tips (vendor blog, resume advice; applying it to About is my reading): https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/
- Carried from last cycle, not re-fetched: https://nu-msr.github.io/portfolios.html , https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://www.nngroup.com/articles/inverted-pyramid/

## Scores
- **AI-tell: 2/10** (was 2). Nothing moved much. No gradients, glass, glow, stat strip, card trio or photo chips seen. What remains is mild: nine evenly built rows, the "For the record" box, and textbook filler in places ("The most important part of a reinforcement learning based solution is the reward formulation", the tethered page's "Can we use satellites..."). The inherited prose is the weak spot, not the design.
- **Looks good: 7/10** (unchanged). Paper, ink rules, hard shadow and dark theme hold together at all three widths. Held back by the near-empty ARGUS page, tall single-column fact strips on phones, and the four-high metadata stack on the first row at tablet. Real photographs were not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical, OG/Twitter, Person/ProfilePage/CreativeWork/BreadcrumbList JSON-LD, sitemap, robots. Held back by hotlinked media, thin ARGUS (74 words in main) and snake (120) pages, and equations and a results table that exist only as images. Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Name, degree, resume button and LinkedIn are on the first phone screen; Back now closes the overlay. Held back by project pages that put the first picture at or below the fold on short phones, collapsed engineering on Hasselhoff, and findings 1 to 4.
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp, struck "three weeks", 404 line and the SpongeBob origin of the submarine's name are earned. Still nothing shows a robot working.

No axis is below 7. Findings 1 to 4 are Major on their own merits and all need the owner.

## Cycle 254 fixes
Seen and holding: overlay opens fitted with a working Actual size / Fit control and a drag hint; browser Back closes it and keeps scroll position (390 px probe); aerobraking Method now reads in order; sysid opens on its objective with the equations under a subhead; "Search, then land" is two clear paragraphs; phone rows share number and stamp; "For the record" order and tether note improved. Small follow-ons: findings 13 and 14.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met.

## Ranked findings

1. **Major (credibility, delight; owner, carried). No video on a robotics portfolio.** All project pages. LOG's baseline entry says the Wix pages had embedded videos that are missing. Gaits, landings on a moving robot and a driven submarine are motion claims shown as text, stills and drawings. [Northwestern's robotics programme](https://nu-msr.github.io/portfolios.html) advises a video of each project working. Owner: clips or links for quadrotor landing, snake, Hasselhoff. No placeholder before then.

2. **Major (content; owner, carried). The research Home leads with has almost no page.** snake-robots: no gait, hardware, terrain or outcome; the drawing's module count is "illustrative". argus-mission: a lede, two facts that restate it, one sentence of motivation; no status or role ([MIT CommLab](https://mitcommlab.mit.edu/meche/commkit/portfolio/) asks how the work performed). Owner: three or four sentences each.

3. **Major (credibility; owner, carried). Role is missing where a team is implied.** Hasselhoff (code under `scott-wade`, passive throughout), quadrotor landing, tethered, ARGUS. Raftar's "My part was..." is the model. One sentence per page.

4. **Major (performance, robustness; owner, carried). Photographs and resume still live on Wix.** A lapsed URL breaks the one boxed button on Home and most of the visual evidence. Project-page images carry no width/height. Owner: commit `media/` and `resume.pdf`.

5. **Minor, unverified (Major if they loop) (accessibility, performance; not raised in recent cycles). Animated GIFs with no way to pause.** assistive-tricycle lead pair (`...b99313...gif`, `...c27918...gif`) and the aerobraking thumbnail on projects.html (`...c839ad...gif`). I could not load them, so animation and weight are unverified. If they run past five seconds beside text, [WCAG 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide) (Level A) needs pause, stop or hide; [web.dev](https://web.dev/articles/replace-gifs-with-videos) shows a 3.7 MB GIF becoming a 551 KB MP4. Home already uses a still PNG for aerobraking, so Projects is also inconsistent with it. Fix now: use the Home PNG (`fcee06...`) as the Projects thumbnail. Tricycle: add a square "Pause" toggle that swaps in a first-frame canvas, paused by default under reduced motion, and test with a synthetic animated GIF. Owner: commit the two files so they can become video with controls.

6. **Minor (information hierarchy, technical clarity). Hasselhoff shows a schematic and folds away the engineering.** hasselhoff-submarine, all widths. CAD views, motor and battery spec, STM32, SPI, waterproofing and the state machine are all behind "Design and state machine / Show". This reopens a cycle 15 decline ("summary is explicit and text is in the HTML"): the page is the one full hardware build, it is short enough unfolded to scan with subheads, and [NN/g](https://www.nngroup.com/articles/accordions-on-desktop/) advises against accordions when readers need most of the content or when hiding it leaves the page looking thin. Above the fold, the drawing shows four identical thrusters captioned "four thrusters drive the hull", while the hidden text says two give planar control and two ballast control. Fix: unfold (Design before Testing), and caption the drawing "Schematic, layout not to scale. Two thrusters move it in the plane, two control depth." The caption's third "99 seconds" can go. Also settle on one word for the person driving (user, pilot, player all appear).

7. **Minor (content order, readability). Tethered opens with a textbook before the project.** tethered-nanosatellite, phone: about two screens of Kessler syndrome, debris categories (three named, "cars" explained, then "hubcaps" never used) and a rhetorical "Can we use satellites..." before "The design is a 3U-1U CubeSat system". The engineering work (B-dot, solar power, thermal) is last. [Inverted pyramid](https://www.nngroup.com/articles/inverted-pyramid/). Fix, no new facts: lead with the design paragraph, deployment and drawing; then libration, power and heat; then a short "Why debris" of three sentences. Drop the question.

8. **Minor (phone first look). Aerobraking, the "Start here" page, delays its picture and then says it twice.** aerobraking-drl: with 16:9 placeholders the lead image starts at 719 px on a 390x844 screen and 704 px on 360x640, under a three-line title, lede and three full-width fact rows. Its 40-word caption then repeats "The problem" directly below. "To target / 46 orbits" reads backwards. Fix: at 620 px and below, set short facts two across; cut the caption to "An aerobraking maneuver: one insertion burn, then repeated drag passes."; label the fact "Orbits to target" with value "46"; delete "The most important part of a reinforcement learning based solution is the reward formulation" and start with the reward itself.

9. **Minor (content; owner). No programming language or robotics software is named anywhere.** about#skills lists methods, FEA, CAD, STM32 and "TCP/IP tooling"; a search of page text found no Python, C++, MATLAB, ROS or training library. For a control and robotics role that is the first thing a screener looks for, and naming tools is standard advice ([Siemens](https://blogs.sw.siemens.com/academic/engineering-student-resume-tips/)). Owner: list the ones actually used. Designer must not guess.

10. **Minor (copy). Raftar says everything two or three times in 134 words.** raftar-formula-racing: "40+ students" in lede, fact strip and first paragraph; the podium in facts and body; two uncaptioned photos. Fix: lede "My part on IIT Madras's first electric Formula SAE car: suspension and brakes." (from the page's own sentences), keep team size and podium in the facts, cut the repeat in body. Owner: one design decision or number about the suspension or brakes would make this the strongest build page.

11. **Minor (technical credibility; owner, carried).** Aerobraking training time on the network model versus the stated 1 week on 50 cores; positioning system for the CrazyFlie; what "30% less platform instability" measures and how many landings "100%" covers; sysid coefficient values and validation; tricycle "Strength checks" lists the FEA load cases but no outcome; action-set units; red/green-only model plot; source for "98%"; which tether end collects charge.

12. **Minor (accessibility, SEO; owner, carried). Equations and the closing "Comparison of traditional and RL based methods" table exist only as images.** Aerobraking ends on that image with no sentence saying what it shows. Needs the owner's source text; do not transcribe unseen images.

13. **Nit (tablet rhythm). Row 01 metadata stacks four high.** Home at 820 px (index-tablet-dark.png): "01", "Start here", stamp and tags each on a line under the description, while cycle 254 tightened this only at 620 px and below. Let number and "Start here" share a line and put stamp and tags on the next.

14. **Nit (history; follow-on to cycle 254). Forward after Back leaves a dead step.** Equation overlay, 390 px: open, Back (closes), Forward: `history.state` is `{lb:1}` again but nothing opens, so the next Back appears to do nothing. Fix: on `popstate` into an `lb` state with no overlay, call `history.back()` or reopen the image.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates; boxed "Resume (PDF)"; struck "three weeks"; "intern at Seagate" link.
- Fitted equation overlay, Actual size toggle with drag hint, Back to close; failed equation images becoming labelled links; white ground for equations.
- Subheads on long pages; two hand-written cross-links; no repeated question line or "More on" formula.
- Sysid objective-first order; aerobraking result stated in one line; "Search, then land" paragraphs.
- No overflow at 320 px or at a 32px default font in the automated passes.
- Raftar's "My part was..."; Hasselhoff's honest testing limit and name story; hold-to-run stamp; 404 line.

## Verdict
The design is coherent, matte and recognisably authored, and last cycle's overlay and ordering fixes work. What is left for the designer is mostly editing and not decoration: stop folding away the submarine's engineering, put the tether design ahead of the debris lecture, tighten the aerobraking opening and the Raftar repetition, and make sure no GIF loops without a stop. The larger ceiling is unchanged and sits with the owner: video, substance on the snake research and ARGUS, his role on team work, the tools he programs in, and media and a resume that do not depend on Wix.

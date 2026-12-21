# Critique, 2026-12-21 (reviewing cycle 356)

**Cycle 356's three changes are in and I saw no breakage: the duplicate result links are gone, the phone Home no longer ends with a stranded "For the record" block, and Tricycle and Tethered parameters are labelled. What is left is mostly substance. Most findings below need the owner; findings 6, 7 and 11 can be done now.**

Method: full `python3 tools/check.py . agents/shots` ran in the background to completion (exit 0; all check lines OK). I viewed Home (desktop, phone, tablet dark), About (phone stub, desktop fold), Projects (desktop fold), Aerobraking (phone dark, landscape fold), Snake, Quadrotor sysid, ARGUS, Raftar, Tethered, Hasselhoff (fold), 404 (phone dark) and one social card. I did not view every screenshot or the lightbox. Extra renders at 844x390, 320x256, 1366x768 and with JavaScript off. I read the visible text of all 13 pages. Wix images are blocked, so picture content, crops and layout shift with real images are unjudged. Not checked: live site, resume PDF, external links, field Core Web Vitals.

## Sources consulted
- W3C, Understanding 1.4.10 Reflow: https://www.w3.org/WAI/WCAG22/Understanding/reflow (320 px width; suggests un-sticking headers in small viewports. The site passes: header is static at 844x390 and 320x256.)
- W3C WAI, groups of images: https://w3.org/WAI/tutorials/images/groups/ (related images each need their own text alternative saying what they show)
- web.dev, optimize CLS: https://web.dev/articles/optimize-cls (always give images width and height, or reserve space with aspect-ratio)
- Not read: https://nngroup.com/articles/information-scent/ (fetch service rate limit, two tries).

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" drawings, the 99-second stamp, the SpongeBob note. Moved since last cycle: the repeated link list is gone, and the Tricycle and Tethered fact boxes no longer pose parameters as results, which was the weakest habit.
- **Looks good: 7/10.** Warm paper, clear serif hierarchy, consistent ink rules, one hard-shadow button; dark mode holds. Against: Snake and ARGUS are a few lines in wide margins; the phone Home opens with two dense paragraphs.
- **SEO: 7/10.** Distinct titles and descriptions, one h1 per page, canonical, social cards, sitemap, JSON-LD. Against: media and resume on Wix hosts; Snake (84 words) and ARGUS (76) give search little to index; project figures have no width/height.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen; pagers and the no-JS state work. Against: roles unstated, no current status, one contact route.
- **Fun and personality: 7/10.** The 99-second stamp, orbit drawing, SpongeBob note, 404 line. ARGUS, Snake and Sysid are plain.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes.
- Not AI-looking: met at 2/10.
- No new notes.

## Findings, ranked
1. **Major. Most project pages never say what Karthik did.** All viewports. Aerobraking, Quadrotor landing, Hasselhoff, Tricycle and ARGUS have no first-person role; Hasselhoff's code link is another account's repository. A reader cannot tell solo work from team work. Owner: per project, "solo or team of N; my part was X" (Aerobraking, Quadrotor landing, Hasselhoff first).
2. **Major. No current status.** Home and About end at 2025; it is December 2026. Nothing says where he is or what he wants next. Owner: one line (`STATUS` in build/build.py).
3. **Major. Snake, named on Home as the CMU research, is still the thinnest evidence.** Two sentences, a lab link, three pictures with no captions and alt "Snake robots project, image 1 of 3". Raftar's two pictures are the same ("image 1 of 2"). WAI's group-of-images guidance says each needs its own description. Owner: one line per picture, and a result or honest current state for Snake.
4. **Major. Media and resume are still on Wix.** If the old site closes, portrait, figures, equations and Resume break. It also blocks a fix: project figures carry no width/height, so text can jump as they load (web.dev CLS; not measured here). The Aerobraking "Against traditional methods" section is a heading over an image with no stated result. Owner: original files and one sentence with the comparison outcome.
5. **Major. One contact route, and ARGUS has no progress.** "Message me on LinkedIn" (owner's decision, as another route publishes an address). ARGUS is aim plus motive: no role, stage or flight status. Owner facts.
6. **Minor. The Quadrotor headline reads as typical performance, but the page supports only "a successful landing".** Home and Projects stamp "2.5 cm error at 0.38 m/s"; the body says "the drone completed a successful landing in 5.6 s with a position error of 2.5 cm". An earlier cycle kept the speed condition so no average was implied, but the stamp still does not say it was one successful landing. One run, best run and average are very different claims, and a professor will ask. Designer can act now without new facts: stamp "Landed at 0.38 m/s", and in the fact box say "A successful landing: 5.6 s, 2.5 cm error". Owner: trial count, also for the "100%".
7. **Minor. Hasselhoff's title is 89 characters** ("Hasselhoff Submarine: a four-thruster mini submarine with a joystick | Karthik Karumanchi"), against 53 to 71 on other pages. Search results and tabs will likely cut the end, which is where the name is (my expectation, not tested). Shorten the descriptive part, e.g. "Hasselhoff Submarine: four thrusters and a joystick | Karthik Karumanchi".
8. **Minor. Quadrotor sysid ends without saying whether the model was any good.** The page fits four coefficients, then shows the final model as an image. No fit error, validation flight or comparison. Owner: one sentence on how it was checked, or say it was not.
9. **Minor. Aerobraking's burn list has no unit.** "−1.0 ... 1.0" under "thirteen ΔVs" on all viewports. ΔV without m/s (or other) is the first thing a controls reader notices. Owner: the unit; do not guess.
10. **Minor. Tethered and the York internship appear to be the same work and are not linked.** Both mention a pin-puller, a 3U CubeSat, solar power and thermal range. My inference. Owner: confirm, then one line linking to About#experience.
11. **Nit. "Design figures" can read as "pictures of the design"** on Tricycle and Tethered, on a site that also captions drawings. "Design targets" suits Tricycle; "Design" suits Tethered (500 m and 3U + 1U are a configuration, not targets). Taste.

## Good and must not regress
- Lede that names where to start, struck "three weeks", Resume as the one primary button.
- Orbit and tether drawings with honest "not to scale" captions.
- Stamps and START HERE; the 99-second stamp with its hint.
- Hasselhoff's round and design lists, and "not yet been tested in a large body of water".
- About: dated experience, outcome bullets, three-column skills.
- Previous/Next with a plain line about each neighbour.
- Header goes static in short viewports; filters hide without JavaScript; self-hosted preloaded fonts.

## Verdict
The design is coherent, matte and clearly made by a person, and I found no visual breakage in what I viewed. More layout work will return little. What limits the site is content only the owner can give: roles, current status, Snake and ARGUS substance, original media. One short message asking for findings 1 and 2 would be worth more than another design cycle. Meanwhile the designer can tighten the Quadrotor claim (6) and the Hasselhoff title (7).

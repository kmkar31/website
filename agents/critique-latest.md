# Critique, 2026-12-21 (reviewing cycle 357)

**Cycle 357's changes are in and I saw no breakage: the landing stamp reads "Landed at 0.38 m/s" with a lowercase unit, the fact box says it was one successful landing, the Hasselhoff title is shorter, and the two fact boxes say "Design". The biggest gaps are still facts only the owner has. The sharpest one is on the flagship page: the comparison with traditional methods is a picture with no stated outcome.**

Method: full `python3 tools/check.py . agents/shots` ran in the background to completion (exit 0; no FAIL or WARN lines). I viewed Home (desktop light, phone dark, phone and 320px stubs), Projects (desktop stub, large-text phone), About (tablet), Aerobraking (phone), Quadrotor landing (desktop), Quadrotor sysid (phone), Raftar (desktop), Snake (desktop dark), ARGUS (phone), Hasselhoff and Tricycle (desktop fold), Tethered (tablet dark), 404 (phone) and assets/og.png. I did not view every screenshot or the lightbox. I read the text, titles, descriptions, alt text and JSON-LD types of all 13 pages. Wix images are blocked, so picture content, crops and layout shift are unjudged. The 404 screenshot shows fallback fonts because its font paths are root-absolute (`/website/...`) and do not resolve from a local file; this is not a site bug. Not checked: live site, resume PDF, external links, field Core Web Vitals.

## Sources consulted
- W3C WAI, complex images: https://www.w3.org/WAI/tutorials/images/complex (charts and diagrams need a short description plus a long one conveying the essential information)
- NN/g, inverted pyramid: https://www.nngroup.com/articles/inverted-pyramid/ (state the conclusion first; this is the lens for findings 1 and 8)
- Google Search Central, title links: https://developers.google.com/search/docs/appearance/title-link (descriptive, concise, no boilerplate; long titles are truncated to device width. Titles here are 35 to 72 characters and distinct; no finding.)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", ink stamps, "not to scale" drawings, the 99-second stamp, the SpongeBob note. Moved since last cycle: the landing claim got more exact, which is the opposite of a template habit.
- **Looks good: 7/10.** Warm paper, clear serif hierarchy, consistent ink rules, one hard-shadow button; dark mode holds, and the Tethered drawing inverts cleanly. Against: Snake, ARGUS and Raftar are a few lines in wide margins; the phone Home opens with two dense paragraphs.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, social card, sitemap, robots.txt, JSON-LD (ProfilePage, Person, CreativeWork, breadcrumbs). Against: media and resume on Wix hosts; Snake and ARGUS give search very little to index; project images have no width/height.
- **UX: 7/10.** Name, degree, Resume and LinkedIn are on the first phone screen; pagers work. Against: roles unstated, no current status, one contact route.
- **Fun and personality: 7/10.** The 99-second stamp, orbit drawing, SpongeBob note, 404 line. ARGUS, Snake, Raftar and Sysid are plain.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes. No drift to gloss seen.
- Not AI-looking: met at 2/10.
- No new notes.

## Findings, ranked
1. **Major. The flagship page never says how the agent compares with anything.** aerobraking-drl.html, all viewports. The intro states the aim as "aerobrake faster and on less fuel". The last section, "Against traditional methods", is a heading, an image and the caption "Comparison of traditional and RL based methods." Its alt is "Methods comparison, full image". So "46 orbits" has no yardstick in text, a screen reader user or a blocked image gets nothing, and search indexes nothing. WAI asks complex images to carry their essential information in text. A reader on the page marked "Start here" wants the verdict. Owner: one or two sentences (fuel and time against the baseline, or "the agent did not beat it"). Do not guess from the image. The two training charts have the same weakness in their alt text, though the return level is stated in prose.
2. **Major. Most project pages do not say what Karthik did.** Aerobraking, Quadrotor landing, Hasselhoff, Tricycle, ARGUS. No first-person role; Aerobraking says "a neural-network-based system model was trained" without saying by whom, right after citing another team's work. Owner: per project, "solo or team of N; my part was X" (Aerobraking first).
3. **Major. No current status.** Home and About end at 2025; it is December 2026. Nothing says where he is or what he wants next. Owner: one line (`STATUS` in build/build.py).
4. **Major. Snake, named on Home as the CMU research, is the thinnest evidence.** Lede, one sentence, a lab link, three pictures with no captions and alt "Snake robots project, image 1 of 3". Raftar's two pictures are the same. Owner: one line per picture, and a result or honest current state.
5. **Major. Media and resume are still on Wix.** If the old site closes, the portrait, figures, equations and Resume break. It also blocks width/height on project images. Owner: original files.
6. **Major. One contact route, and ARGUS shows no progress.** "Message me on LinkedIn" is the only way to reach him. ARGUS is an aim and a motive: no role, stage or flight status. Owner's decision and owner facts.
7. **Minor. Sysid's equations and final result exist only as pictures.** quadrotor-sysid.html. Alt text is just a name ("Translational dynamics", "Resultant system model"), and the page ends on the image with no word on fit quality. The reward equations on Aerobraking do better, with alt that says what they compute. Owner: the equations as text or LaTeX, and how the model was checked. The designer should not transcribe from memory or theory.
8. **Minor. Raftar puts the team description after the pictures.** raftar-formula-racing.html. The page reads: result, "My part", two large uncaptioned pictures, then what the team is. A visitor who does not know Formula SAE gets the context last (inverted pyramid). Designer can act now: move "The team of 40+ students..." above "My part", or join them into one paragraph ahead of the pictures.
9. **Nit. Snake's lede drops the subject.** "Implemented compliant, gait-based controllers..." while Home says "I implemented..." and About confirms it. Designer can act now: add "I". This also helps finding 2 on the one page where the role is already established. Do not add "I" to other pages without the owner's confirmation.
10. **Nit, taste (optional, fun).** The Quadrotor top-view drawing is static, while the page's point is two phases, search then land. A press-to-step between the two, labelled with the existing words, would give a second project the tactile quality of the 99-second stamp. No invented path data, no autoplay, and the current drawing stays as the no-JS state. Skip it if it cannot be done plainly.

## Good and must not regress
- Lede that names where to start, struck "three weeks", Resume as the one primary button.
- "Landed at 0.38 m/s" and "A successful landing: 5.6 s, 2.5 cm error".
- Orbit and tether drawings with honest "not to scale" captions.
- Stamps and START HERE; the 99-second stamp with its hint.
- Hasselhoff's round and design lists, and "not yet been tested in a large body of water".
- About: dated experience, outcome bullets, three-column skills.
- Previous/Next with a plain line about each neighbour.
- Large-text and 320px layouts that reflow; filters that hide without JavaScript (per check.py).

## Verdict
The design is coherent, matte and clearly made by a person, and I found no visual regression in what I viewed. Further layout work will return little. The limit is content: the comparison outcome, roles, current status, Snake and ARGUS substance, original media. One short message to the owner asking for findings 1 to 3 would be worth more than another design cycle. Meanwhile the designer can take findings 8 and 9.

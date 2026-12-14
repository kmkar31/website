# Critique, 2026-12-14 (reviewing cycle 315)

**Cycle 315's fixes hold. The biggest gaps are facts and files only the owner has. The designer can still do two things without him: drop or shrink the borrowed pictures, and give the aerobraking error a scale.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0, no failing lines; it takes over 9 minutes, so run it in the background). I looked at a sample of screenshots at phone, tablet and desktop sizes, some dark (not every page in every combination). Wix media is blocked here, so pictures are grey stand-ins. I read titles, descriptions, headings, alt text, image attributes, robots.txt and the sitemap count from the repo. Not checked: real photos and GIFs, the resume PDF, external links, print, screen readers. **The live site was not checked:** my request to fetch it needed an approval that was not answered. No site files edited.

## Sources consulted
- Google Search Central, image SEO: https://developers.google.com/search/docs/appearance/google-images
- web.dev, Optimize Cumulative Layout Shift: https://web.dev/articles/optimize-cls
- W3C WAI, Images of text (maths as images): https://w3.org/WAI/tutorials/images/textual/
- IEEE Author Center, reusing IEEE material: https://journals.ieeeauthorcenter.ieee.org/choose-a-publishing-agreement/avoid-infringement-upon-ieee-copyright/

NN/g's portfolio article (https://nngroup.com/articles/ux-design-portfolios/) could not be read (fetch service rate limit, two tries), so nothing here rests on it.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the 99-second stamp, the 404 line about landing on the target. What keeps it off 0 is taste: a long run of same-shaped project rows.
- **Looks good: 7/10** (unchanged). Consistent paper tones, rules and serif pairing in both themes; Home has a clear order; About's dates now sit beside their titles. Against: thin pages end in a lot of bare paper around one or two pictures (Raftar, ARGUS), and real photo quality and cropping are unjudged.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, 12 sitemap URLs, social cards and JSON-LD. Against: images on a third-party host under hash names, "image 1 of 3" alt text, no dimensions on project figures, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, resume and two results are near the top on a phone; pagers and breadcrumbs avoid dead ends. Against: no current status, no video, thin pages behind three list rows.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch. A clip of the submarine or quadrotor would be the most memorable addition, and it would carry information.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, warm paper in light and dark, subtle grain, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's line under the name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working or looking. The slot already exists: `STATUS = ""` at `build/build.py` line 359. One sentence from Karthik closes this.

2. **Major (carried, owner). No video of anything that moves.** Quadrotor landing, snake robots and the submarine are still photos only; the only animations are the two tricycle GIFs. The LOG baseline says the original project pages had videos that were never carried over. Need files or links; use a poster image and click to play.

3. **Major (carried, owner). No programming language or software stack.** Home's "Toolbox" and About's "Skills & tools" list methods, hardware and two CAD/FEA tools, but no language or robotics framework. Do not guess; ask for the list.

4. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. The Hasselhoff code is under another account (`scott-wade`), which sharpens the question.

5. **Major (carried, owner). The lead project ends without its payoff.** "Against traditional methods" is one image and a one-line caption with no numbers in text. The page gives Falcone's training time (1 week, 50 cores) to motivate the neural-network stand-in but never says how long his own training took.

6. **Major (carried, owner). Thin pages behind list rows.** ARGUS is three sentences. Snake, the research Home names first, has no method, hardware or outcome. Raftar (row 03, with a stamp) says nothing about the suspension or brakes beyond naming them.

7. **Major (carried, owner files). Resume and media are on Wix.**
   - Where: main button, footer and header on every page; every photo and the portrait.
   - Why: the job application path depends on a third-party host. The resume URL's filename is a hash, so a saved copy may be unidentifiable in a recruiter's downloads (the served filename could not be checked here). Project figures have no `width`/`height`, which web.dev names as a common cause of layout shift. Google says filenames give light clues about an image and recommends short descriptive ones.
   - Fix: commit `Karthik-Karumanchi-Resume.pdf` and the originals under descriptive names, then add dimensions.

8. **Minor (designer can act). Borrowed pictures get the same billing as his own work.**
   - Where: Tethered, desktop and phone. The CubeSatShop board photo and the IEEE Spectrum debris picture are both shown at full figure width, and the page ends on them. The debris picture comes after "Libration, power and heat", far from the debris paragraph that opens the body.
   - Why: a skimmer can take a shop's board for his hardware until reading the small caption. Google advises placing images near relevant text. IEEE's guidance for its journals says citing is not the same as permission (whether this particular picture is IEEE's is unverified).
   - Earlier cycles left this as the owner's "reuse rights" question. That is right for keeping them, but removing or shrinking needs no permission and no new fact.
   - Fix: delete the debris picture (the linked article already makes the point). Remove the board photo too, or set it `.narrow` directly under the magnetorquer sentence with its credit.

9. **Minor (designer; partly new). The aerobraking "8.4 km" has no scale.**
   - Where: facts strip near the top of Aerobraking, "Error at episode end, in training: 8.4 km".
   - Why: it is one of three headline facts, and it is an error with nothing to compare it to. A reader cannot tell if it is good.
   - Fix: put the target beside it, for example "8.4 km, target apoapsis 4906 km" (both numbers are on the page). Confirm from the source text that the error is measured against that target before wording it as "from".

10. **Minor (carried, owner). Pictures carry meaning with no text.** Snake and Raftar photos have placeholder alt text ("image 1 of 3") and no captions; the reward and model equations are images only. W3C says images of maths should be exceptional and prefers MathML. Needs the equation source.

11. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error; Tricycle text says "fatigue" where the caption says "static"; burn values have no unit.

12. **Nit (designer; taste). On phones GPA is at the very bottom.** At 390px "For the record" sits below all nine project rows; on tablet and desktop it is above or beside them. For a professor or a graduate-programme reader, 4.0/4.0 is a 30-second fact. Option: a short GPA mention in the mono line under the name on narrow screens only. Skip it if it pushes the Resume button off a short phone.

13. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

## Good, must not regress
- About: each date beside its title and employer; portrait beside the text from 621px and centred on phones; section rules on the container edges.
- Snake: "The hard part is ..." directly under the summary; pager line "Compliant gaits on modular snake robots".
- Home's first screen: name, two specific paragraphs, one filled Resume button, two result links on phones.
- DM Serif and Source Serif served from the repo; matte dark theme; running text about 60 to 64 characters a line on desktop.
- Home and Projects thumbnail rows; breadcrumbs and pagers; Pause buttons on the GIFs.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Stamps only on the three outcome rows; the Hasselhoff stamp and ruled tables; quadrotor and aerobraking drawings.

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; all four quality axes are at 7. Findings 8, 9 and 12 are small and will not move a score, so further layout cycles have little to give. The next real gain needs the owner, and it is worth asking him directly, in this order: one line on current status; the languages and tools he uses; any video of the quadrotor, snake robot or submarine; his role and year on each project; the aerobraking comparison figures and training time; then the resume and image files.

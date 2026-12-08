# Critique, 2026-12-08 (cycle 282, reviewing cycle 281)

Method: `tools/check.py` ran to completion (rc=0, no failing lines). Screenshots viewed are a sample:
- Home: phone light, tablet light, desktop light.
- Phone: About, Snake, ARGUS, Hasselhoff, Tethered, Quadrotor landing, Tricycle, 404 (light); Aerobraking, Raftar, Sysid, Projects (dark).
- Extra renders: Sysid desktop dark, Home at 844x390, Projects at 320px with the Space filter (the filter survives Back), Hasselhoff without JS, Aerobraking in print, the Home Seagate link at 390 and 1366px.

Web fonts and Wix photos do not load here, so type pairing, photo quality and exact line breaks on the live site are not verified. Live site not fetched.

## Sources consulted
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page (About qualifies and has `mainEntity`, `name`, `sameAs`, `image`; the build already keeps `dateModified` from moving on unchanged pages. No finding.)
- W3C WAI, complex images: https://www.w3.org/WAI/tutorials/images/complex (charts need a short name and a text version of what they show; findings 3 and 8)
- web.dev, Optimize CLS: https://web.dev/articles/optimize-cls (set image width and height or reserve the ratio; finding 5)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat band or card trio. The struck "three weeks", ruled ledgers, ink stamps and drawn plates belong to this content. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes and a clear reading order. Against: Snake, ARGUS and Raftar read as stubs; row 01 is squeezed on tablet (7).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, canonical and social tags, JSON-LD, sitemap with honest dates. Against: generic alt text, equations as images, hotlinked media.
- **UX: 7/10** (unchanged). Name, field and Resume come first on a 390px phone; previous/next and filters work. Against: no current status; LinkedIn is the only contact; the lead page's ending is misfiled (4).
- **Fun and personality: 7/10** (unchanged). The stamp clock, SpongeBob aside, "not to scale" drawings and the now-linked 404 line are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 281 fixes
Holding: the Seagate link now lands with "Experience" clear of the header (top 80px, header 57/61px); the adapter sentence is its own paragraph; tablet row 01 labels sit in the right column; the landing drawing has even margins; new-tab warnings are in the footer markup; About says "three weeks"; the 404 link is there. One side effect: finding 7.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest study date is 2025 and it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. Aerobraking's Method is all passive ("a model was trained"), and the Hasselhoff code link is on another person's account. A professor cannot tell what to credit.
3. **Major (carried, owner). The lead project states an aim and never answers it in text.** Aerobraking, all widths. The aim is "faster and on less fuel", but no fuel or duration figure is typed against any baseline. The comparison exists only as one picture with alt "Methods comparison, full image", so it is lost to screen readers, search and anyone for whom Wix fails (W3C asks for a text version of a complex image). The "A faster stand-in" section likewise quotes the paper's 1 week on 50 cores and never says how long training took with the stand-in, so its point is unproven. Needs the numbers from the owner. Do not read them off pictures or estimate.
4. **Minor, fix first. The lead page files its outcome under "Training".** Aerobraking, all widths, `build/build.py`. The order is Result, then an h3 "Training" inside Result holding the training paragraph, the two training curves, the action-use chart and finally "Comparison of traditional and RL based methods". So the payoff against the stated aim is the last picture of a training subsection, and a reader skimming headings never learns there is a comparison. The page also just stops on it. Fix with no new claims: move the "Training" subsection (paragraph and two curves) up to the end of Method, and leave under Result: the pull quote, drawing, simulator replay, action-use chart, then the comparison under a plain h3 such as "Against traditional methods". Check that the facts strip and "terminal reward" cross-reference still read correctly.
5. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS and Snake have only a few sentences of body. Every photo and the Resume link depend on Wix, and images have no reserved size (web.dev: set width and height). Needed: `resume.pdf` and photos in the repo (which also settles image sizes), a few specific sentences per thin page, yes or no on email.
6. **Minor (carried, owner). Headline results lack their conditions.** "2.5 cm error at 0.38 m/s" is stamped on Home, while the page gives 100% success only below 0.25 m/s and describes "a successful landing" at 0.38: how many landings is it? Also: whether the tether damping was simulated; units on the thirteen ΔV actions; whether the tricycle was built and what the FEA found; how well the fitted quadrotor model matches flight data.
7. **Minor. Tablet row 01 is now three narrow columns.** Home and Projects, 760 to 860px. At 820px the title wraps to three lines and the summary to six short ones, while the drawing is about 150px wide with its caption broken into three lines ("Orbits shrinking / around Mars · not / to scale") and blank paper under it. The row meant to lead is the most cramped on the page. Fix: use the 621 to 759px arrangement (labels right, drawing under the summary) up to 860px, or hide the drawing in that band. Keep the labels in the right column.
8. **Minor (carried, owner). Generic alt text** ("image 1 of 3", "ARGUS Mission project image") on Snake, Raftar and ARGUS. Needs one line per picture.
9. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.
10. **Nit (carried, owner). Tricycle load cases disagree:** text says "fatigue, 3g bump and 2g torsional", the figure caption says "static, ...". Ask; do not pick one.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links on phone, two-line GPA.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Numbers bound to units, unbroken year ranges, curly quotes, printed addresses.
- Seagate landing, project filters in the URL, drawings and image-failure links.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line and link.
- Titles, canonical and social tags, JSON-LD, sitemap dates.

## Verdict
The site is matte, coherent and reads as authored; all four axes hold at 7 and nothing is broken in function. Only two items are the designer's to do this cycle: reorder the end of the aerobraking page (4) and give tablet row 01 room (7). Do not invent work beyond that. What would raise the scores is still with the owner: current status, his part on each project, the aerobraking comparison in numbers, and his own copies of the media and resume.

# Critique, 2026-12-08 (cycle 281, reviewing cycle 280)

Method: `tools/check.py . agents/shots` ran to completion (rc=0, no failing lines). Screenshots viewed (a sample, not every page in every theme and width):
- Home: phone light, tablet light, desktop dark, 320px first screen. Projects: phone dark. About: desktop light, phone (placeholder images). 404: tablet dark.
- Project pages: Quadrotor landing tablet dark, Aerobraking phone dark, Tethered desktop light, Hasselhoff phone light, Sysid phone light, Raftar desktop dark, Tricycle tablet light; ARGUS desktop, Snake and Tricycle phone with placeholder images.
- Social cards: Home, Sysid.

Extra scripts: Shift+Tab through every page under the sticky header at six size/font combinations; the Home "intern at Seagate" link at 390 and 1366px; the two project drawings at 320px; print rendering of About. Web fonts and Wix photos do not load here, so type pairing, photo quality and exact line breaks on the live site are not verified. Live site not fetched.

## Sources consulted (read this cycle)
- W3C, Understanding Focus Not Obscured (SC 2.4.11): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (site passes: no focused control was fully hidden, apart from the skip link, which draws above the header)
- web.dev, font best practices: https://web.dev/articles/font-best-practices (both preconnects and `display=swap` are in place; no finding)
- NN/g, UX design portfolios: https://nngroup.com/articles/ux-design-portfolios/ (state your role, say whether it worked, keep it scannable; findings 2, 3 and 5. Written for UX designers, applied here by analogy)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", ruled ledgers, ink stamps and drawn plates are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes with a clear reading order. Against: Snake, ARGUS and Raftar read as stubs; a sliced heading (6); row 01 falls apart on tablet (7); a cramped drawing (9).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, canonical and social tags, JSON-LD, sitemap. Against: generic alt text, equations as images, hotlinked media.
- **UX: 7/10** (unchanged). Name, field and Resume come first on common phones; previous/next works; keyboard focus stays visible. Against: no current status; LinkedIn is the only contact; the Seagate link lands badly (6).
- **Fun and personality: 7/10** (unchanged). The 99-second stamp clock, the SpongeBob aside, "not to scale" drawings and the 404 line are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 280 fixes
Holding: year ranges stay whole at 320px; About prints with both addresses; the Sysid card is now full and balanced; the "Training" paragraph reads in three clean sentences; About says "IIT Madras's first electric Formula SAE car". No regression found.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest study date is 2025 and it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. The Hasselhoff code link goes to another person's account, which sharpens the question. NN/g lists role and collaboration as basic case-study content.
3. **Major (owner). The lead project states an aim and never answers it in text.** Aerobraking, all widths. "The problem" says the aim is to aerobrake "faster and on less fuel". The text gives 46 orbits, 8.4 km and a preference for near-zero burns, but no fuel or duration against any baseline. The comparison exists only as a picture ("Comparison of traditional and RL based methods"), so it is lost when Wix fails and is invisible to search. This is the row marked "Start here". Needs the figures from that comparison, typed, from the owner. Do not read them off or estimate them.
4. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS and Snake have only a few sentences of body. Every photo and the Resume link depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
5. **Minor. The Tricycle page puts the adapter's job under "Strength checks".** All widths. One paragraph runs FEA load cases, then CAD assembly and drawings, then "The rear sprocket adapter does three jobs... and works as a flywheel", and only then the frame pictures. The adapter sentence sits three figures away from the adapter pictures, and its "flywheel" comes just after the "Seat and flywheel" section has ended. Fix in `build/build.py` (no new words needed): move the adapter sentence to sit directly above the two adapter figures. Separately, ask the owner: the text lists "fatigue, 3g bump and 2g torsional" while the caption under the frame pictures says "static, 3g bump and 2g torsional". A careful reader will see the mismatch. Do not pick one by guessing.
6. **Minor, fix first. The Home link "intern at Seagate" lands with the section heading sliced in half.** About#seagate. At 390px the sticky header's bottom is at 57px and the "Experience" h2 spans 22px to 67px, so only the lower edge of the letters shows under the double rule. At 1366px a stray descender shows in the same place. It looks like a rendering bug, on the link attached to his strongest number. Fix: give `#seagate` its own `scroll-margin-top` so the whole "Experience" heading clears the header (measure at phone and desktop; `html` already has `scroll-padding-top:80px`, so only the difference is needed), or point the link at `#experience`, since Seagate is its first entry.
7. **Minor. Row 01's labels break the right-hand column on tablet.** Home, 820px. Rows 02 to 09 stack number, stamp and tags in one column. Row 01 instead drops them under its blurb, with "01 START HERE" on one line and the stamp plus "Space / Controls" on the next, so the row meant to lead looks like a layout slip. Fix: at tablet widths keep row 01's labels in the same right column and shrink or drop its thumbnail column to make room, or set all four labels on one baseline under the blurb.
8. **Minor (carried, owner). Results lack their conditions or outcome.** Number of landings behind "100%" and "2.5 cm"; whether the tether damping was simulated; whether the tricycle was built and what the FEA found; how well the fitted quadrotor model matches flight data (Sysid ends on an equation picture with no check).
9. **Minor. The landing drawing is crammed against its top edge.** Quadrotor landing, 320px and tablet. "CrazyFlie start (random)" all but touches the border while a clear band is left under the circle. Fix: shift the SVG viewBox or its contents down so top and bottom margins match.
10. **Minor (carried, owner). Generic alt text** ("image 1 of 3", "Methods comparison, full image") on Snake, Raftar, ARGUS and Aerobraking. Needs one line per picture.
11. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.
12. **Nit. New-tab warnings are inconsistent.** About's "LinkedIn" link tells screen readers "(opens in a new tab)"; the identical link on Home, the header icons and the footer links do not, and all open a new tab. Add the hidden text (or `aria-label` suffix) from one helper, or stop forcing new tabs on text links.
13. **Nit (taste). The same number is set two ways.** Home says "three weeks", About says "3 weeks", both struck through. Use one.
14. **Nit (taste, optional). The 404 joke could pay off.** "This page failed to land on the target" refers to the submarine game, but only people who already read it know. Make "land on the target" a link to the Hasselhoff page. No new facts or motion.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links on phone, two-line GPA.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Numbers bound to units, unbroken year ranges, curly quotes, printed addresses.
- Sysid social card strip; drawings and image-failure links.
- Warm dark palette, hard shadows, double-rule header and footer; keyboard focus clear of the sticky header.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line.
- Titles, canonical and social tags, JSON-LD, sitemap.

## Verdict
The site is coherent, matte and reads as authored, and all four axes hold at 7. Nothing is broken in function. The designer has a short, concrete list this cycle: 6 first (a visible slice on a Home link), then 5, 7, 9 and the nits. What would raise the scores is still with the owner: current status, his part on each project, the aerobraking comparison in numbers, and his own copies of the media and resume.

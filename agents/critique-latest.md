# Critique, 2026-12-08 (cycle 279, reviewing cycle 278)

Method: `tools/check.py . agents/shots` ran to completion; no check line reports a failure. Screenshots viewed:
- Home: phone light and dark, tablet dark, desktop light. Projects: phone light, desktop dark. About: phone dark, tablet light. 404: tablet.
- All nine project pages on phone (mixed themes). Aerobraking desktop light, Sysid desktop dark, Hasselhoff desktop dark, ARGUS desktop light, Tricycle tablet dark, Tethered tablet light.
- Placeholder-image renders: Home, Snake, About desktop; Home, Snake, ARGUS, Raftar, Hasselhoff phone; three 320px first screens; Home at 32px default font.
- All social cards.

Extra scripts: number/unit line breaks at 320, 360, 390, 820 and 1366px; Resume position on short screens; layout shift with delayed placeholder images. Not every page was viewed in every theme and width. Web fonts and Wix photos do not load here, so type pairing, photo quality and exact line breaks on the live site are not verified. Live site not fetched.

## Sources consulted (fetched this cycle)
- NN/g, UX design portfolios: https://nngroup.com/articles/ux-design-portfolios/ (role, constraints, scannability; findings 2 and 5)
- W3C, Focus Not Obscured: https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured (stored copy; `scroll-padding-top` is set against the sticky header; no finding raised)
- Chrome for Developers, LCP request discovery: https://developer.chrome.com/docs/performance/insights/lcp-discovery (stored copy; project lead images are in the HTML, not lazy, with `fetchpriority="high"`; no defect)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. Struck "three weeks", ruled ledgers, ink stamps and hand-drawn plates are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes with a clear order of reading. Against: numbers split from units (finding 4), the lopsided aerobraking facts strip (6), and Snake, ARGUS and Raftar read as stubs.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonical and social tags, per-project cards, JSON-LD, sitemap. Against: generic alt text, equations as images, hotlinked media.
- **UX: 7/10** (unchanged). At 360x640 and 390x664 the first screen has name, field and Resume. Previous/next works. Against: no current status; LinkedIn is the only contact.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp clock, SpongeBob aside, "not to scale" drawings and the 404 line are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and warm near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 278 fixes
York is said once, the GPA row breaks cleanly, and the Tricycle and Raftar sentences read well. One flaw remains in the new Quadrotor fact: at 390px it renders "under 0.25 / m/s" (finding 4).

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest study date is 2025 and it is December 2026. A recruiter cannot tell whether he is available. One line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. NN/g reports that hiring managers want "your role, any constraints, project timeline". The Hasselhoff code link goes to another person's account, which sharpens the question.
3. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS and Snake have one to three sentences of body. Every photo and the Resume link depend on Wix. Image sizes are also unreserved: with delayed placeholders on a 390px screen, Hasselhoff shifted 0.08 (16:9 images) to 0.38 (3:4 images). The real figure depends on shapes I cannot see. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
4. **Minor. Numbers break away from their units.** Measured with fallback fonts; live breaks will differ, but nothing prevents them:
   - Quadrotor: "0.25 / m/s" in the facts strip and "0.8 / m" (390px); "0.38 / m/s" (820, 1366px).
   - Aerobraking: the headline result reads "**46 /** **orbits**" (820, 1366px); also "1 / km" and "200,000 / steps" (820, 1366px), "4906 / km" (360px), "10038 / km" and "512 / steps" (390px), "85 / km" (320px).
   - Hasselhoff "99 / seconds" (320px); About "15 / minutes" (360px).
   
   A split figure slows exactly the reader who is skimming for results. Fix once in `build/build.py`: join number and unit with a non-breaking space in body, facts and callouts (a post-process on text nodes only, not on URLs, attributes or SVG). A check in `tools/check.py` would stop it returning.
5. **Minor (carried, owner). Headline results lack their conditions.** Number of landings behind "100%" and "2.5 cm"; what 46 orbits is compared with; whether the tether damping was simulated; whether the tricycle was built.
6. **Minor. The aerobraking facts strip is lopsided on desktop.** At 1366px "46" sits alone on the first line with a large blank to its right, and the other two facts wrap below it. Snake and Tricycle fit three facts on one line. The cause is the long first label. Fix: "Simulated orbits to target" (it keeps the honest word "simulated", and the summary above already says physics simulator), then confirm all three sit on one row at 780px and 1366px, or give the strip a deliberate 1 + 2 grid.
7. **Minor. Straight and curly quotes are mixed.** The body copy is set with curly marks, but these use typewriter ones: "Madras's" and "Hasselhoff's" (Home and Projects rows), "CMU's" (Snake summary), "Madras's" (Raftar summary), "\"vehicle\"" (Hasselhoff, beside a curly “lands” on the same page), "\"daughter\"" and "\"mother\"" (Tethered), "P's" (Sysid caption). It is visible at DM Serif sizes and works against the print direction the owner asked for. Fix the strings in `build/build.py`, including those that feed the social cards.
8. **Minor (carried, owner). Generic alt text** ("image 1 of 3") on Snake, Raftar and ARGUS. Needs one line per photo.
9. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.
10. **Nit. Failed equation links run together on desktop.** Aerobraking, 1366px, images blocked: the two reward links stack as one four-line underlined block with no gap, while phones separate them. Give consecutive fallback links the phone spacing.
11. **Nit. Social cards with long titles are tight.** `og-quadrotor-landing.png` and `og-aerobraking-drl.png`: the descenders of the second title line nearly touch the drawing frame, much closer than the space above the title. Add 16 to 20px above the plate, or reduce its height, in `tools/make_og.py`, and bump the card version.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links, ledger after projects on phone, two-line GPA.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Drawings, image-failure fallbacks and links.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line.
- Titles, canonical and social tags, JSON-LD, sitemap; eager, high-priority lead images.

## Verdict
The site is coherent, matte and reads as authored, and all four axes hold at 7. Nothing is broken. The designer can take 4, 6, 7, 10 and 11; they are small typesetting fixes, with 4 the one worth doing properly because it hits the headline numbers. What would raise the scores is still with the owner: current status, his part on each project, how the results were measured, and his own copies of the media and resume.

# Critique, 2026-12-08 (cycle 280, reviewing cycle 279)

Method: `tools/check.py . agents/shots` ran to completion (rc=0, no failing lines). Screenshots viewed (a sample, not every page in every theme and width):
- Home: phone light, desktop light, 320px first screen. Projects: tablet dark. About: phone dark. 404: phone light.
- Project pages: Aerobraking desktop light, Quadrotor landing phone dark, Hasselhoff tablet light, Sysid desktop dark, Raftar phone light, Tethered phone dark, Tricycle phone light; Snake phone and ARGUS desktop with placeholder images.
- Two social cards (Sysid, Quadrotor landing).

Extra scripts: WCAG text-spacing overrides on every page at 320, 390 and 1366px (no horizontal scroll or clipped text found); date-range line breaks at eight widths; print rendering of Aerobraking and About. Web fonts and Wix photos do not load here, so type pairing, photo quality and exact line breaks on the live site are not verified. Live site not fetched.

## Sources consulted (read this cycle)
- W3C, Understanding Text Spacing (SC 1.4.12): https://www.w3.org/WAI/WCAG22/Understanding/text-spacing (stored copy; site passes the test above, no finding)
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page (stored copy; About has `mainEntity.name`, `image`, `sameAs`, `dateModified`; no finding)
- NN/g, text scanning patterns: https://nngroup.com/articles/text-scanning-patterns-eyetracking/ (avoid walls of text; finding 7)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", ruled ledgers, ink stamps and drawn plates are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). One matte system in both themes with a clear reading order; the aerobraking facts now sit on one row. Against: Snake, ARGUS and Raftar read as stubs; a split date range (4); an empty social card (6).
- **SEO: 7/10** (unchanged). Unique titles and descriptions, one h1 per page, canonical and social tags, JSON-LD, sitemap. Against: generic alt text, equations as images, hotlinked media. The `robots.txt` under `/website/` is not at the host root, so the owner still needs to submit the sitemap in Search Console.
- **UX: 7/10** (unchanged). Name, field and Resume come first on common phones; previous/next works. Against: no current status; LinkedIn is the only contact.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp clock, the SpongeBob aside, "not to scale" drawings and the 404 line are earned.

## Owner critique items (user-critique.md)
- Retro, matte: met. Warm paper and near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Cycle 279 fixes
Holding: the typeset pass is clean, the aerobraking facts are one row at 1366px, the failed equation links are separated, and the long-title social card has room above its plate. No regression found.

## Findings, ranked
1. **Major (carried, owner). Nothing says what Karthik is doing now or what he wants.** Home and About, all widths. The newest study date is 2025 and it is December 2026. A recruiter cannot tell whether he is available. Needs one line from the owner; do not guess.
2. **Major (carried, owner). Most project pages do not say who did what.** ARGUS, Hasselhoff, Tethered and Tricycle give no role or team size; Aerobraking and Quadrotor landing never say solo or team. The Hasselhoff code link goes to another person's account, which sharpens the question.
3. **Major (carried, owner). Thin pages, hotlinked media and resume, no email.** ARGUS and Snake have only a few sentences of body. Every photo and the Resume link depend on Wix. Needed: `resume.pdf` and photos in the repo, a few specific sentences per thin page, yes or no on email.
4. **Minor. Date ranges break across lines.** Home at 320px, first screen: the degree line ends "2023–" and "2025" drops to its own line. About at 344px: "(2023 – 2025)" splits. Measured with fallback fonts. The two pages also set ranges differently: Home, Snake and Raftar use a closed dash ("2023–2025"), About uses a spaced one in both the prose and the timeline. Fix in `build/build.py`: one style for year ranges (closed is usual), kept unbreakable (extend `bind_units()` or wrap in a nowrap span), and add the case to the typeset pass. Month ranges such as "May – Aug 2024" can stay spaced.
5. **Minor. A printed or saved-to-PDF page gives no way to reach him.** About and project pages, print. The footer says "To get in touch, message me on LinkedIn." followed by the words "LinkedIn", "GitHub", "Resume (PDF)", with no address on paper. Professors and recruiters do print or file these. Fix in the `@media print` block: show the LinkedIn and GitHub addresses already in the repo (for example `.footer-links a::after{content:" " attr(href)}` for the two short ones, not the long Wix resume URL). Also hide the "← All projects" breadcrumb, which means nothing on paper.
6. **Minor. The Sysid social card looks unfinished.** `assets/og-quadrotor-sysid.png`: title, rule and summary stop near 390px of 630, leaving the lower third blank, while the other cards viewed carry a drawing plate. The designer already flagged this. Fix in `tools/make_og.py` without new facts: for cards with no facts or drawing, centre the block and set the summary larger, or set the four coefficient symbols already on the page (C_t, C_roll, C_pitch, C_yaw) in a ruled strip with "hover" and "rotation" under them. Bump `OG_V`.
7. **Minor. The aerobraking "Training" paragraph opens with a very long sentence.** All widths. About 50 words, with a parenthesis defining "step" between the verb phrase and the result, so the 8.4 km figure arrives last. It then states "+5" twice. NN/g advises against walls of text. Suggested, same facts: "The agent trained for 1.1 million steps, in batches of 512. One step is a burn at apoapsis, a drag pass and the return to the new apoapsis. The average episodic return levels off around +5 after 200,000 steps, and the trained agent's terminal error was 8.4 km."
8. **Minor (carried, owner). Headline results lack their conditions.** Number of landings behind "100%" and "2.5 cm"; what 46 orbits is compared with; whether the tether damping was simulated; whether the tricycle was built.
9. **Minor (carried, owner). Generic alt text** ("image 1 of 3", "Methods comparison, full image") on Snake, Raftar, ARGUS and Aerobraking. Needs one line per picture.
10. **Minor (carried, owner). Equations exist only as images** on Sysid and Aerobraking. Needs the source equations.
11. **Nit (taste). "our institution's first electric racecar"** on About reads like a brochure. Home and Raftar already say it plainly: "IIT Madras's first electric Formula SAE car". Reuse that.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, two direct result links, two-line GPA.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Numbers bound to their units; curly quotes; one-row aerobraking facts.
- Drawings, image-failure fallbacks and links; layout holds under text-spacing overrides.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock, SpongeBob aside, the 404 line.
- Titles, canonical and social tags, JSON-LD, sitemap.

## Verdict
The site is coherent, matte and reads as authored, and all four axes hold at 7. Nothing is broken. What the designer can do this cycle is small: 4, 5, 6, 7 and 11, with 4 the most visible because it sits on Home's first screen on a narrow phone. What would raise the scores is still with the owner: current status, his part on each project, how the results were measured, and his own copies of the media and resume.

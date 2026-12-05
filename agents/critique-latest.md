# Critique, 2026-12-05 (cycle 259)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; "images not loaded" notes are the sandbox) and viewed a selection of screenshots: Home (phone light and fold, tablet dark, desktop, landscape phone), Projects (phone stub, desktop dark, 32px font phone, Build filter, no-JS), every project page except Hasselhoff and snake in at least one stub or blocked-image render and those two as stubs, ARGUS tablet, About phone and desktop, 404 phone dark, three social cards. Probes: Projects filter, hold-to-run stamp, headings, drawing close-ups at 320, word counts, titles and descriptions, image markup. Web fonts and Wix images are blocked, so type is judged in fallback fonts; photo quality, crops, GIFs and equation images are not judged. WebFetch of the live site and of one Wix image was refused (permission request not answered) and was not retried, so file sizes and the live pages are unverified. Read critic.md, user-critique.md and LOG.md (recent cycles in full, older ones by search). Edited no site files.

## Sources consulted
Topics this cycle: image delivery from Wix, layout shift, images of text, what engineering portfolio reviewers expect.
- Wix, URL-based image transformation reference: https://dev.wix.com/docs/api-reference/assets/media/media-manager/url-image-transformation
- web.dev, Optimize Cumulative Layout Shift: https://web.dev/articles/optimize-cls
- W3C, Understanding SC 1.4.5 Images of Text: https://www.w3.org/WAI/WCAG22/Understanding/images-of-text
- MIT AeroAstro CommLab, portfolios: https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/
- Boston University, Key Factors of Engineering Portfolios: https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf
- G. Falcone, dissertation record (abstract page only; it gives no figure to compare 46 orbits against): https://ideals.illinois.edu/items/124599

## Scores
- **AI-tell: 2/10** (was 2). No gradients, glass, glow, stat strip, card trio or photo chips. Paper, ink rules, hard shadows, struck "three weeks", per-project line drawings and stamps look chosen. Residue: nine evenly built rows, textbook phrasing ("This project aims to demonstrate...", "The objective of this project...", "Existing autopilots can manage..."), a snake zigzag that would fit any snake-robot page. Moved since last cycle: sysid opening and the Kessler sentence are plainer; project links no longer share one aerobraking card. The new "For results with numbers, see ..." line reads as a signpost added afterwards, and on desktop it repeats the row directly below (taste).
- **Looks good: 7/10** (unchanged). Consistent matte system in both themes; phone rows and About are calm and legible. Held back by a lopsided desktop article column (finding 11), three social cards that are half empty (finding 10), and a mostly blank ARGUS page at 820x1180. Real photographs not seen.
- **SEO: 7/10** (unchanged). Unique titles and descriptions, canonicals, one h1, sitemap, robots.txt, JSON-LD and now a card per project. Held back by hotlinked full-size media with no dimensions on project figures, thin ARGUS (72 words in main), snake (119) and Raftar (125) pages, and equations as images. Indexing and rich results not verified.
- **UX: 7/10** (unchanged). Name, degree, resume, LinkedIn and both measured results are on the first 390x844 screen; prev/next and filters work. Held back by thin research pages, no dates on project pages and heavy thumbnails (unmeasured).
- **Fun and personality: 7/10** (unchanged). Hold-to-run stamp (checked: counts down and restores), struck "three weeks", 404 "failed to land on the target", the SpongeBob naming story. Nothing shows a robot moving apart from two knee GIFs not seen here. Nit: the stamp's "seconds" run ten times faster than real; either say so in the hint or keep it as a deliberate joke.

No axis is below 7.

## Cycle 258 fixes
Holding: the tether page now says where the voltage comes from and that gravity holds the tether upright; Home links both result pages above the project list; "at Mars" is in the summary and drawing; with 32px default text on Projects the lead title breaks as "Aero-braking" with the thumbnail gone; each project has its own card; the result orbit drawing reads clearly. No functional regression found. The 57ch cap fixes line length but leaves the composition in finding 11.

## Owner critique (agents/user-critique.md)
1. Retro, matte, flat, warm, print-like, no glossy gradients: met on every screen viewed.
2. Must not look AI-generated: met visually. The remaining risk is in prose that claims more or less than the work shows (findings 1 and 2).

## Ranked findings

1. **Major (accuracy, credibility; designer, owner to confirm).** The tether summaries claim debris removal that the described design does not do. Home row, Projects row and page lede: "Two CubeSats on a 500 m tether, meant to drag debris out of orbit". Pager teaser on two pages: "500 m of tether against space debris". The page body describes the pair lowering **its own** orbit "until the satellites burn up". Nothing captures, attaches to or touches another object. The opening paragraph says the project aims to demonstrate EDTs "in deorbiting space debris", and "Why debris" at the bottom never joins the two (the old linking sentence went in cycle 255/257 edits). A space professor will ask "how does it grab the debris?" Fix using only what the page says: summary "Two CubeSats on a 500 m tether, designed to pull down their own orbit without propellant, as a demonstration for clearing debris." Add one sentence near "The tethered pair" saying the demonstration de-orbits itself. Teaser: "500 m of tether, no propellant". Align the meta description. Owner: confirm, and say if any capture concept existed.

2. **Major (content, evidence; owner, designer must not invent).** The lead project sets an aim it never answers in text. aerobraking-drl "The problem": "aiming to aerobrake faster and on less fuel". The page reports 46 orbits, 8.4 km and a return of +5, but no total delta-V, no duration and no baseline. The only comparison is an image titled "Comparison of traditional and RL based methods", and the page ends on it with no sentence of conclusion. At 30 seconds a reader cannot tell whether it worked better than anything. [MIT AeroAstro CommLab](https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/) asks whether the design worked and what came of it. Owner: one sentence under that table ("Compared with ___, the agent used ___"), plus why episodes start at 10038 km.

3. **Major (credibility, recency; owner, with a small designer part).** Project pages carry no dates, and nothing on the site is later than 2025. Today a visitor sees "MS ... 2023–2025", a 2024 internship and no word on what he does now or wants next. Aerobraking, quadrotor landing, sysid, Hasselhoff, tricycle, tethered and ARGUS cannot be placed in time or context (course, lab, internship, club). [MIT AeroAstro](https://mitcommlab.mit.edu/aeroastro/commkit/portfolios/) puts a graduation year up front and asks for individual contribution; [BU](https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf) asks for context and your specific contribution. Owner: a one-line current status for Home, and year plus context for each project. Designer: add a "When" fact only where the repo already states it; do not infer the others.

4. **Major (performance; designer). Thumbnails shown at about 96x72 CSS px request the untransformed Wix originals.** Home and Projects, all nine rows; the markup has `width="96" height="72"` but the `src` is the bare `.../media/<id>~mv2.jpg|png`. Wix documents resizing on exactly these URLs: [`{url}/v1/fill/w_{w},h_{h}/file.{ext}`](https://dev.wix.com/docs/api-reference/assets/media/media-manager/url-image-transformation) ("fit" keeps the whole image, and neither requires new files). Cycle notes declined this as untestable; the format is now confirmed from the primary doc, though I could not measure any file. Fix: build.py emits thumbnails as `/v1/fill/w_288,h_216/file.<ext>` (the lead image larger), with an `onerror` step in site.js that retries the original once before the existing drop-out, so a wrong guess cannot lose an image. Consider `/v1/fit/w_1440,h_1440/` for in-page figures with the link still pointing at the original; leave GIFs and equation images alone. Ask the owner to check one live page afterwards.

5. **Major (content; owner, carried).** The research Home names first, and ARGUS, have almost no page. snake-robots: no gait, hardware, terrain or outcome; three uncaptioned photos. argus-mission: a lede, two facts restating it, one line of motivation, no role or status; at 820x1180 roughly 300 px of blank paper sits above the footer. Owner: three or four sentences each.

6. **Major (credibility, delight; owner, carried).** No video on a robotics portfolio. Quadrotor landing, snake and Hasselhoff are all motion. [Northwestern robotics](https://nu-msr.github.io/portfolios.html) (carried source) advises video of each. No placeholder.

7. **Major (credibility; owner, carried).** Role is missing where a team is implied: Hasselhoff (code under `scott-wade`, passive voice), quadrotor landing, aerobraking, tethered, ARGUS. [BU](https://www.bu.edu/eng/files/2025/04/Key-Factors-of-Engineering-Portfolios.pdf): discuss your own contributions in group projects. Raftar's "I modeled, designed and manufactured" is the model.

8. **Major (performance, robustness; owner, carried).** Photos and resume depend on Wix. One lapsed URL breaks the only boxed button on Home; project figures have no width/height, which [web.dev](https://web.dev/articles/optimize-cls) says to always include to limit layout shift. Owner: commit `media/` and `resume.pdf`; the designer can then add dimensions.

9. **Minor (clarity; designer).** The quadrotor drawing does not say what is what. quadrotor-landing plate (all widths) and its social card: labels are "start (random)", "origin", "r = 0.8 m". The red square, presumably the platform, is unnamed, and neither CrazyFlie nor Tumbller appears inside the drawing, so on the card (no caption sentence) it is an abstract circle. Fix: label the square "Tumbller" and the cross "CrazyFlie start (random)"; check collisions at 320.

10. **Minor (visual, social; designer).** The title-only cards look unfinished. og-raftar-formula-racing.png (seen), and by the same template ARGUS and sysid: title, rule, summary, then about 45% empty paper. Fix: put the page's own facts in the lower band in the stamp style (Raftar: "40+ students", "Podium, Formula Bharat 2023"; sysid: "4 coefficients"; ARGUS: "LEO"), or centre the block vertically. (Taste.)

11. **Minor (visual design; designer; partly taste).** Desktop project pages now look left-heavy. At 1366 the text stops near x=830 while the h1, facts rule, figures and pager run to about 1043 in a centred 720 px column, so every prose stretch leaves a ragged empty third (aerobraking, sysid, snake, Raftar). Keep the 57ch cap. Either centre the whole column on the text width and let figures break out evenly, or use the spare strip at 1100px+ for real marginal notes: figure captions, "not to scale", the Hasselhoff naming aside. The second also gives the print direction a point of view instead of uniform stacking.

12. **Minor (technical consistency; owner).** Two statements may not agree. aerobraking caption: "Average episode length (number of propulsive maneuvers)", while the action set includes 0 and the next caption calls near-zero actions "no propulsive maneuvers". sysid: the tests text says rotational coefficients come from "recording the global displacements", the result captions say "calculating the roll acceleration". Owner: confirm each.

13. **Minor (content, accessibility; owner or designer with images in view).** Evidence photos without captions: snake (three), Raftar (two), the tricycle image after the goal list, ARGUS. Do not caption unseen.

14. **Minor (content; owner, carried).** about#skills names no programming language or robotics software.

15. **Minor (accessibility; owner, carried).** Equations and the comparison table exist only as images. If the table is text rendered as a picture, it falls under [SC 1.4.5](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text) (AA); graphs and diagrams are exempt, and the page does not address equations. Also still open: network-model training time, positioning system, what "30% less platform instability" and "100%" count, sysid values, tricycle FEA outcomes, action units, the "98%" source, tether orientation, B-dot damping evidence. Owner: send the table and equation source text.

## Good, must not regress
- Flat paper, ink and hard-offset-shadow system; dark theme in the same language.
- Name-first hero with dates, boxed "Resume (PDF)", both result links on the first phone screen.
- Corrected aerobraking problem paragraph and orbit drawings; tether current and libration wording.
- Honest "not to scale" and "illustrative" notes.
- Large-text behaviour (thumbnails hidden, authored hyphen breaks), 57ch measure, full-width phone rows, filters with URL hash.
- Unfolded Hasselhoff page with subheads, testing limits stated plainly, hold-to-run stamp, 404 line.
- Per-project social cards; automated passes clean.

## Verdict
The look is settled, matte and recognisably authored, and last cycle's fixes hold. The designer still has real work: stop the tether summaries promising debris removal the design does not describe, serve thumbnails at thumbnail size using Wix's documented URL form with a safe fallback, name the vehicles in the quadrotor drawing, and finish the desktop composition and the sparse cards. What limits the site more is the owner's material: whether aerobraking beat anything, when each project happened and what he is doing now, substance for snake and ARGUS, video, his role on team work, and media and a resume that do not hang on Wix.

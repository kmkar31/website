# Critique, 2026-12-15 (reviewing cycle 318)

**Cycle 318's three fixes landed and caused no check failures. The biggest limits are still facts only Karthik can supply. The designer has real work this cycle: two list thumbnails show the wrong picture, About stacks its skills in one thin column on tablets, and one JSON-LD claim goes further than the page.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0, no failing lines); `tools/focus_check.py` OK. I looked at my own renders with grey stand-ins for Wix images, at 390x844, 820x1180 and 1366x900: Home, Projects, About and project pages (a sample of pages and themes, not every combination). I read `build/build.py`, `site.js` and parts of `style.css`. Not checked: real Wix photos and GIFs, the resume PDF, external links, print sheets by eye, screen readers. **The live site was not checked:** the fetch needed an approval that was not answered. No site files edited.

## Sources consulted
- W3C, Understanding SC 1.4.11 Non-text Contrast: https://w3.org/WAI/WCAG22/Understanding/non-text-contrast (stored copy)
- Google Search Central, title links: https://developers.google.com/search/docs/appearance/title-link (stored copy)
- Google Search Central, general structured data guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies (stored copy)
- Not read: NN/g on information scent (fetch service rate limit) and Google's favicon page (refused by robots rules). No finding rests on either.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Copy is plain and specific. No tells moved this cycle. What keeps it off 0 is taste: eight same-shaped list rows under the lead one.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines, serif pairing and both themes hold together. Against: tablet Skills is a long thin stack (finding 10), thin pages end on bare pictures, real photo quality is unjudged.
- **SEO: 7/10** (unchanged). One h1 per page, canonical, Open Graph, authored social cards, JSON-LD, sitemap. Against: images and resume on a third-party host, "image 1 of 3" alt text, no dimensions on project figures, no host-root robots.txt.
- **UX: 7/10** (unchanged). On a 390x844 phone the name, focus, resume (bottom at 692px) and two result links are all on the first screen; breadcrumbs and pagers avoid dead ends. Against: no current status, no video, contribution unstated.
- **Fun and personality: 7/10** (unchanged). The struck "three weeks", the 99-second stamp, "failed to land on the target" on the 404 page. A moving clip would add the most. An idea that needs no new facts: an authored "not to scale" drawing of the tethered pair (3U, 1U, 500 m), in the style of the other plates (see finding 8).

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in both themes. Flat surfaces, hard offset shadow, double rules, faint grain, no gloss. Thin dividers are decorative, so their low contrast is not a 1.4.11 failure.
- Not AI-looking: met at 2/10.

## Cycle 318 check
- About: section rules now end on the intro's right edge at 820px. Good. It also made the stacked Skills rules longer (finding 10).
- Home row 01 drawing capped at 360px, caption on one line at 820px. Good.
- Raftar title shortened. Good. Hasselhoff's is now the long one (finding 15).

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's line under the name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working, looking or studying. The slot exists: `STATUS = ""` in `build/build.py`.

2. **Major (carried, owner). Most project pages never say what he did.** Aerobraking, Quadrotor landing, Tethered, Tricycle, ARGUS and Hasselhoff do not say solo or team, or which part was his; several give no year. "Trained" and "Landed" with no subject do not settle it. Ask for one line per project: solo or team of N, what was yours, when.

3. **Major (carried, owner). No programming language or software framework in Toolbox or Skills.** Methods, hardware and CAD/FEA only. This is a first-pass filter for controls and robotics roles. Ask; do not guess.

4. **Major (carried, owner). No video of anything that moves.** Quadrotor, snake robots and submarine are stills. Need files or links; poster image, click to play.

5. **Major (carried, owner). Thin pages behind list rows.** ARGUS is two sentences under its summary plus one picture. Snake, the research Home names first, has one sentence of difficulty, three uncaptioned pictures and a lab link: no method, hardware or result. Raftar names suspension and brakes and says nothing about either.

6. **Major (carried, owner files). Resume and every photo are on Wix.** The main button and the job-application path depend on a third-party host under hash names; project figures have no `width`/`height`. Need the resume PDF and originals committed.

7. **Major (carried, owner). The lead project ends without its payoff.** "Against traditional methods" is a heading, one image and the caption "Comparison of traditional and RL based methods". No text says which did better or by how much, and his own training time is never given next to Falcone's "1 week on a 50 core cluster". Need two sentences with his figures.

8. **Minor (designer; new). The Tethered row shows the generic tether illustration, not his satellites.**
   - Where: Home row 06 and Projects row 06, all viewports.
   - What: the row's `thumb` is `84da68_68cf50c4…png`, the figure the page captions "An electrodynamic tether." (uncredited). The page's lead figure, `84da68_2cd876c1…png`, is captioned "3U mother satellite (left) and the 1U daughter satellite (right)". I could not see either image; this rests on the captions and file IDs.
   - Why: a list picture should preview his work. A stock-looking concept picture reads as filler and raises the reuse question again at the most visible spot.
   - Fix: set `thumb` to the lead figure's ID.

9. **Minor (designer; new in this form since cycle 317). Aerobraking has two different pictures on Home and Projects, and the Projects one is a diagram at 96x72.**
   - Where: Projects row 01, all viewports.
   - What: Home shows the authored orbit drawing. Projects still requests the uncredited definition diagram (`84da68_fcee06d1…png`), cover-cropped to a 96x72 thumbnail. A labelled diagram cannot be read at that size, and the crop can cut it.
   - Why: the same "Start here" project should be recognised between the two lists. The older reason for declining (it would change row layout) need not apply.
   - Fix: put the orbit drawing, without its caption, in the ordinary 96x72 thumbnail slot.

10. **Minor (designer; new). About's Skills stack in one column from 621 to 860px.**
    - Where: About, tablet (seen at 820px, light).
    - What: `.skill-cols{grid-template-columns:1fr}` applies up to 860px. Eleven short items, such as "FEA (ANSYS)", each get a hairline about 780px long, longer since cycle 318 widened the section.
    - Why: it looks like an unfinished table, costs about two thirds more height than needed, and hides the three-group comparison.
    - Fix: keep three columns from 621px (stack only up to 620px); check 621px and large-font passes.

11. **Minor (designer; reopens cycle 4's "owner" hold). Hasselhoff's JSON-LD claims sole authorship.**
    - Where: `hasselhoff-submarine.html`, `CreativeWork.author`.
    - What: it names Karthik as `author`, while the page's own code link is under another account (scott-wade/hasselhoff-bot) and the page never says he worked alone.
    - Why: Google's guidelines require structured data to be "a true representation of the page content". `contributor` is true whether he worked alone or in a team, so it need not wait for the owner; `author` is true only if alone.
    - Fix: use `contributor` here, as for Raftar, until he says otherwise. Visible text stays as is.

12. **Minor (carried, owner). Pictures carry meaning with no text.** Snake and Raftar alt text is "image N of M" with no captions; the Tricycle FEA images share one caption; the tether picture and aerobraking definition diagram are uncredited.

13. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid fit error; Tricycle text says "fatigue" where the caption says "static"; burn values have no unit.

14. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

15. **Nit (designer; new). Hasselhoff's `<title>` is 77 characters and says "submarine" twice.** The others run 53 to 71. Google truncates long title links and advises against verbose text. Try "Hasselhoff Submarine: joystick-driven underwater game | Karthik Karumanchi" or shorter.

## Good, must not regress
- Home's first screen: name, two specific paragraphs, one filled Resume button, LinkedIn; two result links on phones.
- The authored orbit drawing, quadrotor top view and aerobraking apoapsis drawing, all marked not to scale.
- Aerobraking's specific headings, ruled burn scale and pulled-out result line.
- Hasselhoff: stamp countdown, "How a round goes" and "Design" tables.
- About: shared right edge at tablet and desktop; dates beside titles from 861px.
- Projects filters: 44px targets on one line at 390px, state kept in the URL.
- Matte dark theme; fonts served from the repo; comfortable line length.
- Honest wording: "simulated orbits", "with the aim of", "aims to".

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; every quality axis is at 7. Findings 8 to 11 and 15 are small, concrete designer work and will not move a score much. The next real gain needs the owner, asked directly and in this order: current status; role and year on each project; languages and tools; video of the quadrotor, snake robot or submarine; aerobraking comparison figures and training time; then the resume and image files.

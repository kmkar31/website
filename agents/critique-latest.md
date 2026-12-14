# Critique, 2026-12-14 (reviewing cycle 317)

**Cycle 317's changes landed and caused no failures. What still limits the site is content only Karthik can supply: status, role on each project, languages, video. The designer has one alignment fault (About on tablets) and two small polish items.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0, no failing lines). I looked at a sample of screenshots: Home (phone, tablet, desktop, both themes), About, Projects, Sysid, and the grey stand-in renders of most project pages. Not every page in every combination. I measured About and the Home drawing in Chromium at several widths and checked headings, canonical, Open Graph, JSON-LD types and relative links in the built HTML. Not checked: real Wix photos and GIFs, the resume PDF, external links, print sheets by eye, screen readers. **The live site was not checked:** the fetch needed an approval that was not answered. No site files edited.

## Sources consulted
- MIT EECS/MechE Communication Lab, portfolio criteria: https://mitcommlab.mit.edu/meche/commkit/portfolio/ (stored copy)
- W3C WAI, Complex images: https://www.w3.org/WAI/tutorials/images/complex (stored copy)
- Google Search Central, image SEO: https://developers.google.com/search/docs/appearance/google-images (stored copy)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos; no em dashes in any built page. Moved since last cycle: the generic "Problem / Setup / Method / Result" headings are gone, and the borrowed debris and shop pictures are gone. What keeps it off 0 is taste: eight same-shaped list rows under the lead one.
- **Looks good: 7/10** (unchanged). Warm paper, rules, serif pairing and both themes hold together. Against: About's right edge breaks on common tablet widths (finding 8), thin pages end on bare pictures, real photo quality is unjudged.
- **SEO: 7/10** (unchanged). One h1 per page, canonical and Open Graph tags, authored social cards, Person/ProfilePage/CreativeWork/breadcrumb JSON-LD, sitemap. Against: images and resume on a third-party host, "image 1 of 3" alt text, no dimensions on project figures, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, resume and two results are reachable fast on a phone; breadcrumbs and pagers avoid dead ends. Against: no current status, no video, contribution unstated on project pages.
- **Fun and personality: 7/10** (unchanged). Dry and specific: the struck "three weeks", the 99-second stamp, "not to scale". A clip of anything moving would add the most.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in both themes. Flat surfaces, hard offset shadow, double rules, faint grain, no gloss.
- Not AI-looking: met at 2/10.

## Cycle 317 check
- Home row 01 shows the authored orbit drawing. Good choice; see finding 9 for its framing.
- Aerobraking headings now describe their sections. Good.
- Shop picture removed; Tethered reads cleanly.
- Two-line phone subtitle holds at 320 and 390px. Good.
- "Training 1.1M steps" removed from the fact strip. Good.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's line under the name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working, looking or studying. The slot exists: `STATUS = ""` in `build/build.py`.

2. **Major (carried, owner; new measurement). Most project pages never say what he did.** Counting "I" or "my" in each built page's main text: zero on Aerobraking, Quadrotor landing, Snake, Hasselhoff, Tethered, Tricycle and ARGUS. Some open with a subjectless "Trained", "Landed" or "Implemented", which does not say solo or team; Tethered, ARGUS, Hasselhoff and Tricycle give no contribution, team size or year at all. MIT's criteria ask for your specific technical contribution and, for group work, your role ("I was responsible for…"). Fix: ask one line per project: solo or team of N, what was yours, when. Include whether Tethered is the York 2022 internship.

3. **Major (carried, owner). No programming language or software framework anywhere in Toolbox or Skills.** Methods, hardware and CAD/FEA only. For a controls and robotics applicant this is a first-pass filter. Ask; do not guess.

4. **Major (carried, owner). No video of anything that moves.** Quadrotor, snake robots and submarine are stills. The LOG baseline says the original pages had videos. Need files or links; poster image, click to play.

5. **Major (carried, owner). Thin pages behind list rows.** ARGUS is three sentences and one picture. Snake, the research Home names first, is a two-sentence text with no method, hardware or outcome. Raftar names suspension and brakes and says nothing about either. MIT asks each project for objective, visuals, contribution and result against the objective.

6. **Major (carried, owner files). Resume and every photo are on Wix.** The main button and the job-application path depend on a third-party host under hash names; project figures have no `width`/`height`. Google advises short descriptive filenames. Need `Karthik-Karumanchi-Resume.pdf` and the originals committed.

7. **Major (carried, owner). The lead project ends without its payoff.** "Against traditional methods" is a heading, one image and the caption "Comparison of traditional and RL based methods". No number or sentence says which did better. W3C's guidance for complex images is a short alternative plus the essential information as text, ideally visible to everyone. The page also quotes Falcone's training time (1 week, 50 cores) and never his own. Fix: two sentences with the comparison figures and training time, from him or read from the original image.

8. **Minor (designer; new). About's contents column overhangs every section rule from 801 to 860px.**
   - Where: About, tablet, including 820px (and by the same rule 834px).
   - What: Experience, Education and Skills stop at x=780 while "On this page" runs on to the gutter. Measured: 1px over at 801px, 20px at 820px, 60px at 860px; aligned again at 861px and at 800px and below. Visible in `agents/shots/about-tablet-light.png`.
   - Why: two different right edges within one screen reads as a mistake; the 861px rework (cycle 314) left this band behind.
   - Fix: let the sections span the container from 621px (drop the 760px cap there; keep the 38em text measure), or cap the whole page at 760px. Add 820 and 834px to the About edge pass in `tools/check.py`.

9. **Minor (designer; from cycle 317; partly taste). The lead drawing sits small in a wide empty box below desktop width.**
   - Where: Home row 01, 621 to 979px.
   - What: at 621px the orbits are 221px wide in a 565px box; at 820px, 177px in 500px; at 900px, 177px in 580px. The rest is bare grid. At 390px (221 of 350) and desktop (188 of 220) it is fine.
   - Why: the showcase item looks unfinished on tablet.
   - Fix: cap the box near the drawing's own proportions (about 320px wide) and left-align it under the summary, or place it beside the text as on desktop.

10. **Minor (carried, owner). Pictures carry meaning with no text.** Snake and Raftar alt text is "image N of M" with no captions; the Tricycle FEA images share one caption; the electrodynamic-tether picture and the aerobraking definition diagram are uncredited. Needs someone who can see them, and their sources.

11. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid fit error; Tricycle text says "fatigue" where the caption says "static"; burn values have no unit.

12. **Nit (designer). Raftar's `<title>` is 79 characters**, longer than search results usually show, so the name at the end is likely cut. Drop "IIT Madras" or "electric Formula SAE car" to bring it near the others (53 to 70).

13. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

## Good, must not regress
- Home's first screen: name, two specific paragraphs, one filled Resume button, LinkedIn; two result links on phones.
- Two-line phone subtitle with the university's name unbroken.
- The authored confocal orbit drawing, the quadrotor top view and the aerobraking apoapsis drawing and social card, all marked not to scale.
- Aerobraking's specific headings and ruled burn scale.
- Hasselhoff: stamp countdown, "How a round goes" and "Design" tables.
- About: dates beside titles and aligned edges at 861px and up.
- Matte dark theme; fonts served from the repo; comfortable line length.
- Honest wording: "simulated orbits", "with the aim of", "aims to".

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; every quality axis is at 7. Findings 8, 9 and 12 are a short tidy cycle and will not move a score much. The next real gain needs the owner, asked directly and in this order: current status; role and year on each project; languages and tools; video of the quadrotor, snake robot or submarine; aerobraking comparison figures and training time; then the resume and image files.

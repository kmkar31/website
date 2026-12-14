# Critique, 2026-12-14 (reviewing cycle 316)

**Cycle 316's three fixes are in. What would most change a reader's mind still needs the owner: status, video, languages, roles. The designer has four small things left: the Home lead picture, generic headings, the borrowed board photo and the phone subtitle.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0, no failing lines; it takes more than 10 minutes, so run it in the background). I looked at a sample of screenshots: phone, tablet and desktop, some dark, mostly the grey stand-in set, not every page in every combination. I read the built HTML for headings, alt text, image attributes and JSON-LD. Not checked: real Wix photos and GIFs, the resume PDF, external links, print, screen readers. **The live site was not checked:** my fetch needed an approval that was not answered. No site files edited.

## Sources consulted
- NN/g, The layer-cake pattern of scanning: https://www.nngroup.com/articles/layer-cake-pattern-scanning/ (stored copy)
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page (stored copy)
- MDN blog, Fix your site's LCP: https://developer.mozilla.org/en-US/blog/fix-image-lcp/

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the 99-second stamp, the 404 line. What keeps it off 0 is taste: nine same-shaped rows, and textbook section headings on the lead page (finding 9).
- **Looks good: 7/10** (unchanged). Warm paper, rules, serif pairing and both themes hold together. Against: thin pages end with one or two pictures and much bare paper; the phone subtitle splits the university's name; real photo quality and cropping are unjudged.
- **SEO: 7/10** (unchanged). Unique titles, one h1 per page, ProfilePage/Person on About with `image` and `sameAs`, CreativeWork and breadcrumbs on projects, fetchpriority on project lead images and lazy loading below. Against: images and resume on a third-party host under hash names, "image 1 of 3" alt text, no dimensions on project figures, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, resume and two results are near the top on a phone; pagers and breadcrumbs avoid dead ends. Against: no current status, no video, thin pages behind list rows.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is the best touch. A clip of the submarine or quadrotor would be the most memorable addition and would carry information.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, subtle grain, no gloss, in light and dark.
- Not AI-looking: met at 2/10.

## Cycle 316 check
- Debris picture gone; the Tethered page no longer ends on it. Good.
- "Error in training (target 4906 km)" reads clearly. Good.
- GPA is now near the top on phones, at the cost described in finding 11.

## Findings, ranked

1. **Major (carried, owner). No current status.** The line under the name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working or looking. The slot exists: `STATUS = ""` in `build/build.py`.

2. **Major (carried, owner). No video of anything that moves.** Quadrotor, snake robots and submarine are stills only. The LOG baseline says the original project pages had videos that were not carried over. Need files or links; poster image, click to play.

3. **Major (carried, owner). No programming language or software stack.** Home "Toolbox" and About "Skills & tools" list methods, hardware and CAD/FEA, but no language or robotics framework. Ask; do not guess.

4. **Major (carried, owner). Several project pages do not say what he did or when.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. One cheap question to re-ask: **is the Tethered project the York 2022 internship?** About's York bullets (pin-puller, solar power, temperature range) match the Tethered text closely, but nothing states it, so nothing should be linked until he confirms. If yes, one sentence and a link give that page a role, a year and a place, and Home's "CubeSat pin-puller at York University" gets somewhere to go.

5. **Major (carried, owner). The lead project ends without its payoff.** "Against traditional methods" is one image with no numbers in text. The page quotes Falcone's training time (1 week, 50 cores) but never his own.

6. **Major (carried, owner). Thin pages behind list rows.** ARGUS is three sentences. Snake, the research Home names first, has no method, hardware or outcome. Raftar says nothing about the suspension or brakes beyond naming them.

7. **Major (carried, owner files). Resume and media are on Wix.** Main button, header, footer, every photo. The job-application path depends on a third-party host, the resume URL is a hash, and project figures have no `width`/`height`. Need `Karthik-Karumanchi-Resume.pdf` and the originals committed under descriptive names.

8. **Minor (designer; new, partly unverified). Home's one large picture is a definition diagram, not his work.**
   - Where: Home row 01 and the top of Aerobraking, all viewports.
   - What: both use the lead image whose caption is "An aerobraking maneuver: one insertion burn, then repeated drag passes" and whose alt is "Aerobraking maneuver definition". It has no credit. I cannot see it (Wix is blocked), so whether it is borrowed is unknown.
   - Why: the showcase slot should show evidence. The authored orbit drawing, now only the fallback, is specific, matches the print style, needs no third-party request and is already marked "not to scale".
   - Reopening cycle "Home shows real media": that reasoning holds for photos and results, not for an explainer.
   - Fix: on Home, show the authored drawing always. On the project page, keep the diagram beside "The problem" and lead with the replayed-burns result if it is legible at phone width. Ask the owner who made the diagram (and the uncredited electrodynamic-tether one).

9. **Minor (designer; new). The lead page's headings say nothing.**
   - Where: Aerobraking: "The problem", "Setup", "Method", "Result". This is the longest page (6,884px on a 390px phone).
   - Why: NN/g calls scanning by headings the most effective way to scan and asks for headings that describe their section, key words first. These four would fit any project, which is also a template tell. Quadrotor's "Search, then land" and "Two pads" already do it right.
   - Fix, from facts on the page: "Aerobraking at Mars", "Thirteen possible burns", "A neural-network stand-in for the physics" (merging the current Method/h3 pair), "Target reached in 46 orbits". Keep them plain.

10. **Minor (designer can act). The CubeSatShop board photo does not earn its place.** (Answering the question left in cycle 316.)
    - Where: Tethered, "Libration, power and heat".
    - What: it shows a shop's product, not his hardware; the sentence above already explains a magnetorquer. On a 390px phone the "narrow" box is 320px against 358px for the other figures, so it reads as slightly misaligned rather than small (measured on stand-ins). If Wix fails, "A commercial magnetorquer board; picture: CubeSatShop." is left as a stray line with no picture (`agents/shots/blocked-tethered-nanosatellite.png`).
    - Fix: delete the figure and caption. The page then shows only the pair and the tether.

11. **Minor (designer; from cycle 316). Phone subtitle is three grey lines and GPA appears twice.**
    - Where: Home, 390px. It reads "MS Mechanical Engineering, Carnegie / Mellon University, 2023–2025 / GPA 4.0 / 4.0". "For the record" at the bottom repeats 4.0 / 4.0.
    - Why: the institution's name, the most scanned item after his own, is split (taste, but visible in the first screen). The repeat is filler.
    - Fix: two deliberate lines on phones: "MS Mechanical Engineering, GPA 4.0/4.0" and "Carnegie Mellon University, 2023–2025". This should also give back most of the 23px the Resume button lost. In the bottom block on phones, show only the IIT Madras figure. Check 320 and 360px.

12. **Minor (carried, owner). Pictures carry meaning with no text.** Snake and Raftar alt text is "image N of M" with no captions; reward and model equations are images only; the Tricycle's three FEA images share one caption, so on a phone nobody can tell which is static, bump or torsion. Needs the equation source and someone who can see the pictures.

13. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error; Tricycle text says "fatigue" where the caption says "static"; burn values have no unit.

14. **Nit (designer; taste). Aerobraking facts strip on phones** wraps 2 + 1, leaving "Training 1.1M steps" alone on a row. Step count is not a result and is already under "Training"; dropping it gives one clean row of two.

15. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

## Good, must not regress
- Home's first screen: name, two specific paragraphs, one filled Resume button, LinkedIn, two result links on phones.
- DM Serif and Source Serif served from the repo; matte dark theme; comfortable line length on desktop.
- About: dates beside titles; section rules on the container edges.
- Hasselhoff: stamp countdown, "How a round goes" and "Design" ruled tables, honest testing note.
- Quadrotor: specific headings, the top-view drawing, both pads explained with numbers.
- Honest wording: "simulated orbits", "not to scale", "with the aim of".
- Stamps only on the three outcome rows; breadcrumbs, pagers, Pause buttons on GIFs.
- ProfilePage and breadcrumb JSON-LD; fetchpriority on project lead images, lazy below.

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; every quality axis is at 7. Findings 8 to 11 and 14 are worth one tidy cycle but will not move a score much. The next real gain needs the owner, asked directly and in this order: current status; languages and tools; video of the quadrotor, snake robot or submarine; role and year per project (including whether Tethered is the York work); aerobraking comparison figures and training time; then the resume and image files.

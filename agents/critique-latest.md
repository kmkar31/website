# Critique, 2026-12-15 (reviewing cycle 319)

**Cycle 319's fixes landed with no check failures. The new tether drawing is the one thing this cycle got partly wrong: it leaves out the current and the magnetic field that its own caption names, and draws the tether flat. The larger limits are still facts only Karthik can supply.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0, every result line OK); `tools/focus_check.py` OK. I looked at my own renders with grey stand-ins for Wix images, at 390x844, 820x1180 and 1366x900: Home, Projects, About, 404 and project pages (a sample of pages and themes, not every combination), plus close crops of two drawings. I read page text, the titles and descriptions, and parts of `build/build.py` and `style.css`. Not checked: real Wix photos and GIFs, the resume PDF, external links, print sheets by eye, screen readers. **The live site was not checked:** fetching https://kmkar31.github.io/website/ needed an approval that was not answered. No site files edited.

## Sources consulted
- MIT MechE Communication Lab, engineering portfolios: https://mitcommlab.mit.edu/meche/commkit/portfolio/ (stored copy)
- Wikipedia, Electrodynamic tether: https://en.wikipedia.org/wiki/Electrodynamic_tether (stored copy; a secondary source)
- health.gov Health Literacy Online, font size: https://odphp.health.gov/healthliteracyonline/design-easy-scanning/use-readable-font-thats-least-16-pixels (stored copy)
- web.dev, Learn Accessibility: typography: https://web.dev/learn/accessibility/typography.md.txt (stored copy; sets no minimum size, asks for relative units, which the site uses)

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Copy is plain and specific. The new tether drawing and the orbit thumbnail are authored, not stock. What keeps it off 0 is taste: eight same-shaped list rows under the lead one. No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines, serif pairing and both themes hold together; tablet Skills now reads as three columns. Against: thin pages end on bare pictures, Tethered stacks two diagrams of one idea, real photo quality is unjudged.
- **SEO: 7/10** (unchanged). One h1 per page, unique titles and descriptions, canonical, Open Graph, authored social cards, JSON-LD, sitemap. Against: resume and images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (unchanged). On a 390x844 phone the name, focus, resume button and two result links are on the first screen; breadcrumbs and pagers avoid dead ends. Against: no current status, no video, contribution unstated.
- **Fun and personality: 7/10** (unchanged). The struck "three weeks", the 99-second stamp, "failed to land on the target". A moving clip of a real robot would add the most.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in both themes. Flat surfaces, hard offset shadow, double rules, faint grain, no gloss. The new drawing matches the other plates.
- Not AI-looking: met at 2/10.

## Cycle 319 check
- Skills in three columns at 820px: good.
- Orbit drawing as the Projects row 01 thumbnail: recognisably the Home drawing at 80px wide. Good.
- Hasselhoff title and `contributor`: good, but the same reasoning was not carried to other pages (finding 10).
- Tethered thumbnail now the mother/daughter picture: the 96x72 crop is still unseen.
- Tether drawing: legible on a 320px phone, but see finding 3.

## Findings, ranked

1. **Major (carried, owner). No current status.** The line under Home's name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working, looking or studying. The slot exists: `STATUS = ""` in `build/build.py`.

2. **Major (carried, owner). Most project pages never say what he did.** Aerobraking, Quadrotor landing, Hasselhoff, Tethered, Tricycle and ARGUS do not say solo or team, or which part was his; several give no year. MIT's guide says to describe your role in group projects (source above). Ask for one line per project: solo or team of N, what was yours, when. Ask one yes/no as well: is the Tethered project the York 2022 internship? About's York bullets (pin-puller, solar power, temperature range) match its text, and a yes would give that page a role and a date.

3. **Major (designer; new, introduced in cycle 319). The tether drawing does not show the mechanism it captions.**
   - Where: `tethered-nanosatellite.html`, `figure.p-tether-pair`, all viewports.
   - What: the caption says "The current in the tether meets the Earth's magnetic field", but the drawing has no current arrow, no field symbol and no Earth direction. It shows motion up and force down with nothing to connect them. The tether is drawn flat, while the next section says gravity "tends to hold the tether upright".
   - Why: this is a Space / Controls page. A professor will look for current, field and force, and may read the flat tether as a physics mistake.
   - Fix now, from the page text: add a current arrow along the tether pointing from the 1U toward the 3U (conventional current, since the electrons leave at the 1U), and a "⊗ Earth's field" mark. With motion up, a field into the page and current toward the 3U give the force downward as drawn.
   - Better, after one owner fact: turn the drawing a quarter turn (tether upright, 1U below, motion to the right, "to Earth" downward). In the usual drag arrangement electrons leave the lower end (Wikipedia, above), but the page does not say which satellite is lower, so confirm it first.

4. **Major (carried, owner). No programming language or software framework in Toolbox or Skills.** Methods, hardware and CAD/FEA only. Controls and robotics roles filter on this. Ask; do not guess.

5. **Major (carried, owner). No video of anything that moves.** Quadrotor, snake robots and submarine are stills. Need files or links; poster image, click to play.

6. **Major (carried, owner). Thin pages behind list rows.** ARGUS is two sentences under its summary plus one picture. Snake, the research Home names first, has one sentence of difficulty, three uncaptioned pictures and a lab link: no method, hardware or result. Raftar names suspension and brakes and says nothing about either.

7. **Major (carried, owner). The lead project ends without its payoff.** "Against traditional methods" is a heading, one image and "Comparison of traditional and RL based methods." No text says which did better or by how much, and his training time is never set beside Falcone's "1 week on a 50 core cluster". Two sentences with his figures would do.

8. **Major (carried, owner files). Resume and every photo are on Wix.** The main button and the job-application path depend on a third-party host under hash names. Need the resume PDF and originals committed.

9. **Minor (designer; new). The aerobraking burn scale is smallest where there is most room.**
   - Where: `aerobraking-drl.html`, `.notches`, 780px and up.
   - What: measured 11.5px at 1366px (`font-size:.72rem`), against 12.8px at 390px. It holds the thirteen action values and both direction labels, the clearest summary of the action space.
   - Why: 11.5px monospace is hard to read; health.gov advises 16px for text (above). Short labels can be smaller, but not smaller on desktop than on a phone. An earlier cycle already raised other 11.5px labels to 12px.
   - Fix: drop the `.72rem` override or use at least `.8rem`, widening the strip if needed; re-run the overflow passes.

10. **Minor (designer; new, follows from cycle 319's own fix). ARGUS and Tethered JSON-LD still claim sole authorship.**
    - Where: `CreativeWork.author` on both pages.
    - What: cycle 319 moved Hasselhoff to `contributor` because the page never says he worked alone. Neither do these two: ARGUS is a "mission" page with no "I" at all, and Tethered may be the York internship.
    - Fix: add both to `TEAM_OR_UNSTATED` in `build/build.py`. Visible text unchanged.

11. **Minor (designer, then owner; new). Tethered now has two diagrams of one idea.** The uncredited "An electrodynamic tether." picture sits three paragraphs above the authored drawing. I could not see it. Once finding 3 makes the drawing complete, remove the borrowed picture unless it is Karthik's own or shows something the drawing cannot.

12. **Minor (carried, owner). Pictures carry meaning with no text.** Snake and Raftar alt text is "image N of M" with no captions; the Tricycle FEA images share one caption; the aerobraking definition diagram is uncredited.

13. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid fit error; Tricycle text says "fatigue" where the caption says "static"; burn values have no unit.

14. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

15. **Nit (designer; new). One British spelling in an American-English site.** The aerobraking drawing caption says "planet's centre"; the rest uses "modeling", "maneuver", "aluminum". Use "center".

## Good, must not regress
- Home's first screen: name, two specific paragraphs, one filled Resume button, LinkedIn; two result links on phones.
- Authored drawings (orbits, apoapsis, quadrotor top view), all marked not to scale; the same orbit drawing on both lists.
- Aerobraking's specific headings, ruled burn scale layout and pulled-out result line.
- Hasselhoff: stamp countdown, "How a round goes" and "Design" tables.
- About: shared right edge; dates beside titles on wide screens; three skill columns from 621px.
- Projects filters on one line at 390px.
- Matte dark theme; fonts served from the repo; comfortable line length.
- Honest wording: "simulated orbits", "with the aim of", "aims to".

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; every quality axis is at 7. Finding 3 is the designer's priority, because a wrong-looking diagram costs more credibility than no diagram. Findings 9, 10 and 15 are quick. The next real gain still needs the owner, asked directly and in this order: current status; role and year on each project (including the York question and which tether satellite is lower); languages and tools; video of the quadrotor, snake robot or submarine; aerobraking comparison figures and training time; then the resume and image files.

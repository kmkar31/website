# Critique, 2026-12-14 (cycle 315, reviewing cycle 314)

**Cycle 314's three fixes hold. What limits the site is still content only the owner can supply, and two gaps matter more than recent critiques let on: no moving video for three robots, and no programming language named anywhere.**

Method: `python3 tools/check.py . agents/shots` ran to completion and I found no non-OK lines (the first attempt hit my 10-minute command limit, so run it in the background). I looked at screenshots of Home, Projects, About, 404 and the project pages at phone, tablet or desktop sizes, a selection in dark (not every page in every combination). Wix media is blocked here, so pictures are grey stand-ins. Extra checks: tub caption, Snake photo gaps and About edges at 390, 820 and 1366px; Home fold at five sizes; Projects filter and Back; Projects with no JavaScript; JSON-LD, social tags, sitemap and robots.txt in the HTML. Not checked: real photos and GIFs, the resume PDF, the live site, external links, print, screen readers. No site files edited.

## Sources consulted
Read through WebFetch (stored copies and summaries):
- Google Search Central, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page
- W3C, Understanding SC 2.2.2 Pause, Stop, Hide: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
- Nielsen Norman Group, inverted pyramid: https://www.nngroup.com/articles/inverted-pyramid/
- Chrome for Developers, LCP request discovery: https://developer.chrome.com/docs/performance/insights/lcp-discovery

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient text or buttons, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the 99-second stamp, the 404 line about landing on the target. What keeps it off 0 is taste: a long run of same-shaped project rows.
- **Looks good: 7/10** (unchanged). Consistent paper tones, rules and type in both themes; Home has a clear order. Against: About's dates float far from their titles on desktop (finding 11), the phone portrait sits alone (finding 12), and real photos could not be judged.
- **SEO: 7/10** (unchanged). Titles, descriptions, canonicals, 1200x630 cards, Person/ProfilePage/CreativeWork/Breadcrumb JSON-LD and a sitemap are in place; project pages give their first picture `fetchpriority=high` and do not lazy-load it, as Chrome advises. Against: images on a third-party host under hash names, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, resume and the aerobraking result are on the first screen at 375x667 and 390x844; the Projects filter survives Back; the list works without JavaScript. Against: no current status, no video, thin pages behind three list rows.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch. A short clip of the submarine or quadrotor would be the most memorable thing the site could add, and it carries information.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, warm paper in light and dark, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's line under the name ends "2023–2025"; it is December 2026. A recruiter cannot tell whether he is working or looking. NN/g asks for the most important information first; this is it.

2. **Major (owner; raised in earlier cycles, missing from the last critique). No video of anything that moves.** Quadrotor landing, snake robots and the submarine are shown only in still photos; the only animations are the two tricycle linkage GIFs. The LOG baseline says the original Wix project pages had embedded videos that were never carried over. For a robotics portfolio this is the strongest evidence that the thing worked. Need: the video files or links. Use a poster image and click to play, with no autoplay (2.2.2 applies to motion that starts by itself).

3. **Major (owner). No programming language or software stack on the site.** No "Python", "C++", "MATLAB" or "ROS" appears in any page. Home's "Toolbox" and About's "Skills & tools" list methods (MPC, PPO, FEA) and one CAD tool. A recruiter filtering robotics or controls candidates looks for these first. Do not guess; ask the owner for the list, then add one line to both places.

4. **Major (carried, owner). Project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. Tricycle and Tethered never say "I". The Hasselhoff code is under another account (`scott-wade`), which sharpens the question.

5. **Major (carried, owner). The lead project's comparison has no numbers in text.** "Against traditional methods" is one image and a one-line caption, and the page ends there. The page says the aim is "faster and on less fuel" and reports neither. It also gives Falcone's training time (1 week, 50 cores) to motivate the neural-network stand-in, but never says how long his own training took, so the payoff is missing.

6. **Major (carried, owner). Thin pages behind list rows.** ARGUS is three sentences and a picture. Snake, the research Home names first, has no method, hardware or outcome. Raftar (row 03, with a stamp) has nothing on the suspension or brakes he designed beyond naming them.

7. **Major (carried, owner). Resume and media are on Wix.** The main button, every photo, the portrait and the ProfilePage `image` depend on a third-party host. Commit the PDF and originals; that also allows width and height on figures.

8. **Minor (carried, owner). Pictures carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text and no captions; the reward and model equations are images only.

9. **Minor (carried, owner). Results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error. Tricycle load cases differ between text ("fatigue") and caption ("static"). Burn values have no unit.

10. **Minor (new, designer). The Snake pager line drops the hedge.** The "Next" link on Raftar and "Previous" on Hasselhoff read "Compliant gaits for crossing unknown terrain", which states a capability. Everywhere else it is "with the aim of crossing unknown terrain", and no outcome is given. Fix: for example "Compliant gaits on modular snake robots".

11. **Minor (new, designer; follow-on from cycle 314; partly taste). About's dates are detached on desktop.** At 1366px "Advanced Control Engineer Intern" ends at x=493 and its date starts at x=903, about 410px away, in a column holding nothing else. The eye has to travel to pair them. The single right edge is better than before; keep it, but either right-align the dates to that edge and move them into a left column (date, then title and employer), or put each date back with its employer line.

12. **Minor (designer; taste). The phone portrait is stranded.** At 390px it is 240px wide, left-aligned, with 118px blank beside it, between the Resume/LinkedIn links and Experience. It reads as a leftover. Fix: either a smaller picture floated beside the first paragraph, or full column width with a caption built from facts already on the page.

13. **Nit (designer). Tag order is inconsistent.** Sysid reads "Controls / Robotics"; the other rows read "Robotics / Controls".

14. **Minor (carried, owner action). robots.txt and favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain. Reuse permission for the borrowed Tethered pictures is also still unrecorded.

## Good, must not regress
- Tub caption now 320px under a 320px picture at all three widths; About section rules, portrait and date column share the container's right edge; Snake states the problem directly under the summary.
- Home's first screen: name, two specific paragraphs, one filled Resume button, result links on phones.
- DM Serif for name, titles and heads, Source Serif for text, fonts served from the repo; matte dark theme.
- Projects filter held in the URL and kept after Back; list readable with no JavaScript.
- Project social cards (aerobraking checked): real drawing, "not to scale", consistent with the site.
- Pause buttons on the GIFs, which is what 2.2.2 asks for.
- Honest wording: "simulated orbits", "not to scale", "aims to", "has not yet been tested in a large body of water".
- Stamps only on the three outcome rows; the Hasselhoff stamp and ruled tables; quadrotor and aerobraking drawings.

## Verdict
The site is coherent, plain and recognisably one person's, and it holds the retro matte direction; all four quality axes are at 7. The designer's open items (10 to 13) are small and will not move a score, so another layout cycle has little to give. The next real gain needs the owner, and it is worth asking him directly, in this order: one line on current status; the languages and tools he uses; any video of the quadrotor, snake robot or submarine; his role and year on each project; the aerobraking comparison figures; then the resume and image files.

# Critique, 2026-12-14 (cycle 313, reviewing cycle 312)

**Cycle 312's changes mostly hold. One is only half done: paired-figure captions now start at the figure edge, but single-figure captions are still 60px inside it, so a desktop project page has two caption edges. What limits the site is still owner content.**

Method: `python3 tools/check.py . agents/shots` ran; I read the last 80 lines of output, all OK. I looked at Home, About and Projects screenshots from that run. With my own grey stand-in images (scripts outside the repo) I looked at Home, Projects, About and the project pages at 390px or 1366px, and measured caption positions at 390, 768 and 1366px, the About heading at six widths and small targets at 390px. Not checked: real Wix photos, the live site, external links, print, screen readers. No site files edited.

Cycle 312 checks: no `target="_blank"` left; the checker passes same-tab links, paired GIF buttons and the inert page; merged captions read well; the leaner Snake page is an improvement.

A correction to my last critique: "Home after row 01 is eight text-only rows" was wrong about the real page. That was the view with Wix images blocked. When images load, every row has a thumbnail.

## Sources consulted
- Nielsen Norman Group, proximity (spacing and position decide what reads as belonging together; stored copy): https://www.nngroup.com/articles/gestalt-proximity/
- web.dev, the performance effects of too much lazy loading (do not lazy-load first-viewport images; the site's first project figure is eager, which matches; stored copy): https://web.dev/articles/lcp-lazy-loading
- Google Search Central, snippets (a distinct, page-level description per page; stored copy): https://developers.google.com/search/docs/advanced/appearance/snippet

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient text or buttons, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp, the 404 line about landing on the target. What keeps it off 0 is taste: a long run of same-shaped rows, and "the hard part is ..." used for the snake work on three pages (finding 9).
- **Looks good: 7/10** (unchanged). Type, rules and paper tones are consistent in both themes, and Home is well composed with thumbnails present. Against: two caption edges on desktop (finding 7), the About heading broken in two beside empty space (finding 8), and I could not judge the photos.
- **SEO: 7/10** (unchanged). Each page has one h1, its own title and a description of 107 to 153 characters (404: 54); sitemap, Person, ProfilePage and CreativeWork data are present. Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, lead project and resume are on the first phone screen, and Back now works after Resume. Against: no current status, roles missing on several pages, the Home row for his main research does not say what he did (finding 9).
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, paper tones, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. The Hasselhoff code link is under another account (`scott-wade`).

3. **Major (carried, owner). The lead project's comparison has no text numbers.** "Against traditional methods" is one image and the page ends on it. The page says the aim is "faster and on less fuel" and reports neither a time nor a fuel figure.

4. **Major (carried, owner). Resume and project media are on Wix.** The main button, every photo and the portrait depend on a third-party host. Commit the PDF and originals; that also allows width and height on images.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research Home names first and has no method or outcome.

6. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error. Tricycle load cases differ between text ("fatigue") and caption ("static").

7. **Minor (new, designer; left over from cycle 312). Captions have two left edges on desktop.** Measured at 1366px: figures start at x=323. Captions under paired figures start at x=323; captions under single figures start at x=383. Aerobraking has both on one page (the training pair against the five single figures), as does Hasselhoff ("The submarine and its remote control." against "Submarine state machine"); Sysid, Tethered and Quadrotor landing show the inset too. My last finding only named the pairs, so this is partly my miss. A caption that does not share its figure's edge reads as part of the body text rather than of the picture (proximity and grouping, NN/g; the judgement is partly taste). Cause: `assets/style.css` line 311, `.section.narrow .project>figure:not(.plate)>figcaption` with `margin-left:auto;margin-right:auto`. Fix: drop the auto side margins and keep the `max-width`. Check the narrow Hasselhoff tub figure too, where the picture starts at x=523 and its caption at x=383. Extend the checker's caption pass to single figures. Phone and 768px are fine.

8. **Minor (new, designer). The About heading breaks in two at every width from 621 to 1920px.** "About Karthik / Karumanchi", with hundreds of pixels free on the right at 1366px. Cause: `.page-head h1{max-width:22ch}` (671px at desktop size) is narrower than the title. It spends a line of the first screen and looks accidental. Fix: raise the limit (about 26ch) or lift it for this page, and leave the phone wrap as it is.

9. **Minor (new, designer). The Home and Projects row for his main research describes the problem, not his work.** Row 04 reads "Research with Prof. Howie Choset at CMU. A snake robot moves many joints at once, and the hard part is ...". Home's intro has already said who and where one screen up, and "the hard part is coordinating ... without heavy computation" appears again on About and on the Snake page. A skimming reader gets no verb for him. Fix with facts already on the Snake page: lead the row with what he implemented ("compliant, gait-based controllers on modular snake robots"), drop the repeated lab clause, and keep the "hard part" line on the Snake page only, or on the page and About.

10. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text; the reward and Sysid equations are images only.

11. **Minor (carried, owner). The burn scale has no unit** (Aerobraking, Setup), and the quadrotor drawing's "0.8 m circle", "random" start and "origin" still await the confirmation asked for in cycle 306.

12. **Minor (carried, owner action). robots.txt and the favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

13. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered: credited, permission not recorded.

14. **Nit (new, designer). The Raftar fact "B.Tech, IIT Madras, 2019–2023" dates the degree, not the project.** It is the same point on which cycle 312 removed the Snake box. It also sits beside "RFR23" and "Formula Bharat 2023", so it can read as four years on this car. Cut it and keep "40+ students" in the sentence about the team, or leave it until the owner gives his years on the team.

## Good, must not regress
- One-row header at normal text sizes; a wrapped tall header scrolls away.
- DM Serif for name, titles and section heads; Source Serif for summaries and body; fonts served from the repo.
- Every link opens in the same tab.
- Pause buttons on the GIFs, on one line, starting paused under reduced motion; the page behind the image viewer is inert.
- Stamps only on the three outcome rows; Home intro in running prose; Resume as the only filled button.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Snake page without the fact box; quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.

## Verdict
Coherent, plain and clearly one person's, and the retro matte direction holds. All four quality axes are at 7. Findings 7 to 9 are cheap and worth one cycle, but none will move a score. What would change a recruiter's or professor's judgement needs the owner, in this order: one line on current status, his role and year on each project, the comparison figures, a local resume and images, then captions and units.

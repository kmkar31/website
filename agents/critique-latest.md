# Critique, 2026-12-13 (cycle 312, reviewing cycle 311)

**Cycle 311's fixes show no regression in what I checked. What limits the site is still owner content. I found three small things the designer can do: new-tab links, caption alignment on paired figures, and repetition on the Snake page.**

Method: `python3 tools/check.py . agents/shots` ran; I read the last 60 lines of output, all OK. I looked at a sample of screenshots: Home (phone and desktop light, tablet dark, landscape, 320px), About phone, Aerobraking phone, Snake phone dark, Hasselhoff phone, Tricycle and Raftar desktop, Projects phone, the paused GIFs, 404 and the new home-screen icon. I also served the repo locally with grey stand-in images to measure caption and button positions at 390, 768 and 1366px. Not checked: real Wix photos, the live site, external links, print, screen readers. No site files edited.

Cycle 311 checks: the full stop sits inside the marker band; the checker passes the wrapped header cases at 28 and 32px and with text spacing; the touch icon is linked, also from 404 with a root path.

## Sources consulted
- Nielsen Norman Group, opening links in new windows and tabs (default to the same tab; on mobile, open PDFs in the same tab; warn users before a new one): https://www.nngroup.com/alertbox/open_new_windows.html
- WCAG 2.2 Understanding 2.2.2, Pause, Stop, Hide (motion over five seconds needs a pause; the Tricycle GIF buttons meet this): https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
- MDN, ARIA dialog role (move focus in, trap Tab, return focus, make outside content inaccessible; stored copy): https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/dialog_role
- Not read: WAI-ARIA APG modal dialog pattern (https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/), fetch permission not answered. Nothing rests on it.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient text or buttons, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp, the 404 line that links to the submarine. What keeps it off 0 is taste: a long run of same-shaped rows.
- **Looks good: 7/10** (unchanged). Desktop and tablet Home are well composed, with consistent rules, type and paper tones in both themes. Against: Home after row 01 is eight text-only rows, paired-figure captions are misaligned (finding 9), and I could not judge the photos.
- **SEO: 7/10** (unchanged, not re-audited this cycle beyond the checker). Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, lead project, resume and LinkedIn are quick to find. Against: no current status, roles missing on several pages, everything external opens a new tab.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, paper tones, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. The Hasselhoff code link is under another account (`scott-wade`).

3. **Major (carried, owner). The lead project's comparison has no text numbers.** "Against traditional methods" is one image. The page says the aim is "faster and on less fuel" and reports neither a time nor a fuel figure.

4. **Major (carried, owner). Resume and project media are on Wix.** The main button, every photo and the portrait depend on a third-party host. Commit the PDF and originals; that also allows width and height on images.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research Home names first and has no method or outcome.

6. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error. Tricycle load cases also differ between text ("fatigue") and caption ("static").

7. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text; the reward and Sysid equations are images only.

8. **Minor (new, designer). Every external link and both Resume buttons open a new tab, on phones too, with no visible cue.** All pages. The "(opens in a new tab)" text is screen-reader only, so a sighted phone visitor who taps Resume finds Back does nothing. NN/g advises the same tab by default, especially for PDFs on mobile, and a warning before the click otherwise. Fix: drop `target="_blank"` (and the helper that adds the warnings). If the designer keeps new tabs on desktop, the cue should be visible.

9. **Minor (new, designer). Group captions do not line up with their figures.** Desktop, measured at 1366px: paired figures and their own captions start at x=323, the shared caption under them at x=381, 58px further in. On the Tricycle adapter pair, "Deformation" and then, indented 30px below it, "Deformation and stress on the rear sprocket adapter." reads as a mistake. The same happens on Aerobraking's training pair and on Hasselhoff. Fix: give a caption that follows a figure row the row's left edge. Where it only repeats the sub-captions (Tricycle adapter; Aerobraking's "Average episode length ... and average episodic return"), merge them into one.

10. **Minor (new, designer). The Snake page says "CMU Biorobotics Lab" three times in one phone screen.** Summary, "Lab" row and link text. The three-row fact box is taller than the page's body, and "MS at CMU 2023–2025" dates the degree, not the project. Fix, with no new facts: cut the "Lab" row and set the other two side by side, or drop the box and name Prof. Choset in the summary. Less furniture makes the thinness in finding 5 less obvious.

11. **Minor (carried, owner). The burn scale has no unit** (Aerobraking, Setup), and the quadrotor drawing's "0.8 m circle", "random" start and "origin" still await the confirmation asked for in cycle 306.

12. **Minor (carried, owner action). robots.txt and the favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

13. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered: credited, permission not recorded.

14. **Nit (new, designer). The two GIF Pause buttons sit 22px apart in height** (Tricycle, 768 and 1366px), because one caption wraps to two lines and the other does not. Shorten "Knee ROM with the proposed elliptical mechanism" or pin the buttons to a common line.

15. **Nit (new, designer). The lightbox leaves the page behind it technically reachable.** It has `aria-modal`, focus handling and a Tab trap, but outside content is not made `inert`, which MDN asks for. Not tested with a screen reader; skip it if it costs complexity.

## Good, must not regress
- One-row header at normal text sizes; a wrapped tall header scrolls away.
- DM Serif for name, titles and section heads; Source Serif for summaries and body; fonts served from the repo.
- Pause buttons on the GIFs, starting paused under reduced motion.
- Stamps only on the three outcome rows; Home intro in running prose; Resume as the only filled button.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.

## Verdict
Coherent, plain and clearly one person's, and the retro matte direction holds. All four quality axes are at 7. Findings 8 to 10 are worth a cycle but are small and will not move a score much. What would change a recruiter's or professor's judgement needs the owner, in this order: one line on current status, his role and year on each project, the comparison figures, a local resume and images, then captions and units.

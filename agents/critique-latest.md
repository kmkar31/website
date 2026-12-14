# Critique, 2026-12-14 (cycle 314, reviewing cycle 313)

**Cycle 313's fixes mostly hold. One is not what the log says: the Hasselhoff tub caption still runs to 596px under a 320px picture. What limits the site is still content only the owner can supply.**

Method: `python3 tools/check.py . agents/shots` ran to the end. I read the end of its log, not every line. I looked at screenshots from that run of Home, Projects, About, 404 and the project pages (not every page in every viewport and theme; the run uses grey stand-ins or blocked images for Wix media). I measured captions on all pages at 390, 820 and 1366px, checked titles, descriptions, social cards and JSON-LD types in the HTML, and served the 404 page over HTTP (its fonts load; the Times type in the `file://` screenshot is not a bug). Not checked: real Wix photos, the resume PDF, the live site (this sandbox blocks it), external links, print, screen readers. No site files edited.

## Sources consulted
Read through WebFetch, which returned stored copies and summaries:
- W3C WAI, complex images (charts and comparisons need a short alternative and a long one with the values, ideally visible to everyone): https://www.w3.org/WAI/tutorials/images/complex
- web.dev, Cumulative Layout Shift (give images width and height, or an aspect ratio): https://web.dev/articles/optimize-cls
- Nielsen Norman Group, UX design portfolios (your own role, outcomes, scannability; written about UX hiring, so applied to engineering by analogy): https://nngroup.com/articles/ux-design-portfolios/
- Google Search Central, image SEO (descriptive alt text in context; captions help): https://developers.google.com/search/docs/appearance/google-images

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient text or buttons, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the hold-to-run 99-second stamp, the 404 line about landing on the target. What keeps it off 0 is taste: a long run of same-shaped project rows.
- **Looks good: 7/10** (unchanged). Type, rules and paper tones are consistent in both themes; Home has a clear order (name, two paragraphs, one button, list). Against: the tub caption (finding 6), About's two right edges on desktop (finding 7), and the real photos could not be judged.
- **SEO: 7/10** (unchanged). Every page has one h1, a title, a canonical, a 1200x630 card and (except 404) JSON-LD; project pages have CreativeWork and BreadcrumbList. Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (unchanged). Name, focus, resume and at least the lead result are on the first screen at 375x667 and 390x844; pagers lead on from every project. Against: no current status, roles and years missing on several projects.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow on the button, double rules, paper tones, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's line under the name ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. Tricycle and Tethered are written entirely without "I". The Hasselhoff code link is under another account (`scott-wade`), which makes the question sharper. NN/g asks for your specific role in each case study.

3. **Major (carried, owner). The lead project's comparison has no text.** "Against traditional methods" is one image plus "Comparison of traditional and RL based methods.", and the page ends there. The page says the aim is "faster and on less fuel" and reports neither a time nor a fuel figure. On a phone with the image unloaded, the section is a link and that caption. WAI asks for the values in text; a three-row table would do it.

4. **Major (carried, owner). Resume and project media are on Wix.** The main button (`...filesusr.com/ug/...`), every photo and the portrait depend on a third-party host. Commit the PDF and originals. That also allows width and height on the figures, which web.dev asks for; only the list thumbnails have them now.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** ARGUS is three sentences and one picture. Snake is the research Home names first and has no method, hardware or outcome.

6. **Minor (new, designer; regression or incomplete fix from cycle 313). The tub caption is nearly twice as wide as its picture.** Hasselhoff, Testing. Measured: picture 320px, caption 596px at 1366px (599px box) and at 820px. Phone is fine. The 313 log says it "wraps at the picture's 320px"; it does not. Cause: `assets/style.css` line 314, `.section.narrow .project>figure:not(.plate)>figcaption{max-width:77ch}`, outranks line 266, `.project figure.narrow>figcaption{max-width:min(320px,100%)}`. The new checker pass compared left edges only, so it passed. Fix: exclude `.narrow` from line 314 or repeat the limit at higher specificity, and have the checker fail a caption wider than its picture.

7. **Minor (new, designer; partly taste). About has two right edges on desktop.** Measured at 1366px: the header container is 183–1183px and the portrait ends at 1183px, but the Experience and Education rules run 183–943px (skill columns the same in the screenshot), leaving 240px bare down the rest of the page. Home and Projects rules span the full container. The section heads therefore look unrelated to the portrait column. Fix: let the section rules and timeline span the container while running text keeps its measure (date and employer could use a left column), or give the right column something through the page, such as the existing section links (`.toc`, now shown only without a portrait).

8. **Minor (new, designer). Snake page states the problem after the solution, stranded between photos.** Order now: summary ("Implemented compliant, gait-based controllers ..."), photo, one lone sentence "The hard part is coordinating ...", two photos, link. The sentence reads as a misplaced caption, and it is the only reason given for the work. Fix: put it before the first photo, directly under the summary. No new facts needed.

9. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text ("image 1 of 3") and no captions; the reward and system-model equations are images only. Google and WAI both ask for descriptive alternatives.

10. **Minor (carried, owner). Headline results lack conditions.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; no Sysid coefficient values or fit error. Tricycle load cases differ between text ("fatigue") and caption ("static").

11. **Minor (carried, owner). Unexplained units and labels.** The thirteen burn values have no unit (Aerobraking, Setup); the quadrotor drawing's "0.8 m circle", "random" start and "origin" still await confirmation.

12. **Minor (carried, owner action). robots.txt and the favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

13. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered: credited, permission not recorded.

## Good, must not regress
- One-row header at normal text sizes; a wrapped tall header scrolls away.
- DM Serif for name, titles and section heads; Source Serif for summaries and body; fonts served from the repo.
- Single-figure and paired captions sharing the picture's left edge; About heading on one line from tablet up.
- Snake row on Home and Projects saying what he did; Raftar without the fact box.
- Every link opens in the same tab; Pause buttons on the GIFs; the page behind the image viewer is inert.
- Stamps only on the three outcome rows; Home intro in running prose; Resume as the only filled button.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Failed images leaving named links and captions; quadrotor top view and aerobraking drawing; Hasselhoff stamp and ruled tables.

## Verdict
Coherent, plain and recognisably one person's, and the retro matte direction holds. All four quality axes are at 7. Findings 6 to 8 are cheap and worth one short cycle (6 first, since the log believes it is done), but none will move a score, and further layout polish has little left to give. What would change a recruiter's or professor's judgement needs the owner, in this order: one line on current status, his role and year on each project, the comparison figures, a local resume and images, then captions and units.

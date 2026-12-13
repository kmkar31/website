# Critique, 2026-12-13 (cycle 308, reviewing cycle 307)

**Cycle 307's three fixes hold and I saw no regression from them. One layout fault that earlier reports missed is visible on an 820px tablet (6). The larger limits still need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` (exit 0, no non-OK line). Looked at a sample of its screenshots: Home (phone, tablet dark, desktop), About, Projects, Aerobraking, Snake, ARGUS, Hasselhoff, Quadrotor landing, Sysid, Raftar, Tethered, Tricycle and 404. Added my own probes: the lead row at eight widths with images loaded (stand-ins) and blocked, print to A4 and US Letter for every page, four pages with JavaScript off, and the links in `404.html`. Wix photos were not loaded, so photo quality was not judged. The live site was not checked: the permission request to fetch it was not answered. External links were not checked. No site files edited.

Cycle 307 checks: every page link in `404.html` now starts `/website/`; About prints on 2 sheets and Home on 3, with the lead project whole; the Result quote reads "the burns the agent chose".

## Sources consulted (the fetch service marked some as stored copies)
- NN/g, UX design portfolios (role, process, outcome; skimming): https://nngroup.com/articles/ux-design-portfolios/
- NN/g, Gestalt proximity: https://www.nngroup.com/articles/gestalt-proximity/
- Google Search Central, image SEO: https://developers.google.com/search/docs/appearance/google-images
- WCAG 2.2, Understanding 1.4.5 Images of Text: https://www.w3.org/WAI/WCAG22/Understanding/images-of-text

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. What keeps it off 0 is taste: the long run of same-shaped text rows when pictures are missing.
- **Looks good: 7/10.** Ruled rows, serif and mono pairing, a warm dark theme. Against: the stranded label on tablet (6), and ARGUS is a title, two sentences and a link.
- **SEO: 7/10.** Distinct titles and descriptions, canonical and social cards, JSON-LD, sitemap, lead image not lazy-loaded. Against: hash filenames on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10.** Name, field, Resume, LinkedIn and two headline results are on the first two phone screens; pager and no-JS list work. Against: no current status, roles missing on several projects.
- **Fun and personality: 7/10.** Dry and specific; the Hasselhoff stamp is still the best touch.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow, double rules, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home, all widths: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one sentence.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year; hiring managers look for role and outcome (NN/g, above; written about UX portfolios, applied here by analogy). Tethered covers the same three tasks About lists under the York internship (pin-puller, solar power, temperature), but nothing says whether they are one project: an owner yes or no. The Hasselhoff code link is under another account (`scott-wade`).

3. **Major (carried, owner). Resume and project media are on Wix.** The main button and every photo depend on a third-party host, and the resume downloads under a hash name. Needs the PDF and originals committed.

4. **Major (carried, owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" rests on one image, so "46 simulated orbits" has nothing to compare with. Method also says the surrogate model was built "to reduce training time" and never gives the reduced time.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research the Home intro names and links first, and it has no method or outcome.

6. **Minor (new in this report, designer). On tablet the lead project's subjects drop to the bottom of an empty column.** Home, 820 to 979px, both themes, with or without the picture. "01 / Start here / 46 simulated orbits" sits at the top right, then 194 to 271px of nothing, then "Space / Controls" alone beside the foot of the picture (246px at 820 with a stand-in image; `agents/shots/index-tablet-dark.png`). At 819px and 980px the same labels are together (2 to 34px apart), and every other row keeps them together. Items set far apart read as unrelated or get missed (NN/g, proximity), and it looks like a layout break on the first project. Cause: `.row.plate-row .tags .kinds{margin-top:auto}` in the 621 to 979px block of `assets/style.css`. Fix: remove that rule, so the subjects follow the stamp as on other rows, and check 820 and 979px.

7. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid reports no coefficient values or fit error.

8. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text and no caption; Google asks for descriptive alt text and filenames. The Aerobraking reward and Sysid model equations are images only (WCAG 1.4.5).

9. **Minor (carried, owner). The burn scale has no unit.** Aerobraking, Setup: thirteen values from −1.0 to 1.0 with no m/s or other unit. Do not guess it.

10. **Minor (carried, owner action). robots.txt and the K favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

11. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

12. **Nit (new on Tethered, designer). Printed project pages can end on a near-empty sheet.** With stand-in images and fallback fonts, on A4: Aerobraking's 7th sheet and Tethered's 4th hold only the footer; Hasselhoff's 4th holds only "Code" and the footer. Real image ratios will move the breaks. A print-only cap on figure height (for example `max-height` in mm on figure images) would shorten these pages; keep the written-out LinkedIn and GitHub addresses.

13. **Nit (designer). One caption kept the old wording.** Aerobraking, Result: the quote now says "the burns the agent chose", but the replay figure below is still captioned "The PPO agent's inputs replayed...".

14. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

## Good, must not regress
- Stamps only on the three outcome rows.
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- Lead row at desktop and phone: picture, summary and labels read as one unit.
- Honest wording: "simulated orbits", "not to scale", "has not yet been tested in a large body of water".
- Quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.
- 404 links working from nested addresses; About printing on two sheets.
- Projects readable with JavaScript off; with images blocked, equations become labelled links and no empty boxes are left.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds. Cycle 307 did what it said. For the designer there is one visible tablet fault (6) and two small tidy-ups (12, 13). What would change a recruiter's or professor's judgement still needs the owner: current status, his role on each project, the comparison figures, a local resume and images, captions and units.

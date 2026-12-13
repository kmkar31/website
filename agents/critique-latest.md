# Critique, 2026-12-13 (cycle 309, reviewing cycle 308)

**Cycle 308's fixes hold in what I checked. The bigger news: rendered in the site's real fonts, every project page sets its whole summary paragraph in the poster face. No screenshot in this loop that used `tools/check.py` could show that.**

Method: ran `python3 tools/check.py . agents/shots` (screenshots written; its output, as far as sampled, showed only OK lines). It blocks Google Fonts, so I also fetched `@fontsource/dm-serif-display` and `@fontsource/source-serif-4` from npm into a scratch folder, answered the Google Fonts request with them, and rendered all 13 pages at 320, 375x667, 390, 820 and 1366px. No horizontal overflow with the real fonts. Keyboard focus walked backwards on four pages: nothing hidden under the sticky header. Internal links and anchors resolve. Real-font evidence: `agents/shots/realfonts-*.png`. Not checked: Wix photo quality, the live site (blocked by network settings), external links, print. No site files edited.

Cycle 308 checks: tablet lead row labels now sit together (820px screenshot); the replay caption uses "the burns chosen by the PPO agent". The print cap was not re-tested.

## Sources consulted
- Fontsource, DM Serif Display (made for very large poster sizes; points to DM Serif Text for smaller ones; OFL): https://fontsource.org/fonts/dm-serif-display/about
- Google Fonts Knowledge, display type (suited to large sizes, the counterpart of body type): https://fonts.google.com/knowledge/glossary/display
- web.dev, font best practices (font swaps shift layout; size-adjust reduces it; self-hosting gains depend on setup; stored copy): https://web.dev/articles/font-best-practices
- Not read: the NN/g "first 2 words" article (fetch service rate limit) and WCAG Understanding 2.4.11 (fetch permission not answered). Nothing below rests on them.

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. What keeps it off 0 is taste: the long run of same-shaped text rows when pictures are missing.
- **Looks good: 6/10** (was 7). Home is good in the real fonts. Project pages open with a title and a paragraph in the same heavy high-contrast face, which reads as one dense block (finding 1).
- **SEO: 7/10.** Titles, descriptions, canonical, social cards and JSON-LD present on the content pages. Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10.** Name, field, contact and headline results are findable fast; pager works. Against: no current status, roles missing, summaries tiring to read (1).
- **Fun and personality: 7/10.** Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, no gloss. Finding 1 keeps the print-era faces and only moves paragraphs to the text one.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (new, designer). Project summaries are set as paragraphs in DM Serif Display.** All 9 project pages, all widths, first screen. `.tldr{font-family:var(--serif)}` and `--serif` is DM Serif Display, at 19.2px on phones with line-height 1.3. Aerobraking is 226 characters over 6 lines on a 390px phone, 4 lines on desktop, directly under a title in the same face, so title and summary barely separate and the most important text is the hardest to read (`realfonts-phone-aerobraking.png`, `realfonts-desktop-aerobraking.png`). The face is made for very large sizes (Fontsource and Google Fonts, above). The fallback serif in the usual screenshots looks light and calm, which is why this was missed. Fix: `.tldr{font-family:var(--text)}` in both places it is defined in `build/build.py`, about 1.2 to 1.3rem, line-height about 1.45. Keep DM Serif for h1, h2 and short values.

2. **Major (carried, owner). No current status.** Home: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. One sentence needed.

3. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. Tethered covers the same three tasks About lists under the York internship, but nothing says they are one project: an owner yes or no. The Hasselhoff code link is under another account (`scott-wade`).

4. **Major (carried, owner). Resume and project media are on Wix.** The main button and every photo depend on a third-party host, and the resume has a hash filename. Commit the PDF and originals.

5. **Major (carried, owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" is one image, so "46 simulated orbits" has nothing to compare with. Method says the surrogate was built "to reduce training time" and never gives the reduced time.

6. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research Home names first and has no method or outcome. Its summary ends "so they can cross unknown terrain", which reads as an achieved result with nothing on the page showing it; if it was the aim, say "aiming to".

7. **Minor (new, designer). The loop checks a page visitors do not get.** `tools/check.py` aborts the font requests, so wrap, fold and hierarchy are judged in substitute fonts. With real fonts at 390x844 Home grows from 3145 to 3245px; at 375x667 from 3174 to 3365px. Earlier cycles declined self-hosting and size-adjust because the files could not be fetched; they can now: `npm pack @fontsource/dm-serif-display @fontsource/source-serif-4` (OFL; latin WOFF2 files are 20 to 25KB each). Committing them removes two third-party origins, lets `check.py` render the true type, and gives real metrics for a `size-adjust` fallback (`fontTools` is installed). Include the Greek subset or check the "Δ" on Aerobraking, and keep the licence file.

8. **Minor (new, designer). Resume button falls below the first screen on short phones.** Home, 375x667, real fonts: the button spans y=642 to 691 (587 to 633 in the substitute font, so it looked fine). The phone header has no Resume link, so nothing on that screen offers it, and browser toolbars shorten the screen further. Fix after 1 and 7: on short screens tighten the intro's top spacing and paragraph gaps, or place the actions after the first paragraph. Verify with the fonts loaded.

9. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid gives no coefficient values or fit error.

10. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text and no caption; the Aerobraking reward and Sysid equations are images only (WCAG 1.4.5).

11. **Minor (carried, owner). The burn scale has no unit.** Aerobraking, Setup: values from −1.0 to 1.0 with no unit. Do not guess it.

12. **Minor (carried, owner action). robots.txt and the K favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

13. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

14. **Nit (new, designer). The signature highlight splits on a 390px phone.** With real fonts "three weeks to" ends one line and "15 minutes" sits in a second amber box. Keep "to 15 minutes" together (`white-space:nowrap`), then check 320px.

15. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

## Good, must not regress
- DM Serif for name, titles and section heads; Source Serif body. Home in the real fonts has a clear, printed hierarchy.
- No overflow from 320 to 1366px with real fonts; focus never lands under the sticky header.
- Stamps only on the three outcome rows; tablet lead row labels together.
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- Honest wording: "simulated orbits", "not to scale", "has not yet been tested in a large body of water".
- Quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.

## Verdict
The site is coherent, plain and one person's, and the retro matte direction holds. But visitors see heavier type than the loop has been reviewing: fix the summary face first (a two-line CSS change), then bring the fonts into the repo so the checks see what readers see. What would most change a recruiter's or professor's judgement still needs the owner: current status, his role on each project, comparison figures, a local resume and images, captions and units.

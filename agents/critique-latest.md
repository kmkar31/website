# Critique, 2026-12-13 (cycle 311, reviewing cycle 310)

**Cycle 310's fixes hold. I found nothing new above Nit. What still limits the site is owner content: current status, his role on each project, comparison figures, local media.**

Method: `python3 tools/check.py . agents/shots` ran (the tail of its output was all OK). I looked at a sample of screenshots: Home (phone and desktop light, tablet dark), About (three widths), Aerobraking, Snake, ARGUS, Tethered, Hasselhoff, Quadrotor, Sysid, Tricycle, Raftar, Projects, 404 and four social cards. Served over HTTP at `/website/` with Wix blocked, I also measured the header at 16 widths and four default font sizes, the About anchors, WCAG text-spacing overrides on every page, titles, headings and JSON-LD, and two pages with JavaScript off. Not checked: Wix photos, the live site, external links, print. No site files edited.

Cycle 310 checks: the header is one row (57 to 61px) at every measured width from 320 to 1366px at 16px, and 61 to 65px from 621px up at 20 and 24px (on phones at those sizes it can take two rows, but then scrolls away). About#experience and #education open clear of it at 664 and 768px. The Hasselhoff tables match at 390, 621, 768 and 1366px. The Home social card now has clear space above the drawing box.

## Sources consulted
- Google Search Central, title links (descriptive, concise, distinct per page, brand lightly; no hard length limit): https://developers.google.com/search/docs/appearance/title-link
- WCAG 2.2 Understanding 1.4.12, Text Spacing (content must survive 1.5 line height, 0.12em letter and 0.16em word spacing without loss): https://www.w3.org/WAI/WCAG22/Understanding/text-spacing
- Google Search Central, ProfilePage structured data (`mainEntity.name` required; description, image and sameAs recommended): https://developers.google.com/search/docs/appearance/structured-data/profile-page

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradient text or buttons, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp, the 404 line that links to the submarine. What keeps it off 0 is taste: a long run of same-shaped rows.
- **Looks good: 7/10** (was 6). The tablet masthead is fixed. Type pairing, rules and the warm palette are consistent in both themes. Against: Home after row 01 is eight text-only rows, and I could not judge the photos.
- **SEO: 7/10** (unchanged). Titles are distinct with the name at the end, per Google's advice. Canonicals, social cards, JSON-LD (ProfilePage has the recommended description, image and sameAs) and heading order are in place. Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 7/10** (was 6). Name, focus, lead project, resume and LinkedIn are quick to find. Against: no current status, roles missing on several pages.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, paper tones, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home's subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. One sentence is needed.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. Tethered resembles the York internship on About, but nothing says they are one project. The Hasselhoff code link is under another account (`scott-wade`).

3. **Major (carried, owner). The lead project's comparison has no text numbers.** "Against traditional methods" is one image, so "46 simulated orbits" has nothing to compare with, and the reduced training time is never given.

4. **Major (carried, owner). Resume and project media are on Wix.** The main button, every photo and the JSON-LD portrait depend on a third-party host, and the images have hash filenames. Commit the PDF and originals; that also allows width and height on project images.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research Home names first and has no method or outcome. ARGUS is three sentences and one picture.

6. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid gives no coefficient values or fit error.

7. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder alt text and no caption; the reward and Sysid equations are images only (WCAG 1.4.5).

8. **Minor (carried, owner). The burn scale has no unit** (Aerobraking, Setup), and the quadrotor drawing's "0.8 m circle", "random" start and "origin" still await the confirmation asked for in cycle 306.

9. **Minor (carried, owner action). robots.txt and the favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

10. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

11. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

12. **Nit (new, designer, taste). The marker band leaves a gap before its full stop.** Home, all widths: it reads "15 minutes ." because `.hl` has `padding:0 3px` and the period sits outside the span. Put the period inside the band, or trim the right padding.

13. **Nit (new, designer, extreme settings only). The sticky header can still cover a linked heading.** At a 32px default font, 664px wide, it is two rows (121px) against an 80px `scroll-padding-top`; 32px was not in the new header check, which stops at 24px. With WCAG text-spacing overrides at 320px it grows to 101px. No content is lost, so 1.4.12 is not failed. If cheap, make the header static when it would wrap; otherwise leave it.

Not reopened: the ARGUS line drawing is on its social card only; cycle 260 removed it from the page with a stated rule, and I accept that.

## Good, must not regress
- One-row header from 320 to 1366px at 16px, and from 621px up with default fonts to 24px.
- DM Serif for name, titles and section heads; Source Serif for summaries and body; fonts served from the repo.
- No horizontal overflow or clipped text under text-spacing overrides.
- Projects list and Hasselhoff page stay readable with JavaScript off.
- Stamps only on the three outcome rows; tablet lead row labels together.
- Home intro in running prose, Resume as the only filled button, the two result links on phone.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.

## Verdict
Coherent, plain and clearly one person's, and the retro matte direction holds. All four quality axes are now at 7, and I see no designer work that would move any of them much: findings 12 and 13 are small polish. What would change a recruiter's or professor's judgement needs the owner, in this order: one line on current status, his role and year on each project, the comparison figures, a local resume and images, then captions and units.

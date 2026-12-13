# Critique, 2026-12-13 (cycle 310, reviewing cycle 309)

**Cycle 309's fixes hold in what I checked. But with the real type, the header breaks into two rows on common tablet widths, including 768px, and then hides the heading that Home's "intern at Seagate" link jumps to.**

Method: `python3 tools/check.py . agents/shots` ran to completion (exit 0; the lines that are not plain "OK" that I sampled are blocked-Wix-image notes). I looked at a sample of its screenshots, not all of them: Home (stub phone, 621, desktop; desktop light; phone dark), Aerobraking, Quadrotor, Snake, ARGUS, Hasselhoff, About, and two social cards. I also measured header height at every width from 621 to 1000px, tested anchor jumps at 768 and 820px, walked focus backwards on five pages, and read titles, headings and JSON-LD on every page. Not checked: Wix photos, the live site, external links, print. No site files edited.

Cycle 309 checks: summaries are now in the text face and read calmly; fonts load from the repo; the marker band stays whole; the Snake summary says "with the aim of"; the short-phone Resume check passes.

## Sources consulted
- WCAG 2.2 Understanding 2.4.11, Focus Not Obscured (Minimum) (AA: a focused item must not be entirely hidden by a sticky header; scroll-padding is technique C43): https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html
- Nielsen Norman Group, sticky headers (keep them as small as possible; a header that takes much of the screen works against readers): https://www.nngroup.com/articles/sticky-headers/
- MDN, scroll-padding-top (set the offset to the fixed header's height; first part of the page read): https://developer.mozilla.org/docs/Web/CSS/scroll-padding-top

## Scores
- **AI-tell: 2/10** (unchanged; no tell moved). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. What keeps it off 0 is taste: a long run of same-shaped rows.
- **Looks good: 6/10** (unchanged). Summaries are much better. At 621 to 664 and 761 to 811px the masthead looks broken (finding 1).
- **SEO: 7/10.** Titles, descriptions, canonical, social cards, JSON-LD and heading order are in place. Against: hash-named images on a third-party host, "image 1 of 3" alt text, no host-root robots.txt.
- **UX: 6/10** (was 7). Tablet header and hidden anchor heading (1), no current status (2), roles missing (3).
- **Fun and personality: 7/10.** Dry and specific; the Hasselhoff stamp is still the best touch.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, hard offset shadow, double rules, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (new to the loop, designer). The header wraps to two rows on tablets and covers anchored headings.** All pages, widths 621 to 664px and 761 to 811px (measured at every width), which includes 768 and 810px portrait tablets.
   - The sticky header grows from 61px to 113 to 125px. The second row starts at the left with a stray vertical rule (`.header-tools{border-left}`) before "Resume (PDF)". Evidence: `agents/shots/tablet768-header.png`; the stub `*-narrowtab.png` shots (621px) show it too.
   - `scroll-padding-top` is 80px. At 768px, tapping "intern at Seagate" on Home opens About with the "Experience" heading wholly under the header (heading at y=80 to 124, header ends at 125); `#education` does the same. Evidence: `agents/shots/tablet768-seagate-anchor.png`. Shift+Tab also leaves the top 45px of list rows covered. That is partial, so 2.4.11 AA still passes; the hidden headings are the real fault (MDN, NN/g above).
   - Why the checks miss it: they measure at 390, 820 and 1366px; 820 is just past the broken range.
   - Fix, tested by injecting CSS: extend the compact masthead query from `max-width:760px` to `819px`, and add `@media (min-width:621px) and (max-width:679px){.brand-name{display:none}}` (the K stays). That gave no wrapped header at any width from 621 to 1000px. If hiding the name is unwanted on project pages at those widths, the byline breadcrumb used on phones could be extended with it. Add a `check.py` assertion: header under 80px at 621, 664, 768 and 810.

2. **Major (carried, owner). No current status.** Home's subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. One sentence is needed.

3. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. Tethered resembles the York internship on About, but nothing says they are one project. The Hasselhoff code link is under another account (`scott-wade`).

4. **Major (carried, owner). Resume and project media are on Wix.** The main button and every photo depend on a third-party host, and the images have hash filenames. Commit the PDF and originals; that also allows width and height on project images.

5. **Major (carried, owner). The lead project's comparison has no text numbers.** "Against traditional methods" is one image, so "46 simulated orbits" has nothing to compare with, and the reduced training time is never given.

6. **Major (carried, owner). ARGUS and Snake pages are thin.** Snake is the research Home names first and has no method or outcome. ARGUS is three sentences and one picture.

7. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; Sysid gives no coefficient values or fit error.

8. **Minor (carried, owner). Images carry meaning with no text.** Snake, Raftar and ARGUS photos have placeholder or empty text and no caption; the reward and Sysid equations are images only (WCAG 1.4.5).

9. **Minor (carried, owner). The burn scale has no unit** (Aerobraking, Setup). Do not guess it.

10. **Minor (carried, owner action). robots.txt and the favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

11. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

12. **Nit (new, designer). Hasselhoff's two ruled tables differ in width at 621px.** "How a round goes" is 543px wide and "Design" 581px, so their rules end at different places. They match at 390, 820 and 1366px.

13. **Nit (new, designer, taste). Home social card is crowded at bottom right.** In `assets/og.png` the drawing box starts about 12px under the date line while the rest of the card has generous space. Move it down or shrink it.

14. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

## Good, must not regress
- DM Serif for name, titles and section heads; Source Serif for summaries and body.
- Fonts served from the repo, so the checks render what readers see.
- One-row header at 390, 820 and desktop; landscape phones let it scroll away.
- Stamps only on the three outcome rows; tablet lead row labels together.
- Home intro in running prose, the marker band unbroken, Resume as the only filled button, the two result links on phone.
- Honest wording: "simulated orbits", "not to scale", "with the aim of", "has not yet been tested in a large body of water".
- Quadrotor top view and aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.

## Verdict
Coherent, plain and clearly one person's, and the retro matte direction holds. The one thing the designer should fix now is the tablet masthead: it looks unfinished on the most common portrait tablet and hides the heading a Home link promises. It is a few lines of CSS plus a width check. What would most change a recruiter's or professor's judgement still needs the owner: current status, his role on each project, comparison figures, a local resume and images, captions and units.

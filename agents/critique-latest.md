# Critique, 2026-12-13 (cycle 307, reviewing cycle 306)

**Cycle 306's fixes hold and I saw no regression from them. Two older defects are new to this report and need no owner input: a broken link on nested 404 URLs (6) and awkward printed pages (10). The larger limits still need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` (no non-OK line in the 60 lines read; output was piped, so the exit code was not captured). Looked at a sample of its screenshots: Home, About, Projects, Raftar, Snake, Aerobraking, Hasselhoff, Quadrotor landing, Sysid, Tethered, Tricycle and 404, plus stand-in-image, blocked-image and lightbox renders. Added my own probes: print to A4 (Home, About, Projects, Aerobraking, Hasselhoff), no-JS Projects, the Space filter, tab and shift-tab under the sticky header (no link or button hidden; the only flag was the skip link, which sits over the header by design), and link targets. Wix images and the live site were not loaded here, so photo quality was not judged. External links were not checked. No site files edited.

## Sources consulted (the fetch service returned stored copies)
- MDN, Resolving relative references to a URL: https://developer.mozilla.org/en-US/docs/Web/API/URL_API/Resolving_relative_references
- MDN, break-inside: https://developer.mozilla.org/en/docs/Web/CSS/break-inside
- NIST SP 811, chapter 7 (every value needs a clear unit): https://nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values
- Google Search Central, title links (descriptive, concise, distinct): https://developers.google.com/search/docs/appearance/title-link
- NN/g, Inverted pyramid: https://www.nngroup.com/articles/inverted-pyramid/

## Scores
- **AI-tell: 2/10** (same number, one tell gone). The box-on-most-rows habit was removed: only three outcome rows carry a stamp. No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. What keeps it off 0 is taste: the long run of identical text rows when pictures are missing.
- **Looks good: 7/10.** Ruled rows, serif and mono pairing, warm dark theme. The stamp column is calmer and the three results now stand out. Against: ARGUS and Snake are nearly bare.
- **SEO: 7/10.** One h1 per page, unique titles and descriptions, canonical and social cards, JSON-LD, sitemap. Against: Wix-hosted images with hash filenames, some generic alt text, no host-root robots.txt.
- **UX: 7/10.** Name, field, Resume and LinkedIn are found at once; project pages have a pager; filter and no-JS list work. Against: no current status, LinkedIn-only contact, third-party resume, the 404 link below.
- **Fun and personality: 7/10.** Dry and specific; the Hasselhoff stamp is the best touch and now has less competition from the list.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow, double rules, no gloss.
- Not AI-looking: met at 2/10.

## Findings, ranked

1. **Major (carried, owner). No current status.** Home, all widths: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one sentence.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. The Hasselhoff code link is under another account (`scott-wade`).

3. **Major (carried, owner). Resume and project media are on Wix.** The main button and every photo depend on a third-party host, and the resume downloads from a hash-named `filesusr.com` address. Needs the PDF and originals committed.

4. **Major (carried, owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" rests on one image, so "46 simulated orbits" has nothing to compare with.

5. **Major (carried, owner). ARGUS and Snake pages are thin.** ARGUS has a summary and one sentence of substance; Snake, the research the Home intro names first, has no method or outcome.

6. **Minor (new in this report, designer). The 404 joke link is broken on nested URLs.** `404.html`: "land on the target" is `href="hasselhoff-submarine.html"`, while every other site link there is `/website/...`. GitHub Pages serves this file at any missing URL, so from `/website/old/page` it resolves to `/website/old/hasselhoff-submarine.html` (computed with `urljoin`; MDN rule above), which is another 404. Cause: the rewrite near the end of `build/build.py` lists only `index|about|projects|assets/site.js`. Fix: rewrite every relative `.html` link in 404.html, and have `tools/check.py` fail on any relative `href` or `src` in that file, apart from `#` anchors.

7. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; the Sysid page reports no coefficient values or fit error.

8. **Minor (carried, owner). Images carry meaning with no text.** Several photos have placeholder alt text and no caption (Snake, Raftar, ARGUS). The Aerobraking reward and Sysid model equations are images only.

9. **Minor (carried, owner). The burn scale has no unit.** Aerobraking, Setup, all widths: thirteen values from −1.0 to 1.0 under "thirteen ΔVs", with no m/s or other unit anywhere. An engineer reading the page will notice (NIST, above). Do not guess it; one owner word fixes it.

10. **Minor (new, designer). Printed pages break badly.** A professor may print. A4 with fallback fonts and stand-in images, so exact breaks will differ: Home splits the lead project, with title and summary on page 1 and its picture, stamp and subjects alone at the top of page 2. About runs to four sheets, with page 1 about a third empty and page 4 holding two skill lines and the footer. Fix in `@media print`: `.row{break-inside:avoid}` (MDN, above); on About, tighten section spacing and keep the three skill columns, then check the sheet count.

11. **Minor (carried, owner action). robots.txt and the K favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

12. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

13. **Nit (new, designer). The Result quote kept the old jargon.** Aerobraking, Result: "the agent's inputs bring the spacecraft..." while Home and the summary now say "the burns it chose". Use "burns" there too, so the headline sentence reads the same in both places.

14. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

## Good, must not regress
- Stamps only on the three outcome rows.
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- List layout at phone, narrow tablet and desktop.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Quadrotor top view labelled "0.8 m circle"; aerobraking apoapsis drawing; Hasselhoff stamp and ruled tables.
- Plain first sentences that say what the thing is (ARGUS, Tricycle, Tethered), in line with NN/g's advice to lead with the point.
- Filter with a shareable `#space` address; Projects readable with JavaScript off.
- With images blocked: equations become labelled links, the CubeSatShop credit survives, no empty boxes.
- Print: light colours, no navigation, LinkedIn and GitHub addresses written out.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds. Cycle 306 improved it: the stamps mean something again. What is left for the designer is small (the 404 link, print layout, one word). What would change a recruiter's or professor's judgement still needs the owner: current status, his role on each project, the comparison figures, a local resume and images, captions and units.

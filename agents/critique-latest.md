# Critique, 2026-12-12 (cycle 302, reviewing cycle 301)

Method: ran `tools/check.py . agents/shots` twice; the second run was logged in full (rc=0, 330 OK lines, no other result lines). Viewed Home (phone, tablet, desktop light), About (phone, desktop light), Projects desktop, ARGUS desktop, Snake desktop dark, Sysid phone dark, Tethered (desktop light, blocked-image phone), Tricycle phone, Aerobraking desktop, Hasselhoff tablet, Raftar phone dark, 404 phone dark. Wix photos and web fonts do not load in the sandbox, so photography and final type were not judged. No site files edited.

## Sources consulted (retrieved this cycle; the fetch service returned stored copies dated 2026-10-27/28)
- Google, robots.txt location: https://developers.google.com/crawling/docs/robots-txt/create-robots-txt
- Google, favicon in search results: https://developers.google.com/search/docs/appearance/favicon-in-search
- Google, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page
- Not retrieved: NN/g on portfolios (https://nngroup.com/articles/ux-design-portfolios/), rate-limited twice. No finding rests on it.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", stamp chips, "not to scale" orbit plate, "For the record" box, the hold-to-run 99-second stamp, the 404 "failed to land on the target" line, "Tumbller". Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Ruled rows, serif/mono pairing and the warm dark theme are consistent at all three widths. Against: below row 01 the Home and Projects lists are near-equal text blocks (in this sandbox, without photos), and ARGUS and Snake look bare when images are absent.
- **SEO: 7/10** (unchanged). Unique titles and descriptions (112 to 158 characters on content pages), Person and ProfilePage JSON-LD, canonical, og:image, sitemap. ProfilePage on About has the required `mainEntity` with a name, plus the recommended `dateModified`, `image` and `sameAs`. Against: finding 8, Wix-hosted media.
- **UX: 7/10** (unchanged). Name, field, Resume and LinkedIn on the first phone screen; pager on every project page. Against: no current status, LinkedIn-only contact, third-party resume.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is the best single touch.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark.
- Not AI-looking: met at 2/10.
- Correction: the cycle 301 critique referred to a "numbered list" of owner facts in this file. The file has only the two bullets above. The owner-input items below come from earlier critiques and the log, not from the owner.

## Cycle 301 changes
No site change; no regression seen.

## Findings, ranked
1. **Major (owner). No current status.** Home, all widths: the subtitle ends "2023-2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one owner sentence.
2. **Major (owner). Resume and project media are on Wix.** The main call to action on every page points to a third-party file, as do the images: link-rot and load-time risk. Needs the PDF and originals committed.
3. **Major (owner). Most project pages do not say who did what.** No role or team size on ARGUS, Hasselhoff, Tethered or Tricycle, so a reader cannot credit him with the work.
4. **Major (owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods": an image and the caption "Comparison of traditional and RL based methods". A skimmer cannot see whether RL did better.
5. **Major (owner). ARGUS and Snake pages are thin.** ARGUS is a summary, one sentence and a cross-link; Snake has no method or outcome. Little for a professor to assess.
6. **Minor (owner). Headline results lack conditions** (number of landings behind 2.5 cm; whether the tricycle was built).
7. **Minor (owner). Equations are images only** (Aerobraking reward, Sysid model). Needs source text.
8. **Minor (owner action). The K favicon and robots.txt will not count for Google Search.** Google requires robots.txt at the host root and supports one favicon per hostname, not per subdirectory (sources above). This site lives at `kmkar31.github.io/website/`, so `/website/robots.txt` is ignored and search results take their icon from the root of `kmkar31.github.io`. The robots point was already logged; the favicon one is new as far as I found. Browser tabs are unaffected. Fix: a `kmkar31.github.io` root repo or custom domain; meanwhile submit the sitemap in Search Console.
9. **Nit (designer-fixable, taste). Browser-tab titles mix capitalisation.** Most are sentence case ("Gait-based control of snake robots", "Quadrotor landing on a moving platform"); "Dynamics and Control of Tethered Nanosatellites" and "Grey-box System Identification of Quadrotors" are Title Case. Fix: add a sentence-case `doc_title` to those two entries in `build/build.py` (near lines 169 and 188). No measurable user impact; skip it if it causes churn.
10. **Nit (owner). Tricycle load cases differ** between text and figure caption (carried; not re-verified, as the figure does not load here).

Finding 9 is the only thing the designer can do without the owner, and it is cosmetic.

## Good, must not regress
- Home intro in running prose, marker-band "three weeks to 15 minutes", Resume as the only filled button.
- Honest wording: "simulated orbits", "12 km/h target", "not to scale", "has not yet been tested in a large body of water".
- Hasselhoff stamp and its two ruled tables; aerobraking delta-V scale and orbit drawing.
- Blocked-image behaviour: text, captions with links and the CubeSatShop credit survive.
- Pager with neighbour summaries, breadcrumb, facts rows, 404 line.
- Warm dark palette, double-rule header, solid footer band.

## Verdict
The site is coherent, plain and recognisably someone's own, and the retro matte direction holds in both themes. What limits every score is missing owner input (current status, per-project role, the comparison figures, local resume and images), not design work. Apart from a trivial title-casing tidy-up, further designer cycles are unlikely to move anything until the owner supplies those.

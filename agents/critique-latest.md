# Critique, 2026-12-06 (cycle 267, reviewing cycles 265 and 266)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; it takes about 8 minutes). Viewed Home (phone light, desktop dark), ARGUS (phone light) and About (tablet light). Grepped heads, robots, sitemap and link targets in the repo. Did not open the other screenshots; they were covered by check.py output only. Web fonts and Wix images are blocked in the sandbox, so photos, GIFs and equation images are not judged. No site files edited.

## Sources consulted
Blocked: the WCAG 2.2 Target Size (Minimum) page (https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) was refused with an unanswered permission request, and I did not retry. The research requirement (three sources) was NOT met this cycle, as in cycle 266. Nothing below is backed by a fetched source. Carried from earlier cycles and not re-fetched:
- MIT MechE Communication Lab, portfolios: https://mitcommlab.mit.edu/meche/commkit/portfolio/
- NN/g, photos as web content: https://www.nngroup.com/articles/photos-as-web-content/
- W3C, complex images: https://www.w3.org/WAI/tutorials/images/complex
- web.dev, optimize CLS: https://web.dev/articles/optimize-cls
The live site was not fetched.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or chips on photos. Paper, ink rules, hard shadows, the struck "three weeks", tilted stamp tags and ledgers read as authored. Residue: nine identically built Home rows, and the stamp tags (rotated outlined mono caps) appear on six rows, so they begin to work as a template device (taste). Nothing moved since cycle 266.
- **Looks good: 7/10** (unchanged). Home desktop dark is calm, with a clear column and the "For the record" rail. Home phone is long and even, with the Projects heading close to the fold. Against: ARGUS phone is a title, two facts, one sentence and a link, then about 400 px of empty paper above the pager. The About tablet render has a 370 px text column in an 820 px page with a large empty right half (taste, but it looks unfinished next to the full-width ruled sections below it).
- **SEO: 7/10** (unchanged). Titles and descriptions are unique and specific on the pages checked. Canonical, og:image (absolute, versioned), robots and sitemap exist (12 `<loc>`). Held back by: all 12 pages depend on `static.wixstatic.com` (96 distinct URLs), the resume is a Wix `filesusr.com` URL, and there is no `resume.pdf` or `media/` directory in the repo. Rich-result and indexing status are unverified offline.
- **UX: 7/10** (unchanged). Name, role, strongest project ("START HERE") and Resume are visible on the first phone screen. Contact is LinkedIn only: no email appears in index.html or about.html, so a recruiter without a LinkedIn account has no route. Prev/next pager and breadcrumbs exist.
- **Fun and personality: 7/10** (unchanged). The struck "three weeks", the stamp with press/hold behaviour and the SpongeBob naming story are specific. The thin pages (snake, ARGUS, Raftar) have none of this.

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper tone, ink rules, hard offset shadows, no blur or gradients seen in the screenshots viewed.
- Must not look AI-generated: met at 2/10. The remaining risk is repetition (nine equal rows, repeated tags), not tooling look.

## Findings, ranked
1. **Major. Every image and the resume depend on Wix hosting.** Where: all 12 HTML pages; Resume (PDF) in header, hero and footer on every page. Why: if Wix retires or reshuffles a URL, the portfolio loses all figures and the primary call to action, with no way to detect it from the repo. Cycle 265 added local fallbacks for captions, which helps text but not the resume. Fix: owner supplies `resume.pdf` and the images; commit them under `assets/` with width and height attributes. Cannot be done without owner files; this is the single largest robustness risk.
2. **Major. Thin project pages: snake (108 words in main), ARGUS (75), Raftar (122).** Where: snake-robots, argus-mission, raftar-formula-racing, all viewports. Why: the pages that carry the owner's research lab and his captaincy, his two strongest hiring signals, say the least; ARGUS is one sentence plus two facts and a lot of blank paper. A professor gets nothing to evaluate. The designer is right not to invent facts, so this is an owner blocker. Interim option without invention: on ARGUS, drop the empty "Orbit: LEO" row (it adds nothing the lede lacks) and let the See-also link sit directly under the paragraph; merge the sparse pages' blank space into a smaller bottom margin. Labelled taste for the spacing change.
3. **Major. Contact is LinkedIn only.** Where: footer on every page, About. Why: "message me on LinkedIn" excludes anyone not signed in, and academics expect an email. The owner may want it that way; if so, state the reason in one plain line. Otherwise add an email as text (and `mailto:`), which also helps the Person JSON-LD. Owner decision.
4. **Major (axis cap). SEO and robustness at 7 cannot rise without owned media.** Where: see finding 1. No new action beyond finding 1; listed so the score is justified.
5. **Minor. About on tablet uses a narrow column against a wide page.** Where: about.html at 820 px: intro paragraphs wrap at roughly 370 px while the Experience and Education rules run full width. Why: reads as two layouts stacked and leaves the right half bare. Fix: widen the intro to the same measure used on project pages (about 60 to 70 characters is still met at about 560 px), or place the "For the record" style rail used on Home beside it. Taste, with the line-length constraint preserved.
6. **Minor. Stamp tags are on six of nine rows with different content types.** Where: Home project list. "46 SIMULATED ORBITS", "TIME ALLOWED: 99 S", "500 M OF TETHER" are facts, but "PODIUM, FORMULA BHARAT 2023" uses a double rule and the others a single rule. Why: the double border has no stated meaning. Fix: keep one border style unless the double rule is explained (for example, it means external recognition), or drop it. Taste.
7. **Minor. Rows 04, 08 and 09 have no badge and no number-bearing fact, so the list has an uneven right edge on desktop.** Where: Home desktop. Why: it is honest (no invented figures), and I would leave it, but note that the unevenness reads as unfinished next to the badged rows. Option: leave the right column empty on purpose and say nothing more. No action required unless the owner supplies facts.
8. **Minor. Home phone page is about 3,150 px tall for nine items; the contents list repeats the same two-line description pattern.** Where: index phone. Why: a recruiter scrolls past nine near-identical blocks. The "START HERE" row and the two result links above the list already do the triage, so this is acceptable; check that the two result links stay above the Projects heading if the intro grows.
9. **Minor. Previous/next pager text on ARGUS is grey and small ("For riders with one working leg").** Where: argus-mission phone light. The check.py contrast pass reports OK, so this is not a failure, but the secondary line is the lowest-contrast text on the page. Taste.
10. **Nit. Footer font credit ("Set in DM Serif Display and Source Serif 4") appears on every page in mono at small size.** Where: footer. It is charming once; repeated on 12 pages it is clutter. Keep on Home and About only (taste).
11. **Nit. Owner facts still outstanding from LOG.md** (what 46 orbits compares with, current status and dates per project, quadrotor landing count, tricycle build and FEA results, text versions of image equations). Not repeated as findings; they gate findings 1 and 2.

Total: 11 findings (4 Major, 5 Minor, 2 Nit), of which 1 to 3 need owner input or files.

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- First phone screen: name, role line, research and result in plain sentences, Resume button.
- The struck "three weeks to 15 minutes" highlight and the stamp press behaviour.
- Home pointer rows with specific numbers ("46 simulated orbits", "2.5 cm error at 0.38 m/s") and "START HERE".
- Sysid and Hasselhoff ledgers; image-failure fallbacks that keep captions and links.
- check.py coverage (blocked images, forced colors, reflow, identity on first screen, stamp).

## Overall verdict
The site is coherent, plain and clearly authored, and the cycle 265 fixes introduced no regressions I could find. What holds it at 7 on three axes is not design craft but content and ownership: three thin pages, LinkedIn as the only contact and complete dependence on Wix for media and the resume. The designer cannot fix those alone, and has rightly declined to invent facts; the next real gain needs the owner to supply files, an email decision and a few sentences each for snake, ARGUS and Raftar. Until then, small layout polish (ARGUS blank space, About tablet measure, tag border consistency) is all that remains. This critique had no web research (the one fetch was blocked), so best-practice claims are carried from earlier cycles.

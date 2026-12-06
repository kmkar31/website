# Critique, 2026-12-06 (cycle 269, reviewing cycle 268)

Method: ran `python3 tools/check.py . agents/shots` (rc=0, no failing lines; it needs about 8 minutes). Viewed Home phone light, Home desktop dark, About tablet light, ARGUS phone dark and snake desktop light. Counted words per page and grepped titles, mailto, og tags and Wix URLs. Wix images are blocked in the sandbox, so photos and equation images are not judged. The Raftar, tether, sysid, Hasselhoff and 404 screenshots were not opened this cycle, so nothing below is claimed about them from sight. No site files edited. The live site was not fetched.

## Sources consulted
WebSearch worked this cycle but returned result lists only. I did not open the pages, so the points below rest on the titles and on earlier cycles, not on read text:
- https://www.w3.org/WAI/WCAG22/Understanding/text-spacing (found by search, not opened)
- https://developers.google.com/search/docs/appearance/structured-data/profile-page (found by search, not opened)
- https://web.dev/articles/social-discovery (found by search, not opened)
- https://uxdesign.cc/ever-wonder-how-recruiters-look-at-your-design-portfolio-cc8dd1ecb698 and https://www.toptal.com/designers/ux/ux-portfolio-tips-recruiter (search hits on what recruiters scan for, not opened)
- Earlier cycles: https://mitcommlab.mit.edu/meche/commkit/portfolio/ , https://www.nngroup.com/articles/photos-as-web-content/ , https://www.w3.org/WAI/tutorials/images/complex , https://web.dev/articles/optimize-cls
Honest status: the three-source requirement is met in the letter (three URLs located) and not in substance (none read). Treat the claims as carried from earlier cycles.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip, card trio or floating chips. The paper tone, ink rules, hard shadows, struck "three weeks", tilted stamps and ledgers read as authored. Residue: nine identically built Home rows (a deliberate contents list, taste), and the generic snake lead-in ("A snake robot coordinates many joints at once, so it can reach places other machines cannot"), which would fit any snake-robot page. Tells moved since last cycle: none.
- **Looks good: 7/10** (unchanged). Home desktop dark is calm and well ordered: large serif name, mono kicker, "For the record" rail, ruled rows with right-hand stamps. Home phone is even. Against: the About tablet text column leaves roughly 30% of the width empty (the intro is capped near 57ch, so this is a reasoned choice, but it reads lopsided next to the full-width Experience rules below). ARGUS phone is a title, one sentence, a heading, one sentence and a link, with a large gap before the pager. Snake desktop is similar. The thin pages feel unfinished next to Home and About.
- **SEO: 7/10** (unchanged). Titles are unique and descriptive on all 12 pages, including a noindex 404. The og:image is absolute with a version query, and robots.txt, sitemap and JSON-LD exist. Held back by hotlinked media (finding 1) and by pages with almost no indexable text (finding 2). Some titles are plain names (Raftar, Hasselhoff, tricycle) with no descriptor. I cannot verify indexing or rich-result status offline.
- **UX: 7/10** (unchanged). The first phone screen shows name, degree, research, the Seagate result, Resume and LinkedIn, and the two result links are good triage. Project pages have breadcrumbs and a previous/next pager. Contact is LinkedIn only and there is no `mailto` in any page.
- **Fun and personality: 7/10** (unchanged). The struck "three weeks", the stamps and the Hasselhoff name story are specific. The newer pages have no equivalent moment. Ideas are in finding 9.

## Owner critique items (user-critique.md)
- Retro, matte: met. Flat paper and ink tones, rules, hard offset shadows, no blur or gradient in the five screenshots viewed.
- Must not look AI-generated: met at 2/10. The remaining risk is repetition and the generic snake prose, not a tooling look.

## Findings, ranked
1. **Major. Images and the resume depend on Wix hosting.** Where: every project page and Home (2 to 8 `wixstatic` URLs per page); Resume (PDF) in the header, hero and footer. Why: one URL change on Wix removes every figure and the main call to action, and nothing in the repo can detect it. `assets/` holds only the site script, the stylesheet and og images. Fix: owner supplies `resume.pdf` and the images, committed under `assets/` with width and height attributes. Owner blocker, open since cycle 1.
2. **Major. Thin pages: snake (108 words in main), Raftar (122), ARGUS (73).** Where: those pages, all viewports. Why: they carry the lab research and the captaincy, his strongest signals, and say the least. The snake lede and the one paragraph under it hold no result, no method and no problem he hit. Designer is right not to invent. Owner needs three or four specific sentences each (what he implemented, what was measured, what went wrong). An interview-style Q and A in his own words would also work.
3. **Major. Contact is LinkedIn only.** Where: footer on every page, About. Why: it excludes anyone without LinkedIn, and academics expect an email. Owner decision. If LinkedIn-only is intended, say so in one plain line.
4. **Major (axis cap). Looks good, SEO and UX sit at 7 for the reasons in 1 to 3.** Raised per the below-7 rule only where a score is under 7; none are, so this is a note that three axes cannot pass 7 without owner input. No separate action.
5. **Minor. ARGUS and snake pages have large empty bands and a lone sentence.** Where: ARGUS phone (about 120 px of blank paper between the "See also" line and the pager), snake desktop. Why: reads as unfinished. Cycle 268 declined this as intentional pinned-footer spacing, which is sound for the footer; the gap I mean is inside main above the pager. Taste. Fix: tighten the main bottom padding on pages with under ~150 words.
6. **Minor. ARGUS "Approach" label plus h2 "Visual orbit determination" introduces a single sentence.** Where: ARGUS phone. Why: a two-level heading block for one line is heavier than its content. Fix: fold the approach into the lede or drop the heading.
7. **Minor. About text column on tablet is narrow against full-width sections.** Where: About tablet 820 px. Why: the right third is empty in the intro while Experience spans the full width, so the page rhythm changes. Taste; the line length is correct. A small ruled "At a glance" rail (degree, years, lab) in that space, using facts already on the page, would use it. Same trade-off as before, so do not widen the text.
8. **Minor. Titles of Raftar, Hasselhoff and the tricycle carry no descriptor.** Where: `<title>` of those three. Why: search snippets for "Hasselhoff Submarine" will not say robotics or student project. Fix: "Hasselhoff Submarine: joystick-controlled mini submarine | Karthik Karumanchi" style, using words already in the page.
9. **Minor. Fun is concentrated on Home and one project.** Where: snake, ARGUS, Raftar. Ideas grounded in repo facts: on Raftar, give the stamp a plain aside about the RFR23 podium; on the tricycle page, a hover on the four-bar linkage heading; on ARGUS, a one-line "no GPS, no ground station" aside styled like the Home stamps. Each must carry a fact, not decoration. Trade-off: do not add more stamps to rows that have no stated number.
10. **Nit. Rows 04, 08 and 09 on Home have no stamp.** Uneven right edge, honest. No action.
11. **Nit. Home phone is long.** Nine blocks. The "START HERE" tag and two result links triage it. Recheck only if the intro grows.
12. **Nit. Pager secondary line is small and pale.** Contrast passes; deliberate hierarchy. No action.
13. **Nit. Owner facts still outstanding** (46-orbit baseline, status and dates per project, quadrotor trial count, tricycle build and FEA results, text versions of equation images). They gate findings 1 and 2.

Total: 13 findings (3 Major plus one axis note, 5 Minor, 4 Nit).

## Good and must not regress
- Retro matte system in both themes: paper tone, double rules, hard offset shadows, no blur.
- Home first screen, the "For the record" rail and the nine ruled rows with stamps.
- The struck "three weeks to 15 minutes" highlight, mirrored on About.
- Home pointer rows with specific numbers ("46 simulated orbits", "2.5 cm error at 0.38 m/s") and "START HERE".
- Sysid and Hasselhoff ledgers, and image-failure fallbacks that keep captions and links.
- Breadcrumb plus previous/next pager on project pages.
- check.py coverage (blocked images, forced colors, reflow, identity on first screen, stamp).

## Overall verdict
The site is coherent, plain and clearly authored, and cycle 268 changed nothing, so no regression is possible from it. Three axes stay at 7 because of content and ownership, not craft: three thin pages, LinkedIn as the only contact, and all media plus the resume hosted on Wix. The designer has correctly declined to invent facts. The next real gain needs the owner to send image and PDF files, decide on an email, and write a few specific sentences each for snake, Raftar and ARGUS. Smaller layout work (empty bands on thin pages, ARGUS heading weight, descriptive titles) is optional polish. Research this cycle located sources but did not read them, so best-practice claims are carried from earlier cycles. Raftar, tether, sysid, Hasselhoff and 404 were not visually reviewed.

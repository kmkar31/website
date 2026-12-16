# Critique, 2026-12-16 (reviewing cycle 327)

**Cycle 327 changed no site files (HEAD cde221c only logs). The site is stable, plain and authored-looking, with no regressions. What is left is content only Karthik can supply, plus the Wix hotlinks. One item is now date-sensitive: the home page still shows "2023-2025" with no status, and it is December 2026.**

Method: `python3 tools/check.py --quick . <scratch>/shots` finished in about 4 minutes with no non-OK lines (212 screenshots). I looked at Home phone light and About desktop dark, and read sitemap, robots, titles and Wix references in the repo. Wix images are blocked in the sandbox (environment limit), so photo crops are unjudged. Not checked: live site, resume PDF, external links, screen readers, other pages' screenshots this cycle (no new claim about them).

## Sources consulted
- https://www.nngroup.com/videos/ux-portfolios-hiring/ (fetched). Only the summary was available: NN/G asked 200+ hiring managers what they want, and expectations differ for junior and senior candidates. No transcript, so I draw no specific rule from it.
- WebSearch results (not fetched) pointing to NN/G, NYU Tandon "Building a portfolio" and others; I cite none of their content.
Three fetched sources were not reached again; findings rest on screenshots and repo HTML. Owner action: allow w3.org, web.dev, developer.mozilla.org for the critic, or drop the three-source rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Struck "three weeks", stamped results and the plate drawings are specific. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, double rules, DM Serif plus Source Serif and mono hold together in both themes; About dark is calm and well ruled. Against: Home phone is about 6500 px tall and rows 04 to 09 are text only after the one plate on row 01; About dark has a wide empty band to the right of the Experience and Education bullets (taste; the column is capped at 760 px by design).
- **SEO: 7/10** (unchanged). Unique titles, one h1, per-project og images under assets/, sitemap (12 URLs, lastmod) and robots.txt with a sitemap line, JSON-LD per earlier cycles. Against: about 40 Wix references in the HTML, `alt=""` on Home thumbnails (width/height are set at 96), CLS and LCP unverified once Wix images return. Title "Hasselhoff Submarine: a joystick-driven game" calls a submarine a game; low risk but a search snippet will read oddly (Minor).
- **UX: 7/10** (unchanged). Phone first screen: name, affiliation, intro, Resume and LinkedIn. About has dated rows, breadcrumbs, pager. Against: LinkedIn is the only contact route, no availability or status, no role per project.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second stamp, "not to scale" drawings. Snake and ARGUS have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink rules, hard shadows, faint grain; no blur or gradient in the shots, both themes.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines where they need owner facts.

## Findings, ranked
1. **Major, status and dates are stale-looking.** Where: Home line "Carnegie Mellon University, 2023-2025" and About "(2023-2025)", with today at December 2026 and an empty STATUS slot. A recruiter cannot tell if he is graduated, employed or searching. Not invented here; Karthik must give one line (for example "Graduated May 2025; now at X" or "Open to roles from Y"). Role and year per project are also missing (only Raftar says "I captained"). Needs owner.
2. **Major, Snake page is the weakest page for the lead claim.** Home calls snake robots his CMU research and START HERE sits on aerobraking instead; the Snake page has no figure, result or method detail. Needs his results, figure or video. Also reconsider whether row 01 should be Snake (owner choice; the lede and the START HERE row point at different projects).
3. **Major, media and resume hotlinked from Wix.** Wix references remain in 12 of 13 HTML files plus the Resume button. If Wix changes URLs or blocks hotlinking, figures and the resume vanish; it is the one thing a recruiter definitely wants. Needs original files under assets/ with real alt text and dimensions.
4. **Major, contact is one channel (LinkedIn).** Footer on every page. A professor without LinkedIn has no route. Owner's call; trade-off is spam against reachability (a JS-assembled mailto with a visible fallback is the common compromise).
5. **Major, ARGUS is one idea in two sentences.** "Aims to work out where it is" leaves it unclear whether it flew, and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 have no result stamp.** Only rows 01 to 03 do. Ask for one-line results for Snake, Tethered, Tricycle.
7. **Minor, short project pages leave bare paper (Snake, ARGUS).** Taste; content is the fix, not decoration.
8. **Minor, Hasselhoff `<title>` says "game".** Suggest "Hasselhoff Submarine: a four-thruster mini submarine with a joystick" or similar, using the page's own facts.
9. **Minor, `alt=""` on Home thumbnails.** Acceptable while row link text names the project; re-verify when images are re-hosted.
10. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`; the full run exceeds a session. Owner to add `--quick` (designer may not edit it).
11. **Fun idea, repo facts only:** one anecdote from Karthik (a gait that failed, a Hasselhoff run that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit and tether plates with "not to scale" captions.
- START HERE and stamped results on rows 01 to 03.
- About: dated rows, outcome-led bullets, ruled skills columns, "On this page" index.
- Breadcrumbs plus previous/next with blurbs; no dead ends.
- Retro matte system in both themes; hard shadows, no blur; dark footer band.
- One h1 per page, unique titles, per-project og images, sitemap, robots.txt.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and the no-change responses of recent cycles were right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The one change in urgency is time: with the calendar at December 2026, an undated "2023-2025" and no status line now costs more than it did. The gain comes from a status line, per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

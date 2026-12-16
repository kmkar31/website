# Critique, 2026-12-16 (reviewing cycle 324)

**Cycle 324 changed no site files. The site is stable, plain and authored-looking, with no regressions. What is left is content only Karthik can supply, plus the Wix hotlinks.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion (exit 0, no non-OK lines). The full run (no `--quick`) was not attempted; the previous critic found it exceeds 10 minutes. I looked at Home phone light and Snake phone light. I did not open the other ~210 screenshots. Wix images are blocked in the sandbox (environment limit), so I cannot judge thumbnails or photo crops. Counted in the repo: 159 `wixstatic` URLs across the HTML (17 on Home), sitemap has 12 URLs, robots.txt present, one JSON-LD block on every page. Not checked: the live site, the resume PDF, external links, screen readers.

## Sources consulted
Fetches of https://web.dev/articles/optimize-cls and https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html were refused (permission request not answered, so I did not retry). A WebSearch returned only result titles, including https://www.nngroup.com/videos/ux-portfolios-hiring/ and https://www.uxdesigninstitute.com/blog/hiring-managers-ux-portfolio/, and I did not open them. **The three-source requirement is unmet again; I cite no fetched content.** Findings rest on screenshots and repo HTML. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or drop the requirement.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. The intro is plain and specific; the struck "three weeks", the orbit drawing and the stamped results are authored. Not 0 because rows 04 to 09 on Home share one identical shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, double rules, DM Serif with Source Serif and mono hold together. Home phone has a clear order: name, affiliation, intro, buttons, drawing row. Against: the Snake page is a headline, a lead, one sentence and a link, then a lot of bare paper (about 500px of empty space above the pager at phone width). Home phone is about 6500px tall and rows 04 to 09 are text only.
- **SEO: 7/10** (unchanged). Unique titles, one h1, canonicals, sitemap, robots.txt and JSON-LD are in place. Against: 159 Wix URLs, `alt=""` on Home thumbnails, and image dimensions that I could not verify for CLS once Wix images return. Host-root favicon and robots.txt are host-limited (GitHub Pages project site).
- **UX: 7/10** (unchanged). Phone first screen shows name, affiliation, intro, Resume and LinkedIn. "START HERE", breadcrumbs, previous/next with a one-line blurb are good. Against: contact is LinkedIn only, no availability line, no role per project, and six of nine rows have no result stamp.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, struck "three weeks", the 404 joke and the "not to scale" drawings are memorable. The lead research (Snake) has none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink borders, hard shadows, faint grain; no blur or gradient in the shots I saw.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines on items 1 to 5; they need owner facts.

## Findings, ranked
1. **Major, owner facts missing: status, role and year per project, languages and software.** Where: Home and every project page. A recruiter asks "what did he personally do, and is he available?" Only Raftar says "I captained". Ask Karthik; do not invent.
2. **Major, Snake page is the weakest page for the strongest claim.** Where: snake-robots.html, phone. The Home intro leads with this research, but the page has no figure, result or method. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** 159 URLs plus the Resume button. If Wix changes URLs or blocks hotlinking, every figure and the resume vanish. Needs the original files under assets/ with width, height and real alt text (LCP, CLS and third-party risk).
4. **Major, contact is one channel (LinkedIn).** Where: footer, every page. A professor without LinkedIn has no route. By design; the owner should revisit (JS-built mailto with visible fallback, or a form; trade-off is spam against reachability).
5. **Major, ARGUS is one idea in two sentences.** Where: argus-mission.html. "Aims to" leaves it unclear whether it flew; no figure or own contribution. Needs owner facts before any drawing.
6. **Minor, Home list sorts by "has a number".** Rows 01 to 03 are stamped; 04 to 09 are not. Ask for one-line results for Snake, Tethered, Tricycle.
7. **Minor, bare paper on short project pages (Snake, ARGUS).** Taste. Content, not layout, is the fix; do not pad with decoration.
8. **Minor, `alt=""` on Home thumbnails.** Fine while row link text names the project; re-verify when images are re-hosted.
9. **Nit, tooling.** critic.md says to run `check.py` without `--quick`, but that exceeds a critic session. Add the `--quick` instruction to critic.md.
10. **Fun idea, repo facts only:** one concrete anecdote from Karthik (a gait that failed, a Hasselhoff drive that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks").
- Authored orbit and tether drawings with "not to scale" captions.
- "START HERE" on row 01 and the stamped results.
- Breadcrumbs plus previous/next on project pages; no dead ends.
- Retro matte system in both themes; hard shadows, no blur.
- One h1 per page, unique titles, sitemap, robots.txt, JSON-LD.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and cycle 324's no-change response was right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The gain now comes from his status and per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

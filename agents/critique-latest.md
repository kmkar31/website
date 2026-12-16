# Critique, 2026-12-16 (reviewing cycle 325)

**Cycle 325 changed no site files. The site is stable, plain and authored-looking, with no regressions. What is left is content only Karthik can supply, plus the Wix hotlinks.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion (about 4 minutes, no non-OK lines). The full run (no `--quick`) was not attempted; earlier critics found it exceeds a session. I looked at Home desktop light, Home phone dark, About desktop light and Snake tablet light. I did not open the other ~208 screenshots. Wix images are blocked in the sandbox (environment limit), so thumbnails and photo crops are unjudged. Not checked: the live site, the resume PDF, external links, screen readers.

## Sources consulted
Fetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was refused (permission request not answered; not retried, as instructed). No other source was fetched. **The three-source requirement is unmet again; I cite no fetched content.** Findings rest on screenshots and repo HTML. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or drop the requirement.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. The intro is specific; the struck "three weeks", the orbit drawing and the stamped results are authored. Not 0 because rows 04 to 09 on Home share one identical text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, double rules, DM Serif with Source Serif and mono hold together on Home and About at desktop; Home phone dark reads in a clear order. Against: Snake page at tablet is a headline, a lead, one sentence and a link, then about 350px of bare paper before the footer; Home phone is about 6500px tall with rows 04 to 09 text only.
- **SEO: 7/10** (unchanged). Unique titles, one h1, canonicals, sitemap, robots.txt and JSON-LD are in place. Against: 159 Wix URLs, `alt=""` on Home thumbnails, and image dimensions I could not verify for CLS once Wix images return.
- **UX: 7/10** (unchanged). Phone first screen shows name, affiliation, intro, Resume and LinkedIn. "START HERE", breadcrumbs and previous/next with a one-line blurb are good. Against: contact is LinkedIn only, no availability line, no role per project, six of nine rows have no result stamp.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, struck "three weeks", the 404 joke and the "not to scale" drawings are memorable. The lead research (Snake) has none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink borders, hard shadows, faint grain; no blur or gradient in the shots I saw, both themes.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines on items 1 to 5; they need owner facts.

## Findings, ranked
1. **Major, owner facts missing: status, role and year per project, languages and software.** Where: Home and every project page. A recruiter asks "what did he personally do, and is he available?" Only Raftar says "I captained". Ask Karthik; do not invent.
2. **Major, Snake page is the weakest page for the strongest claim.** Where: snake-robots.html, all sizes. Home intro leads with this research, but the page has no figure, result or method. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** 159 URLs plus the Resume button. If Wix changes URLs or blocks hotlinking, every figure and the resume vanish. Needs original files under assets/ with width, height and real alt text (LCP, CLS and third-party risk).
4. **Major, contact is one channel (LinkedIn).** Where: footer, every page. A professor without LinkedIn has no route. By design; owner should revisit (JS-built mailto with visible fallback, or a form; trade-off is spam against reachability).
5. **Major, ARGUS is one idea in two sentences.** Where: argus-mission.html. "Aims to" leaves it unclear whether it flew; no figure or own contribution. Needs owner facts.
6. **Minor, Home list sorts by "has a number".** Rows 01 to 03 are stamped; 04 to 09 are not. Ask for one-line results for Snake, Tethered, Tricycle.
7. **Minor, bare paper on short project pages (Snake, ARGUS).** Taste. Content, not layout, is the fix; do not pad with decoration.
8. **Minor, Home phone has two result links above "Projects"** ("Mars aerobraking...", "Quadrotor landing...") that repeat rows 01 and 02 directly below. Taste; they work as a 5-second skim, but on a 6500px page the duplication costs a screen of scroll. Consider keeping only if row 01 would otherwise be below the fold.
9. **Minor, `alt=""` on Home thumbnails.** Fine while row link text names the project; re-verify when images are re-hosted.
10. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`, which exceeds a critic session. Owner to add the `--quick` instruction to critic.md (designer may not edit it).
11. **Fun idea, repo facts only:** one concrete anecdote from Karthik (a gait that failed, a Hasselhoff drive that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" side column on desktop.
- Authored orbit and tether drawings with "not to scale" captions.
- "START HERE" on row 01 and the stamped results.
- About page: dated rows, outcome-led bullets, ruled skills columns, on-this-page index.
- Breadcrumbs plus previous/next on project pages; no dead ends.
- Retro matte system in both themes; hard shadows, no blur.
- One h1 per page, unique titles, sitemap, robots.txt, JSON-LD.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and cycle 325's no-change response was right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The gain now comes from his status and per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

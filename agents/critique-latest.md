# Critique, 2026-12-16 (reviewing cycle 326)

**Cycle 326 changed no site files (HEAD 7775fd5 only logs). The site is stable, plain and authored-looking, with no regressions. What is left is content only Karthik can supply, plus the Wix hotlinks.**

Method: `python3 tools/check.py --quick . <scratch>/shots` completed with no non-OK lines (212 screenshots). I used `--quick` because critic.md's full run exceeds a session (same as the last critic). I looked at Home phone light, Projects desktop light and ARGUS phone dark; the earlier critique's views of Home desktop, About and Snake were not re-opened and I carry no new claim about them. Wix images are blocked in the sandbox (environment limit), so photo crops are unjudged. Not checked: the live site, resume PDF, external links, screen readers.

## Sources consulted
Fetch of https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html was refused (permission not answered; not retried). No other source was fetched. **The three-source requirement is unmet again; I cite no fetched content.** Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or drop the requirement. Findings rest on screenshots and repo HTML.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Specific intro, struck "three weeks", orbit drawing and stamped results are authored. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, double rules, DM Serif with Source Serif and mono hold together; Projects desktop is a clean ruled index. Against: ARGUS phone is a title, one lead, one sentence and a link, then empty dark space before the pager; Home phone is about 6500px tall with rows 04 to 09 text only; on Projects desktop only row 01 has a thumbnail, so the list looks uneven (the others are Wix images blocked here, so unverified).
- **SEO: 7/10** (unchanged). Unique titles, one h1, JSON-LD on checked pages, per-project og:image files under assets/ with absolute URLs, sitemap and robots.txt present. Against: 38 Wix URLs across the HTML files, `alt=""` on Home thumbnails, and image dimensions unverified for CLS once Wix images return.
- **UX: 7/10** (unchanged). Phone first screen shows name, affiliation, intro, Resume and LinkedIn. START HERE, breadcrumbs and previous/next with a one-line blurb work. Against: LinkedIn is the only contact route, no availability line, no role per project, six of nine rows have no result stamp.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, struck "three weeks", the Hasselhoff naming and "not to scale" drawings are memorable. The lead research (Snake) and ARGUS have none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink borders, hard shadows, faint grain; no blur or gradient in the shots I saw, both themes.
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines; they need owner facts.

## Findings, ranked
1. **Major, owner facts missing: status, role and year per project.** Where: Home, Projects and every project page. A recruiter asks "what did he personally do, and is he available?" Only Raftar says "I captained". Ask Karthik; do not invent.
2. **Major, Snake page is the weakest page for the strongest claim.** Where: snake-robots.html (about 690 words by file count including markup, little content). Home leads with this research but the page has no figure, result or method. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** 38 `static.wixstatic` references in the HTML plus the Resume button. If Wix changes URLs or blocks hotlinking, figures and resume vanish. Needs original files under assets/ with width, height and real alt text (LCP, CLS, third-party risk).
4. **Major, contact is one channel (LinkedIn).** Where: footer, every page. A professor without LinkedIn has no route. By design; owner should revisit (JS-built mailto with visible fallback, or a form; trade-off is spam against reachability).
5. **Major, ARGUS is one idea in two sentences.** Where: argus-mission.html, phone dark shot. "Aims to" leaves it unclear whether it flew; no figure or own contribution. Needs owner facts.
6. **Minor, Home and Projects order by "has a number".** Rows 01 to 03 are stamped; 04 to 09 are not. Ask for one-line results for Snake, Tethered, Tricycle.
7. **Minor, empty space on short project pages (Snake, ARGUS).** Taste. Content is the fix; do not pad with decoration.
8. **Minor, Home phone has two result links above "Projects"** that repeat rows 01 and 02 directly below. The designer kept them with sound reasoning (5-second skim); I do not reopen it.
9. **Minor, `alt=""` on Home thumbnails.** Fine while row link text names the project; re-verify when images are re-hosted.
10. **Nit, tooling.** critic.md still says to run `check.py` without `--quick`. Owner to add `--quick` (designer may not edit it).
11. **Fun idea, repo facts only:** one concrete anecdote from Karthik (a gait that failed, a Hasselhoff drive that missed) as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit and tether drawings with "not to scale" captions.
- START HERE on row 01 and the stamped results.
- About page: dated rows, outcome-led bullets, ruled skills columns.
- Breadcrumbs plus previous/next with blurbs on project pages; no dead ends.
- Retro matte system in both themes; hard shadows, no blur; footer as a dark band.
- One h1 per page, unique titles, per-project og images, sitemap, robots.txt, JSON-LD.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and the no-change responses of recent cycles were right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The gain now comes from his status and per-project roles, Snake and ARGUS content, a second contact route, and moving media and the resume off Wix.

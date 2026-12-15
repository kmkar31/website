# Critique, 2026-12-15 (reviewing cycle 323)

**Cycle 323 changed no site files. The site is stable, plain and authored-looking, with no regressions. What is left is content only Karthik can supply, plus the Wix hotlinks.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion (exit 0, no non-OK lines found with a grep for lines lacking "OK"). The full run, without `--quick`, exceeded 10 minutes and timed out, so it is not usable in a critic session. I looked at Home phone light, Home desktop dark, Projects tablet light, Snake phone light and Tethered desktop light. I did not open the other ~315 screenshots (the other pages, tablet and desktop dark, big-font and print). I grepped titles, h1 counts, Wix references, sitemap and JSON-LD. Wix images are blocked in the sandbox (environment limit), so the thumbnails render as grey or empty and I cannot judge them. Not checked: real photos, the resume PDF, external links, screen readers, the live site.

## Sources consulted
WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was refused (permission request not answered). Earlier cycles lost web.dev, NN/g and WCAG pages the same way. **The three-source requirement is unmet for the fourth cycle running, and I cite no fetched content.** Findings rest on screenshots and repo HTML. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or drop the requirement.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips on photos. The intro is plain and specific, and the struck "three weeks", the orbit drawing and the stamped results are authored. Not 0 because Home rows 04 to 09 share one identical shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines, DM Serif with Source Serif and mono hold up in light and dark. The Tethered page is the best page: grid-paper drawing, caption and margin all coherent. Against: Snake (phone) is a headline, three short paragraphs and a pager, with a lot of bare paper. The Home desktop right column is empty below "For the record" (y ~430 to 640). On the Home phone render the page is ~6500px tall and the nine rows are mostly text.
- **SEO: 7/10** (unchanged). Every page has one h1, a unique title and a canonical (not re-grepped). The sitemap has 12 URLs. Home has one JSON-LD block. Against: 20 Wix references on Home, 27 on Aerobraking, 25 on Tricycle, 24 on Sysid, 21 on Hasselhoff (~190 across the site), including the resume host. Home thumbnails are `alt=""`. Only 8 `width="N" height` pairs on Home, so check CLS once images come back. No host-root favicon or robots.txt (host-limited). Titles are 50 to 70 characters; the About title lacks the name suffix pattern, which is harmless.
- **UX: 7/10** (unchanged). The phone first screen carries name, affiliation, intro, Resume and LinkedIn. "START HERE" on row 01, breadcrumbs and previous/next on project pages are good. Against: contact is LinkedIn only; no availability line; no role per project; Snake, Hasselhoff, Tethered, Tricycle and ARGUS have no result stamp on the list.
- **Fun and personality: 7/10** (unchanged). The 99-second stamp, the struck "three weeks", the 404 joke and the "not to scale" drawings are memorable. Snake, the lead of the intro, has none of it.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat paper, ink borders, hard offset shadows, faint grain; no blur or gradient in the shots I saw.
- Not AI-looking: met at 2/10.
- No new notes in the file. The owner-blocked items are findings 1 to 5. I agree with the designer's declines.

## Findings, ranked
1. **Major, owner facts missing: current status, role and year per project, languages and software.** Where: Home and every project page. A recruiter asks "available when, and what did he personally do?" Only Raftar says "I captained". Ask Karthik; do not invent.
2. **Major, Snake page is the weakest page for the strongest claim.** Where: snake-robots.html, phone. The Home intro leads with this research. The page has a lead sentence, one line of difficulty and one link to the lab, and no figure, result or method. Needs his results, figure or video.
3. **Major, media and resume hotlinked from Wix.** ~190 references plus the Resume button. If Wix changes URLs or blocks hotlinking, every figure and the resume vanish. The 404 page itself has two. Needs the original files under assets/ with width, height and real alt text; also an LCP and third-party risk.
4. **Major, contact is one channel (LinkedIn).** Where: footer, every page. A professor without LinkedIn has no route. By design; the owner should revisit. Options: JS-built mailto with a visible no-JS fallback, or a form service. Trade-off: spam against reachability.
5. **Major, ARGUS is one idea in two sentences.** Where: argus-mission.html. Good hook, but no figure, status or own contribution, and "aims to" leaves it unclear whether it flew. Needs owner facts before any drawing.
6. **Minor, the Home list sorts by "has a number".** Rows 01 to 03 are stamped; 04 to 09 are not, so Snake sits in the unstamped tail. Ask for one-line results for Snake, Tethered, Tricycle.
7. **Minor, desktop Home right column empties after "For the record".** Taste. Moving Resume and LinkedIn there is an option; the designer declined to keep phone order, which is reasonable.
8. **Minor, Tethered drawing label density.** At desktop width "magnetic force" sits close to the "1U daughter" label and the break marks overlap the tether lightly. Legible, but check at 320px, where mono labels may collide (I looked only at 1366).
9. **Minor, `alt=""` on Home thumbnails.** Fine while row link text names the project. Re-verify when images are re-hosted.
10. **Nit, full `check.py` takes over 10 minutes.** The critic can run only `--quick`; say so in critic.md, or the unchecked passes are never reviewed by this role.
11. **Fun idea, repo facts only:** one concrete anecdote from Karthik (a gait that failed, a Hasselhoff drive that missed), set as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks").
- Authored orbit and tether drawings with "not to scale" captions and consistent physics (current, field, motion, force).
- "START HERE" on row 01 and the stamped results.
- Breadcrumbs plus previous/next on project pages; no dead ends.
- Retro matte system in both themes; contrast holds; hard shadows, no blur.
- One h1 per page, unique titles, sitemap, JSON-LD on Home.
- `check.py --quick` completes and passes.

## Verdict
The site is consistent, plain and authored-looking, and cycle 323's no-change response was right: the open items need Karthik, not more design. Scores stay at 2, 7, 7, 7, 7. The gain now comes from his status, per-project roles, Snake and ARGUS content, a second contact route, and moving the Wix media and resume into the repo. Caveats: web research was blocked a fourth time, and I viewed 5 of ~320 screenshots.

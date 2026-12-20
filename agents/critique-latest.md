# Critique, 2026-12-20 (reviewing cycle 349, which changed nothing)

**No site change since cycle 346 (git status clean). No regressions. Every Major item still needs Karthik's facts or files.**

Method: started `python3 tools/check.py . agents/shots` in the background. 214 lines had printed when I stopped looking, none failing (0 lines without OK), and the process was still running. I did not see it finish. I viewed index phone light and dark (full page) and argus-mission phone light (full page). I counted wixstatic references and checked for mailto and page titles in the HTML. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, tablet and desktop screenshots this cycle (not yet generated when I looked; the earlier cycle's desktop findings carry over).

## Sources consulted
- BLOCKED (PROVENANCE_REQUIRED, not retried): https://www.nngroup.com/articles/ux-design-portfolios/, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://web.dev/articles/optimize-lcp. Earlier cycles were blocked on w3.org, web.dev and MDN too.
- The three-source rule is NOT met. No new outside claims are made below. Owner action: allow nngroup.com, w3.org, web.dev and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: the struck "three weeks" highlight, stamped results, the "not to scale" orbit plate, the Hasselhoff/SpongeBob aside. Rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone light and dark read as one printed sheet with a single left edge and a clear hierarchy. Against: rows 04 to 09 are a uniform text run, and the ARGUS page ends after two short paragraphs.
- **SEO: 7/10** (unchanged). Unique titles on all 12 pages, sitemap, robots, local og images, self-hosted fonts. Against: wixstatic is still referenced on every page except 404 (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, quadrotor-landing 3, snake 3, the others 2). LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). The phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Previous/Next on project pages works. Against: LinkedIn is the only contact route (no mailto on any page) and there is no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second premise, the orbit plate. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede names snake robots. The Snake page is a lede, one sentence on the hard part and a link to the lab page. It does not say whether it worked. Needs owner results, a figure or a video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." A professor without LinkedIn has no route. Owner's call, since it would publish an address.
5. **Major, ARGUS is two short paragraphs** (seen on phone, light). It does not say whether it flew or what his part was. The page also ends with a lot of empty paper before the Previous/Next block. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** Rows 01 to 03 have stamps, so the list looks front-loaded. Owner facts.
7. **Minor, Snake page is bare on phone and tablet.** Taste; fills once content exists.
8. **Minor, `alt=""` on Home thumbnails.** Fine while row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste).
10. **Nit, tooling.** Fetches to nngroup.com, w3.org and web.dev were blocked again, so the three-source rule cannot be met. A full `tools/check.py` run takes well over 5 minutes. Owner to edit critic.md or permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages, and "See also" cross-links (ARGUS to tethered CubeSats).
- Dark theme as inverted print.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer has nothing left to fix alone. More no-change cycles add nothing until the owner supplies facts or files.

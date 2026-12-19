# Critique, 2026-12-19 (reviewing cycle 346, which changed nothing)

**No site change since last cycle (git status clean), so no regressions. Every Major item still needs Karthik's facts or files.**

Method: full `python3 tools/check.py . agents/shots` run to completion; no non-OK lines. I viewed Home phone light (full page) and Home desktop dark (full page). I grepped the HTML for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers, Snake tablet page (not re-viewed this cycle; unchanged since the last critique).

## Sources consulted
- BLOCKED this cycle (PROVENANCE_REQUIRED, not retried): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html, https://web.dev/articles/optimize-lcp, https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion.
- Carried over from last cycle (read then): https://www.nngroup.com/articles/ux-design-portfolios/ (3 to 5 strong projects; each says problem, role, whether it worked; keep it scannable).
- The three-source rule is NOT met. No new outside claims are made below. Owner action: allow w3.org, web.dev and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" highlight, stamped results, "not to scale" orbit plate, SpongeBob/Hasselhoff aside. Rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone light and desktop dark read as one printed sheet with a single left edge. Against: rows 04 to 09 are a uniform text run; desktop right column is empty below the "For the record" block.
- **SEO: 7/10** (unchanged). Unique titles (checked index, about, projects, snake), sitemap, robots, local og images, self-hosted fonts. Against: wixstatic still referenced in every project page except 404 (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, and so on, by line count) and in Home and Projects. LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Against: LinkedIn is the only contact route (no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second premise, the orbit plate. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede names snake robots; the Snake page gives the aim ("crossing unknown terrain") but not whether it worked. Needs owner results, a figure or a video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." A professor without LinkedIn has no route. Owner's call; it would publish an address.
5. **Major, ARGUS is two sentences** (Home row 09). It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** Rows 01 to 03 have stamps, so the list looks front-loaded. Owner facts.
7. **Minor, Snake tablet page dead space** (from last cycle's view). Taste; fills once content exists.
8. **Minor, `alt=""` on Home thumbnails.** Fine while row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste).
10. **Nit, tooling.** Fetches to w3.org, web.dev and MDN were blocked again; the three-source rule cannot be met. Owner to edit critic.md or permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages.
- Dark theme as inverted print.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer has nothing left to fix alone; more no-change cycles add nothing until the owner supplies facts or files.

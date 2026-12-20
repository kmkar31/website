# Critique, 2026-12-20 (reviewing cycle 350, which changed nothing)

**No site change since cycle 346 (git status clean before and after my run). No regressions. Every Major item still needs Karthik's facts or files.**

Method: ran `python3 tools/check.py . agents/shots` in the background. It printed 216 lines, none failing (0 lines without OK), and was still running at about 7 minutes, so I stopped it (I had started it). I did not see it finish. I viewed index phone light (full page) and index desktop light (full page). I did not look at the other pages' PNGs this cycle; the argus and snake findings carry over from the earlier cycle's views. I counted wixstatic references per page, checked for mailto, page titles, og:image and JSON-LD in the HTML. Wix images are blocked in the sandbox (environment limit), so the thumbnail crops are unjudged. Not checked: the live site, the resume PDF, external links.

## Sources consulted
- BLOCKED (PROVENANCE_REQUIRED, not retried): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and https://web.dev/articles/optimize-lcp. The permission prompt went unanswered. I did not attempt WebSearch.
- The three-source rule is NOT met (zero sources read). No new outside claims are made below. Owner action: allow nngroup.com, w3.org, web.dev and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: the struck "three weeks" highlight, stamped results, the "not to scale" orbit plate, the Hasselhoff/SpongeBob aside. Rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop and phone read as one printed sheet with a clear hierarchy. Against: rows 04 to 09 are a uniform text run, and on desktop the "For the record" sidebar floats at the top right with empty paper below it.
- **SEO: 7/10** (unchanged). Unique titles (checked index and about), local og image on index, JSON-LD present on about and aerobraking (only the first three pages were counted), sitemap, robots. Against: wixstatic is still referenced on every page except 404 (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, quadrotor-landing 3, snake 3, the rest 2). LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). The phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Against: no mailto on any page, and no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second premise, the orbit plate. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is searching. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede links snake robots. The Snake page (seen in an earlier cycle) is a lede, one sentence on the hard part and a link to the lab page. It does not say whether it worked. Needs owner results, a figure or a video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." No mailto anywhere. A professor without LinkedIn has no route. Owner's call, since it would publish an address.
5. **Major, ARGUS is two short paragraphs** (seen in an earlier cycle). It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** Rows 01 to 03 have stamps, so the list looks front-loaded (visible in both screenshots). Owner facts.
7. **Minor, desktop home: "For the record" sidebar** sits alone in the right column beside the lede, with the right edge of the project list (x about 1167) wider than the sidebar rule (x about 1160). A 7px mismatch of right edges is small but visible against the otherwise strict left edge. Taste and a possible CSS check.
8. **Minor, `alt=""` on Home thumbnails.** Fine while row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
9. **Minor, About has no personal line** beyond CV facts (taste).
10. **Nit, tooling.** Source fetches were blocked again, and a full `tools/check.py` run takes over 7 minutes. Owner to edit critic.md or permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages, and "See also" cross-links.
- Dark theme as inverted print.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer has almost nothing left to fix alone (only finding 7, if it measures as a real mismatch). More no-change cycles add nothing until the owner supplies facts or files.

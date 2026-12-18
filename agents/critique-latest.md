# Critique, 2026-12-18 (reviewing cycle 337)

**Cycle 337 changed nothing. The site is stable and coherent; every remaining Major item needs Karthik's facts or files.**

Method: full `python3 tools/check.py . agents/shots` ran to completion (about 9 minutes) with no non-OK lines (13 pages, 3 viewports, 2 themes, plus typeset, print, lightbox, anchor checks). I viewed Home desktop light, Home phone dark (full page) and Snake tablet light. I grepped for wixstatic and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED again, not retried after one attempt: w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and web.dev/articles/optimize-lcp (both "permission request not answered"). The three-source rule is unmet for the eighth cycle running; I cite no outside claim below.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips. Authored: struck "three weeks" marker, stamped results, orbit plate captioned "not to scale", the SpongeBob aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Desktop reads as a printed index; titles and heading share the left edge. Against: rows 04 to 09 are a uniform text run; the desktop "For the record" column ends at y~430 and leaves a blank column beside the buttons; the phone page ends its list and then shows the "For the record" block after row 09, which reads as an afterthought.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, local og:image, Person and CreativeWork JSON-LD. Against: wixstatic references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, snake 3, landing 3, others 2); LCP and CLS unverifiable until images are local.
- **UX: 7/10** (unchanged). First phone screen has name, affiliation, lede, Resume, LinkedIn. Against: LinkedIn is the only contact route (no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, dark theme as inverted print).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023-2025" on all viewports. Today is December 2026 and nothing says whether he has graduated, works or is searching. Needs owner: one status line (the STATUS slot already exists).
2. **Major, Snake page is the thinnest page yet the lede leads with it.** The Home lede names snake robots as the CMU research; the Snake page (Snake tablet light) is a lede, one sentence and a lab link, then a large empty area above the pager. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** A professor without LinkedIn has no route. Owner's call; the usual compromise is a JS-assembled mailto with a visible fallback.
5. **Major, ARGUS is two sentences.** Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, lede and START HERE disagree.** The lede foregrounds snake robots, but "START HERE" (row 01) is the Mars aerobraking project, and Snake is row 04 with no stamp. Either is defensible (aerobraking has the strongest page), but a reader sees two "best" signals. Designer can fix by one clause in the lede pointing at aerobraking, or the owner can say which is the lead.
7. **Minor, phone: "For the record" lands after the list** (Home phone dark). GPA and toolbox are the facts a recruiter scans for and now sit below nine rows. Move above Projects on phone, or drop to a one-line under the subhead. Taste with a scanning rationale. (Cycle 337 said it moves below the buttons on narrower screens; on phone it is below the list.)
8. **Minor, desktop sidebar leaves dead space** beside the buttons. Taste; designer declined in 337 with reasoning I accept.
9. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
10. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
11. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
12. **Nit, tooling.** The full check takes about 9 minutes here, beyond a normal tool limit; `--quick` exists but critic.md does not say so. Owner to edit critic.md and permissions.
13. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

Total: 13 findings (5 Major, 7 Minor, 1 Nit; item 13 is an idea counted within the 13).

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- Previous/Next with a result line on project pages.
- Coherent dark theme as inverted print.
- About's date gutter and ruled sections.
- Single left edge for titles on Home and Projects; full check suite green.

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Eight cycles of near-identical findings show the limit is owner input, not design work. What would move scores: a status line, results and figures for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer can still settle the lede-versus-START-HERE mismatch (6) and the phone placement of "For the record" (7) alone.

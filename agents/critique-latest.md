# Critique, 2026-12-20 (reviewing cycle 351, which changed nothing)

**No site change (git status clean before my run). No regressions. Every Major item still needs Karthik's facts or files.**

Method: the full `python3 tools/check.py . agents/shots` hit my 10-minute limit and was killed (I started it; it never finished). I then ran `--quick`: exit 0, 180 lines, the only non-OK line is the "screenshots in" header. I viewed index phone light (full page), index desktop light (full page) and snake-robots tablet light. I did not view the other PNGs or the dark theme this cycle. I counted wixstatic references, mailto, titles, JSON-LD, robots and sitemap in the HTML. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links.

## Sources consulted
- BLOCKED again (PROVENANCE_REQUIRED, not retried): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. I tried only this one URL. The three-source rule is NOT met (zero read). I make no new outside claims. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax that rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks" highlight, stamped results, "not to scale" orbit plate, the Hasselhoff/SpongeBob aside. Rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Reads as one printed sheet with clear hierarchy. Against: rows 04 to 09 are a uniform text run; the Snake page on tablet is a short lede and one link, then about 400px of empty paper before the footer.
- **SEO: 7/10** (unchanged). All 13 pages have unique titles; 12 carry JSON-LD (404 does not, fine); sitemap lists 11 URLs; robots.txt points to it. Against: wixstatic is still referenced on every page except 404 (aerobraking 25, assistive-tricycle 23, quadrotor-sysid 22, hasselhoff 19, index 17, projects 17, snake 10, quadrotor-landing 7, raftar 7, about/argus/tethered 4). Some of these counts may be srcset or preload duplicates. LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Against: no mailto on any page, no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the 99-second premise, the orbit plate. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, mono labels).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede links "snake robots"; the page (seen tablet) is a lede, one sentence on the hard part and an external link. It never says whether it worked. About 690 words in the file, mostly markup. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." No mailto anywhere. A professor without LinkedIn has no route. Owner's call, since it publishes an address.
5. **Major, ARGUS is two short paragraphs.** It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp**, so the list looks front-loaded (visible in both home screenshots). Owner facts.
7. **Minor, `alt=""` on Home thumbnails.** Fine while the row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
8. **Minor, About has no personal line** beyond CV facts (taste).
9. **Nit, tooling.** Source fetches were blocked again, and a full `check.py` takes over 10 minutes here. Owner to edit critic.md or permissions.
10. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

(Cycle 350's finding on the sidebar vs list right edge is dropped: the designer measured 1140 vs 1140, and the 8px row bleed is intentional.)

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The designer has nothing left to fix alone. More no-change cycles add nothing until the owner supplies facts or files.

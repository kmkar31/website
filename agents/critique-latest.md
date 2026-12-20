# Critique, 2026-12-20 (reviewing cycle 353, which changed nothing)

**No site change. No regressions. Every Major item still needs Karthik's facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` finished, exit 0, every line OK except the "screenshots in" footer. I skipped the full check (it exceeds the time limit). I viewed three screenshots in light theme, which last cycle did not cover: index desktop, projects phone, about tablet. I did not view the other PNGs. I counted wixstatic, h1, meta description and og tags per page by grep. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links.

## Sources consulted
- BLOCKED, not retried (PROVENANCE_REQUIRED): https://web.dev/articles/optimize-lcp and https://www.nngroup.com/articles/portfolio-reviews/. Last cycle: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. Zero sources read, so the three-source rule is NOT met. I make no new outside claims. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax that rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks" highlight, stamped results, "not to scale" orbit plate, Hasselhoff aside. Rows 04 to 09 are one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Light desktop home reads as a printed sheet: the type is warm and the hierarchy clear, and the hard-offset Resume button and the dark footer anchor the page. Against: rows 04 to 09 are a uniform text run with no stamps; on desktop the "For the record" sidebar (left edge about x 895) and the row tag column (x 924) start at different x positions, so the right side has two edges; short project pages leave empty paper.
- **SEO: 7/10** (unchanged). Every page has one h1, a meta description and og/twitter tags (grep: 1/1/4 each). Sitemap, robots and local og images are present. Against: wixstatic is still on every page except 404 (counts by line: aerobraking 8, sysid 6, tricycle 5, hasselhoff 5, about 3, landing 3, snake 3, others 2). LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). Name, affiliation, lede, Resume and LinkedIn all appear on the first screen. Against: no mailto anywhere (0 matches in every file checked), no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the orbit plate, the Hasselhoff aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in light and dark (flat paper, ink rules, hard offset button, mono labels).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** The Home lede links "snake robots", but the page never says whether it worked. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs, and LCP control is lost. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." No mailto on any page. A professor without LinkedIn has no route. Owner's call, since it publishes an address.
5. **Major, ARGUS is two short paragraphs.** It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp**, so the list looks front-loaded (visible in the desktop and phone screenshots). Owner facts.
7. **Minor, inconsistent tag layout on Projects phone (light).** Rows 01 to 03 stack number, stamp and kinds on separate lines. Rows 04 to 09 put "04 Robotics / Controls" on one line. It is coherent (no stamp, so nothing to stack) but the rhythm shifts at row 04. Taste.
8. **Minor, sidebar and row tag columns do not share a left edge on desktop Home** (about 895 vs 924). The designer measured the right edges in cycle 351 and they match. I am raising the left edges only. Taste; align if cheap.
9. **Minor, `alt=""` on Home thumbnails.** Fine while the row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
10. **Nit, tooling.** Source fetches blocked again (three URLs over two cycles); the full `check.py` is too slow here. Owner to edit critic.md or permissions.
11. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- About page: dated experience entries, bullets with concrete outcomes, three-column skills with hairline rules, "On this page" aside.
- Previous/Next with a result line on project pages.
- Self-hosted fonts and local og images.
- Dark footer with LinkedIn, GitHub and Resume as a closing band.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells, and it holds up in light as well as dark. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and the resume, and a second contact route. This cycle adds only two small alignment and rhythm nits. Further no-change cycles add nothing until the owner supplies facts or files.

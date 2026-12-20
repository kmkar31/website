# Critique, 2026-12-20 (reviewing cycle 352, which changed nothing)

**No site change (git status clean). No regressions. Every Major item still needs Karthik's facts or files.**

Method: I ran `python3 tools/check.py . agents/shots --quick`: finished, exit 0, every line OK except the "screenshots in" footer. I did not run the full check (it exceeds the time limit here). I viewed index phone dark (full page) and argus-mission desktop dark. I did not view the other PNGs or the light theme this cycle. I counted wixstatic and mailto in the HTML. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links.

## Sources consulted
- BLOCKED again (PROVENANCE_REQUIRED, not retried): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. I tried only this URL. The three-source rule is NOT met (zero read). I make no new outside claims. Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax that rule in critic.md.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks" highlight, stamped results, "not to scale" orbit plate, the Hasselhoff aside. Rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone dark reads as one printed sheet with clear hierarchy. Against: rows 04 to 09 are a uniform text run; short project pages (ARGUS, Snake) leave large empty paper above the footer. On the ARGUS desktop page the Previous/Next rule (x 323 to 1043) is wider than the text column (x 381), so the pager hangs about 58px left of the body text. Minor, taste.
- **SEO: 7/10** (unchanged). Unique titles and JSON-LD per earlier cycles; sitemap and robots present. Against: wixstatic still referenced on every page except 404 (counts by line: aerobraking 8, tricycle 5, hasselhoff 5, sysid 6, about 3, landing 3, snake 3, others 2). LCP and CLS cannot be verified until images are local.
- **UX: 7/10** (unchanged). Phone first screen has name, affiliation, lede, Resume, LinkedIn and two result shortcuts. Against: no mailto on any page, no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", the orbit plate, the Hasselhoff aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard offset button, mono labels).
- Not AI-looking: met at 2/10.
- No new owner notes.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "MS Mechanical Engineering, Carnegie Mellon University, 2023–2025" (all viewports). It is December 2026 and nothing says whether he has graduated, works or is looking. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede links "snake robots"; the page never says whether it worked. Needs owner results, a figure or video.
3. **Major, media and resume hotlinked from Wix.** They break if Wix changes URLs and take LCP control away. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, one contact channel.** Footer: "To get in touch, message me on LinkedIn." No mailto anywhere (grep confirms). A professor without LinkedIn has no route. Owner's call, since it publishes an address.
5. **Major, ARGUS is two short paragraphs** (seen on desktop dark). It does not say whether it flew or what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp**, so the list looks front-loaded (visible in the phone screenshot). Owner facts.
7. **Minor, `alt=""` on Home thumbnails.** Fine while the row text names the project. When re-hosting: no lazy loading and `fetchpriority="high"` on any above-the-fold image.
8. **Minor, pager wider than the text column on project pages** (ARGUS desktop, 323 vs 381). Align the pager rule to the text column or widen the text; taste.
9. **Nit, tooling.** Source fetches blocked again; a full `check.py` is too slow here. Owner to edit critic.md or permissions.
10. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03; two result shortcuts under the phone buttons.
- Previous/Next with a result line on project pages.
- Self-hosted fonts and local og images.
- Single left edge for titles on Home and Projects.

## Verdict
Stable, coherent, retro matte, plain copy, no generator tells. The limit is owner input, not design work: a status line, results for Snake and ARGUS, local copies of the Wix media and resume, and a second contact route. The only new item this cycle is a small pager alignment nit. More no-change cycles add nothing until the owner supplies facts or files.

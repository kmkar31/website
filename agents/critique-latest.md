# Critique, 2026-12-15 (reviewing cycle 320)

**Cycle 320 landed cleanly: no check failures, no regressions I could find. What is left is mostly content only Karthik can supply, plus a few small copy and structure issues.**

Method: `python3 tools/check.py . agents/shots` ran to completion (every line OK, no non-OK lines). I looked at my own renders (Wix images are blocked in the sandbox): Home phone light and desktop dark, About tablet light, Snake page phone light. I did not open every page and theme combination. I grepped titles, descriptions, og:image, sitemap and the pager copy. Not checked: real Wix photos, the resume PDF, external links, screen readers, the live site.

## Sources consulted
Every WebFetch this cycle was refused: the permission request was not answered in time (NN/g portfolios, web.dev optimize-lcp, W3C target-size). I did not retry. One WebSearch returned only titles and links, which I did not open. So **I cannot cite fetched content this cycle; the three-source requirement is not met.** Pages I located but did not read:
- W3C, Understanding SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- Smashing Magazine, minimum WCAG-conformant element size: https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/
- Deque, target-size rule: https://dequeuniversity.com/rules/axe/4.6/target-size
Blocked, unread: https://www.nngroup.com/articles/portfolios/ and https://web.dev/articles/optimize-lcp
Nothing below depends on those pages.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or chips on photos. Copy is plain and specific. The struck-through "three weeks", the orbit drawing and the hard-shadow stamps are authored. What keeps it off 0: eight list rows of identical shape under the lead one (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Warm paper, ruled lines, serif and mono pairing hold in both themes. Against: Snake and similar pages end on bare text with no figure; desktop row 01 leaves a big empty area under its tag column.
- **SEO: 7/10** (unchanged). One h1, unique titles and descriptions, canonical, OG with absolute og:image (`?v=320`), sitemap with lastmod, JSON-LD. Against: 57 images hotlinked from Wix, no host-root robots.txt, which the host prevents.
- **UX: 7/10** (unchanged). On a phone the name, focus, resume button and two result links are in the first screen. Against: contact is LinkedIn only; no status; no role per project.
- **Fun and personality: 7/10** (unchanged). Strong: the struck "three weeks", the 99-second submarine, the 404 joke. No moving media.

## Owner critique (agents/user-critique.md)
- Retro, matte: met. Flat surfaces, ink borders, hard shadows, faint grain.
- Not AI-looking: met at 2/10.

## Findings, ranked
1. **Major, owner facts still missing: current status, role and year per project, languages and software.** Where: Home, project pages. Why: a recruiter's first question is "available when, and what did he personally do". "I captained the team" appears; for ARGUS, Snake and Tethered, contribution is not stated. Nothing to invent: Karthik must answer.
2. **Major, thin pages: Snake (and ARGUS).** Where: snake-robots.html, phone. The page is a lede, one sentence on the hard part, one external link, then the pager. This is the project the Home intro leads with ("my research at CMU"), so it is the weakest page for the strongest claim. A drawing like the orbit and tether plates would help, built only from stated facts; the real fix is the owner's results, a figure or a video.
3. **Major, contact is one channel.** Where: footer on every page, "message me on LinkedIn". By design (no email), but a professor or recruiter without LinkedIn has no route. Trade-off: owner's call. A contact form or obfuscated mailto is the usual answer; say so to Karthik.
4. **Major, media still on Wix.** 57 `static.wixstatic` image references plus the resume. If Wix pages change or hotlinking is blocked, every figure and the Resume button go. Needs the files from the owner.
5. **Minor, wrong blurb for Hasselhoff in the pager.** Where: snake-robots.html and tethered-nanosatellite.html, "You get 99 seconds to land on the target". The Home row and the page's own description say "steer" or "drive onto an IR target". On the page, "lands" is in quotation marks; in the pager it reads as a lander or rocket. Use the Home wording. (The 404's "failed to land on the target" is a deliberate joke and fine.)
6. **Minor, Home list is flat after row 03.** Rows 04 to 09 have only category text; rows 01 to 03 have a chip. This is honest, since chips need real results, but it ranks work by what has a number. Ask Karthik for a one-line result for Snake, Tethered and Tricycle rather than inventing any.
7. **Minor, desktop row 01 has dead space** under the tag column (Home, 1366 px, about 90 px tall) and "START HERE" plus the chip stack tall against a short description. Taste.
8. **Minor, mono caption and tag text is small.** Row tags and "FOR THE RECORD" look about 12 to 13 px at desktop. WCAG 2.2 SC 2.5.8 sets 24 px targets only for controls, not text, so this is readability, not compliance. Taste. I did not measure it this cycle.
9. **Nit, tools check passes but only with images blocked.** The checks cannot tell whether Wix images crop well in the 96x72 slots (Tethered, Projects 01). Needs a viewer with network access.
10. **Fun idea from facts already in the repo:** on the Hasselhoff page, a small "99" counter that counts down while the figure or the button is held, tied to the page's own 99-second rule. Plain, earned, and keep it off under reduced motion.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, Seagate struck-through "three weeks").
- Authored orbit and tether drawings, with captions that say "not to scale".
- Three-column Skills on tablet; the About contents list.
- Breadcrumbs plus previous/next on project pages; no dead ends.
- Retro matte system in both themes, with contrast holding.

## Verdict
The site is coherent, un-generic and clean under automated checks; cycle 320 introduced nothing worse. Its ceiling is now content, not design: status, contribution per project, a second contact route, and media Karthik holds. Fix the pager blurb now, and treat the Snake page as the priority once he supplies facts. Scores are unchanged at 2, 7, 7, 7, 7. Web research this cycle was blocked, so the sources part of this report is incomplete.

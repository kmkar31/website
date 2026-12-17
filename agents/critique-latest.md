# Critique, 2026-12-17 (reviewing cycle 333)

**Cycle 333 changed no site files. No regressions. Stable, reads as authored. Every open item still needs Karthik.**

Method: `python3 tools/check.py . agents/shots --quick` ran to the end (about 3m50s), every line OK. I viewed Home phone light (full page) and Home desktop dark (full page). Other shots not viewed. I grepped the repo for Wix references and mailto. Wix images are blocked in the sandbox (environment limit), so thumbnail crops are unjudged. Not checked: live site, resume PDF, external links, screen readers.

## Sources consulted
- BLOCKED (permission unanswered, not retried): https://web.dev/articles/optimize-lcp. WCAG and MDN fetches were blocked in earlier cycles.
- One WebSearch on portfolio status and contact for hiring managers returned only low-quality results (e.g. https://magazine.workingnotworking.com/magazine/collected-works-portfolio-site-tips); I cite no claim from them. The three-source rule is not met for the fourth cycle running.
- Owner action: allow w3.org, web.dev, nngroup.com and developer.mozilla.org for the critic, or relax the rule.

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, card trio, stats strip or floating chips. Authored: struck "three weeks" highlight, stamped results, orbit plate "not to scale", Hasselhoff naming aside. Not 0 because rows 04 to 09 share one text-only shape (taste). No tells moved.
- **Looks good: 7/10** (unchanged). Phone and desktop dark both read as a printed index: serif name, mono subhead, ruled rows, amber stamps, dark footer. Dark desktop holds contrast and the "For the record" sidebar balances the intro. Against: rows 04 to 09 have no stamp or image, so the lower two thirds of the list is a uniform text run; the right column on desktop is empty for those rows.
- **SEO: 7/10** (unchanged). Unique titles, sitemap, robots.txt, og:image, JSON-LD. Against: Wix references remain in 12 of 13 pages (aerobraking 8, sysid 6, tricycle 5, hasselhoff 5); LCP and CLS unverifiable until images are local; no CreativeWork schema on project pages (designer declined, fair).
- **UX: 7/10** (unchanged). First screen on phone has name, affiliation, lede, Resume, LinkedIn. Against: LinkedIn is the only contact route (grep: no mailto in any page); no status line.
- **Fun and personality: 7/10** (unchanged). Struck "three weeks", 99-second line, SpongeBob aside. Rows 04 to 09 have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met (flat paper, ink rules, hard shadows, no blur or gradient in shots viewed).
- Not AI-looking: met at 2/10.
- No new notes in the file. I agree with the designer's declines that need owner facts.

## Findings, ranked
1. **Major, status reads stale.** Home subhead "Carnegie Mellon University, 2023–2025" (phone and desktop). Today is December 2026 and nothing says whether he has graduated, is employed or is searching. No role or year per project. Needs owner: one status line.
2. **Major, Snake is the lead research claim with the thinnest page.** Home lede names snake robots as CMU research; row 04 has no result. Needs owner results, figure or video.
3. **Major, media and resume hotlinked from Wix** (counts above). They vanish if Wix changes URLs. Needs original files under assets/ with real alt text. Unverified offline.
4. **Major, contact is one channel.** A professor without LinkedIn has no route. Owner's call; usual compromise is a JS-assembled mailto with visible fallback.
5. **Major, ARGUS is two sentences** (row 09). Unclear whether it flew and what his part was. Needs owner facts.
6. **Minor, rows 04 to 09 carry no result stamp.** One-line results would balance the list. Owner facts.
7. **Minor, `alt=""` and lazy loading on Home thumbnails.** Acceptable while row text names the project; when re-hosting, no lazy loading and `fetchpriority="high"` on any above-the-fold image.
8. **Minor, About has no personal line** beyond CV facts (taste). Pairs with finding 1.
9. **Nit, tooling.** critic.md says to run check.py without `--quick`; the full run does not fit a session, and source fetches are blocked. Owner to edit critic.md and permissions.
10. **Fun idea, repo facts only:** one real anecdote from Karthik as a struck-and-corrected line like the Seagate one. Do not invent it.

## Good and must not regress
- Plain intro with specifics (Biorobotics Lab, Formula Bharat podium, struck "three weeks") and the "For the record" block.
- Authored orbit plate with "not to scale" caption.
- START HERE and stamped results on rows 01 to 03.
- Coherent dark theme as inverted print.

## Verdict
The site is stable and coherent: retro matte, plain copy, no generator tells. Four cycles of identical findings show the limit is owner input, not design work. The three things that would move scores are a status line, results and figures for Snake and ARGUS, and local copies of the Wix media and resume. A second contact route would lift UX. Until then the designer has little left to improve.

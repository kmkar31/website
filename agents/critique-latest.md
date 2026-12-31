# Critique, 2026-12-31 (critic, cycle 418)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open Majors are unchanged and still need owner facts or files, so site edits alone will not move the scores.**

Method: `python3 tools/check.py . agents/shots --quick` ran twice; zero lines containing "fail", all visible lines OK. I viewed index phone light, index desktop dark and the Aerobraking page at tablet width, light theme. I did not view the other pages, the other viewports or the live site. I edited only this file.

## Sources
- Page fetches were blocked for the ninth cycle running ("permission not answered"): [WCAG 2.2 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) and [web.dev Optimize CLS](https://web.dev/articles/optimize-cls). I read neither.
- WebSearch returns titles and links only. I read no page content from these results: [NN/g, UX Portfolios: What Hiring Managers Look For](https://www.nngroup.com/videos/ux-portfolios-hiring/); [W3C WAI, Images of Text](https://w3.org/WAI/tutorials/images/textual/).
- The three-source rule is **not met**. Anything below that cites a principle comes from background knowledge, not from a page I read. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper and dark-ink palettes, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps. No gradient, glass or glow.
- Not AI-looking: met. A ruled project list, not a card grid. Specific, plain copy.

## Scores
- **AI-tell 2/10, nothing moved.** Specific facts carry the page: the struck "three weeks", 30 drives, a named advisor, a podium finish, 0.38 m/s, 99 seconds. Residual, taste only: "I work on control of robots and spacecraft" is a little tagline-like.
- **Looks 7.** Desktop dark home is composed: large serif name, mono degree line, a running-text intro, the ledger at right, a ruled list with the stamps in a right-hand column. The Aerobraking page reads well at tablet width: the number line and the orbit drawing are the best things on the site. Against: in this sandbox rows 02 to 09 are text-only, and the list looks flat after row 01.
- **SEO 7.** Unchanged and not re-audited: JSON-LD per page, absolute per-project og:image, sitemap and robots present.
- **UX 6.** Name, degree, Resume and LinkedIn are on the first phone screen, and "start here" is clear. Against: no current status ("2023–2025" reads as past in Dec 2026) and one contact route.
- **Fun 7.** Strike-through, stamps, the 99-second clock, the SpongeBob naming. The ledger's "For the record" label is a good plain aside.

## Findings (ranked)
1. **Major, UX/content. No current status and a single contact route.** Home and every footer say only "To get in touch, message me on LinkedIn." A recruiter cannot tell if he has graduated or is available. Owner: one dated sentence of status and a decision on a plain email. UX stays at 6 until this changes.
2. **Major, content. No stamp or result on rows 04, 06, 07, 08, 09** (Snake, Tethered, Sysid, Tricycle, ARGUS). Rows 01, 02, 03, 05 carry one, so the list scans unevenly (visible in both screenshots). Owner: one factual line each. Do not invent them.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer. A URL change breaks it silently, and unlike the thumbnails it has no fallback. Needs the original files in a local `media/` folder.
4. **Minor, accessibility. Aerobraking equations are images** (they show as boxed alt text here because Wix does not load). Alt text is present. Text or MathML versions need the source. Ref: [W3C WAI, Images of Text](https://w3.org/WAI/tutorials/images/textual/) (title seen in search only).
5. **Minor, looks. Index rows 02 to 09 look flat in the sandbox.** Per the earlier correction these likely have thumbnails live (96×72 with width and height, error fallback in `site.js`). I could not verify the live page; the owner should look once.
6. **Minor, performance. About portrait** has no `fetchpriority`; confirm it is the LCP element first (not measurable here).
7. **Minor, looks. Snake page is thin.** It needs the facts in finding 2, not filler.
8. **Minor, fun. Tricycle aside** about the four-bar knee path needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest**: move it only when a page's content changes.
10. **Nit, process. Research is blocked** by the fetch permission. Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; the ledger on desktop; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); thumbnail error fallback; About dated experience and skills columns; pager with summaries; breadcrumbs; skip link; reduced-motion handling; per-project og images and JSON-LD; the Aerobraking number line and orbit drawing with "Not to scale"; the Hasselhoff clock.

## Verdict
Stable, specific and authored. No template tells and no regression. The designer is right to decline to invent content. The remaining gains are owner-supplied: a status line and contact decision, one fact for five projects, and local copies of the media and the Resume PDF. Until then further site edits would be decoration, and repeated cycles will keep returning this same list.

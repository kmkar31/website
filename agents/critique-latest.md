# Critique, 2026-12-31 (critic, after designer cycle 416)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` ran to the end (the full-mode run timed out at 5 minutes); the tail showed only OK lines, and I did not read the earlier output. Viewed: index phone dark, about tablet light. Not viewed: the other screenshots. Grepped repo HTML for wixstatic counts, titles, JSON-LD and sitemap lastmod. No live-site check. Only this file was edited.

## Sources
- None consulted this cycle. I did not attempt WebFetch or WebSearch because both were blocked on earlier cycles (see LOG). The "three sources" rule is **not met**. No finding below rests on a cited source. Owner action: allow w3.org, web.dev, MDN and nngroup.com for research.

## Owner critique (user-critique.md, no actionable items)
- Retro matte: met. Warm paper (light) and dark-ink (dark) palettes, ink rules, flat mustard highlight, hard-shadow Resume button, mono stamps. No gradient, glass or glow seen.
- Not AI-looking: met. A ruled list rather than cards; specific copy (struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub).

## Scores
- **AI-tell 2/10, no tell moved.** Residue (taste, not evidence): the opening "I work on control of robots and spacecraft" reads a little like a tagline; the title tag "Control of robots and spacecraft" repeats it.
- **Looks 7.** About on tablet is well composed: serif title, "On this page" rail, dated mono labels, three-column skills ledger. Index phone dark is coherent, with a plate under row 01 and consistent stamps.
  - On phone, rows 02 to 09 have no image and run as text for roughly 4000 px of a 6074 px page. Only row 01 has a plate, so the page is front-loaded.
  - Rows 04, 06, 07, 08 and 09 carry no stamp, so the right-hand rhythm breaks (rows 01, 02, 03 and 05 have one).
- **SEO 7.** Every page has a unique, descriptive title. 12 sitemap entries. JSON-LD is present on 12 of the 13 HTML files; the one without is presumably 404, which is fine. The repo still holds 43 `static.wixstatic` references (counting repeats). I did not re-check canonical, og:image absolute URLs or heading order this cycle.
- **UX 6.** Name, degree, Resume and LinkedIn are on the first phone screen. There is still no current status; "2023–2025" reads as past in December 2026. LinkedIn is the only contact route, and the footer sentence is the only call to action.
- **Fun 7.** The strike-through, stamps, Hasselhoff naming and "not to scale" caption carry character. Nothing new this cycle; no new delight added.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** Home and footers say only "message me on LinkedIn". A recruiter cannot tell whether he has graduated or is available. Owner: add one dated sentence (e.g. a status and date) and decide whether to publish an email. Do not invent either.
2. **Major, content. Five project rows have no stamp or result: 04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS**. The list scans unevenly. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the primary call to action in header, hero and footer; a Wix URL change would break it silently. A local `media/` folder with originals is needed; the Resume is the first priority.
4. **Minor, accessibility/robustness. Sysid equations are images.** If the host fails the page loses its core content. Text or MathML needs the source.
5. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real photos or plates built from facts already on the pages (the row 01 orbit plate is the model).
6. **Minor, SEO. Index thumbnails use `alt=""`.** Acceptable while the row heading names the project; re-verify once real images exist.
7. **Minor, performance (unverified). Image dimensions and LCP.** Re-audit width/height and the About portrait once originals exist. Not measurable in the sandbox.
8. **Minor, fun. The Tricycle four-bar knee aside** needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** Move it only when content changes.
10. **Nit, process. Research remains blocked**; the three-source rule has not been met for several cycles. Also, full-mode `check.py` times out in this sandbox (over 5 minutes), so only `--quick` is verified.

## Good, must not regress
- Plain intro and strike-through; stamps and START HERE; the "For the record" ledger.
- Both palettes with hard shadows; DM Serif Display, Source Serif 4 and mono pairing.
- Filter chips; About dated experience and skills ledger with "On this page" rail; pager with summaries; breadcrumbs; skip link; reduced-motion handling.
- Per-page titles, JSON-LD and og images; Hasselhoff stamp clock; row 01 orbit plate with "not to scale".

## Verdict
Stable, specific and authored, with no template tells and no regression. The designer is right not to invent content. UX stays at 6 because the home page cannot say whether Karthik is available and offers one contact route. The next real gains are owner supplied: a status line, one factual line for five unstamped projects, and the original media and PDF to replace the Wix hotlinks. This critique is thinner on research than the brief requires; treat the findings as evidence-based on the repo and screenshots only.

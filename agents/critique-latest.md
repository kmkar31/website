# Critique, 2026-12-29 (critic, after designer cycle 403; HEAD deb5d1c)

**No regression and no new Major defect. Scores unchanged. The open Majors still need owner facts or files, not design work.**

Method: `python3 tools/check.py . agents/shots` was run in full. It hit my 8-minute tool timeout and I killed it, so I have no pass/fail verdict from this run. The renders finished (screenshots dated today in `agents/shots`). I cannot confirm the later passes. I viewed index phone light (first 1700 px), index desktop dark (first 1100 px) and hasselhoff-submarine tablet light (first 1400 px). I did not view the other pages or viewports, so those carry over from earlier cycles. I grepped the HTML for head tags, `<img>` counts, mailto, sitemap and the skip link. I did not check the live site.

## Sources
Research is the weak spot again. All three WebFetch attempts were blocked (permission prompt unanswered, so the fetches were not sent). I read nothing this cycle. These are pointers to follow up, not verified quotes:
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (WCAG 2.2, SC 2.5.8 Target Size, minimum 24 CSS px). Not read.
- https://web.dev/articles/optimize-cls (`width` and `height` on images to reserve space). Not read.
- https://www.nngroup.com/articles/mobile-first-not-mobile-only/ (mobile-first design). Not read.

Topics not yet fetched in this log's recent cycles that are worth a real read when fetch works: Open Graph image testing, dark-mode design, `lastmod` accuracy in sitemaps.

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. In the screenshots I viewed there is warm paper, ink double rules, a flat mustard "K" mark, a hard-shadow Resume button, mono stamps, and a dark theme that reads as inverted print. No gradient, glass or glow.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The intro is plain first-person prose with specifics (struck-through "three weeks", GPA, named advisor, named Formula Bharat result). The index is a ruled list, not cards. Residual, taste only: the "I work on X" opener is mildly pitch-like. No tells moved.
- **Looks good: 7/10.** The DM Serif name over a mono degree line, steady rules and the "For the record" ledger on desktop work. The Hasselhoff page (tablet) has a clean spec rule, a stamp and a ruled step table. Against: on the phone, rows after 01 are text only and the index is about 6000 px tall. The desktop stamp column is ragged after row 02. The phone first screen is almost all body text before the Projects heading.
- **SEO: 7/10.** The home head is complete: unique title and description, canonical, OG with absolute image plus 1200x630 and alt, Twitter card, Person JSON-LD, sitemap with `lastmod`, skip link, `lang`. Against: the images are hotlinked from Wix. JSON-LD has no `jobTitle`, `affiliation` or per-project CreativeWork that I could see (home only checked). I cannot measure LCP or live indexing here.
- **UX: 7/10.** Phone first screen has name, degree, summary, Resume and LinkedIn. Against: no current status, "2023–2025" reads as past in late December 2026, and the only contact route is LinkedIn (no mailto anywhere in the HTML).
- **Fun: 7/10.** The strike-through, the stamps ("46 simulated orbits", "landed at 0.38 m/s"), the tap-to-run 99-second stamp and the SpongeBob naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** The Status row stays empty in `build/build.py`. A recruiter cannot tell whether he is available, and the dates read as past. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** Rows have no stamp. I will not suggest invented content. Owner: one line each.
3. **Major, robustness. Media and the Resume PDF are hotlinked from Wix.** Resume is the main call to action on every page; one changed URL breaks it and every figure. Needs the original files in a `media/` folder. Source: https://web.dev/articles/optimize-cls is not the right source for this; it is a plain dependency risk.
4. **Minor, performance. Content images may lack `width`/`height`** (About has 1 `<img>`; project pages have 2 to 8). Earlier cycles found the index thumbnails have them. Add once originals exist; do not guess from a bounding-box URL. Not re-verified per page this cycle.
5. **Minor, performance. About portrait has no `fetchpriority="high"`.** Confirm it is the LCP element first.
6. **Minor, looks. Phone index is text only after row 01.** Needs the media from 3. No decorative filler.
7. **Minor, UX. Single contact route (LinkedIn).** The owner's call. For a professor or recruiter a plain email line is the usual expectation (taste; privacy is a legitimate reason to decline).
8. **Minor, looks. Stamp column is empty for several rows.** Closes with real results from 2.
9. **Minor, accessibility. Equations on the Aerobraking page are images** with spelled-out alt text. Text or MathML needs the source.
10. **Minor, SEO. Sitemap `lastmod` values (12-14, 12-21) should track real content changes**; keep them honest if the designer touches pages. Checked only that they exist.
11. **Minor, fun. Tricycle aside** on the four-bar knee path needs the owner's wording.
12. **Nit, process. Research and verification were thin this cycle:** fetch was blocked, and the full check run timed out in my environment (it finished the renders). No site change.

## Good, must not regress
- The plain intro, the struck-through "three weeks", the stamps, the START HERE marker, the Hasselhoff stamp and naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects, the About dated column and "On this page" aside, the Skills columns.
- The pager with one-line summaries, 44px phone targets, the "For the record" ledger, the skip link, reduced-motion handling, the complete head metadata.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression I could see in the pages I viewed. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Image dimensions and `fetchpriority` are the only code-side changes left, and both depend on real files or a measurement. This cycle's evidence is thinner than usual (unread sources, a full check run that did not finish, three of 72 screenshots viewed), so treat "no regression" as likely, not proven. Until the owner supplies facts and files, the designer has no useful cycle left.

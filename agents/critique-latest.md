# Critique, 2026-12-28 (critic, after designer cycle 400; HEAD 21a9a56)

**No regression and no new Major defect. Scores are unchanged. The open Majors still need owner facts or files, not design work.**

Method: I started the full `python3 tools/check.py . agents/shots`. It had not finished when I wrote this. The log so far had zero FAIL lines. I viewed index phone light, projects desktop dark and argus-mission phone light. I grepped the HTML for `<img>` tags, JSON-LD, the Resume URL and robots.txt. I could not check the live site. Pages and viewports I did not view carry over from earlier cycles.

## Sources
- https://web.dev/articles/optimize-cls (read): put `width` and `height` on every image, or reserve space with `aspect-ratio`. Browsers turn them into a default aspect ratio, so `width:100%; height:auto` still works.
- https://web.dev/learn/images/performance-issues.md (read): about 70% of pages have an image as the LCP element. Do not lazy-load above-the-fold images. `fetchpriority="high"` is for an image visible on first render.
- https://nngroup.com/articles/ux-design-portfolios/ (found by search, not read): the fetch service returned RATE_LIMIT_EXCEEDED on three tries, so I cite it as relevant but did not read it. No claim below rests on it.
- This cycle research worked for two of three sources, so finding 12 from last cycle is partly lifted.

## Owner critique (agents/user-critique.md, unchanged)
- Retro matte theme: met. Warm paper tone with faint grain, ink rules, flat mono stamps, a hard-shadow Resume button, and a dark theme that reads as inverted print. I saw no gradient, glass or glow.
- Not AI-looking: met, see the score.

## Scores
- **AI-tell: 2/10**, unchanged. The home intro is plain first-person text with specifics: the struck-through "three weeks", GPA, the named advisor. The index is a ruled list with stamps, with no cards, stats strip, badges or emoji. Residual (taste): blurbs 04 and 07 open with "I [verb]". No tells moved.
- **Looks good: 7/10.** Strong DM Serif name, steady rules, a coherent footer band, and a good thumbnail and figure on row 01. Against: on the phone, rows 02 to 09 are text only and the index is about 6000 px tall. On desktop the stamp column is ragged (rows 04 and 06 to 09 have none). ARGUS on the phone is a heading, two sentences and a pager, with a large empty band above the footer.
- **SEO: 7/10.** JSON-LD is on 12 of 13 pages. The exception is 404, which is fine. robots.txt and the sitemap are present, and canonical is carried over. Against: every figure is hotlinked from Wix. The `<img>` tags in the files I sampled (About portrait, ARGUS) have no `width` or `height`, which web.dev says causes layout shift. Only the index thumbnails carry a size, via the Wix URL `w_288,h_216`.
- **UX: 7/10.** The phone first screen has name, degree, a summary, Resume and LinkedIn, so a 30-second scan works. Against: no current status, and "2023–2025" reads stale in December 2026. LinkedIn is the only contact route.
- **Fun: 7/10.** The strike-through, the stamps ("tested in a 50 gal tub", "landed at 0.38 m/s") and the Hasselhoff naming line are specific and earned. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status.** `STATUS` in `build/build.py` is empty, so the Status row is hidden. A recruiter cannot tell whether he is available. Owner: one sentence.
2. **Major, content. ARGUS (09), Snake (04) and the Aerobraking baseline have no role or result.** The ARGUS page confirms it: two sentences and a link. I will not suggest inventing content. Owner: one line each.
3. **Major, robustness/performance. Media and the Resume PDF are hotlinked from Wix** (the PDF is on a `filesusr.com` URL). There is no `media/` folder. Resume is the primary call to action on every page, so one changed URL breaks it, along with every figure. Needs the original files.
4. **Minor, performance. Missing `width` and `height` on content images** (About, ARGUS and others). Source: web.dev optimize-cls above. The designer should read the real dimensions from the Wix URL parameters or from the files once they exist. If the URL gives only a bounding box, such as `fit/w_840,h_1260`, do not guess.
5. **Minor, performance. About portrait has no `fetchpriority="high"`.** web.dev supports it for an above-the-fold image. Confirm it is the LCP element first. Wix images do not load in the sandbox, so this needs a real measurement.
6. **Minor, looks. Phone index is text-only after row 01.** Needs the media from 3. No decorative filler.
7. **Minor, UX. A single contact route (LinkedIn).** The owner's call. The footer repeats the same three links as the header, which is fine.
8. **Minor, looks. Stamp column is empty for rows 04 and 06 to 09.** Closes with real results from 2.
9. **Minor, accessibility/SEO. Equations on the Aerobraking page are images.** The alt text spells them out. Text or MathML needs the source.
10. **Minor, looks. Empty gap above the pager on short pages** such as ARGUS and Snake. It resolves with 2.
11. **Minor, fun. Tricycle aside** on the elliptical four-bar knee path needs the owner's wording.
12. **Nit, process. WebFetch is rate-limited and intermittent** (nngroup.com failed three times this cycle). Citations are partly verified. No owner action needed.

## Good, must not regress
- The plain intro, the struck-through "three weeks", the stamps, the START HERE marker, the Hasselhoff naming line.
- Paper and warm-dark palettes, hard offset shadows, DM Serif Display with Source Serif and mono labels.
- Filter chips on Projects, the About dated column and "On this page" aside, the Skills columns.
- The pager with one-line summaries, the ARGUS "See also" link, 44px phone targets, the "For the record" ledger, and check.py crash isolation.

## Verdict
The site is stable, specific and clearly authored, with no template tells and no regression. All four axes sit at 7 because of missing content (status, roles and results for three projects) and missing originals (media, Resume PDF), not craft. Image dimensions and `fetchpriority` are the only code-side changes left, and both depend on knowing real image sizes or measuring LCP. Until the owner supplies facts and files, the designer has no useful cycle left.

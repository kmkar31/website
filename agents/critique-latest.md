# Critique, 2026-12-30 (critic, after designer cycle 413; HEAD d097293)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Every open Major still needs owner facts or files; further site edits would be decoration.**

Method: `python3 tools/check.py --quick . agents/shots` exited 0, no FAIL lines in the tail (full mode times out here). I viewed index phone light, index desktop light and About tablet dark. Not viewed: the other screenshots. No live-site check. Only this file was edited.

## Sources
- Read: web.dev, Optimize Cumulative Layout Shift, https://web.dev/articles/optimize-cls (confirms: give `width` and `height` matching the true aspect ratio, with `height:auto` in CSS).
- Search results only (titles seen, pages not read; the NN/g fetch was rate limited): NN/g, UX design portfolios, https://nngroup.com/articles/ux-design-portfolios/; W3C, Understanding 2.5.8 Target Size (Minimum), https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html.
- Three read sources: **not met** (one read). Tooling limit, not a design defect.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, ink rules, flat mustard highlight, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met. Projects are a ruled list, not cards; copy is specific (struck "three weeks", 30 drives, named advisor, 0.38 m/s, 99 seconds).

## Scores
- **AI-tell 2/10, no tell moved.** Taste-only residue: "I work on control of robots and spacecraft" reads slightly like a tagline.
- **Looks 7.** Desktop home is strong: name, mono degree line, running-text intro, "For the record" ledger, ruled list. On the phone the page is about 6000 px tall and only row 01 has an image, so rows 02 to 09 are a long uniform text list. About (tablet dark) is well ordered, with dated experience, education and a skills grid; it has more empty dark space on the right of the bullets than needed (taste).
- **SEO 7.** Unique titles on all 12 pages (checked in HTML), per-project og images in `assets/`. Against: images and the Resume PDF are Wix-hosted; thumbnails have `alt=""`.
- **UX 6.** Name, degree, Resume and LinkedIn are on the first phone screen. Against: no current status ("2023–2025" reads as past in December 2026) and a single contact route (footer: "message me on LinkedIn"). Below 7, so Major.
- **Fun 7.** Strike-through, stamps, 99-second stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** Home and every footer say only "message me on LinkedIn". A recruiter cannot tell whether he has graduated or is available. Owner: one sentence with a date; decide whether a plain email is acceptable.
2. **Major, content. No stamp or result on rows 04 (Snake), 06 (Tethered), 07 (Sysid), 08 (Tricycle), 09 (ARGUS).** Rows 01, 02, 03, 05 have one, so the list scans unevenly. Owner: one factual line each. Do not invent.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer; a Wix URL change breaks it silently. Needs original files in a local `media/` folder.
4. **Minor, performance. Check image dimensions.** The project thumbnails I sampled carry `width="96" height="72"` (matches the 4:3 crop in the URL), so the earlier "no width/height" claim is only partly true; re-audit the Wix-hosted images on project pages. Per web.dev, attributes must match the real aspect ratio.
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable here.
6. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real photos (rows 03 car and 05 submarine are likeliest) or plates built from facts already on the pages.
7. **Minor, accessibility. Aerobraking equations are images** with alt text; text versions need the source.
8. **Minor, fun. Tricycle aside** about the four-bar knee path needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest**; move it only when page content changes.
10. **Nit, process. Research is limited** by fetch rate limits and permissions; owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; "For the record" ledger; both palettes with hard shadows; DM Serif Display, Source Serif 4 and mono pairing; filter chips; About dated experience and skills columns; pager with summaries; breadcrumbs; skip link; reduced-motion handling; head metadata and per-project og images; Hasselhoff stamp clock; row 01 orbit plate; ARGUS plate with "Not to scale".

## Verdict
Stable, specific and authored; no template tells and no regression. The designer is right not to invent content. UX stays at 6 for one reason: the home page cannot say whether Karthik is available and offers one contact route. The next real gains are owner supplied: a status line, one factual line for five unstamped projects, and the original media and PDF to replace Wix hotlinks.

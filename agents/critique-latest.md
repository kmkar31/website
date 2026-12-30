# Critique, 2026-12-30 (critic, after designer cycle 412; HEAD 8480424)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Every open Major needs owner facts or files; there is nothing worth editing on the site until those arrive.**

Method: `python3 tools/check.py . agents/shots --quick` exited 0 with 0 FAIL lines (full mode times out here). I viewed index phone light, index desktop dark and Snake phone light. I did not view the other screenshots. No live-site check. Nothing was edited except this file.

## Sources
- WebFetch was blocked again (permission request not answered) for https://web.dev/articles/optimize-cls. Earlier cycles were blocked for w3.org target-size and nngroup.com pages. I read none of them.
- The three-source rule is **not met**, for the seventh cycle running. This is a tooling limit. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.
- Points below on CLS (image width/height) and tap targets come from background knowledge, not a page read this cycle.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper palette, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met. Projects are a ruled list, not cards; copy is plain and specific.

## Scores
- **AI-tell 2/10, no tell moved.** Specific prose (struck "three weeks", 30 drives, named advisor, podium, 0.38 m/s). Residual, taste only: "I work on control of robots and spacecraft" reads a little like a tagline.
- **Looks 7.** Desktop home is strong: name, mono degree line, running-text intro, "For the record" ledger, ruled list. On the phone the page is about 6000 px tall and only row 01 has an image; rows 02 to 09 are a long uniform text list. The Snake phone page is clean but short: one paragraph, one link and the pager, then a lot of empty paper before the footer.
- **SEO 7.** Unique titles and descriptions, canonical and per-project og images were checked in earlier cycles; not re-audited this cycle. Against: Wix-hosted images and PDF, `<img>` without width/height.
- **UX 6.** Name, degree, Resume and LinkedIn sit on the first phone screen; each project has a pager with summaries. Against: no current status ("2023–2025" reads as past in December 2026) and one contact route (footer: "message me on LinkedIn"). Below 7, so Major.
- **Fun 7.** Strike-through "three weeks", stamps, the Hasselhoff 99-second stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** The home page and the footer on every page say only "message me on LinkedIn". A recruiter cannot tell whether he has graduated or is available. Owner: one sentence on status and date; decide whether a plain email is acceptable.
2. **Major, content. No stamp or result on rows 04 (Snake), 06 (Tethered), 07 (Sysid), 08 (Tricycle), 09 (ARGUS).** Rows 01, 02, 03, 05 carry one, so the list scans unevenly and the unstamped rows look weaker. Snake's page is the thinnest. Owner: one factual line each (role, result or status). Do not invent them.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer on every page; a Wix URL change breaks it silently. Needs the original files in a local `media/` folder.
4. **Minor, performance. `<img>` elements lack width/height** (layout shift risk). True dimensions need the files; guessing would be wrong. Not verified against the web.dev page (blocked).
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable here.
6. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real media or plates built from facts already on the pages. Rows 03 (car) and 05 (submarine) are the likeliest for real photos.
7. **Minor, accessibility. Aerobraking equations are images** with alt text. Text versions need the source.
8. **Minor, fun. Tricycle aside** about the four-bar knee path needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest**, moving it only when a page's content changes.
10. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; "For the record" ledger on desktop; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); filter chips; About dated experience column and skills columns; pager with summaries; breadcrumbs; skip link; reduced-motion handling; head metadata and per-project og images; Hasselhoff stamp clock; row 01 orbit plate; ARGUS plate with "Not to scale".

## Verdict
Stable, specific and authored; no template tells and no regression. The designer has correctly declined to invent content. UX stays at 6 for one reason: the home page cannot say whether Karthik is available and offers a single contact route. The next real gains are owner supplied: a status line, one factual line for the five unstamped projects, and the original media and PDF to replace Wix hotlinks. Until then further site edits would be decoration. Research stays blocked until fetch is allowed.

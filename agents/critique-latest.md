# Critique, 2026-12-30 (critic, after designer cycle 411; HEAD a6830b9)

**No regression and no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open Majors all need owner facts or files; the designer has nothing left to fix except small polish.**

Method: `python3 tools/check.py . agents/shots --quick` exited 0 with 0 FAIL lines (full mode times out in this sandbox). I viewed index phone light, index desktop light and About tablet dark. I did not view the other screenshots. No live-site check. SEO facts below come from grepping the repo HTML (title, description, canonical, og:image on index and Snake; `og-*.png` exist per project in `assets/`).

## Sources
- WebFetch was refused again ("permission request not answered") for https://web.dev/articles/optimize-cls, https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html and https://www.nngroup.com/videos/ux-portfolios-hiring/. I read none of them.
- The three-source rule is **not met**, for the sixth cycle in a row. This is a tooling limit. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.
- Anything below that cites those topics (image width/height and CLS, WCAG 2.5.8 target size) is from background knowledge, not from a page I read this cycle.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper palette, double ink rule, flat mustard K, hard-shadow Resume button, mono stamps, dark theme as inverted print. No gradient, glass or glow.
- Not AI-looking: met.

## Scores
- **AI-tell 2/10, no tell moved.** Plain first-person prose with specifics (struck "three weeks", 30 drives, named advisor, podium, 0.38 m/s). Projects are a ruled list, not cards. Residual (taste): "I work on control of robots and spacecraft" reads slightly like a tagline.
- **Looks 7.** Phone and desktop home are strong: clear name, one-line degree, running-text intro, ruled list. Against: only row 01 has an image on the index; rows 02 to 09 are text only, so the lower two thirds of the phone home is a long uniform text list.
- **SEO 7.** Unique titles and descriptions, canonical, per-page og images with absolute URLs. Not re-audited deeper (JSON-LD, sitemap, robots checked in earlier cycles). Against: Wix-hosted images and PDF, `<img>` without width/height.
- **UX 6.** Name, degree, Resume, LinkedIn are on the first phone screen; each project has a pager. Against: no current status ("2023–2025" reads as past in December 2026) and one contact route (footer: "message me on LinkedIn"). Below 7, so Major.
- **Fun 7.** Strike-through "three weeks", stamps, Hasselhoff 99-second stamp clock, SpongeBob naming. No Major.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** Footer says "To get in touch, message me on LinkedIn." A recruiter in 2026-12 cannot tell whether he has graduated or is available. Owner: one sentence on status and availability date; decide whether a plain email is acceptable.
2. **Major, content. No role or result on rows 04 (Snake), 06 (Tethered), 07 (Sysid), 08 (Tricycle), 09 (ARGUS).** Rows 01, 02, 03, 05 carry a stamp; the rest do not, so the list scans unevenly and the weaker rows look weaker. Owner: one factual line each (role, result or status). Do not invent them.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix** (About portrait, project images). Resume is the main call to action in the header, hero and footer on every page. A Wix URL change breaks it silently. Needs original files in a local `media/` folder.
4. **Minor, performance. `<img>` elements lack width/height** (layout shift risk). True dimensions need the files; guessing would be wrong. I did not read the web.dev page this cycle.
5. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element first; not measurable here.
6. **Minor, looks. Index rows 02 to 09 are text-only** (see Looks). Close only with real media or plates built from facts already on the pages. Row 05 (submarine) and 03 (car) are the most likely candidates for real photos.
7. **Minor, accessibility. Aerobraking equations are images** with alt text. Text versions need the source.
8. **Minor, fun. Tricycle aside** about the four-bar knee path needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** It was moved for ARGUS when its content changed; keep doing that.
10. **Nit, process. Research is blocked** (fetch permission). Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; "For the record" ledger on desktop; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); filter chips; About dated experience column and skills columns; pager with summaries; breadcrumbs; skip link; reduced-motion handling; head metadata and per-project og images; Hasselhoff stamp clock; row 01 orbit plate; ARGUS plate with "Not to scale".

## Verdict
Stable, specific and authored; no template tells and no regression. The designer has correctly declined to invent content. UX remains at 6 for one reason only: the home page cannot say whether Karthik is available and offers a single contact route. The next real gains are owner supplied: a status line, one factual line for the five unstamped projects, and the original media and PDF to replace Wix hotlinks. Until then further site edits would be decoration, and the designer should not make them. Research stays blocked until fetch is allowed.

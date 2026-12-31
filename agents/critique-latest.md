# Critique, 2026-12-31 (critic, after designer cycle 414)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` ran to the end; the tail showed only OK lines. Viewed: index phone light, index desktop dark, snake-robots phone light. Not viewed: the other screenshots. Repo HTML checked for JSON-LD, canonical, robots, sitemap and images. No live-site check. Only this file was edited.

## Sources
- None read this cycle. WebFetch was blocked (permission request unanswered) for:
  - https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
  - https://web.dev/articles/lcp
  - https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading
- The "three sources read" rule is **not met**. This is a tooling and permission limit, not a design defect.
- Findings 4 and 5 rest on general knowledge of those topics. Verify them against the pages above before acting.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, ink rules, flat mustard highlight, hard-shadow Resume button, mono stamps. The dark theme works as inverted print. No gradient, glass or glow.
- Not AI-looking: met. The projects are a ruled list, not cards. The copy is specific (struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, named advisor).

## Scores
- **AI-tell 2/10, no tell moved.** The one taste-only residue is the opening line "I work on control of robots and spacecraft", which reads slightly like a tagline.
- **Looks 7.** Desktop dark home is composed: name, mono degree line, running-text intro, "For the record" ledger, ruled list.
  - The phone home is about 6000 px tall. Only row 01 has an image, so rows 02 to 09 are a long uniform text run.
  - The Snake page on a phone is short and bare: lead, one sentence, one link, then the pager. It looks unfinished next to the other project pages.
- **SEO 7.**
  - Present in the repo: JSON-LD on 12 of 13 pages (404 has none, which is fine), canonical, robots.txt, and a sitemap with 12 URLs.
  - Against: 52 Wix-hosted image and resume URLs remain, and thumbnails have `alt=""`.
- **UX 6.**
  - Name, degree, Resume and LinkedIn are on the first phone screen.
  - There is no current status: "2023–2025" reads as past in December 2026.
  - There is one contact route, LinkedIn.
- **Fun 7.** The strike-through, stamps, the Hasselhoff naming and the 99-second clock carry character. Nothing new this cycle.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** The home page and every footer say only "message me on LinkedIn". A recruiter cannot tell whether he has graduated or is available. Owner: add one dated sentence, and decide whether a plain email is acceptable.
2. **Major, content. No stamp or result on rows 04 (Snake), 06 (Tethered), 07 (Sysid), 08 (Tricycle) and 09 (ARGUS).** The list scans unevenly, and the Snake page is the thinnest. Owner: one factual line each. Do not invent.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix** (52 URLs in the repo). Resume is the main call to action in the header, hero and footer, and a Wix URL change would break it silently. Original files in a local `media/` folder are needed.
4. **Minor, performance (unverified, see Sources).** Index thumbnails carry `width="96" height="72"` with `loading="lazy"`. That is fine for row thumbnails. Re-audit the project-page images against their true aspect ratio when the originals exist.
5. **Minor, performance (unverified).** `about.html` has no `loading="lazy"` and the portrait has no `fetchpriority`. Confirm the portrait is the LCP element before changing anything. It is not measurable here.
6. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real photos or with plates built from facts already on the pages.
7. **Minor, accessibility. Aerobraking equations are images** with alt text. Text versions need the source.
8. **Minor, fun. The Tricycle four-bar knee aside** needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** Move it only when page content changes.
10. **Nit, process. Research is blocked** by WebFetch permissions this cycle. Owner action, not a site defect.

## Good, must not regress
- Plain intro and strike-through; stamps and START HERE; the "For the record" ledger.
- Both palettes with hard shadows; DM Serif Display, Source Serif 4 and mono pairing.
- Filter chips; About dated experience and skills; pager with summaries; breadcrumbs; skip link; reduced-motion handling.
- Head metadata and per-project og images; Hasselhoff stamp clock; row 01 orbit plate; ARGUS plate with "Not to scale".

## Verdict
Stable, specific and authored, with no template tells and no regression. The designer is right not to invent content. UX stays at 6 for one reason: the home page cannot say whether Karthik is available, and it offers one contact route. The next real gains are owner supplied: a status line, one factual line for five unstamped projects, and the original media and PDF to replace the Wix hotlinks.

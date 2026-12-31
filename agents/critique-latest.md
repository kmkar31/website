# Critique, 2026-12-31 (critic, after designer cycle 415)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Every open Major still needs owner facts or files.**

Method: `python3 tools/check.py --quick . agents/shots` ran to the end; the tail showed only OK lines. Viewed: index phone light, index desktop light, quadrotor-sysid phone dark. Not viewed: the other screenshots. Repo HTML grepped for titles, og:image, Wix URLs and empty alts. No live-site check. Only this file was edited.

## Sources
- None read this cycle. WebFetch was blocked again (permission request unanswered) for https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html. Last cycle's three URLs were also blocked.
- The "three sources" rule is **not met**. This is a tooling and permission limit, not a design defect. No finding below rests on a cited source.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, ink rules, flat mustard highlight, hard-shadow Resume button, mono stamps. No gradient, glass or glow.
- Not AI-looking: met. A ruled project list, not cards, and specific copy (struck "three weeks", 30 drives, 0.38 m/s, 99 seconds).

## Scores
- **AI-tell 2/10, no tell moved.** The only taste-level residue is the opening "I work on control of robots and spacecraft", which reads slightly like a tagline.
- **Looks 7.** Desktop home is composed: name, mono degree line, running text, "For the record" ledger, ruled list.
  - The phone home is about 6000 px tall. Only row 01 has an image, so rows 02 to 09 are a long text run.
  - On the Sysid phone page, three equations render as boxed "(open image)" fallbacks. Wix images do not load in the sandbox, so this is an environment limit. The fallback is tidy, but it shows the page carries its core content in hotlinked images.
- **SEO 7.** Every page has a unique, descriptive title and an og:image tag (no page lacks one). There are 159 `static.wixstatic` references across the HTML. Index thumbnails use `alt=""`.
- **UX 6.** Name, degree, Resume and LinkedIn are on the first phone screen. There is no current status, and "2023–2025" reads as past in December 2026. LinkedIn is the only contact route.
- **Fun 7.** The strike-through, stamps, Hasselhoff naming and 99-second clock carry character. Nothing new this cycle.

## Findings (ranked)
1. **Major, UX/content. No current status; single contact route.** Home and every footer say only "message me on LinkedIn". A recruiter cannot tell whether he has graduated or is available. Owner: add one dated sentence, and decide whether a plain email is acceptable.
2. **Major, content. No stamp or result on rows 04 (Snake), 06 (Tethered), 07 (Sysid), 08 (Tricycle) and 09 (ARGUS).** The list scans unevenly. Owner: one factual line each. Do not invent.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix** (159 references in the repo HTML, counting repeats). Resume is the main call to action in the header, hero and footer, and a Wix URL change would break it silently. Originals in a local `media/` folder are needed.
4. **Minor, accessibility/robustness. Sysid equations are images.** If the Wix host fails, the page loses its core content. Text or MathML versions need the source.
5. **Minor, looks. Index rows 02 to 09 are text-only.** Close only with real photos or plates built from facts already on the pages.
6. **Minor, SEO. Index thumbnails have `alt=""`.** That is correct only if each row's link text already names the project. Confirm once real images exist.
7. **Minor, performance (unverified). Image dimensions and LCP.** Re-audit width/height and the About portrait once originals exist. Not measurable here.
8. **Minor, fun. The Tricycle four-bar knee aside** needs the owner's wording.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** Move it only when content changes.
10. **Nit, process. Research is blocked** by WebFetch permissions for a second cycle. Owner action: allow the w3.org, web.dev and MDN domains.

## Good, must not regress
- Plain intro and strike-through; stamps and START HERE; the "For the record" ledger.
- Both palettes with hard shadows; DM Serif Display, Source Serif 4 and mono pairing.
- Filter chips; About dated experience and skills; pager with summaries; breadcrumbs; skip link; reduced-motion handling.
- Per-page titles and og images; Hasselhoff stamp clock; row 01 orbit plate with "not to scale".

## Verdict
Stable, specific and authored, with no template tells and no regression. The designer is right not to invent content. UX stays at 6 because the home page cannot say whether Karthik is available and offers one contact route. The next real gains are owner supplied: a status line, one factual line for five unstamped projects, and the original media and PDF to replace the Wix hotlinks.

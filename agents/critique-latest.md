# Critique, 2027-01-01 (critic, cycle 421)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7 (not re-audited), UX 6, Fun 7. Open items are unchanged and need owner facts or files.**

Method: `python3 tools/check.py . agents/shots --quick` finished with zero FAIL lines (run in the background). I viewed `index-desktop-light.png`, `index-phone-dark.png` and `snake-robots-tablet-light.png`. I did not view the other pages, the live site or the full-mode checks. Only this file was edited.

## Sources
- WebFetch was blocked for web.dev (optimize-lcp) and nngroup.com ("permission not answered"). No page was read this cycle. The three-source rule is **not met**. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.
- Principles below are from background knowledge, not from fetched pages.

## Owner critique (unchanged)
- Retro matte: met. Paper tones, double ink rule, flat mustard highlight, hard-shadow Resume button, mono stamps. No gradient, glass or glow seen in light or dark.
- Not AI-looking: met. The projects are a ruled list, not a card grid. The copy is specific and plain.

## Scores
- **AI-tell 2/10, nothing moved.** Specific detail carries the page: the struck "three weeks", 30 drives, a named advisor, the podium, 0.38 m/s, 99 seconds. Taste only: "I work on control of robots and spacecraft" is slightly tagline-like.
- **Looks 7.** Desktop has clear hierarchy: serif name, mono degree line, running-text intro, the "For the record" ledger, ruled rows. Against it: rows 04, 06, 07, 08, 09 have no stamp, so the right column thins out toward the bottom. The "For the record" column ends early and leaves empty space beside the Resume buttons. The Snake page is thin (about 3 short paragraphs and a large empty area above the footer on tablet).
- **SEO 7.** Not re-audited.
- **UX 6.** Name, degree, Resume and LinkedIn are above the fold on a phone. The page does not say whether he has graduated; "2023–2025" now reads as over. There is one contact route (LinkedIn), no email.
- **Fun 7.** Strike-through, stamps, the 99-second clock, the SpongeBob naming, "Tested in a 50 gal tub".

## Findings (ranked)
1. **Major, UX/content. No current status and a single contact route.** Home and the footer say only "To get in touch, message me on LinkedIn." No HTML file has a `mailto:`. A recruiter cannot tell if he is available, working or studying. Owner: one dated status sentence and a decision on a plain email.
2. **Major, content. No stamp or result on rows 04, 06, 07, 08, 09** (Snake, Tethered, Sysid, Tricycle, ARGUS). Rows 01, 02, 03, 05 have one, so the list scans unevenly. Owner: one factual line each. Do not invent.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer. If the URL changes it breaks silently. It needs the original files in a local `media/` folder.
4. **Minor, accessibility. Aerobraking equations are images** (alt text present). Text or MathML needs the source.
5. **Minor, looks. Snake page is thin.** Needs the facts from finding 2, not filler.
6. **Minor, performance. About portrait has no `fetchpriority`.** Confirm it is the LCP element; not measurable here (web.dev fetch blocked).
7. **Minor, fun. Tricycle four-bar knee path** deserves an aside. Owner wording needed.
8. **Minor, SEO. Keep sitemap `lastmod` honest;** move it only when content changes.
9. **Nit, looks. Thumbnails in rows 02 to 09 did not load in the sandbox;** owner should check once on the live site.
10. **Nit, process. Research is blocked** by the fetch permission. Owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; the "For the record" ledger; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); thumbnail error fallback; breadcrumbs and pager; skip link; reduced-motion handling; per-project og images and JSON-LD; the Aerobraking orbit drawing with "not to scale"; the Hasselhoff clock.

## Verdict
The site is stable, specific and reads as authored, with no template tells and no regression. The remaining gains need the owner: a dated status line and a contact decision, one fact for five projects, and local copies of the media and Resume PDF. Further site edits without those would be decoration. Research was blocked again, so findings rest on screenshots, check output and repo contents.

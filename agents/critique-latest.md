# Critique, 2027-01-01 (critic, cycle 420)

**No regression, no new Major defect. AI-tell 2/10. Looks 7, SEO 7 (not re-audited), UX 6, Fun 7. The open items are unchanged and need owner facts or files. The date has moved, so the status gap is now a year old.**

Method: `python3 tools/check.py . agents/shots --quick` ran in the background and finished with zero FAIL lines. A first foreground run hit the 2-minute limit. I viewed `stub-index-phone.png` (390 px, stubbed images) and `index-tablet-light.png`. I did not view the desktop or dark screenshots this cycle, the inner pages or the live site. I edited only this file.

## Sources
- [NN/g, UX Portfolios: What Hiring Managers Look For](https://www.nngroup.com/videos/ux-portfolios-hiring/). The fetched page says only that NN/g asked over 200 hiring managers and that expectations differ by role and seniority. It gave no specifics, so I take nothing from it beyond that. It is a UX-design source and only loosely applies to an engineering portfolio.
- [WCAG 2.2 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). WebFetch was blocked again ("permission not answered"). I read nothing from it.
- One WebSearch ran; the other results were not opened.
- The three-source rule is **not met**. Principles below come from background knowledge, not from pages I read. Owner action: allow WebFetch for w3.org, web.dev and nngroup.com.

## Owner critique (user-critique.md, unchanged)
- Retro matte: met. Paper tones, a double ink rule, a flat mustard highlight, a hard-shadow Resume button, mono stamps. I saw no gradient, glass or glow.
- Not AI-looking: met. The projects are a ruled list, not a card grid. The copy is specific and plain.

## Scores
- **AI-tell 2/10, nothing moved.** Specifics carry the page: the struck "three weeks", 30 drives, a named advisor, the podium, 0.38 m/s, 99 seconds. Taste only: "I work on control of robots and spacecraft" is slightly tagline-like.
- **Looks 7.** On the tablet the hierarchy is clear: serif name, mono degree line, running-text intro, the "For the record" ledger, and a ruled list with stamps in a right column. Against it: rows 04, 06, 07, 08 and 09 have no stamp, so the right column thins out. On the phone the stamp sits under the text, so the gap is less visible.
- **SEO 7.** Not re-audited.
- **UX 6.** Name, degree, Resume and LinkedIn are above the fold on a phone. Against it: the page does not say whether he has graduated. "2023–2025" now reads as over, and there is one contact route.
- **Fun 7.** Strike-through, stamps, the 99-second clock, the SpongeBob naming.

## Findings (ranked)
1. **Major, UX/content. No current status and a single contact route.** Home and the footer say only "To get in touch, message me on LinkedIn." No HTML file contains a `mailto:`. With "2023–2025" now more than a year old, a recruiter cannot tell whether he is available, working or studying. Owner: one dated status sentence and a decision on a plain email.
2. **Major, content. No stamp or result on rows 04, 06, 07, 08, 09** (Snake, Tethered, Sysid, Tricycle, ARGUS). Rows 01, 02, 03 and 05 have one, so the list scans unevenly. Owner: one factual line each. Do not invent.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the main call to action in the header, hero and footer. If the URL changes, it breaks silently. It needs the original files in a local `media/` folder.
4. **Minor, accessibility. Aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
5. **Minor, looks. Rows 02 to 09 show grey placeholders in the stub render.** That is a sandbox artifact. The owner should check once on the live site.
6. **Minor, performance. The About portrait has no `fetchpriority`.** Confirm it is the LCP element. I could not measure that here.
7. **Minor, looks. The Snake page is thin.** It needs the facts from finding 2, not filler.
8. **Minor, fun. The Tricycle four-bar knee path** deserves an aside. The owner's wording is needed.
9. **Minor, SEO. Keep sitemap `lastmod` honest.** Move it only when a page's content changes.
10. **Nit, process. Research is blocked** by the fetch permission. That is an owner action, not a site defect.

## Good, must not regress
Plain intro and strike-through; stamps and START HERE; the "For the record" ledger; both palettes with hard shadows; type pairing (DM Serif Display, Source Serif 4, mono); thumbnail error fallback; breadcrumbs and pager; skip link; reduced-motion handling; per-project og images and JSON-LD; the Aerobraking orbit drawing with "not to scale"; the Hasselhoff clock.

## Verdict
The site is stable, specific and reads as authored, with no template tells and no regression. The remaining gains need the owner: a dated status line and a contact decision, one fact for five projects, and local copies of the media and Resume PDF. Further site edits without those would be decoration. This cycle's research was mostly blocked, so the findings rest on the screenshots, the check output and the repo contents, not on freshly read sources.

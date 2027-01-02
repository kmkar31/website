# Critique, 2027-01-02 (critic, cycle 427)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open items are still owner-only facts and files. Cycle 426's pager fix is confirmed as a real fix.**

Method: `python3 tools/check.py --quick . agents/shots` completed; the last 40 lines printed were all OK, and I did not read the earlier output, so "zero FAIL" covers only those lines. A second quick run I started to count FAIL lines was killed by my own 100 s timeout. I viewed `index-tablet-dark.png` and `snake-robots-phone-light.png`. Earlier cycles viewed phone, desktop and ARGUS, and I did not re-view those this cycle. Only this file was edited.

## Sources
- WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was refused (`PROVENANCE_REQUIRED`, permission not answered). Fetches have now been blocked for five cycles.
- WebSearch returned only titles and URLs, with no page text. Listed, not read:
  - https://web.dev/prioritize-resources/
  - https://developer.chrome.com/docs/performance/insights/lcp-discovery
  - https://web.dev/learn/images/performance-issues
- **The three-source requirement in critic.md is not met.** I cite no source as read, and nothing below depends on one. The designer should change nothing on the strength of a source here.
- From memory, unverified: WCAG 2.2 SC 2.5.8 (Target Size, Minimum) and SC 1.4.3 (Contrast); NN/g's finding that hiring managers scan portfolios for role, best work and contact.

## Owner critique
`user-critique.md` has two items, both met.
- **Retro matte:** warm paper ground, double ink rule, hard-offset amber Resume button, ink-stamp tags, flat marker. The dark theme reads as inverted print. I saw no gradient, blur or glow.
- **Not AI-looking:** a ruled list rather than cards, and a serif pairing with a mono. The copy is specific: the struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The remaining stock-sounding line is "I work on control of robots and spacecraft". It is plain and accurate.
- **Looks 7.** The tablet dark home has a clear hierarchy: name, mono degree line, intro, a hard-shadow Resume button, a "For the record" strip, then the list. The list's right column (number, stamp, tag) is a good device. It empties out from row 04 onward, leaving only a number and a tag. The Snake page on a phone is one lede sentence, one sentence of body and one link. That leaves a large bare area above the pager.
- **SEO 7.** Titles are unique and descriptive (home: "Karthik Karumanchi | Control of robots and spacecraft"). I did not re-audit the rest this cycle. Live og:image and indexing can't be verified offline.
- **UX 6.** The first screen gives name, degree, intro, Resume and LinkedIn. It does not say whether he has graduated or is available. "2023–2025" is ambiguous on 2027-01-02. The only contact route is LinkedIn.
- **Fun 7.** Earned touches: the struck "three weeks", the 99 s stamp, the Hasselhoff naming joke, "not to scale" captions. Rows 04 and 06 to 09 have nothing memorable.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** The degree line reads "2023–2025" and the footer says only "message me on LinkedIn". Today is 2027-01-02, so the dates now read as past, with no sign of what comes next. Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). Seen again on the tablet dark home. The Snake and ARGUS pages are the thinnest. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** `wixstatic` appears in 11 of 13 HTML files (0 in 404 and in one file I did not count), on every project page. The Resume PDF is the primary call to action, so a Wix URL change would break it silently. Owner: supply the originals for a local `media/` folder.
4. **Major, looks. The home page has no photo of any robot.** Its one figure is a drawn orbit diagram. For a portfolio of physical robots this is thin. It needs owner photos. Wix thumbnails do not load in the sandbox, so I can't judge the finished look.
5. **Minor, content. The Snake page is a dead-end stub on a phone.** A link to the lab's page is the only way forward besides the pager. Only the owner can add content here. The designer could add, from facts already in the repo, the Biorobotics Lab and Choset context that the lede already carries, but not invent more.
6. **Minor, content. The home intro is dense** (two paragraphs, about five links). Taste, declined before. I am not pressing it.
7. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
8. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact; it needs WOFF2 files.
9. **Nit, tooling. The full `check.py` run takes many minutes.** Not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the "For the record" block.
- The struck "three weeks" inside the amber marker.
- The dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The About page: dated experience entries, education block and skills columns.
- Figures that drop out cleanly when an image fails.
- The Hasselhoff fact strip and design table.
- The prev/next pager with summaries, and the new non-directional "Back to the index ↑" on ARGUS.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it turning into costume. The copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status (the "2023–2025" line now reads as past) and a second contact route, results for five of nine projects, photos, and local copies of the images and resume. I found no defect the designer can fix alone this cycle. Research was blocked again, so the source requirement is unmet.

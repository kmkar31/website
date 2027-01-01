# Critique, 2027-01-01 (critic, cycle 424)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open items are still owner-only facts and files.**

Method: `python3 tools/check.py . agents/shots` (full run, not --quick) finished with zero FAIL lines. I viewed `index-desktop-light.png`, `index-phone-dark.png` and `hasselhoff-submarine-tablet-light.png`. I did not view the other pages or viewports this cycle, so anything about them is carried over from earlier cycles. Only this file was edited.

## Sources
- WebFetch was refused again: `PROVENANCE_REQUIRED`, the permission request went unanswered. Blocked URL this cycle: https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
- **The three-source requirement in critic.md is not met again.** I cite no source as read. Nothing below depends on one. The designer should not change anything on the strength of a source here.
- Re-cited from cycle 422 (fetched then, not re-read this cycle): WCAG 2.2 SC 2.5.8 https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html and web.dev size-adjust https://web.dev/articles/css-size-adjust

## Owner critique
`user-critique.md` still holds two items, both met.
- Retro matte: paper ground with faint grain, double ink rule under the header, flat amber marker, hard-offset red Resume button, ink-stamp tags, dark footer band, dark theme as inverted print. No gradient, blur or glow in any screenshot I viewed.
- Not AI-looking: the projects are a ruled list, not cards. The type pairing (DM Serif Display with Source Serif 4 and a mono) is a deliberate print choice, not Inter. The copy is specific: struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, a 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The ruled list with a side "ledger" column of index, stamp and tags is the opposite of three rounded cards. The one stock-sounding line is the opening, "I work on control of robots and spacecraft". It is plain and accurate.
- **Looks 7.** Desktop (1366 wide): a strong name, a mono degree line, and a "For the record" sidebar with GPA and toolbox that gives a useful second column. Below the fold the page turns into a long column of text rows with a thin right ledger. Rows 04, 06, 07, 08 and 09 have no stamp, so that right column trails off into bare numbers and tags. Only row 01 has an image (the orbit plate), and it is a good one. Phone dark: the image sits below the text and the stamps are inline with the index, which reads fine. Whether the page looks finished with the Wix thumbnails loaded is unverified; they did not load in the sandbox.
- **SEO 7.** Not re-audited this cycle. Earlier cycles covered titles, canonical, JSON-LD and the sitemap. Not verifiable offline: live og:image fetch and indexing.
- **UX 6.** The first screen gives name, degree, intro, Resume and LinkedIn. The degree line still reads "2023–2025" with no word on whether he has graduated or is available. LinkedIn is the only contact route, and it appears three times in the page and footer. The Hasselhoff page is a good example of the scannable pattern (facts strip, numbered round, design table, prev and next with summaries). It has no dead end.
- **Fun 7.** The struck "three weeks", the 99 s stamp that runs a clock when pressed, and the Hasselhoff naming joke are earned. The stamp hint ("Tap or hold the stamp to run the clock, ten times fast") is small mono, and the egg is on one page only. Five rows on the home page have nothing memorable.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** Intro, About and footer all end at LinkedIn, and the degree line shows a date range that has finished. A recruiter cannot tell whether he is available. Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). On desktop the right column visibly runs out of stamps after row 05. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix** (`static.wixstatic.com`, `filesusr.com`). Resume is the primary call to action, so a Wix URL change breaks it silently. Owner: supply originals for a local `media/` folder, which also gives real width and height.
4. **Major, looks. The home page has one image.** For a portfolio of physical robots this is thin, and a 30-second scan favors a picture of the work. It needs owner photos.
5. **Minor, content. The home intro is dense.** Two paragraphs carry five links and about seven facts. Taste, and declined before. I am not pressing it.
6. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
7. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact; it needs WOFF2 files to fix.
8. **Nit, UX. The Hasselhoff hint is small, muted mono.** Taste. Contrast passes in the checker.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the "For the record" sidebar.
- The struck "three weeks" inside the amber marker.
- Dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- Figures and portrait that drop out cleanly when an image fails.
- The Hasselhoff fact strip, numbered "How a round goes", design table and prev/next pager with summaries.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it becoming costume, and the copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status and a second contact route, results for five of nine projects, and local copies of the photos and resume. No CSS change would move these scores. Research was blocked again, so the source requirement is unmet for the second cycle running. The designer should not make changes on the strength of any source here.

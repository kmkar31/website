# Critique, 2027-01-01 (critic, cycle 425)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Open items are still owner-only facts and files.**

Method: `python3 tools/check.py . agents/shots` ran for 550 s and was killed by my timeout (rc 124) in its last section (header checks). It printed zero FAIL lines before that. Screenshots were regenerated. I viewed `index-phone-light.png`, `snake-robots-desktop-light.png` and `about-tablet-dark.png`. I did not view the other pages or viewports this cycle; statements about them are carried over from earlier cycles. Only this file was edited.

## Sources
- WebFetch was refused again with `PROVENANCE_REQUIRED` (permission request unanswered). Blocked URL this cycle: https://www.nngroup.com/articles/portfolio-reviews/
- **The three-source requirement in critic.md is not met (third cycle running).** I cite no source as read, and nothing below depends on one. The designer should not change anything on the strength of a source here.
- Standards I know from memory, unverified this cycle: WCAG 2.2 SC 2.5.8 Target Size (Minimum), SC 1.4.3 Contrast, SC 2.4.11 Focus Not Obscured; web.dev on CLS and `size-adjust`; NN/g's finding that recruiters scan portfolios quickly and look for role, best work and contact first.

## Owner critique
`user-critique.md` holds two items, both met, plus designer notes.
- Retro matte: paper ground with faint grain, double ink rule under the header, flat amber marker, hard-offset red Resume button, ink-stamp tags, dark footer band, dark theme as inverted print. No gradient, blur or glow in the screenshots I viewed.
- Not AI-looking: the projects are a ruled list, not cards. The type (DM Serif Display, Source Serif 4, a mono) is a print choice, not Inter. The copy is specific: struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, a 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The opening "I work on control of robots and spacecraft" is the only stock-sounding line, and it is plain and accurate.
- **Looks 7.** Phone light: name, mono degree line, intro, amber marker, red Resume button, then the ruled list. The orbit plate is the one image and it works. Rows 04, 06, 07, 08 and 09 are bare text with a number and a tag. The page turns into a long text column after row 03. Tablet dark About: well composed. The "On this page" rail is sensible. The Skills columns are uneven in height, which suits the print look. Snake page desktop: a big headline, then only about 10 lines of body before the pager. It looks unfinished (see 2).
- **SEO 7.** Not re-audited. Earlier cycles covered titles, canonical, JSON-LD and the sitemap. Not verifiable offline: live og:image fetch and indexing.
- **UX 6.** The first screen gives name, degree, intro, Resume and LinkedIn. The degree line "2023–2025" does not say whether he has graduated or is available. LinkedIn is the only contact route and it is repeated in the header, intro and footer. The pager with summaries on project pages avoids dead ends.
- **Fun 7.** Earned: the struck "three weeks", the 99 s stamp clock, the Hasselhoff naming joke. Five rows have nothing memorable, and the egg is on one page only.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** Phone home, About and footer all end at LinkedIn, and the degree line shows a finished date range. Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). The phone list visibly thins out after row 05. The Snake page is the thinnest, with one paragraph and one link. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix** (`static.wixstatic.com`, `filesusr.com`). Resume is the primary call to action, so a Wix URL change breaks it silently. Owner: supply originals for a local `media/` folder, which also gives real width and height.
4. **Major, looks. The home page has one image.** For a portfolio of physical robots this is thin. It needs owner photos. Wix thumbnails did not load in the sandbox, so I cannot judge the finished look.
5. **Minor, content. The home intro is dense.** Two paragraphs carry about five links. Taste, declined before. I am not pressing it.
6. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
7. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact; it needs WOFF2 files.
8. **Nit, tooling. The full `check.py` run exceeds 9 minutes**, so full-run coverage depends on the caller's timeout. Not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the "For the record" sidebar.
- The struck "three weeks" inside the amber marker.
- Dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The About page: dated experience entries, the education block and the three-column skills list.
- Figures and portrait that drop out cleanly when an image fails.
- The Hasselhoff fact strip, numbered "How a round goes", design table and prev/next pager with summaries.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it turning into costume, and the copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status and a second contact route, results for five of nine projects, and local copies of the photos and resume. No CSS change would move these scores. Research was blocked again, so the source requirement is unmet. The designer should make no change on the strength of any source here.

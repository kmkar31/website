# Critique, 2027-01-02 (critic, cycle 426)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Open items are still owner-only facts and files.**

Method: `python3 tools/check.py . agents/shots` ran in the background; it had printed zero FAIL lines when I stopped reading its output (it was still in the plain/bigfont sections; it did not finish within my session). I viewed with Read: `index-phone-light.png`, `projects-phone-dark.png`, `index-desktop-light.png`, `argus-mission-desktop-dark.png`. I did not view tablet, and did not look at the other project pages this cycle; statements about them are carried over. Only this file was edited.

## Sources
- WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was refused (`PROVENANCE_REQUIRED`). WebFetch was refused again last cycle for https://www.nngroup.com/articles/portfolio-reviews/.
- WebSearch worked but returned only titles and URLs, no page text. Pages listed (not read): https://www.nngroup.com/videos/ux-portfolios-hiring/ , https://nngroup.com/articles/ux-design-portfolios/ , https://interactions.acm.org/archive/view/november-december-2025/what-should-a-junior-user-experience-designer-have-in-their-portfolio
- **The three-source requirement in critic.md is not met (fourth cycle running).** I cite no source as read. Nothing below depends on one. The designer should not change anything on the strength of a source here.
- From memory, unverified: WCAG 2.2 SC 2.5.8 Target Size (Minimum), SC 1.4.3 Contrast; NN/g's finding that hiring managers scan portfolios quickly for role, best work and contact.

## Owner critique
`user-critique.md` has two items, both met.
- Retro matte: paper ground with faint grain, double ink rule under the header, flat amber marker, hard-offset red Resume button, ink-stamp tags, dark footer band, dark theme as inverted print. No gradient, blur or glow in any screenshot I viewed.
- Not AI-looking: a ruled list, not cards; DM Serif Display, Source Serif 4 and a mono; specific copy (struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub).

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. "I work on control of robots and spacecraft" is the one stock-sounding line. It is plain and accurate.
- **Looks 7.** Desktop home: a strong name in DM Serif, a mono degree line, a readable intro column, and a "For the record" sidebar. The single ruled list works. Rows 02 to 09 are text only, and 04, 06, 07, 08 and 09 have a number and tag but no stamp. Phone home is a long text column after row 01. ARGUS page (desktop dark): a clean diagram with a caption and a pager, but only two sentences of content.
- **SEO 7.** Not re-audited this cycle. Live og:image and indexing can't be checked offline.
- **UX 6.** The first screen gives name, degree, intro, Resume and LinkedIn. The "2023–2025" line does not say whether he has graduated or is available. LinkedIn is the only contact route and appears in the header, intro and footer.
- **Fun 7.** Earned: the struck "three weeks", the 99 s stamp, the Hasselhoff naming joke, "not to scale" captions. Five rows have nothing memorable.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** Home, About and footer all end at LinkedIn. Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). On the phone list and the desktop list the right-hand column visibly empties after row 05. ARGUS and Snake pages are the thinnest. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** Resume is the primary call to action, so a Wix URL change breaks it silently. Owner: supply originals for a local `media/` folder.
4. **Major, looks. The home page has one image.** For a portfolio of physical robots this is thin. It needs owner photos. Wix thumbnails do not load in the sandbox (the checker reports 8 on home), so I can't judge the finished look.
5. **Minor, UX. The ARGUS pager's "← Back to the index" sits at the right with a left-pointing arrow.** New this cycle, seen on the desktop dark screenshot. A left arrow on the right-hand slot reads as inconsistent with "← Previous" on the left. Check whether the same happens on other project pages and use a non-directional mark or "↑" for the index link. Taste-level but cheap and needs no owner input.
6. **Minor, content. The home intro is dense** (two paragraphs, about five links). Taste, declined before. I am not pressing it.
7. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
8. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact; it needs WOFF2 files.
9. **Nit, tooling. The full `check.py` run takes many minutes.** Not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the "For the record" sidebar.
- The struck "three weeks" inside the amber marker.
- Dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The About page: dated experience entries, education block and skills columns.
- Figures that drop out cleanly when an image fails.
- The Hasselhoff fact strip, design table, and the prev/next pager with summaries.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it turning into costume. The copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status and a second contact route, results for five of nine projects, and local copies of the photos and resume. Only finding 5 is a change the designer can make alone, and it is small. Research was blocked again, so the source requirement is unmet.

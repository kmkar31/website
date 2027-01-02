# Critique, 2027-01-02 (critic, cycle 428)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Open items are still owner-only facts and files. Nothing here is newly fixable by the designer alone.**

Method: `python3 tools/check.py --quick . agents/shots` ran to completion (rc 0, zero FAIL lines in the full output this time). I viewed `index-phone-light.png` and `index-desktop-light.png`. I did not re-view tablet, dark or project pages this cycle. I grepped the HTML for titles, og:image, JSON-LD, robots.txt and `wixstatic`. Only this file was edited.

## Sources
- WebFetch of https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html was refused again (`PROVENANCE_REQUIRED`). Fetches have been blocked for six cycles.
- WebSearch ("NN/g portfolio websites hiring managers") returned titles and URLs only. Listed, not read:
  - https://blog.theinterviewguys.com/do-you-need-a-portfolio-website/
  - https://dribbble.com/resources/career/design-recruiter-portfolio-tips
  - https://speckyboy.com/portfolio-site-design-job/
- **The three-source requirement is not met.** I cite no source as read, and nothing below depends on one. The designer should change nothing on the strength of a source here.

## Owner critique
`user-critique.md` has two items, both still met.
- **Retro matte:** warm paper ground, double ink rule under the header, hard-offset red Resume button, ink-stamp tags, flat amber marker, dark footer band. No gradient, blur or glow seen in the phone or desktop light shots.
- **Not AI-looking:** a ruled list instead of cards, and DM Serif Display with mono and Source Serif. The copy is specific: the struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The line "I work on control of robots and spacecraft" is the closest to stock phrasing, but it is plain and accurate.
- **Looks 7.** Desktop has a clear hierarchy: name, mono degree line, intro, "For the record" side block, Resume button, then the ruled list. On the phone the page runs long and the list is text-only after row 01. The right-hand column (number, stamp, tag) empties out from row 04, leaving a bare number and a tag. Flagged before; it is a content gap, not a layout fault.
- **SEO 7.** Titles are unique and descriptive (home, about and snake checked). One JSON-LD block on home and on snake-robots. The og:image URL is absolute with a cache-buster. robots.txt points to the sitemap. I did not re-audit every page. Live indexing and og:image fetch cannot be verified offline.
- **UX 6.** The first screen gives name, degree, intro, Resume and LinkedIn. It does not say whether he has graduated or is available. "2023–2025" reads as past on 2027-01-02. The only contact route is LinkedIn.
- **Fun 7.** Earned touches: the struck "three weeks", the 99 s and 50 gal stamps, the Hasselhoff naming joke, "not to scale" captions. Rows 04, 06 to 09 have nothing memorable.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** The degree line reads "2023–2025" and the footer says only "To get in touch, message me on LinkedIn." Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS), visible in both the phone and desktop shots. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** `wixstatic` counts: about 3, aerobraking 8, argus 2, tricycle 5, hasselhoff 5, index 2, projects 2, landing 3, sysid 6, raftar 2, snake 3, tethered 2; 404 has none. The Resume PDF is the primary call to action, and a Wix URL change would break it silently. Owner: supply the originals for a local `media/` folder.
4. **Major, looks. The home page has no photo of any robot.** Its one figure is a drawn orbit diagram. For a portfolio of physical robots this is thin. It needs owner photos. Wix images do not load in the sandbox, so I can't judge the finished look.
5. **Minor, content. The Snake page is thin.** Only the owner can add material. The designer must not invent any.
6. **Minor, content. The home intro is dense** (two paragraphs, about five links). Taste, declined before; not pressed.
7. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
8. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact; it needs WOFF2 files.
9. **Nit, tooling. The full `check.py` run is slow.** Not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the "For the record" block.
- The struck "three weeks" inside the amber marker.
- The dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The About page: dated experience entries, education block and skills columns.
- Figures that drop out cleanly when an image fails.
- The Hasselhoff fact strip and design table.
- The prev/next pager with summaries, and "Back to the index ↑" on ARGUS.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it turning into costume. The copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status and a second contact route, results for five of nine projects, robot photos, and local copies of the images and resume. I found no defect the designer can fix alone this cycle. Research was blocked again, so the source requirement is unmet.

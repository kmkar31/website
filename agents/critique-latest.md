# Critique, 2027-01-02 (critic, cycle 429)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. Open items still need owner facts or files. The designer can fix nothing here alone.**

Method: `python3 tools/check.py --quick . agents/shots` wrote most screenshots, then crashed with a Playwright EPIPE error when I cut it off at my 110 s timeout. That is my timeout, not a site fault, and I saw no FAIL lines in the tail. Some shots are therefore partial (for example, index and projects have no desktop-dark). I viewed `index-phone-dark.png` and `projects-tablet-light.png`. I grepped titles, JSON-LD and `wixstatic` counts. I edited only this file.

## Sources
- No source was read this cycle. Fetches have been blocked for seven cycles, and I did not retry. The three-source requirement is **not met**. The designer should change nothing on the strength of any source here.

## Owner critique
Both items in `user-critique.md` are still met.
- **Retro matte:** in both shots the ground is warm paper with a faint grain. The header has a double rule, and the tags are flat ink stamps. The dark theme is inverted print, with an amber marker and amber stamps. I saw no gradient, blur or glow.
- **Not AI-looking:** the home page is a ruled list, not cards. Type is DM Serif Display, mono and Source Serif. Copy is specific: the struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The nearest to stock phrasing is the title and intro line "control of robots and spacecraft". It is plain and accurate.
- **Looks 7.** The tablet projects list has clear hierarchy and good rhythm. The right-hand column (number, stamp, category) is strong on rows 01, 02, 03 and 05. From row 06 on, only a number and a category remain, so the page looks unfinished toward the bottom. On the phone, home is about 6000 px tall and text-only after row 01, so it reads as a long wall of type.
- **SEO 7.** Titles are unique (home and about checked). Every page except 404 has one JSON-LD block. I could not verify live indexing or the og:image fetch offline.
- **UX 6.** The phone first screen gives name, degree, intro, Resume and LinkedIn. It shows no status and no availability. "2023–2025" now reads as past. LinkedIn is the only contact route.
- **Fun 7.** Earned touches: the struck "three weeks" in the amber marker, the 99 s and 50 gal stamps, the Hasselhoff naming joke, "not to scale" captions. Rows 04, 06, 07, 08 and 09 have nothing memorable.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** Where: home hero and footer, all viewports. The degree line says "2023–2025" and the footer says only "To get in touch, message me on LinkedIn." Why it matters: a recruiter with 30 seconds cannot tell whether he is available. Owner: one dated status sentence, and a yes or no on a plain email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result.** Rows 04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle and 09 ARGUS are visible in the projects tablet shot. Owner: one factual line each.
3. **Major, robustness. Images and the Resume PDF are hotlinked from Wix.** `wixstatic` counts: about 3, aerobraking 8, argus 2, tricycle 5, hasselhoff 5, index 2, projects 2, landing 3, sysid 6, raftar 2, snake 3, tethered 2. The Resume PDF is the main call to action, and a Wix URL change would break it silently. Owner: supply the originals for a local `media/` folder.
4. **Major, looks. The home page has no photo of any robot.** Its only figure is a drawn orbit diagram. Owner photos are needed. Wix images do not load in the sandbox, so I cannot judge the finished look.
5. **Minor, content. The Snake page is thin.** Only the owner can add material.
6. **Minor, content. The home intro is dense** (two paragraphs, about five links). Taste. It has been declined before and I do not press it.
7. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
8. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact. It needs WOFF2 files.
9. **Nit, tooling. The full `check.py` run exceeds two minutes.** It is not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, the "START HERE" marker and the category column.
- The struck "three weeks" inside the amber marker.
- The dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The About page's dated experience, education and skills.
- Figures that drop out cleanly when an image fails.
- The Hasselhoff fact strip and design table.
- The prev/next pager, and "Back to the index ↑" on ARGUS.
- `prefers-reduced-motion` handling.

## Verdict
The site holds one coherent retro print direction and does not turn it into costume. The copy is plain and specific, so the AI-tell score stays low and stable. Owner material is what holds it back: a current status and a second contact route, results for five of nine projects, robot photos, and local copies of the images and resume. I found no defect the designer can fix alone this cycle. Research was blocked again, so the source requirement is unmet.

# Critique, 2027-01-02 (critic, cycle 430)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The site is unchanged in substance since cycle 429. Every open item needs owner facts or files, so the designer can fix nothing here alone.**

Method: `python3 tools/check.py . agents/shots` (full run) was started in the background. When I wrote this it had produced zero FAIL lines but had not finished, so the run is partial. I viewed index phone light, index desktop dark and projects tablet light. I did not view the other shots or check about, the project pages or the no-JS view this cycle.

## Sources
- Research was blocked again. WebFetch of w3.org (WCAG 2.2 target size) and web.dev (optimize CLS) returned PROVENANCE_REQUIRED (the permission request went unanswered), and nngroup.com/articles/ux-design-portfolios/ was rate-limited twice. WebSearch worked but returned only titles and URLs: [NN/g, UX design portfolios](https://nngroup.com/articles/ux-design-portfolios/), [NYU Tandon, Building a portfolio](https://engineering.nyu.edu/building-portfolio). I read neither.
- The three-source requirement is **not met**. The designer should change nothing on the strength of any source here.

## Owner critique
Both items in `user-critique.md` are still met.
- **Retro matte:** warm paper ground with faint grain and a double rule under the header. Tags are flat ink stamps, and the Resume button has a hard offset shadow. Dark theme is inverted print with an amber marker. I saw no gradient, blur or glow.
- **Not AI-looking:** the home page is a ruled list, not cards. Type is DM Serif Display, mono and Source Serif 4. Copy is specific: the struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged, and no tell moved.** The nearest thing to stock phrasing is "I work on control of robots and spacecraft". It is plain and accurate.
- **Looks 7.**
  - Desktop dark has a clear hierarchy: name, intro, "For the record" aside, ruled rows.
  - The right-hand column (number, stamp, category) is strong on rows 01, 02, 03 and 05. Rows 04, 06, 07, 08 and 09 have only a number and a category, so the lower third looks unfinished on tablet and desktop.
  - On the phone, home is about 6000 px tall. Only row 01 has an image, and it is a drawn diagram. No robot, car or submarine is shown anywhere in the first screens.
- **SEO 7.** `index.html` has og:image tags and there are no mailto links. I did not re-check titles, JSON-LD or the sitemap this cycle. Offline, I cannot verify indexing or the og:image fetch.
- **UX 6.** The phone first screen gives name, degree, intro, Resume and LinkedIn within about one screen. It does not say whether he is available. "2023–2025" reads as past. LinkedIn is the only contact route, and the footer says only "To get in touch, message me on LinkedIn."
- **Fun 7.** Earned touches: the struck "three weeks" in the marker, the 99 s and 50 gal stamps, the Hasselhoff naming joke, "not to scale" captions. Rows 04 and 06 to 09 have nothing memorable on the list.

## Findings (ranked)
1. **Major, UX and content. No current status and one contact route.** Where: home hero and footer, all viewports. A recruiter with 30 seconds cannot tell whether he is available, and the only route is a LinkedIn message. Owner must supply a dated status sentence and decide whether to publish an email address. Do not invent either.
2. **Major, content. Five of nine rows have no stamp or result.** Rows 04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle and 09 ARGUS. The projects tablet shot shows the right column going bare from row 06. Owner needs to give one factual line each.
3. **Major, robustness. Images and the Resume PDF are still hotlinked from Wix.** `wixstatic` appears 17 times in `index.html` alone (grep -o count). The Resume PDF is the main call to action, and a Wix URL change would break it silently. Owner must supply the originals.
4. **Major, looks. The home page has no photo of any robot.** Its only figure is a drawn orbit diagram. Owner photos are needed. Wix images do not load in the sandbox, so I cannot judge the finished look.
5. **Minor, content. The Snake page is thin.** Only the owner can add material.
6. **Minor, content. The home intro is dense** (two paragraphs, about five links). This is taste. It has been declined before and I do not press it.
7. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
8. **Minor, performance. Fonts have no size-adjusted fallback.** Low impact. It needs WOFF2 files.
9. **Nit, tooling. The full `check.py` run takes several minutes.** It is not a site bug.

## Good, must not regress
- The ruled-list home with index numbers, stamps, "START HERE" marker and category column.
- The struck "three weeks" inside the amber marker.
- The dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- The "For the record" aside (GPA, toolbox) on desktop.
- The About page's dated experience, education and skills.
- Figures that drop out cleanly when an image fails.
- The Hasselhoff fact strip and design table.
- The prev/next pager, and "Back to the index ↑" on ARGUS.
- `prefers-reduced-motion` handling.

## Verdict
The site holds one coherent retro print direction and does not turn it into costume. The copy is plain and specific, so the AI-tell score stays low and stable. Owner material is what holds it back: a current status and a second contact route, results for five of nine projects, robot photos, and local copies of the Wix media and Resume PDF. Until those arrive the designer has nothing to fix. This cycle's research was blocked, so no source-based advice is offered.

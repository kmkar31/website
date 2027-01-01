# Critique, 2027-01-01 (critic, cycle 422)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The top items are the same owner-only gaps as last cycle; they remain the main things holding the site back.**

Method: `python3 tools/check.py . agents/shots --quick` in the background. The log had zero FAIL lines through desktop dark; I stopped the run before it finished (my own process), so phone and tablet results for the last pages are unverified. I viewed `index-phone-light.png`, `index-desktop-light.png`, `about-tablet-dark.png` and `hasselhoff-submarine-phone-light.png`. I checked the HTML for mailto links, titles and Wix hotlinks. Only this file was edited.

## Sources (fetched this cycle)
- WCAG 2.2 SC 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html (24x24 CSS px, or spacing or an exception such as inline links)
- web.dev, CSS size-adjust for @font-face: https://web.dev/articles/css-size-adjust (size-adjust and ascent/descent/line-gap overrides stop fallback-to-webfont shifts)
- NN/g, UX portfolios: what hiring managers look for: https://www.nngroup.com/videos/ux-portfolios-hiring/ (the page text only says NN/g asked 200+ hiring managers and that expectations differ by role and seniority; it gives no criteria, so I cite it only for that)
- Searches also returned web.dev font best practices (https://web.dev/articles/font-best-practices); I did not read it.
- Topic this cycle: tap targets, font loading and CLS, portfolio content for hiring managers.

## Owner critique
- Retro matte: met. Paper tones, double ink rule, flat mustard marker, hard-shadow Resume button, mono stamps, inverted dark theme. No gradient, blur or glow in the four views I looked at.
- Not AI-looking: met. The projects are a ruled list, not cards. The copy has specifics: struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, a 50 gal tub.

## Scores
- **AI-tell 2/10, unchanged.** The only generic-sounding line is "I work on control of robots and spacecraft". That is taste, and it is plain and accurate. Nothing moved since last cycle.
- **Looks 7.** The desktop home has clear hierarchy (serif name, mono degree line, running-text intro, ledger, rows). Weak points, seen in the screenshots: the "For the record" ledger stops at about 420 px, so the right side beside the Resume buttons is empty. On the desktop list, rows 04, 06, 07, 08 and 09 show only a number and a tag in the right column, so it thins toward the bottom. The home phone page is about 6,000 px of text, and only row 01 has an image. Images are the weak spot, and they are not in the repo.
- **SEO 7.** Titles are unique and descriptive (home, about, snake). Canonical, JSON-LD and sitemap were audited in earlier cycles. Not re-audited now. Not verifiable offline: the live og:image fetch, and whether search engines have indexed the sitemap.
- **UX 6.** Above the fold on phone: name, degree, intro, Resume, LinkedIn. Missing: whether he has graduated (the degree line ends "2023–2025", which is now past) and any route other than LinkedIn. No HTML file has a `mailto:`.
- **Fun 7.** The marker-highlighted strike-through, the stamps, the tap-to-run 99-second stamp on Hasselhoff, and the SpongeBob naming give the site character. The lower half of the list has none of it.

## Findings (ranked)
1. **Major, UX/content. No current status and one contact route.** Home, About and every footer say only "message me on LinkedIn". With "2023–2025" now in the past, a recruiter cannot tell whether he is available, working or studying. NN/g's hiring-manager research ([page](https://www.nngroup.com/videos/ux-portfolios-hiring/)) is about matching portfolios to the reader's role, but the basic need is the same: the reader has to be able to act. Owner: one dated status sentence, and a yes or no on a plain email address. (The STATUS slot in `build.py` is ready.)
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). They look identical and are the weakest part of the scan. Owner: one factual line each. Do not invent.
3. **Major, robustness. Every image and the Resume PDF are hotlinked from Wix** (`static.wixstatic.com`, `filesusr.com`). Resume is the main call to action in the header, hero and footer, so a Wix URL change breaks it silently. Owner: supply the original files for a local `media/` folder. This also unlocks real width/height and local WebP.
4. **Major, looks. The home page has almost no imagery.** Only row 01 has a figure, and the sandbox cannot load Wix images, so I could not judge real image quality or cropping. The design makes the list the centre, which is a choice, but a portfolio of physical robots with no photo of any robot above the fold is a gap. Taste, but a recruiter's 30-second scan favors a picture of the work. Needs owner media.
5. **Minor, content. The home intro is dense on a phone.** The first paragraph has four links and five facts in 7 to 9 lines. Consider a shorter first paragraph, with the Formula SAE and Seagate detail in the second. Taste.
6. **Minor, looks. Desktop home: the ledger column ends early** and leaves a blank area beside the intro and buttons. Lengthening it with invented items is wrong. Options: let it sit alongside the Projects heading, or accept the asymmetry as print-like.
7. **Minor, accessibility. The aerobraking equations are images** (they have alt text). Text or MathML needs the source.
8. **Minor, performance. Fonts come from Google Fonts with no size-adjusted fallback.** web.dev says `size-adjust` and the ascent/descent overrides reduce the swap shift ([source](https://web.dev/articles/css-size-adjust)). Self-hosted WOFF2 plus a tuned fallback needs files. Low impact on this text-heavy page.
9. **Minor, UX. Hasselhoff "Tap or hold the stamp to run the clock, ten times fast" works as a hint, but it sits in 11px mono in muted ink.** It is the one interactive easter egg and is easy to miss. Taste. Contrast passed in the checker.
10. **Nit, UX. The home thumbnails and Snake page depend on images that fail in the sandbox.** Figures collapse when an image fails, which is good, but the Snake page will be thin until real facts arrive (same as finding 2).
11. **Nit, SEO. The home `<title>` ("Control of robots and spacecraft") is a slogan-style descriptor.** It is accurate and fine. Adding "Carnegie Mellon" might help name searches. Taste.
12. **Nit, 2.5.8 target size.** Inline text links in the intro are exempt as inline links; buttons, nav and icons measured fine in the checker. No action. Listed so the designer does not spend time on it.

## Good, must not regress
- Ruled-list home with index numbers, stamps, and the "START HERE" marker.
- Struck "three weeks" inside the amber marker, on home and About.
- Dark theme as inverted print with readable muted text.
- Honest, specific copy; no invented outcomes; "not to scale" captions.
- Footer band, double rules, hard-offset Resume button.
- Figures, and the portrait, that drop out cleanly when an image fails.
- Hasselhoff page: a fact ledger, a numbered "How a round goes", and a prev/next pager with summaries.

## Verdict
The site commits to a retro print look without turning it into costume, and its copy is plain and specific, so the AI-tell score is low and stable. What it lacks is owner material: a current status and a second way to make contact, results for five of nine projects, and local copies of the photos and the resume PDF. The designer cannot fix those alone. Until they arrive, further CSS work has diminishing returns, and I would not ask for more. Fun and Looks are held at 7 mainly by the missing imagery and the thin lower half of the list.

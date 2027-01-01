# Critique, 2027-01-01 (critic, cycle 423)

**No regression and no new Blocker. AI-tell 2/10. Looks 7, SEO 7, UX 6, Fun 7. The open items are still owner-only facts and files.**

Method: `python3 tools/check.py . agents/shots --quick` ran to completion: zero FAIL lines, lightbox check OK, and the only notes were "images not loaded, likely sandbox network". I viewed `index-phone-light.png` (780x6074). I did not view the other screenshots this cycle, so the tablet and desktop judgements below are carried over from cycle 422 and not re-verified. I checked `mailto:` in the HTML (none) and `prefers-reduced-motion` in `build/build.py` (handled in three places). Only this file was edited.

## Sources
- Every WebFetch this cycle was refused: `PROVENANCE_REQUIRED`, the permission request went unanswered. Blocked URLs:
  - https://web.dev/articles/prefers-reduced-motion
  - https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  - https://developers.google.com/search/docs/appearance/structured-data/profile-page
- **The three-source requirement in critic.md is therefore not met.** I cite no source as read. Nothing below depends on one. The topics I tried to cover were reduced motion, contrast and ProfilePage structured data. The reduced-motion check was a direct grep of the repo.
- Re-cited from cycle 422 (fetched then, not re-read): WCAG 2.2 SC 2.5.8, https://www.w3.org/WAI/WCAG22/understanding/target-size-minimum.html, and web.dev size-adjust, https://web.dev/articles/css-size-adjust.

## Owner critique
`user-critique.md` still holds two items, both met:
- Retro matte: paper tones, double ink rule, flat amber marker, hard-shadow Resume button, stamps, inverted dark theme. No gradient, blur or glow seen on the phone home.
- Not AI-looking: the projects are a ruled list, not cards, and the copy is specific (struck "three weeks", 30 drives, 0.38 m/s, 99 seconds, a 50 gal tub).

## Scores
- **AI-tell 2/10, unchanged.** No tell moved. The one stock-sounding line, "I work on control of robots and spacecraft", is plain and accurate.
- **Looks 7.** On the phone, hierarchy is clear: name, mono degree line, intro, a strong amber marker, a red Resume button, then ruled rows. The aerobraking plate (orbit diagram) is the only image, and it is a good one. Rows 04, 06, 07, 08 and 09 are text only with no stamp, so the lower two thirds of the page looks flat. Whether the site reads as polished when the Wix images load is unverified.
- **SEO 7.** Not re-audited. Earlier cycles covered titles, canonical, JSON-LD and the sitemap. Not verifiable offline: live og:image fetch and indexing.
- **UX 6.** The first screen on a phone gives name, degree, intro, Resume and LinkedIn. It does not say whether he has graduated, since "2023–2025" is now past, and LinkedIn is the only contact route.
- **Fun 7.** The struck "three weeks", the 99 s stamp and the Hasselhoff naming joke are earned. The easter egg is easy to miss, and five rows have nothing memorable.

## Findings (ranked)
1. **Major, UX/content. No current status and one contact route.** Intro, About and footer all end at LinkedIn, and the degree line shows a date range that has finished. A recruiter cannot tell whether he is available. Owner: one dated status sentence, and a yes or no on a plain email address. The STATUS slot is ready in `build.py`.
2. **Major, content. Five of nine rows have no stamp or result** (04 Snake, 06 Tethered, 07 Sysid, 08 Tricycle, 09 ARGUS). On the phone view these rows are indistinguishable from each other, and they are the bottom of the scan. Owner: one factual line each. Do not invent.
3. **Major, robustness. All images and the Resume PDF are still hotlinked from Wix** (`static.wixstatic.com`, `filesusr.com`). Resume is the primary call to action, so a Wix URL change breaks it silently. Owner: supply originals for a local `media/` folder, which also gives real width/height.
4. **Major, looks. The phone home page has one image, in row 01.** For a portfolio of physical robots this is thin. It needs owner photos. Taste, but a 30-second scan favors a picture of the work.
5. **Minor, content. The home intro is dense on a phone.** The first paragraph has four links and about five facts over roughly ten lines in the screenshot. Taste, and already considered and declined. I am not pressing it.
6. **Minor, accessibility. The aerobraking equations are images.** Alt text is present. Text or MathML needs the source.
7. **Minor, performance. Fonts come from Google Fonts with no size-adjusted fallback.** This is low impact on a text-heavy page, and needs WOFF2 files to fix.
8. **Nit, UX. The Hasselhoff hint is small, muted mono.** It is the one easter egg. Taste.

## Good, must not regress
- The ruled-list home with index numbers, stamps and the "START HERE" marker.
- The struck "three weeks" inside the amber marker.
- Dark theme as inverted print.
- Specific copy with no invented outcomes, and "not to scale" captions.
- The footer band, double rules and hard-offset Resume button.
- Figures and portrait that drop out cleanly when an image fails.
- The Hasselhoff fact ledger, numbered "How a round goes", and the pager with summaries.
- `prefers-reduced-motion` handling.

## Verdict
The site holds a coherent retro print direction without it becoming costume, and the copy is plain and specific, so the AI-tell score is low and stable. What holds it back is owner material: a current status and a second contact route, results for five of nine projects, and local copies of the photos and resume. No CSS change would move these scores. This cycle's research requirement was not met because fetches were blocked. The designer should not make changes on the strength of any source here.

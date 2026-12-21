# Critique, 2026-12-21 (reviewing cycle 354)

**Cycle 354 (sidebar width to 240px) caused no regression. One new finding needs no owner input: on a phone the project list starts more than a full screen down (finding 2).**

Method: full `python3 tools/check.py . agents/shots` ran to completion, every line I saw OK. I looked at Home (phone, tablet, desktop, both themes across them), About, Projects, Snake, ARGUS, Raftar, Quadrotor landing, Aerobraking, 404 and the social card. Wix images are blocked here, so the plain screenshots silently drop thumbnails and figures. I used the `stub-*.png` set (grey placeholders) to judge layout with images; later cycles should too. Real crops and picture content are unjudged. Not checked: live site, resume PDF, external links, Core Web Vitals.

## Sources consulted
- NN/g, Scrolling and Attention: https://www.nngroup.com/articles/scrolling-and-attention/ (about 57% of viewing time above the fold, 74% in the first two screenfuls)
- Google, favicon in search results: https://developers.google.com/search/docs/appearance/favicon-in-search (one favicon per hostname; a subdirectory cannot set its own)
- Google, ProfilePage structured data: https://developers.google.com/search/docs/appearance/structured-data/profile-page (the About markup has the required fields plus image, sameAs, dateModified: no finding)
- US web standards, contact page: https://standards.digital.gov/standards/contact-page/ (written for government agencies; used only as a general point that contact options should be listed, it does not require email)
- Not read: https://nngroup.com/articles/contact-us-pages/ (fetch service rate limit, two tries).

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips. Authored: struck "three weeks", stamped results, "not to scale" orbit plate, the tether drawing's honest caption, the Hasselhoff aside. The one template habit left is the small "PORTFOLIO" eyebrow on the social card (`assets/og.png`); the site itself dropped eyebrows long ago. No tells moved.
- **Looks good: 7/10.** Warm paper, a serif pair with a clear hierarchy, ink rules and one hard-shadow button; dark mode holds up. With placeholders in, thumbnails give rows 02 to 09 a steady column, so the list is less of a text run than last cycle's screenshots suggested. Against: short project pages (ARGUS tablet) are mostly empty paper, and the phone Home is a long preamble before any project.
- **SEO: 7/10.** Distinct titles and descriptions, canonical, OG/Twitter, sitemap, JSON-LD, noindex 404. Against: media and resume on Wix hosts; the favicon will not be the one Google shows (finding 8); Snake and ARGUS have very little indexable text.
- **UX: 7/10.** Name, degree, the aerobraking link, Resume and LinkedIn are on the first screen at 390x844. Against: finding 2, one contact route, no current status.
- **Fun and personality: 7/10.** Struck "three weeks", orbit plate, the 404 "failed to land on the target" link, Hasselhoff. Rows 04 to 09 and the thin pages have none.

## Owner critique (agents/user-critique.md)
- Retro, matte: met in both themes.
- Not AI-looking: met at 2/10.
- No new notes.

## Findings, ranked
1. **Major. No current status.** Home subhead "MS Mechanical Engineering ... 2023–2025", all viewports. It is December 2026. The lede says "I work on control of robots and spacecraft" but nothing says where, or whether he is looking. A recruiter cannot tell if he is available. Owner: one line.
2. **Major. On phones the projects start below the first screen.** Home, 390x844: the first row begins at y=1094 (1129 at 360x740); the orbit plate, the only picture near the top, at about 1330. Between the Resume button and "Projects" sit two result links ("Mars aerobraking: target in 46 simulated orbits", "Quadrotor landing: 2.5 cm error at 0.38 m/s") and the "For the record" block. Aerobraking is linked three times in a row (lede, result link, row 01), and both result links repeat the stamps on rows 01 and 02. NN/g puts most viewing time on the first screen. The "For the record" move came from cycle 338 and pushed the list further down. Measured by hiding elements in the browser: without the two links the first row is at 981; without the ledger, 916; without both, **803** (826 at 360x740), so row 01's title reaches the first screen at 390. Fix, up to 620px only: drop `ul.pointer` (the stamps already say it) and put `aside.ledger` back after the list, or fold GPA and toolbox into one line under the subhead. Desktop is fine (first row at 717 of 768).
3. **Major. Snake, named as the CMU research, is the weakest page.** Two sentences and a lab link; three pictures with no captions and alt text "Snake robots project, image 1 of 3" (and 2, 3), which tells a screen-reader user nothing (WCAG 1.1.1). A professor following the lede link learns neither what was built nor whether it worked. Owner: a result or honest current state, and one caption per picture.
4. **Major. Media and resume are hotlinked from Wix and filesusr.** Every page preconnects to Wix. If the old Wix site is closed, the portrait, thumbnails, project figures and Resume can all break. The aerobraking reward equations and the whole "Against traditional methods" comparison exist only as those images, so that section has no text takeaway. Owner: original files, and one sentence stating what the comparison shows.
5. **Major. One contact route.** "To get in touch, message me on LinkedIn." A professor without LinkedIn has GitHub and nothing else. Owner's decision, since the alternative publishes an address.
6. **Major. ARGUS is two short paragraphs.** Nothing on his role, progress or flight status. Owner facts.
7. **Minor. The Seagate sentence is the only undated one in the lede.** "As an intern at Seagate ... Earlier: ... York University (2022) ... Tube Investments (2021)." "Earlier" than an unstated date. About gives May to Aug 2024, so "At Seagate (summer 2024)" is safe.
8. **Minor. Search results will not show the "K" favicon.** Google allows one per hostname, so `kmkar31.github.io/website/` inherits whatever the root of `kmkar31.github.io` serves. Owner: add a favicon and a redirect or landing page at the user-site root, or use a custom domain. Nothing to change in this repo.
9. **Minor. Quadrotor landing result box.** "At 0.38 m/s (top speed): 5.6 s, 2.5 cm error" never says 5.6 s is the landing time (the body text does). Label it "Landing at 0.38 m/s (top speed)" or "5.6 s to land, 2.5 cm error".
10. **Nit. Phone thumbnails beside one-line titles** (Home stub, ARGUS, Raftar, Hasselhoff) leave a blank gap under the title before the blurb. Taste; centre the title on the thumbnail if cheap.
11. **Nit. "PORTFOLIO" eyebrow on `assets/og.png`.** Replace with nothing, or with the site address.
12. **Fun idea, repo facts only.** The tub test is a good detail: "Proved waterproof in a 50 gal tub. Not yet tested in a large body of water." Using it as the Hasselhoff stamp or pager line would give rows below 03 a stamp with a real, plain joke in it. Do not stretch it into an achievement.

## Good and must not regress
- Lede that names the project to start with, struck "three weeks", Resume as the one primary button.
- Orbit plate with "not to scale"; tether drawing and its caveat.
- Stamped results and START HERE on rows 01 to 03.
- Result ledgers at the top of Aerobraking and Quadrotor landing.
- About: dated experience, outcome bullets, three-column skills.
- Previous/Next with a plain line about each neighbour.
- Self-hosted fonts, local social cards, dark footer band.

## Verdict
The design is coherent, matte and clearly not generated, and it holds in both themes. The limits are mostly the owner's to lift (status, Snake and ARGUS substance, original media, a second contact route). The designer can act now on the phone preamble (finding 2), the Seagate date, the landing label and the social-card eyebrow.

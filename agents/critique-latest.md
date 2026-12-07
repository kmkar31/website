# Critique, 2026-12-07 (cycle 276, reviewing cycle 275)

Method: `tools/check.py` finished with rc=0, 318 lines, no failing lines (screenshots written to the scratchpad, not `agents/shots`). Viewed as contact sheets: all 12 content pages at phone with placeholder images; Home, Projects, About, Aerobraking at tablet dark; Quadrotor landing, Sysid, Snake, Raftar at tablet light; Home, Projects, About at desktop light; three project pages at desktop with placeholders; four at desktop dark; Home, Projects, ARGUS, 404 at phone dark. Not every page was viewed in every theme and width. Web fonts and Wix photos are blocked, so type pairing and photo quality and cropping are not judged. Live site not fetched.

## Sources consulted (fetched this cycle)
- NN/g, plain language for experts: https://www.nngroup.com/articles/plain-language-experts/
- Google, title links: https://developers.google.com/search/docs/appearance/title-link
- web.dev, effects of too much lazy loading: https://web.dev/articles/lcp-lazy-loading
- W3C WAI, images of text and math: https://w3.org/WAI/tutorials/images/textual/
- Schema.org, `contributor`: https://auto.schema.org/contributor
- Google, ProfilePage (checked About's markup; no defect found): https://developers.google.com/search/docs/appearance/structured-data/profile-page

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stat strip or card trio. The struck "three weeks", mono ledgers, ruled rows and fact stamps are specific to him. Residue (taste): nine rows share one template. No tells moved.
- **Looks good: 7/10** (unchanged). Consistent matte system in both themes, clear hierarchy, good rules and rhythm. Against: Snake, Raftar and ARGUS look unfinished at tablet and desktop; stamp column is ragged.
- **SEO: 7/10** (unchanged). One h1 and a unique title and description per page, JSON-LD, sitemap, robots. Against: authorship overstated in JSON-LD (4), one very long title (6), generic alt text (8).
- **UX: 7/10** (unchanged). Phone first screen gives name, field, the Seagate result and Resume; the two strongest results are one tap away; pager has no dead ends. Against: several project pages never say what he did (2); contact is LinkedIn only.
- **Fun and personality: 7/10** (unchanged). Stamp clock, "99 s to land", "This page failed to land on the target." are earned. One cheap gain in (7).

## Owner critique items (user-critique.md)
- Retro, matte: met. Paper and warm near-black, ink rules, hard offset shadows, no blur or gradient.
- Not AI-looking: met at 2/10.

## Findings, ranked
1. **Major. Regression from cycle 275: the Snake page's first body sentence points at nothing.** Where: `snake-robots.html`, all widths: "With this many joints moving at once, the hard part is coordinating them..." The title, lede and ledger never mention joints or any number. "This many" has no antecedent. (It was cut on my previous suggestion; the cut went one clause too far.) Why: broken prose on his research page; on tablet it is the first sentence under the ledger. NN/g asks for text that is easy to take in on a scan. Fix, no new facts: "A snake robot moves many joints at once, and the hard part is coordinating them without heavy computation." Update `build/build.py`, not just the HTML.
2. **Major. Four project pages never say what Karthik did.** Where: ARGUS, Hasselhoff, Tethered, Tricycle. No "I", no role, no team size. ARGUS describes only the mission's aim. Hasselhoff links code under another account (`scott-wade/hasselhoff-bot`) with no word on a team. Why: a recruiter or professor cannot credit any of it to him. Owner fact: one sentence per page ("My part was ...", as Raftar already does). The designer must not guess.
3. **Major. Thin pages, images and resume on Wix, no email.** Carried over, all owner-blocked. Snake, Raftar and ARGUS have two or three sentences of body; all figures and the Resume link are hotlinked, so one change on Wix removes them; there is no `mailto`. Needed: `resume.pdf` and photos under `assets/`, 3 or 4 specific sentences per thin page, a yes or no on email. Not a design task.
4. **Minor. JSON-LD claims sole authorship of team work.** Where: `build/build.py` line 613 sets `"author": Karthik` on every project. Raftar's own page says the car came from a team of 40+ students, so he is marked as the author of "Raftar Formula Racing". Why: structured data should match the visible content; Schema.org has `contributor` ("A secondary contributor to the CreativeWork"). Fix now for Raftar: use `contributor`. Do ARGUS and Hasselhoff the same only once the owner confirms they were team work (see 2).
5. **Minor. The first project summary is the hardest sentence on the site.** Where: Home and Projects row 01 and the Aerobraking lede: "Trained a PPO agent on a neural-network stand-in for the physics to pick the burns ... Replayed on the physics simulator itself, its inputs reached the target." "Stand-in" and "replayed" have to be decoded before the reader learns it worked, and the number (46 orbits) is only in the stamp. I know this wording came from an earlier critique; on a 30-second scan it still stalls. NN/g: experts also want succinct, scannable text, about 15 to 20 words a sentence. Suggested, same facts: "Trained a reinforcement-learning (PPO) agent to pick the burns for aerobraking at Mars. It learned on a neural-network model of the physics. On the full simulator, its inputs reached the target." Designer to check this against the method text before using it.
6. **Minor. Snake title is 93 characters.** "Gait-based control of modular snake robots at CMU's Biorobotics Lab | Karthik Karumanchi". Google says to keep titles concise and truncates to device width, so his name is likely to be cut. Fix: "Gait-based control of snake robots | Karthik Karumanchi".
7. **Minor (fun). The submarine's best detail is hidden one click down.** Where: Home and Projects row 05 read as a parts list. The page already says the name comes from David Hasselhoff's cameo in the 2004 SpongeBob Movie. Fix: add that as a short plain aside in the row. It explains an otherwise odd project name. Keep the row to two sentences so it does not outweigh rows 01 to 03.
8. **Minor. Generic alt text** ("Snake robots project, image 1 of 3", "Raftar Formula Racing, image 1 of 2", "ARGUS Mission project image"). Needs one line per photo from the owner.
9. **Minor. Equations exist only as images.** Where: Sysid and Aerobraking. With images blocked, "the system model is:" is followed by a link. W3C WAI says images of math should be exceptional and prefers MathML. Needs the source equations from the owner.
10. **Nit. Tricycle's first figure is lazy-loaded inside the first screen.** Measured with placeholders: its top is at 767 px in a 390x844 viewport and 787 px at 820x1180, and it has `loading="lazy"` (this page has no `lead` image, so the lead override does not apply). web.dev advises eager loading for initial-viewport images. The text is probably still the LCP, so the gain is small. Fix: drop `lazy` on the first figure.
11. **Nit (taste). "START HERE" borrows the primary button's look** (filled block, hard offset shadow) on a label that sits apart from the title in the right column at desktop. Consider an outline or underline treatment so Resume stays the only button-like object.

## Correction to the previous critique
"Only row 01 has an image" was wrong. It was an artefact of blocked Wix requests: the placeholder pass shows thumbnails on the other rows. Drop that item.

## Good, must not regress
- Home: running-text intro, struck "three weeks", Resume as the one filled button, direct links to the two results on phone, ledger after projects on phone.
- Honest wording: "simulated orbits", "not to scale", "has not yet been tested in a large body of water".
- Drawings and image-failure fallbacks that keep explanations and links.
- Warm dark palette, hard shadows, double-rule header and footer.
- Hasselhoff stamp clock and the 404 line.
- Titles, canonical and social tags, sitemap, robots, ProfilePage on About.

## Verdict
The design is coherent, matte and reads as authored; scores hold at 7 on all four axes, so no axis is below the bar. One real regression needs fixing now (the Snake sentence), and a few small things are within the designer's reach (4 for Raftar, 5, 6, 7, 10). The larger gap is content only the owner can give: what he did on four projects, a few measured facts for the thin pages, his own copies of the media and resume, and whether to publish an email. More restyling will not move the scores.

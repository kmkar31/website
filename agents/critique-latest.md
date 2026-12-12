# Critique, 2026-12-12 (cycle 306, reviewing cycle 305)

**Cycle 305 changed no site files, so it introduced no regression. A fresh read of the copy and drawings found five points the designer can fix without the owner (4, 11 to 14). The larger limits still need owner facts or files.**

Method: ran `python3 tools/check.py . agents/shots` to the end; the last 80 output lines, which I read, are all OK (I piped the output, so I did not capture the exit code). Looked at Home (phone light, tablet dark, desktop light), About (phone light, desktop light), Aerobraking (upper part, phone light and desktop dark), Quadrotor landing (phone), Hasselhoff (phone dark, desktop light), Tethered, Tricycle, ARGUS, Snake (phone light) and Sysid (phone dark). Other screenshots were not opened. Wix images and web fonts do not load here, so photo quality and final type were not judged. The live site and external links were not checked (the sandbox proxy refuses the live host). No site files edited.

## Sources consulted (the fetch service returned stored copies)
- Laws of UX, Von Restorff effect (limit emphasis so items do not compete): https://lawsofux.com/von-restorff-effect
- Baymard, badge UI (a badge on most items stops working as a highlight; wording should be self-explanatory): https://baymard.com/blog/badge-ui
- W3C, Understanding 2.5.3 Label in Name: https://www.w3.org/WAI/WCAG21/Understanding/label-in-name
- NN/g, Avoid PDF for on-screen reading: https://www.nngroup.com/articles/avoid-pdf-for-on-screen-reading/

## Scores
- **AI-tell: 2/10** (unchanged). No gradients, glass, glow, stats strip, card trio or chips on photos. Authored: the struck-through "three weeks", the "not to scale" drawings, "For the record", the hold-to-run 99-second stamp. One tell is creeping in: a chip on seven of nine rows is the uniform-decoration habit, whatever its style (finding 4). No tells moved since last cycle.
- **Looks good: 7/10** (unchanged). Ruled rows, serif and mono pairing and a warm dark theme hold. Against: the right column of the list is now a stack of red boxes that compete with each other; ARGUS and Snake are nearly bare.
- **SEO: 7/10** (unchanged). One h1, unique titles and descriptions, social cards, JSON-LD, sitemap. Against: Wix-hosted images with hash filenames, generic alt texts, no host-root robots.txt or favicon.
- **UX: 7/10** (unchanged). Name, field, Resume and LinkedIn are easy to find, and project pages have a pager. Against: no current status, LinkedIn-only contact, third-party resume, a lead summary that takes two reads.
- **Fun and personality: 7/10** (unchanged). Dry and specific; the Hasselhoff stamp is still the best touch, and it loses force when six other rows wear the same box.

No axis is below 7.

## Owner critique items (agents/user-critique.md)
- Retro, matte: met in light and dark. Flat surfaces, hard offset shadow, double rules, no gloss.
- Not AI-looking: met at 2/10. Watch the chip repetition (finding 4).

## Findings, ranked

1. **Major (carried, owner). No current status.** Home, all widths: the subtitle ends "2023–2025" and it is December 2026. A recruiter cannot tell whether he is working or looking. Needs one sentence.

2. **Major (carried, owner). Several project pages do not say what he did.** ARGUS, Tethered, Hasselhoff and Tricycle give no role, team size or year. The Hasselhoff code link is under another account (`scott-wade`). Also still open as a question: whether the York 2022 pin-puller work on About is the Tethered project (the designer rightly did not link them unconfirmed).

3. **Major (carried, owner). Resume and project media are on Wix.** The main button and every photo depend on a third-party host, and the resume downloads from a hash-named `filesusr.com` address. A PDF also reads poorly on a phone (NN/g, above); About is the on-screen version, so keep it current. Needs the PDF and originals committed.

4. **Major (new, designer). The result stamps have stopped meaning "result", and one misleads.** Home and Projects, all widths. Seven of nine rows carry the same red box. Only "46 simulated orbits", "2.5 cm error at 0.38 m/s" and "Podium" are outcomes. "99 s to land" is the game's time limit, but in a column of results it reads as a time he achieved ("lands in 99 s"). "4 fitted coefficients" counts model parameters, "12 km/h target" is a requirement, and "500 m of tether" is a design dimension. When most rows are highlighted, none stands out (Von Restorff, Baymard, above). Cycle 22 removed label-only stamps so that stamps sat "only where the number is the point"; cycle 277 added two back. Fix: keep the box for the three outcomes. Drop it from the other rows, or set those facts as plain mono text in the subject line. If Hasselhoff keeps one, word it "99 s time limit".

5. **Major (carried, owner). The lead project's comparison has no text numbers.** Aerobraking, "Against traditional methods" rests on one image, so "46 simulated orbits" has nothing to compare with.

6. **Major (carried, owner). ARGUS and Snake pages are thin.** ARGUS has a summary and one sentence of substance; Snake, the research the Home intro names first, has no method or outcome.

7. **Minor (carried, owner). Headline results lack conditions or values.** Number of landings behind "100%" and "2.5 cm"; whether the tricycle was built; the Sysid page reports no coefficient values or fit error.

8. **Minor (carried, owner). Images carry meaning with no text.** Six photos have placeholder alt text and no caption (Snake 3, Raftar 2, ARGUS 1). The Aerobraking reward and Sysid model equations are images only.

9. **Minor (carried, owner action). robots.txt and the K favicon sit under `/website/`.** Needs a `kmkar31.github.io` root repo or a custom domain.

10. **Minor (carried, owner). Reuse rights for borrowed pictures** on Tethered (IEEE Spectrum, CubeSatShop): credited, permission not recorded.

11. **Minor (new, designer). The drawing states a radius the text does not.** Quadrotor landing, "Top view": the plate labels `r = 0.8 m`, while the text and caption say "a 0.8 m circle", which a reader could equally take as the diameter. I found nothing in the repo, back to the first commit, that says which. Fix: label the line's circle "0.8 m circle" with no `r =`, and ask the owner.

12. **Minor (new, designer). The lead project's summary is hard to parse.** Home row 01, Projects row 01 and the Aerobraking lede: "On the physics simulator itself, its inputs reached the target." "Inputs" is control jargon here, and "itself" has nothing to contrast with until the reader reconstructs the sentence before. This is the most-read sentence about the strongest project. Suggested, using only what the page says: "Replayed on the physics-based simulator, the burns it chose still reached the target."

13. **Nit (new, designer). "then tracks it" points at the wrong noun.** Quadrotor drawing caption: "flies from a random start to the origin and then tracks it." Grammatically "it" is the origin. Say "then tracks the Tumbller", after checking that is what happened (the section text says the controller tracked the landing platform).

14. **Nit (new, designer). The running countdown keeps its old accessible name.** Hasselhoff: after a press the button shows "92 seconds" while `aria-label` still says "99 seconds. Starts or resets the clock." (measured). The name no longer contains the visible text (2.5.3, above; the page does not address changing text, so this is my reading). Fix: drop `aria-label` and use a visually hidden or `aria-describedby` hint for "starts or resets the clock".

15. **Nit (carried, owner). Tricycle load cases** differ between text ("fatigue") and figure caption ("static").

## Good, must not regress
- Home intro in running prose, the marker band on "three weeks to 15 minutes", Resume as the only filled button, the two result links on phone.
- List layout at all three ranges: phone, two columns on narrow tablets, three columns from 820px.
- Honest wording: "simulated orbits", "12 km/h target" on the Tricycle page, "not to scale", "has not yet been tested in a large body of water".
- Hasselhoff stamp and ruled tables; delta-V scale; quadrotor top-view drawing.
- With images blocked: equations become labelled links and no empty boxes remain.
- Pager with neighbour summaries, breadcrumb, facts rows, double-rule header, solid footer band.

## Verdict
The site is coherent, plain and recognisably one person's, and the retro matte direction holds. It is not finished: the stamp column has drifted from marking results to decorating rows, and one technical drawing asserts more than the text does. Both are cheap to fix. The bigger gains still need the owner: current status, his role on each project, the comparison figures, a local resume and images, captions and alt text.

#!/usr/bin/env python3
"""Screenshot + automated checks for the portfolio.

Usage: python3 tools/check.py [site_dir] [out_dir] [--quick]
--quick runs the renders (all pages, 3 sizes, 2 themes) and the fonts, stub, theme, pager, identity, header and link passes only.
Defaults: site_dir=. , out_dir=agents/shots

Renders every page at phone / tablet / desktop in light and dark themes, saves
screenshots, and prints objective findings: horizontal overflow, tap targets
under 44px, low text contrast (WCAG AA), missing alt text, images that failed
to load, missing <h1>, console errors.
Note: external requests (Wix images) are blocked on purpose so the run is fast; broken images are
reported separately and are not layout bugs. Fonts are local files, so every pass renders the real type;
a font pass fails if a face does not load or Home's Resume button leaves a short phone's first screen.
A second "stub" pass answers every Wix image request with a grey 1600x900
placeholder (screenshots stub-*.png) so image layout, order and the lightbox can
be checked, at 320, 340, phone, 621 (narrow tablet) and desktop widths.
A transparent-PNG pass covers equation images (fitted overlay, actual size,
browser Back, failed-load links) at several image shapes.
A drawing pass checks that plate labels do not clip, collide or have a line through them, Projects stamps stay on one line and, on phones, sit beside their row number under full-width text.
A word pass raises the default font size step by step and fails if a heading splits a word without a hyphen; a measure
pass keeps desktop running text at or under about 80 characters a line.
A blocked-image pass checks that explanations and source links outlive failed pictures.
A theme pass compares system dark with toggled dark and checks the current-page and filter cues in forced colours; a pager pass
checks its width on wide screens. An identity pass requires the owner's name on the first phone screen.
A stamp pass clicks, taps, holds and keys the Hasselhoff stamp, with and without reduced motion.
A header pass fails a masthead that wraps at any width from 621 to 1100px (16, 20 and 24px default fonts) or a section anchor hidden under it,
and a wrapped one that stays sticky (28 and 32px fonts, WCAG text spacing on narrow phones).
A typeset pass fails a figure that can wrap away from its unit, a year range that is spaced or can wrap, or a straight quote, in visible text.
A 404 pass fails any relative link in 404.html. A print pass keeps each list row and About's skill columns on one sheet and About to two A4 sheets.
A synthetic animated GIF covers the Pause/Play control, with and without reduced motion.
Another pass sets a 32px browser default font size and checks for overflow. Placeholders say nothing about photo quality or true aspect ratios.
"""
import glob, os, re, struct, sys, zlib
from playwright.sync_api import sync_playwright, Page

_goto = Page.goto
def _goto_retry(self, url, **kw):
    # file:// navigations occasionally abort in the sandbox (net::ERR_ABORTED); retry before failing
    for attempt in range(3):
        try:
            return _goto(self, url, **kw)
        except Exception as e:
            if "ERR_ABORTED" not in str(e) or attempt == 2:
                raise
            self.wait_for_timeout(300)
Page.goto = _goto_retry

QUICK = "--quick" in sys.argv  # renders, core checks, fonts, stub, theme, pager, identity; skips the exhaustive passes
sys.argv = [a for a in sys.argv if a != "--quick"]
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "agents/shots")
os.makedirs(OUT, exist_ok=True)
VIEWPORTS = {"phone": (390, 844), "tablet": (820, 1180), "desktop": (1366, 900)}

JS_CHECKS = """() => {
  const lum = c => { const [r,g,b] = c.map(v => { v/=255; return v<=.03928 ? v/12.92 : Math.pow((v+.055)/1.055, 2.4); }); return .2126*r+.7152*g+.0722*b; };
  const parse = s => { const m = s.match(/rgba?\\(([^)]+)\\)/); if(!m) return null; const p = m[1].split(',').map(Number); return {c:p.slice(0,3), a: p.length>3?p[3]:1}; };
  const bgOf = el => { while (el) { const cs0 = getComputedStyle(el); if (cs0.backgroundImage && cs0.backgroundImage !== 'none') return null; const p = parse(cs0.backgroundColor); if (p && p.a > .9) return p.c; el = el.parentElement; } return [255,255,255]; };
  const out = {overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth, small: [], contrast: [], noAlt: [], h1: document.querySelectorAll('h1').length};
  document.querySelectorAll('a,button').forEach(e => { if (e.classList.contains('skip')) return; const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    if (r.width > 0 && cs.display !== 'inline' && (r.height < 44 || r.width < 44) && cs.visibility !== 'hidden') out.small.push((e.className || e.tagName) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height)); });
  document.querySelectorAll('p,li,h1,h2,h3,span,a,strong,figcaption,button').forEach(e => {
    if (!e.childNodes.length || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
    const cs = getComputedStyle(e); const fg = parse(cs.color); if (!fg || cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)') return;
    const bg = bgOf(e); if (!bg) return; const L1 = lum(fg.c), L2 = lum(bg); const ratio = (Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight) >= 700; const need = (size >= 24 || (size >= 18.66 && bold)) ? 3 : 4.5;
    if (ratio < need) out.contrast.push(e.tagName + '.' + (e.className||'') + ' "' + e.textContent.trim().slice(0,28) + '" ' + ratio.toFixed(2) + ' < ' + need); });
  document.querySelectorAll('img').forEach(i => { if (!i.hasAttribute('alt')) out.noAlt.push(i.src.slice(-40)); });
  out.brokenImages = [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0).length;
  return out; }"""

def grey_png(w=1600, h=900):
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    rows = (b"\x00" + b"\x9a" * w) * h
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")

PNG = grey_png()

def stub_route(route):
    u = route.request.url
    if u.startswith("file:"): route.continue_()
    elif u.startswith("https://static.wixstatic.com/"): route.fulfill(status=200, content_type="image/png", body=PNG)
    else: route.abort()

def clear_png(w=1400, h=200):
    # transparent ground with a black bar, like an exported equation
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    ink, none = b"\x00\x00\x00\xff", b"\x00\x00\x00\x00"
    mid = b"\x00" + none * 20 + ink * (w - 40) + none * 20
    rows = b"".join(mid if h // 2 - 6 <= y < h // 2 + 6 else b"\x00" + none * w for y in range(h))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")

def transparent_pass(b):
    # every figure.plain: overlay on any width, opens with the whole image on a white ground that hugs it;
    # "Actual size" pans at natural width (max 1200); a tap never dismisses; Close and browser Back close it
    # and stay on the page; with images failing, a text link stays where the figure was
    shapes = {"wide": (1400, 200), "mid": (900, 600), "small": (260, 70), "tall": (700, 1800)}
    state = """(() => { const l = document.getElementById('lightbox'), i = l.querySelector('img'), x = l.querySelector('.lb-box'), r = i.getBoundingClientRect(), q = x.getBoundingClientRect();
      return {open: !l.hidden, bg: getComputedStyle(x).backgroundColor, w: r.width, l: r.left, t: r.top, r: r.right, b: r.bottom, bw: q.width, bh: q.height, h: r.height,
              panx: x.scrollWidth - x.clientWidth, pany: x.scrollHeight - x.clientHeight, bar: !l.querySelector('.lb-bar').hidden, hint: !l.querySelector('.lb-hint').hidden,
              btn: l.querySelector('.lb-size').getBoundingClientRect().height} })()"""
    loaded = "(() => { const i = document.querySelector('#lightbox img'); return i.complete && i.naturalWidth > 0 })()"
    sizes = {"reflow320": (320, 640), "phone": VIEWPORTS["phone"], "landscape": (844, 390), "desktop": VIEWPORTS["desktop"]}
    for vp, (w, h) in sizes.items():
        for shape, (nw, nh) in list(shapes.items()) + [("noimg", (0, 0))]:
            fail = shape == "noimg"
            png = None if fail else clear_png(nw, nh)
            ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=vp != "desktop", is_mobile=vp != "desktop", color_scheme="dark")
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else (r.abort() if fail or not r.request.url.startswith("https://static.wixstatic.com/") else r.fulfill(status=200, content_type="image/png", body=png)))
            pg = ctx.new_page()
            for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
                if 'class="plain"' not in open(f).read(): continue
                name = os.path.basename(f)[:-5]
                pg.goto("file://" + os.path.join(SITE, "projects.html") + "#controls", wait_until="domcontentloaded")
                pg.click(f'#project-list a[href="{name}.html"]')
                pg.wait_for_url("**/" + name + ".html", wait_until="domcontentloaded")
                pg.evaluate("[...document.images].forEach(i => { i.loading = 'eager'; })")
                pg.wait_for_function("[...document.images].filter(i => i.getAttribute('src')).every(i => i.complete)")
                pg.wait_for_timeout(200)
                n = pg.evaluate("document.querySelectorAll('.project figure.plain').length")
                flags = []
                if fail:
                    boxes = pg.evaluate("[...document.querySelectorAll('.project figure.plain a.open-img')].map(a => [a.getBoundingClientRect().height, a.textContent.trim()])")
                    if len(boxes) != n or any(bx[0] < 44 or not bx[1].endswith("(open image)") for bx in boxes): flags.append(f"failed equation images not replaced by links {boxes}")
                    if pg.evaluate("document.documentElement.scrollWidth") > w: flags.append("HORIZONTAL OVERFLOW")
                    pg.screenshot(path=os.path.join(OUT, f"noimg-{name}-{vp}.png"), full_page=True)
                else:
                    natural = min(nw + 24, 1200)
                    for k in range(n):
                        link = f".project figure.plain a.zoom >> nth={k}"
                        pg.locator(link).scroll_into_view_if_needed(); pg.wait_for_timeout(700)
                        y = pg.evaluate("scrollY")
                        pg.click(link); pg.wait_for_function(loaded); pg.wait_for_timeout(100)
                        s = pg.evaluate(state)
                        if not s["open"]: flags.append("overlay not opened"); break
                        if s["bg"] != "rgb(255, 255, 255)": flags.append(f"ground not white {s['bg']}")
                        if s["l"] < 0 or s["t"] < 0 or s["r"] > w + .5 or s["b"] > h + .5 or s["panx"] > 1 or s["pany"] > 1: flags.append(f"fitted view does not show the whole image {s}")
                        if abs(s["bw"] - s["w"]) > 1 or abs(s["bh"] - s["h"]) > 1: flags.append(f"white ground not sized to image {s}")
                        shrunk = natural > s["w"] + 1
                        if s["bar"] != shrunk: flags.append(f"size button shown={s['bar']} but shrunk={shrunk}")
                        if k == 0: pg.screenshot(path=os.path.join(OUT, f"plain-lightbox-{name}-{shape}-{vp}.png"))
                        pg.mouse.click(4, h / 2)
                        if not pg.evaluate(state)["open"]: flags.append("tap on the backdrop closed the overlay")
                        if shrunk and s["bar"]:
                            if s["btn"] < 44: flags.append("size button under 44px")
                            pg.click("#lightbox .lb-size"); a = pg.evaluate(state)
                            if abs(a["w"] - natural) > 1: flags.append(f"not at natural size {a['w']} != {natural}")
                            if (a["panx"] > 1 or a["pany"] > 1) != a["hint"]: flags.append(f"pan hint wrong {a}")
                            if a["l"] < -.5 or a["t"] < -.5: flags.append(f"start of image unreachable {a}")
                            if k == 0: pg.screenshot(path=os.path.join(OUT, f"plain-actual-{name}-{shape}-{vp}.png"))
                            pg.mouse.click(a["l"] + 20, a["t"] + 20); a = pg.evaluate(state)
                            if not a["open"] or abs(a["w"] - s["w"]) > 1: flags.append(f"tap on image did not return to fit {a}")
                        # browser Back closes the overlay and keeps the reader's place
                        pg.go_back(); pg.wait_for_timeout(250)
                        if not pg.url.endswith(name + ".html"): flags.append(f"Back left the page: {pg.url[-40:]}"); break
                        if pg.evaluate(state)["open"]: flags.append("Back did not close the overlay")
                        if abs(pg.evaluate("scrollY") - y) > 2: flags.append(f"Back moved the page {y} -> {pg.evaluate('scrollY')}")
                        # Forward reopens the image, and one Back closes it again without a dead step
                        pg.go_forward(); pg.wait_for_timeout(250)
                        if not pg.evaluate(state)["open"]: flags.append("Forward did not reopen the overlay")
                        pg.go_back(); pg.wait_for_timeout(250)
                        if pg.evaluate(state)["open"] or not pg.url.endswith(name + ".html"): flags.append("Back after Forward did not just close the overlay")
                        # Close and Escape leave no stale entry; reopening at once still works
                        for how in ("close", "escape"):
                            pg.click(link); pg.wait_for_function(loaded)
                            if how == "close": pg.click("#lightbox .lb-close")
                            else: pg.keyboard.press("Escape")
                            pg.wait_for_timeout(200)
                            if pg.evaluate(state)["open"] or pg.evaluate("!!(history.state && history.state.lb)"): flags.append(f"{how} did not close cleanly")
                    # reload with the overlay open, then one Back must leave the page, to the filtered list
                    pg.click(".project figure.plain a.zoom >> nth=0"); pg.wait_for_function(loaded)
                    pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(300)
                    pg.go_back(); pg.wait_for_timeout(400)
                    if not pg.url.endswith("projects.html#controls") or pg.get_attribute('.filter[data-filter="controls"]', "aria-pressed") != "true": flags.append(f"Back after overlay did not return to the filtered list: {pg.url[-40:]}")
                print(f"[plain-{shape}/{vp}] {name}: " + ("OK" if not flags else " || ".join(flags)))
            ctx.close()

def anim_gif(w=120, h=80):
    # two solid frames (red, then blue), 100 ms each, looping; clear codes keep the LZW width at 3 bits
    def frame(colour):
        codes = []
        for n in range(0, w * h, 2): codes += [4, colour, colour]
        codes.append(5)
        acc = bits = 0; out = bytearray()
        for c in codes:
            acc |= c << bits; bits += 3
            while bits >= 8: out.append(acc & 255); acc >>= 8; bits -= 8
        if bits: out.append(acc & 255)
        blocks = b"".join(bytes([len(out[i:i + 255])]) + bytes(out[i:i + 255]) for i in range(0, len(out), 255))
        return b"!\xf9\x04\x04\x0a\x00\x00\x00" + b"," + struct.pack("<HHHHB", 0, 0, w, h, 0) + b"\x02" + blocks + b"\x00"
    return (b"GIF89a" + struct.pack("<HHBBB", w, h, 0x91, 0, 0) + bytes([200, 0, 0, 0, 0, 200, 0, 0, 0, 0, 0, 0])
            + b"!\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00" + frame(0) + frame(1) + b";")

def gif_pass(b):
    gif = anim_gif()
    def route(r):
        u = r.request.url
        if u.startswith("file:"): r.continue_()
        elif u.startswith("https://static.wixstatic.com/"): r.fulfill(status=200, content_type="image/gif" if u.endswith(".gif") else "image/png", body=gif if u.endswith(".gif") else PNG)
        else: r.abort()
    pixel = """(() => [...document.querySelectorAll('canvas.still')].map(c => { const k = document.createElement('canvas'); k.width = c.width; k.height = c.height;
        const r = c.getBoundingClientRect(); return {w: c.width, shown: r.width > 0, label: c.getAttribute('aria-label')} }))()"""
    for vp, motion in (("phone", "no-preference"), ("phone", "reduce"), ("desktop", "reduce")):
        w, h = VIEWPORTS[vp]
        ctx = b.new_context(viewport={"width": w, "height": h}, reduced_motion=motion, has_touch=vp == "phone", is_mobile=vp == "phone")
        ctx.route("**/*", route)
        pg = ctx.new_page()
        pg.goto("file://" + os.path.join(SITE, "assistive-tricycle.html")); pg.wait_for_timeout(500)
        flags = []
        def state(): return pg.evaluate("[...document.querySelectorAll('.gif-toggle')].map(x => [x.textContent, x.getBoundingClientRect().height, x.getBoundingClientRect().width])"), pg.evaluate(pixel)
        def middle(): 
            png = pg.locator('.project figure:has(img[src$=".gif"])').first.locator("canvas.still, img").locator("visible=true").screenshot()
            return png
        btn, still = state()
        want = "Play" if motion == "reduce" else "Pause"
        if len(btn) != 2 or any(t != want or hh < 44 or ww < 44 for t, hh, ww in btn): flags.append(f"buttons {btn}")
        if len(still) != (2 if motion == "reduce" else 0): flags.append(f"initial stills {still}")
        gaps = pg.evaluate("""[...document.querySelectorAll('.gif-toggle')].map(b => { const f = b.closest('figure'), c = f.querySelector('figcaption').getBoundingClientRect(), r = b.getBoundingClientRect(), a = f.querySelector('a').getBoundingClientRect(), n = f.closest('.fig-row').nextElementSibling.getBoundingClientRect(), row = f.closest('.fig-row').getBoundingClientRect(); return [c.top - a.bottom, r.top - c.bottom, n.top - row.bottom] })""")
        if any(not (0 <= cap < 20 and btn >= 0 and nxt >= 24) for cap, btn, nxt in gaps): flags.append(f"caption/button/next spacing {gaps}")
        if motion == "no-preference":
            pg.click(".gif-toggle >> nth=0"); pg.wait_for_timeout(100)
        a = middle(); pg.wait_for_timeout(150); c = middle(); pg.wait_for_timeout(130); e = middle()
        if not (a == c == e): flags.append("paused picture still changes")
        pg.locator('.project figure:has(img[src$=".gif"])').first.scroll_into_view_if_needed()
        pg.screenshot(path=os.path.join(OUT, f"gif-paused-{vp}-{motion}.png"))
        pg.click(".gif-toggle >> nth=0"); pg.wait_for_timeout(100)
        seen = set()
        for _ in range(8): seen.add(middle()); pg.wait_for_timeout(70)
        if len(seen) < 2: flags.append("playing picture does not animate")
        if state()[0][0][0] != "Pause": flags.append("label after Play wrong")
        print(f"[gif/{vp}/{motion}] assistive-tricycle: " + ("OK" if not flags else " || ".join(flags)))
        ctx.close()

def plate_pass(b):
    # drawing labels stay inside their plate and clear of each other; stamps on Projects stay on one line
    pages = sorted(os.path.basename(f) for f in glob.glob(os.path.join(SITE, "*.html")))
    for w in (320, 390, 620, 621, 667, 740, 760, 819, 820, 979, 1366):
        ctx = b.new_context(viewport={"width": w, "height": 844})
        ctx.route("**/*", stub_route)
        pg = ctx.new_page(); flags = []
        for n in pages:
            pg.goto("file://" + os.path.join(SITE, n)); pg.wait_for_timeout(150)
            flags += pg.evaluate("""(n) => { const bad = []; document.querySelectorAll('figure.plate svg').forEach(s => { const q = s.getBoundingClientRect();
                const t = [...s.querySelectorAll('text')].map(e => [e.textContent, e.getBoundingClientRect()]);
                t.forEach(([a, r], i) => { if (r.left < q.left - .5 || r.right > q.right + .5 || r.top < q.top - .5 || r.bottom > q.bottom + .5) bad.push(n + ' label outside drawing: ' + a);
                  t.slice(i + 1).forEach(([c, u]) => { if (r.left < u.right && u.left < r.right && r.top < u.bottom && u.top < r.bottom) bad.push(n + ' labels overlap: ' + a + ' / ' + c); }); }); });
              document.querySelectorAll('figure.plate svg').forEach(s => { const t = [...s.querySelectorAll('text')].map(e => [e.textContent, e.getBoundingClientRect()]);
                s.querySelectorAll('path,circle,ellipse,rect,line').forEach(g => { const len = g.getTotalLength(), m = g.getScreenCTM();
                  for (let d = 0; d <= len; d += 1) { const q = g.getPointAtLength(d).matrixTransform(m);
                    // the middle of the glyph box: ascender and descender space may brush a line
                    t.forEach(x => { const r = x[1], pad = r.height * .22; if (!x[2] && q.x > r.left + 1 && q.x < r.right - 1 && q.y > r.top + pad && q.y < r.bottom - pad) { x[2] = 1; bad.push(n + ' line through label: ' + x[0]); } }); } }); });
              if (n === 'projects.html') document.querySelectorAll('.row .stamp').forEach(e => { if (e.offsetHeight > 30) bad.push('stamp wraps: ' + e.textContent); });
              if (n === 'projects.html' && innerWidth <= 620) document.querySelectorAll('.row.has-thumb').forEach(row => {
                const q = s => row.querySelector(s), no = q('.tags .no').getBoundingClientRect(), st = q('.tags .stamp:not(.here~.stamp)'), p = q('p').getBoundingClientRect(), th = q('.thumb').getBoundingClientRect(), name = q('h3').textContent;
                if (st) { const r = st.getBoundingClientRect(); if (r.top >= no.bottom || r.bottom <= no.top) bad.push('stamp not beside its number: ' + name); }
                if (Math.abs(p.left - th.left) > 1 || no.top < p.bottom - 1) bad.push('row text or number not full width below: ' + name); });
              return bad; }""", n)
        # rows: the summary is never narrower than on a 390px phone
        for n in ("index.html", "projects.html"):
            pg.goto("file://" + os.path.join(SITE, n), wait_until="domcontentloaded")
            pg.wait_for_function("[...document.images].filter(i => i.getAttribute('src') && i.loading !== 'lazy').every(i => i.complete)")
            flags += pg.evaluate("""() => { const bad = [];
              if (innerWidth >= 390) document.querySelectorAll('.row p').forEach(p => { const q = p.getBoundingClientRect().width; if (q < 349) bad.push('row summary only ' + Math.round(q) + 'px wide'); });
              // row 01's subjects follow its stamp, not the foot of the tall column
              const st = document.querySelector('.row.plate-row .tags .stamp'), k = document.querySelector('.row.plate-row .tags .kinds');
              if (st && k && innerWidth > 620 && k.getBoundingClientRect().top - st.getBoundingClientRect().bottom > 40) bad.push('lead row subjects stranded from the stamp');
              // below desktop width, row 01's box stays near its drawing's size
              const box = document.querySelector('.row .thumb.plate-thumb');
              if (box && innerWidth > 620 && innerWidth < 980 && box.getBoundingClientRect().width > 362) bad.push('lead drawing in a wide empty box: ' + Math.round(box.getBoundingClientRect().width) + 'px');
              return bad; }""")
        print(f"[plates/{w}] labels and stamps: " + ("OK" if not flags else " || ".join(flags)))
        ctx.close()

def big_font_pass(b):
    # a reader's 32px default font size (not page zoom) must not cause sideways scroll
    for vp, (w, h) in {"phone": VIEWPORTS["phone"], "tablet": VIEWPORTS["tablet"], "desktop": VIEWPORTS["desktop"]}.items():
        ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=(vp == "phone"), is_mobile=(vp == "phone"))
        ctx.route("**/*", stub_route)
        pg = ctx.new_page()
        cdp = ctx.new_cdp_session(pg)
        cdp.send("Page.enable")
        cdp.send("Page.setFontSizes", {"fontSizes": {"standard": 32, "fixed": 26}})
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            name = os.path.basename(f)[:-5]
            pg.goto("file://" + f, wait_until="domcontentloaded")
            size = pg.evaluate("parseFloat(getComputedStyle(document.body).fontSize)")
            over = pg.evaluate("document.documentElement.scrollWidth") - w
            pg.screenshot(path=os.path.join(OUT, f"bigfont-{name}-{vp}.png"))
            flags = []
            if size < 30: flags.append(f"body text ignores default font size ({size}px)")
            if over > 0: flags.append(f"HORIZONTAL OVERFLOW {over}px")
            print(f"[bigfont/{vp}] {name}: " + ("OK" if not flags else " || ".join(flags)))
        ctx.close()

MIDWORD = """() => { const bad = [];
  document.querySelectorAll('h1,h2,h3,.pager strong').forEach(h => { if (!h.getClientRects().length || h.closest('.sr-only') || h.classList.contains('sr-only')) return;
    const walk = document.createTreeWalker(h, NodeFilter.SHOW_TEXT); let n;
    while ((n = walk.nextNode())) for (const m of n.data.matchAll(/\\S+/g)) { let prev = null, soft = false;
      for (let i = m.index; i < m.index + m[0].length; i++) { const ch = n.data[i];
        if (ch === '\\u00ad') { soft = true; continue; }
        const g = document.createRange(); g.setStart(n, i); g.setEnd(n, i + 1);
        const rs = [...g.getClientRects()].filter(r => r.width > 0); if (!rs.length) continue; const r = rs[rs.length - 1];
        if (prev && r.top > prev.r.top + prev.r.height / 2 && !soft && !'-\\u2013/'.includes(prev.ch)) { bad.push(m[0].replace(/\\u00ad/g, '')); break; }
        prev = {r, ch}; soft = false; } } });
  return bad; }"""

def word_break_pass(b):
    # headings never split a word (a hyphenated break is fine) as the reader's default font grows
    pages = sorted(glob.glob(os.path.join(SITE, "*.html")))
    for w, h in ((320, 640), (390, 844), (620, 900), (820, 1180), (1366, 900)):
        for size in (16, 18, 20, 22, 24, 28, 32):
            ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=w < 700, is_mobile=w < 700)
            ctx.route("**/*", stub_route)
            pg = ctx.new_page(); cdp = ctx.new_cdp_session(pg)
            cdp.send("Page.enable"); cdp.send("Page.setFontSizes", {"fontSizes": {"standard": size, "fixed": size - 3}})
            flags = []
            for f in pages:
                pg.goto("file://" + f, wait_until="domcontentloaded")
                bad = pg.evaluate(MIDWORD)
                if bad: flags.append(f"{os.path.basename(f)[:-5]}: {sorted(set(bad))}")
                if pg.evaluate("document.documentElement.scrollWidth") > w: flags.append(f"{os.path.basename(f)[:-5]}: HORIZONTAL OVERFLOW")
                if w == 390 and size == 32 and f.endswith(("projects.html", "index.html", "aerobraking-drl.html")):
                    pg.screenshot(path=os.path.join(OUT, f"words-{os.path.basename(f)[:-5]}.png"))
            print(f"[words/{w}/{size}px] headings: " + ("OK" if not flags else " || ".join(flags)))
            ctx.close()

def measure_pass(b):
    # desktop running text on project and About pages: average characters per full line stays at or under 80
    ctx = b.new_context(viewport={"width": 1366, "height": 900}); ctx.route("**/*", stub_route); pg = ctx.new_page()
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        pg.goto("file://" + f, wait_until="domcontentloaded")
        worst = pg.evaluate("""() => Math.max(0, ...[...document.querySelectorAll('.project>p:not(.mono-block):not(.cap),.about .prose p,.project li')].map(p => {
            const lines = []; const walk = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); let n, top = null;
            while ((n = walk.nextNode())) for (let i = 0; i < n.data.length; i++) { const g = document.createRange(); g.setStart(n, i); g.setEnd(n, i + 1);
              const r = g.getClientRects()[0]; if (!r || !r.width) continue;
              if (top === null || r.top - top > 12) { lines.push(0); top = r.top; } lines[lines.length - 1]++; }
            const full = lines.slice(0, -1); return full.length >= 2 ? full.reduce((a, c) => a + c, 0) / full.length : 0 }))""")
        if worst: print(f"[measure/1366] {os.path.basename(f)[:-5]}: " + (f"OK ({worst:.0f} chars)" if worst <= 80 else f"LONG LINES ({worst:.0f} chars)"))
    ctx.close()

def stub_pass(b):
    sizes = {"reflow320": (320, 640), "narrow340": (340, 720), "phone": VIEWPORTS["phone"], "narrowtab": (621, 900), "desktop": VIEWPORTS["desktop"]}
    for vp, (w, h) in sizes.items():
        touch = vp != "desktop"
        ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch)
        ctx.route("**/*", stub_route)
        pg = ctx.new_page()
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            name = os.path.basename(f)[:-5]
            pg.goto("file://" + f, wait_until="domcontentloaded")
            pg.evaluate("[...document.images].forEach(i => { i.loading = 'eager'; i.decoding = 'sync'; })")
            pg.wait_for_function("[...document.images].filter(i => i.getAttribute('src')).every(i => i.complete)")
            pg.screenshot(path=os.path.join(OUT, f"stub-{name}-{vp}.png"), full_page=True)
            pg.screenshot(path=os.path.join(OUT, f"stub-{name}-{vp}-fold.png"))
            flags = []
            # on mobile, overflowing content widens the layout viewport, so compare with the device width
            over = pg.evaluate("document.documentElement.scrollWidth") - w
            if over > 0: flags.append(f"HORIZONTAL OVERFLOW {over}px")
            if touch:
                small = pg.evaluate(JS_CHECKS)["small"]
                if small: flags.append("small tap targets: " + "; ".join(sorted(set(small))[:6]))
            if pg.query_selector(".project a.zoom"):
                inline = pg.evaluate("document.querySelector('.project a.zoom img').getBoundingClientRect().width")
                if pg.evaluate("!!document.querySelector('.project a.zoom').closest('figure.plain')"):
                    pass  # equations and tables are covered by transparent_pass
                elif w <= 620:
                    # phones: the tap must follow the link to the full file, not open the overlay
                    pg.click(".project a.zoom >> nth=0")
                    pg.wait_for_timeout(200)
                    if not pg.url.startswith("https://static.wixstatic.com/"): flags.append("phone image tap did not open the full file")
                else:
                    pg.click(".project a.zoom >> nth=0")
                    pg.wait_for_function("(() => { const i = document.querySelector('#lightbox img'); return i.complete && i.naturalWidth > 0 })()")
                    r = pg.evaluate("(() => { const r = document.querySelector('#lightbox img').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom] })()")
                    if r[0] < 0 or r[1] < 0 or r[2] > w + .5 or r[3] > h + .5 or abs(r[0] - (w - r[2])) > 1: flags.append(f"LIGHTBOX off screen or off centre {[round(v) for v in r]}")
                    if r[2] - r[0] < inline - .5: flags.append(f"LIGHTBOX smaller than inline: {r[2] - r[0]:.0f} < {inline:.0f}")
                    if name == "snake-robots": pg.screenshot(path=os.path.join(OUT, f"stub-lightbox-{vp}.png"))
                    pg.keyboard.press("Escape")
            print(f"[stub/{vp}] {name}: " + ("OK" if not flags else " || ".join(flags)))
        ctx.close()

def fallback_pass(b):
    # resized Wix copies that fail must be replaced by the original, with nothing dropped
    def route(r):
        u = r.request.url
        if u.startswith("file:"): r.continue_()
        elif u.startswith("https://static.wixstatic.com/") and "/v1/" not in u: r.fulfill(status=200, content_type="image/png", body=PNG)
        else: r.abort()
    for vp in ("phone", "desktop"):
        w, h = VIEWPORTS[vp]
        ctx = b.new_context(viewport={"width": w, "height": h}); ctx.route("**/*", route); pg = ctx.new_page()
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            if "data-full=" not in open(f).read(): continue
            pg.goto("file://" + f, wait_until="domcontentloaded")
            pg.evaluate("[...document.images].forEach(i => { i.loading = 'eager'; })")
            pg.wait_for_timeout(700)
            bad = pg.evaluate("""() => { const o = [...document.images].filter(i => i.getAttribute('src') && (!i.naturalWidth || i.src.includes('/v1/'))).map(i => i.src.slice(-50));
                if (document.querySelector('.no-thumb,.broken-fig,.no-portrait')) o.push('an image dropped out');
                if (document.querySelector('.project a.zoom.wait,.project a.zoom[aria-hidden]')) o.push('figure link left held');
                return o }""")
            print(f"[fallback/{vp}] {os.path.basename(f)[:-5]}: " + ("OK" if not bad else " || ".join(bad)))
        ctx.close()

def blocked_pass(b):
    # with every picture blocked, explanations and source links must still be on the page
    keep = {"tethered-nanosatellite": ["Kessler syndrome", "IEEE Spectrum", "solenoids"], "assistive-tricycle": ["brake rotor"],
            "aerobraking-drl": ["200,000 steps"], "quadrotor-sysid": ["thrust balances", "accelerations"]}
    ctx = b.new_context(viewport={"width": 390, "height": 844}); ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort()); pg = ctx.new_page()
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        if 'class="proj-hero"' not in open(f).read(): continue
        name = os.path.basename(f)[:-5]
        pg.goto("file://" + f, wait_until="domcontentloaded")
        pg.evaluate("[...document.images].forEach(i => { i.loading = 'eager'; })")
        pg.wait_for_function("[...document.images].filter(i => i.getAttribute('src')).every(i => i.complete)"); pg.wait_for_timeout(500)
        text = pg.evaluate("document.querySelector('main').innerText").replace("\u00a0", " ")
        bad = [f"text lost: {t}" for t in keep.get(name, []) if t not in text]
        bad += pg.evaluate("[...document.querySelectorAll('.project a:not(.zoom):not(.open-img)')].filter(a => !a.getClientRects().length).map(a => 'link hidden: ' + a.href)")
        if name in keep: pg.screenshot(path=os.path.join(OUT, f"blocked-{name}.png"), full_page=True)
        print(f"[blocked/390] {name}: " + ("OK" if not bad else " || ".join(bad)))
    ctx.close()

def theme_pass(b):
    # system dark and toggled dark must be one theme; forced colours must keep the current page and active filter marked
    probe = """() => { const r = getComputedStyle(document.documentElement), c = (s, p) => getComputedStyle(document.querySelector(s))[p];
      return [...'bg bg2 fg muted ink line card a1 a2 hi btn-bg btn-fg shadowc grid band-bg band-fg band-mute band-link'.split(' ').map(n => n + '=' + r.getPropertyValue('--' + n).trim()),
        c('body', 'backgroundColor'), c('.site-footer', 'backgroundColor'), c('.copyright', 'color')] }"""
    def palette(scheme, toggled):
        ctx = b.new_context(color_scheme=scheme); ctx.route("**/*", stub_route)
        if toggled: ctx.add_init_script("localStorage.setItem('theme','dark')")
        pg = ctx.new_page(); pg.goto("file://" + os.path.join(SITE, "index.html")); out = pg.evaluate(probe); ctx.close(); return out
    system, toggled = palette("dark", False), palette("light", True)
    diff = [(x, y) for x, y in zip(system, toggled) if x != y]
    print("[theme] system dark matches toggled dark: " + ("OK" if not diff else f"DIFFERENT {diff}"))
    for scheme in ("light", "dark"):
        ctx = b.new_context(viewport={"width": 390, "height": 844}, forced_colors="active", color_scheme=scheme); ctx.route("**/*", stub_route); pg = ctx.new_page()
        pg.goto("file://" + os.path.join(SITE, "projects.html") + "#space"); pg.wait_for_timeout(300)
        r = pg.evaluate("""() => { const s = e => getComputedStyle(e), nav = [...document.querySelectorAll('.site-header nav a')], f = [...document.querySelectorAll('.filter')];
          return {page: s(document.body).backgroundColor, cur: nav.filter(a => a.hasAttribute('aria-current')).map(a => s(a).borderBottomColor), other: nav.filter(a => !a.hasAttribute('aria-current')).map(a => s(a).borderBottomColor),
                  on: f.filter(x => x.classList.contains('active')).map(x => s(x).backgroundColor), off: f.filter(x => !x.classList.contains('active')).map(x => s(x).backgroundColor)} }""")
        ok = r["cur"] and r["on"] and all(c == r["page"] for c in r["other"]) and r["cur"][0] != r["page"] and r["on"][0] not in r["off"]
        pg.screenshot(path=os.path.join(OUT, f"forced-projects-{scheme}.png"))
        print(f"[forced/{scheme}] current page and filter marked: " + ("OK" if ok else f"LOST {r}")); ctx.close()

def pager_pass(b):
    # on wide screens the pager is as wide as the figures, centred, and a lone link spans it
    for w in (780, 1366):
        ctx = b.new_context(viewport={"width": w, "height": 900}); ctx.route("**/*", stub_route); pg = ctx.new_page(); flags = []
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            if 'class="pager"' not in open(f).read(): continue
            pg.goto("file://" + f, wait_until="domcontentloaded")
            r = pg.evaluate("(() => { const p = document.querySelector('.pager').getBoundingClientRect(); return [p.width, p.left, innerWidth - p.right, [...document.querySelectorAll('.pager a')].map(a => a.getBoundingClientRect().width)] })()")
            if abs(r[0] - 720) > 1 or abs(r[1] - r[2]) > 16 or (len(r[3]) == 1 and abs(r[3][0] - r[0]) > 1): flags.append(f"{os.path.basename(f)}: {r}")
        print(f"[pager/{w}] width and centring: " + ("OK" if not flags else " || ".join(flags))); ctx.close()

def identity_pass(b):
    # any page can be the first one seen: the owner's name is rendered on the first phone screen
    for w in (320, 360, 390, 620):
        ctx = b.new_context(viewport={"width": w, "height": 640}, has_touch=True, is_mobile=True); ctx.route("**/*", stub_route); pg = ctx.new_page(); flags = []
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            if os.path.basename(f) == "404.html": continue
            pg.goto("file://" + f, wait_until="domcontentloaded")
            if os.path.basename(f) == "projects.html": continue  # the index itself; its title tag carries the name
            ok = pg.evaluate("""() => [...document.querySelectorAll('main h1, main .crumbs .by')].some(e => { const r = e.getBoundingClientRect(); return r.height > 0 && r.bottom <= innerHeight && /Karthik\\s+Karu\\u00ad?manchi/.test(e.textContent) })""")
            if not ok: flags.append(os.path.basename(f))
        print(f"[identity/{w}] name on first screen: " + ("OK" if not flags else "MISSING " + ", ".join(flags))); ctx.close()

def header_pass(b):
    # the sticky header stays on one row at every width (a wrapped one covers linked headings), also with a 20px or 24px
    # default font, and a jump to a section on About leaves its heading clear of it
    ctx = b.new_context(); ctx.route("**/*", stub_route); pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg); cdp.send("Page.enable")
    for size in (16, 20, 24):
        cdp.send("Page.setFontSizes", {"fontSizes": {"standard": size, "fixed": size}})
        for n in ("index", "about", "aerobraking-drl"):
            pg.set_viewport_size({"width": 621, "height": 900})
            pg.goto("file://" + os.path.join(SITE, n + ".html")); pg.evaluate("document.fonts.ready.then(() => 1)")
            tall = []
            for w in range(621, 1101):
                pg.set_viewport_size({"width": w, "height": 900})
                h = pg.evaluate("document.querySelector('.site-header').offsetHeight")
                if h >= 80: tall.append(w)
            print(f"[header/{size}px] {n} one row, 621 to 1100px: " + ("OK" if not tall else f"WRAPS at {len(tall)} widths, {tall[0]} to {tall[-1]}"))
    # beyond that the header may wrap, but a wrapped one must not stick
    state = """() => new Promise(r => requestAnimationFrame(() => setTimeout(() => { const h = document.querySelector('.site-header'); r([h.offsetHeight, getComputedStyle(h).position]) }, 30)))"""
    spacing = "*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}"
    for size, widths, css in ((28, range(621, 1101, 8), ""), (32, range(621, 1101, 8), ""), (16, (320, 360, 390, 664), spacing)):
        cdp.send("Page.setFontSizes", {"fontSizes": {"standard": size, "fixed": size}})
        pg.set_viewport_size({"width": 621, "height": 900})
        pg.goto("file://" + os.path.join(SITE, "about.html")); pg.evaluate("document.fonts.ready.then(() => 1)")
        if css: pg.add_style_tag(content=css)
        stuck = []
        for w in widths:
            pg.set_viewport_size({"width": w, "height": 900})
            h, pos = pg.evaluate(state)
            if h > 80 and pos == "sticky": stuck.append(f"{w}px ({h}px tall)")
        print(f"[header/{size}px{' spaced' if css else ''}] about, no sticky wrapped header: " + ("OK" if not stuck else "STICKY at " + ", ".join(stuck[:5])))
    cdp.send("Page.setFontSizes", {"fontSizes": {"standard": 16, "fixed": 16}})
    for w in (621, 768, 810):
        pg.set_viewport_size({"width": w, "height": 1000}); flags = []
        for anchor in ("experience", "education"):
            pg.goto("about:blank"); pg.goto("file://" + os.path.join(SITE, "about.html") + "#" + anchor); pg.wait_for_timeout(900)
            top, head = pg.evaluate(f"[document.getElementById('{anchor}').getBoundingClientRect().top, document.querySelector('.site-header').getBoundingClientRect().bottom]")
            if top < head - 1: flags.append(f"#{anchor} starts at {top:.0f}, header ends at {head:.0f}")
        print(f"[header/anchor {w}px] about: " + ("OK" if not flags else " || ".join(flags)))
    ctx.close()

def stamp_pass(b):
    # the Hasselhoff stamp: a bare click, a tap, a hold and the keyboard all do something; reduced motion stays static
    sel = ".facts div.stamped dd"
    for motion in ("no-preference", "reduce"):
        ctx = b.new_context(viewport={"width": 390, "height": 844}, reduced_motion=motion); ctx.route("**/*", stub_route); pg = ctx.new_page()
        pg.goto("file://" + os.path.join(SITE, "hasselhoff-submarine.html"), wait_until="domcontentloaded"); pg.wait_for_timeout(300)
        text = lambda: pg.evaluate(f"document.querySelector('{sel}').textContent")
        orig, flags = text(), []
        if motion == "reduce":
            if pg.locator(sel + " button").count(): flags.append("button added under reduced motion")
        else:
            btn = pg.locator(sel + " button")
            # the name is the visible text, also while the clock runs; the instructions are a description
            if btn.get_attribute("aria-label") is not None: flags.append("aria-label overrides the visible countdown")
            if not btn.evaluate("e => (document.getElementById(e.getAttribute('aria-describedby') || '') || {}).textContent || ''"): flags.append("no description")
            def running(): a = text(); pg.wait_for_timeout(350); return text() != a
            def idle(): pg.wait_for_timeout(250); return text() == orig
            btn.evaluate("e => e.click()")
            if not running(): flags.append("bare click does not start")
            pg.wait_for_timeout(450); btn.evaluate("e => e.click()")
            if not idle(): flags.append("second bare click does not reset")
            btn.click()
            if not running(): flags.append("quick click does not keep running")
            btn.click()
            if not idle(): flags.append("second quick click does not reset")
            btn.hover(); pg.mouse.down()
            if not running(): flags.append("hold does not run")
            pg.wait_for_timeout(200); pg.mouse.up()
            if not idle(): flags.append("release after a hold does not reset")
            pg.mouse.move(0, 0); pg.wait_for_timeout(450); btn.focus(); pg.keyboard.press("Enter")
            if not running(): flags.append("Enter does not start")
            pg.keyboard.press("Space")
            if not idle(): flags.append("Space does not reset")
            pg.keyboard.down("Space")
            if not running(): flags.append("held Space does not run")
            pg.wait_for_timeout(200); pg.keyboard.up("Space")
            if not idle(): flags.append("releasing held Space does not reset")
        print(f"[stamp/{motion}] hasselhoff-submarine: " + ("OK" if not flags else " || ".join(flags))); ctx.close()

def subtitle_pass(b):
    # phones: the line under Home's name is two deliberate lines (degree and GPA, then school and years), GPA 4.0 shown once
    for w in (320, 360, 375, 390, 620):
        ctx = b.new_context(viewport={"width": w, "height": 844}, has_touch=True, is_mobile=True); ctx.route("**/*", stub_route); pg = ctx.new_page()
        pg.goto("file://" + os.path.join(SITE, "index.html")); pg.evaluate("document.fonts.ready.then(() => 1)")
        r = pg.evaluate("""() => { const p = document.querySelector('.subhead'); return [p.innerText.split('\\n').length,
            Math.round(p.getBoundingClientRect().height / parseFloat(getComputedStyle(p).lineHeight)), document.querySelector('main').innerText.split(/4\\.0 ?\\/ ?4\\.0/).length - 1] }""")
        print(f"[subtitle/{w}] two lines, GPA once: " + ("OK" if r == [2, 2, 1] else f"NO, {r[0]} parts, {r[1]} lines, GPA {r[2]} times")); ctx.close()

def nested_404_pass():
    # GitHub Pages serves 404.html at any missing URL, however deep, so a relative link there is another 404
    with open(os.path.join(SITE, "404.html")) as f: page = f.read()
    bad = re.findall(r'\b(?:href|src)="(?![a-z]+:|/|#)([^"]*)"', page) + re.findall(r'url\((fonts/[^)]*)\)', page)
    print("[404] no relative links: " + ("OK" if not bad else "RELATIVE " + ", ".join(bad)))

def link_pass(b):
    # links open in the same tab (Back works); a caption shared by a figure row starts at the row's left edge;
    # paired GIF buttons share a line; the open image viewer makes the page behind it inert
    ctx = b.new_context(viewport={"width": 1366, "height": 900}); ctx.route("**/*", stub_route); pg = ctx.new_page(); flags = []
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        name = os.path.basename(f)[:-5]
        if 'target="_blank"' in open(f).read(): flags.append(f"{name}: a link opens a new tab")
        for w in (390, 768, 1366):
            pg.set_viewport_size({"width": w, "height": 900}); pg.goto("file://" + f, wait_until="domcontentloaded")
            off = pg.evaluate("[...document.querySelectorAll('.project .cap')].filter(c => { const r = c.closest('.fig-row'); return !r || Math.abs(c.getBoundingClientRect().left - r.querySelector('figure').getBoundingClientRect().left) > 1 }).length")
            if off: flags.append(f"{name} {w}px: {off} shared caption(s) off the row's edge")
    print("[links/captions] same tab, captions aligned: " + ("OK" if not flags else " || ".join(flags)))
    # every captioned picture shares its caption's left edge, whether it is large, small or portrait
    for iw, ih in ((1600, 900), (260, 400)):
        c2 = b.new_context(); body = grey_png(iw, ih)
        c2.route("**/*", lambda r: r.fulfill(status=200, content_type="image/png", body=body) if "wixstatic" in r.request.url else (r.continue_() if r.request.url.startswith("file:") else r.abort()))
        p2 = c2.new_page(); flags = []
        for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
            for w in (390, 768, 1366):
                p2.set_viewport_size({"width": w, "height": 900}); p2.goto("file://" + f, wait_until="domcontentloaded")
                p2.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
                p2.wait_for_function("[...document.querySelectorAll('.project figure img')].every(i => i.complete)")
                p2.wait_for_timeout(100)
                off = p2.evaluate("""[...document.querySelectorAll('.project figure:not(.plate)')].map(g => { const c = g.querySelector(':scope>figcaption'), i = g.querySelector('canvas.still:not([hidden])') || g.querySelector('img'); if (!c || !i || !i.getBoundingClientRect().width) return 0; return Math.round(c.getBoundingClientRect().left - i.getBoundingClientRect().left) }).filter(d => Math.abs(d) > 1)""")
                if off: flags.append(f"{os.path.basename(f)[:-5]} {w}px: {off}")
                if iw == 1600:  # a large picture's caption is never wider than the picture as shown
                    wide = p2.evaluate("[...document.querySelectorAll('.project figure:not(.plate)')].map(g => { const c = g.querySelector(':scope>figcaption'), i = g.querySelector('img'); if (!c || !i || !i.getBoundingClientRect().width) return 0; return Math.round(c.getBoundingClientRect().width - i.getBoundingClientRect().width) }).filter(d => d > 2)")
                    if wide: flags.append(f"{os.path.basename(f)[:-5]} {w}px: caption wider than its picture by {wide}")
        print(f"[captions/{iw}x{ih}] picture and caption share an edge: " + ("OK" if not flags else " || ".join(flags))); c2.close()
    p2 = ctx.new_page(); flags = []
    p2.goto("file://" + os.path.join(SITE, "about.html"), wait_until="domcontentloaded"); p2.evaluate("document.fonts.ready")
    for w in range(621, 1921, 13):
        p2.set_viewport_size({"width": w, "height": 900})
        lines = p2.evaluate("(() => { const h = document.querySelector('.page-head h1'); return Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight)) })()")
        if lines != 1: flags.append(w)
    print("[heading] About title on one line, 621 to 1920px: " + ("OK" if not flags else f"WRAPS at {len(flags)} widths, {flags[0]} to {flags[-1]}")); p2.close()
    # About: intro and section rules end on the header's right edge from tablet up; on wide screens each date sits just left of its title
    flags = []
    for w in (621, 768, 801, 820, 834, 860, 861, 1024, 1366, 1920):
        pg.set_viewport_size({"width": w, "height": 900}); pg.goto("file://" + os.path.join(SITE, "about.html"), wait_until="domcontentloaded")
        bad = pg.evaluate("""() => { const box = e => e.getBoundingClientRect(), s = document.querySelector('.section.about'), right = box(s).right - parseFloat(getComputedStyle(s).paddingRight);
            const top = Math.max(...[...s.querySelectorAll('.about-top>*')].filter(e => box(e).width).map(e => box(e).right));
            return [...(Math.abs(top - right) > 1 && innerWidth <= 860 ? ['intro ends off the edge by ' + Math.round(right - top)] : []), ...(getComputedStyle(s.querySelector('.skill-cols')).gridTemplateColumns.split(' ').length !== 3 ? ['skills not in three columns'] : []), ...[...s.querySelectorAll(':scope>h2,.timeline,.skill-cols')].filter(e => Math.abs(box(e).right - right) > 1).map(e => 'short rule: ' + e.textContent.trim().slice(0, 20)),
                    ...[...s.querySelectorAll('.when')].filter(e => innerWidth > 860).filter(e => { const t = box(e.parentNode.querySelector('h3')), r = document.createRange(); r.selectNodeContents(e); const w = r.getBoundingClientRect(), gap = t.left - w.right; return gap < 8 || gap > 100 || w.top >= t.bottom || w.bottom <= t.top || w.height > 1.6 * parseFloat(getComputedStyle(e).lineHeight) }).map(e => 'date detached from its title: ' + e.textContent)] }""")
        if bad: flags.append(f"{w}px: {bad[:3]}")
    print("[about] rules end on one edge, wide dates beside their titles: " + ("OK" if not flags else " || ".join(flags)))
    gif = anim_gif(); flags = []
    ctx.route("**/*.gif", lambda r: r.fulfill(status=200, content_type="image/gif", body=gif))
    for w in (768, 900, 1366):
        pg.set_viewport_size({"width": w, "height": 900}); pg.goto("file://" + os.path.join(SITE, "assistive-tricycle.html")); pg.wait_for_timeout(500)
        tops = pg.evaluate("[...document.querySelectorAll('.gif-toggle')].map(x => x.getBoundingClientRect().top)")
        if len(tops) != 2 or abs(tops[0] - tops[1]) > 1: flags.append(f"{w}px: {tops}")
    print("[gif] paired buttons on one line: " + ("OK" if not flags else " || ".join(flags)))
    pg.goto("file://" + os.path.join(SITE, "snake-robots.html"), wait_until="domcontentloaded")
    pg.wait_for_function("document.querySelector('.project a.zoom img').naturalWidth > 0")
    live = "[...document.body.children].filter(e => e.id !== 'lightbox' && !e.inert).length"
    pg.click(".project a.zoom >> nth=0"); shut = pg.evaluate(live); pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    back = pg.evaluate("[document.querySelectorAll('[inert]').length, document.activeElement.className]")
    print("[lightbox] page inert while open, restored after: " + ("OK" if shut == 0 and back == [0, "zoom"] else f"open leaves {shut} live, after {back}"))
    ctx.close()

def print_pass(b):
    # paper: a list row never splits across sheets, About keeps its three skill columns and fits two sheets
    ctx = b.new_context(); ctx.route("**/*", stub_route); pg = ctx.new_page()
    for n, fmt in (("index", "A4"), ("projects", "A4"), ("about", "A4"), ("about", "Letter")):
        pg.goto("file://" + os.path.join(SITE, n + ".html"))
        pg.evaluate("[...document.images].forEach(i => { i.loading = 'eager'; })")
        pg.wait_for_function("[...document.images].filter(i => i.getAttribute('src')).every(i => i.complete)")
        pg.emulate_media(media="print")
        flags = pg.evaluate("""() => { const bad = [];
            if ([...document.querySelectorAll('.row')].some(r => getComputedStyle(r).breakInside !== 'avoid')) bad.push('a list row can split');
            const s = document.querySelector('.skill-cols'); if (s && getComputedStyle(s).gridTemplateColumns.split(' ').length !== 3) bad.push('skills not in three columns');
            return bad; }""")
        sheets = len(re.findall(rb"/Type\s*/Page\b", pg.pdf(format=fmt, margin={k: "12mm" for k in ("top", "bottom", "left", "right")})))
        if n == "about" and not 1 <= sheets <= 2: flags.append(f"{sheets} sheets")
        pg.emulate_media(media="screen")
        print(f"[print/{fmt}] {n}: " + ("OK" if not flags else " || ".join(flags)))
    ctx.close()

def typeset_pass(b):
    """Visible text keeps each figure with its unit (non-breaking space), sets year ranges closed and unbreakable, and uses curly quotes."""
    pg = b.new_page(java_script_enabled=True)
    pg.route("**/*", lambda route: route.continue_() if route.request.url.startswith("file:") else route.abort())
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        pg.goto("file://" + f, wait_until="domcontentloaded")
        bad = pg.evaluate("""() => { const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
          for (let n; (n = w.nextNode());) { if (n.parentElement.closest('script,style,svg')) continue; const t = n.textContent;
            if (/[0-9]%?M?[ \\t\\n]+(m\\/s|km\\/h|km|cm|mm|mAh|m|s|gal|seconds|minutes|weeks?|orbits|steps|million|core|bit)(?![A-Za-z0-9_\\/])/.test(t)) out.push('loose unit: ' + t.trim().slice(0, 60));
            if (/(19|20)[0-9]{2}\\s*–\\s*(19|20)[0-9]{2}/.test(t) && (/\\s–|–\\s/.test(t.match(/(19|20)[0-9]{2}\\s*–\\s*(19|20)[0-9]{2}/)[0]) || getComputedStyle(n.parentElement).whiteSpace !== 'nowrap')) out.push('loose year range: ' + t.trim().slice(0, 60));
            if (/['"]/.test(t)) out.push('straight quote: ' + t.trim().slice(0, 60)); }
          return out; }""")
        print(f"[typeset] {os.path.basename(f)[:-5]}: " + ("OK" if not bad else " || ".join(bad[:5])))
    pg.close()

def font_pass(b):
    ctx = b.new_context(); ctx.route("**/*", stub_route); pg = ctx.new_page(); flags = []
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        if os.path.basename(f) == "404.html": continue  # root-prefixed paths: they resolve only on the host
        pg.goto("file://" + f)
        bad = pg.evaluate("""async () => { const want = ['400 16px "DM Serif Display"', '400 16px "Source Serif 4"', '600 16px "Source Serif 4"', 'italic 400 16px "Source Serif 4"'];
          const out = []; for (const w of want) { try { const got = await document.fonts.load(w); if (!got.length || got.some(x => x.status !== 'loaded')) out.push(w); } catch (e) { out.push(w); } } return out }""")
        if bad: flags.append(f"{os.path.basename(f)}: not loaded {bad}")
    print("[fonts] local faces load: " + ("OK" if not flags else " || ".join(flags))); ctx.close()
    for w, h in ((375, 667), (360, 640), (390, 664)):
        ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=True, is_mobile=True); ctx.route("**/*", stub_route); pg = ctx.new_page()
        pg.goto("file://" + os.path.join(SITE, "index.html")); pg.evaluate("document.fonts.ready.then(() => 1)"); pg.wait_for_timeout(200)
        bottom = pg.evaluate("document.querySelector('.actions .btn').getBoundingClientRect().bottom")
        print(f"[fonts/{w}x{h}] Resume button on first screen: " + ("OK" if bottom <= h else f"NO, ends at {bottom:.0f}")); ctx.close()

def render_pass(b, vp, w, h, theme):
    ctx = b.new_context(viewport={"width": w, "height": h}, color_scheme=theme, has_touch=(vp == "phone"), is_mobile=(vp == "phone"), device_scale_factor=2 if vp == "phone" else 1)
    # Fail external requests fast (fonts/Wix images) so the run stays quick and deterministic.
    ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith("file:") else route.abort())
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
        name = os.path.basename(f)[:-5]
        pg.goto("file://" + f, wait_until="domcontentloaded")
        # Smooth scrolling would interrupt the scripted scroll below and leave sections unrevealed.
        pg.add_style_tag(content="html{scroll-behavior:auto!important}")
        pg.wait_for_timeout(300)
        H = pg.evaluate("document.documentElement.scrollHeight"); y = 0
        while y < H:  # scroll like a user so reveal-on-scroll fires
            pg.evaluate(f"scrollTo(0,{y})"); pg.wait_for_timeout(90); y += 400
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e => e.classList.add('in'))")  # deterministic screenshots
        pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(700)
        pg.screenshot(path=os.path.join(OUT, f"{name}-{vp}-{theme}.png"), full_page=True)
        r = pg.evaluate(JS_CHECKS)
        flags = []
        if r["overflow"] > 0: flags.append(f"HORIZONTAL OVERFLOW {r['overflow']}px")
        if r["small"] and vp == "phone": flags.append("small tap targets: " + "; ".join(sorted(set(r["small"]))[:6]))
        if r["contrast"]: flags.append("low contrast: " + " | ".join(r["contrast"][:4]))
        if r["noAlt"]: flags.append(f"{len(r['noAlt'])} img without alt")
        if r["h1"] != 1: flags.append(f"{r['h1']} h1 elements")
        if errs: flags.append("JS errors: " + "; ".join(errs[:2]))
        print(f"[{vp}/{theme}] {name}: " + ("OK" if not flags else " || ".join(flags)) + (f"  (note: {r['brokenImages']} images not loaded, likely sandbox network)" if r["brokenImages"] else ""))
    ctx.close()

CRASHES = []  # passes that died (browser/driver errors such as Node EPIPE); the run continues and exits 1 at the end

with sync_playwright() as p:
    def launch():
        return p.chromium.launch(args=["--allow-file-access-from-files"])  # lets file: pages load the preloaded fonts
    B = [launch()]
    def safe(fn, *a):
        """Run one pass; on any error (incl. a dead Playwright driver) log it, relaunch the browser and carry on."""
        name = getattr(fn, "__name__", "pass") + (" " + "/".join(map(str, a[:1] + a[3:])) if fn is render_pass else "")
        try:
            return fn(B[0], *a) if fn is not nested_404_pass else fn()
        except Exception as e:
            CRASHES.append(name); msg = (str(e).splitlines() or [""])[0][:160]
            print(f"[{name}] FAIL: pass crashed ({type(e).__name__}: {msg}); relaunching browser", flush=True)
            try: B[0].close()
            except Exception: pass
            B[0] = launch()
    safe(font_pass)
    for vp, (w, h) in VIEWPORTS.items():
        for theme in ("light", "dark"):
            safe(render_pass, vp, w, h, theme)
    safe(stub_pass)
    if not QUICK:
        for fn in (big_font_pass, transparent_pass, gif_pass, plate_pass, word_break_pass, measure_pass, fallback_pass, blocked_pass):
            safe(fn)
    for fn in (theme_pass, pager_pass, identity_pass):
        safe(fn)
    if not QUICK:
        safe(subtitle_pass); safe(stamp_pass)
    safe(header_pass)
    if not QUICK:
        safe(typeset_pass)
    safe(nested_404_pass)
    safe(link_pass)
    if not QUICK:
        safe(print_pass)
    try: B[0].close()
    except Exception: pass
print("screenshots in", OUT)
if CRASHES:
    print("FAIL: passes crashed: " + ", ".join(CRASHES)); sys.exit(1)

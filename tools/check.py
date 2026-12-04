#!/usr/bin/env python3
"""Screenshot + automated checks for the portfolio.

Usage: python3 tools/check.py [site_dir] [out_dir]
Defaults: site_dir=. , out_dir=agents/shots

Renders every page at phone / tablet / desktop in light and dark themes, saves
screenshots, and prints objective findings: horizontal overflow, tap targets
under 44px, low text contrast (WCAG AA), missing alt text, images that failed
to load, missing <h1>, console errors.
Note: external requests (Wix images, Google Fonts) are blocked on purpose so the
run is fast; broken images are reported separately and are not layout bugs.
A second "stub" pass answers every Wix image request with a grey 1600x900
placeholder (screenshots stub-*.png) so image layout, order and the lightbox can
be checked, at 320, 340, phone, 621 (narrow tablet) and desktop widths.
A transparent-PNG pass covers equation images (overlay and failed-load links).
Another pass sets a 32px browser default font size and checks for overflow. Placeholders say nothing about photo quality or true aspect ratios.
"""
import glob, os, struct, sys, zlib
from playwright.sync_api import sync_playwright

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
    # every figure.plain: overlay on any width, white ground, natural size (max 1200), only Close dismisses;
    # and with images failing, a text link stays where the figure was
    png = clear_png()
    for vp, (w, h) in {"reflow320": (320, 640), "phone": VIEWPORTS["phone"], "desktop": VIEWPORTS["desktop"]}.items():
        for fail in (False, True):
            ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=vp != "desktop", is_mobile=vp != "desktop", color_scheme="dark")
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else (r.abort() if fail or not r.request.url.startswith("https://static.wixstatic.com/") else r.fulfill(status=200, content_type="image/png", body=png)))
            pg = ctx.new_page()
            for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
                if 'class="plain"' not in open(f).read(): continue
                name = os.path.basename(f)[:-5]
                pg.goto("file://" + f, wait_until="domcontentloaded")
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
                    for k in range(n):
                        pg.click(f".project figure.plain a.zoom >> nth={k}")
                        pg.wait_for_function("(() => { const i = document.querySelector('#lightbox img'); return i.complete && i.naturalWidth > 0 })()")
                        s = pg.evaluate("(() => { const l = document.getElementById('lightbox'), i = l.querySelector('img'), x = l.querySelector('.lb-box'); return {open: !l.hidden, bg: getComputedStyle(x).backgroundColor, w: i.getBoundingClientRect().width, left: i.getBoundingClientRect().left, pan: x.scrollWidth - x.clientWidth} })()")
                        if not s["open"] or not pg.url.startswith("file:"): flags.append("overlay not opened"); break
                        if s["bg"] != "rgb(255, 255, 255)": flags.append(f"ground not white {s['bg']}")
                        if abs(s["w"] - 1200) > 1: flags.append(f"not at natural size {s['w']}")
                        if w < 1200 and (s["pan"] <= 0 or s["left"] < 0): flags.append(f"cannot pan to the whole image {s}")
                        if k == 0: pg.screenshot(path=os.path.join(OUT, f"plain-lightbox-{name}-{vp}.png"))
                        pg.mouse.click(w / 2, h / 2)
                        if pg.evaluate("document.getElementById('lightbox').hidden"): flags.append("tap on image closed the overlay")
                        pg.click("#lightbox .lb-close")
                        if not pg.evaluate("document.getElementById('lightbox').hidden"): flags.append("Close did not close")
                print(f"[plain{'-noimg' if fail else ''}/{vp}] {name}: " + ("OK" if not flags else " || ".join(flags)))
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

with sync_playwright() as p:
    b = p.chromium.launch()
    for vp, (w, h) in VIEWPORTS.items():
        for theme in ("light", "dark"):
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
    stub_pass(b)
    big_font_pass(b)
    transparent_pass(b)
    b.close()
print("screenshots in", OUT)

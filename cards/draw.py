"""Draws every card in img/. Edit the text in config.py, then run: python cards/draw.py
Only the Python standard library is needed. A GitHub Action redraws the timeline nightly."""
import base64, html, math, pathlib, random, re, sys, textwrap, urllib.request
import datetime as dt
import config as C

HERE = pathlib.Path(__file__).parent
IMG = HERE.parent / "img"
IMG.mkdir(exist_ok=True)
W = 900
BG, GREEN, GLOW, GOLD, PALE, TEXT, DIM, TVA = (
    "#07110c", "#1f9d55", "#4dff9a", "#d9b45b", "#f6e3a8", "#dfe9e1", "#8fa899", "#ff9a3c")
esc = html.escape

DEFS = f'''<defs>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1bd"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#7d5a1c"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1bd"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<radialGradient id="aura"><stop offset="0" stop-color="{GREEN}" stop-opacity=".55"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
<linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#10241a"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<filter id="glow" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1500" height="1000"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>'''


def fonts(*keys):
    out = []
    for k in keys:
        b = base64.b64encode((HERE / "fonts" / f"{k}.woff2").read_bytes()).decode()
        out.append(f"@font-face{{font-family:{k};src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return "".join(out)


def save(name, h, body, css="", extra=(), w=W, label=""):
    style = (fonts("head", "mono", "monob", *extra)
             + ".h{font-family:head,Georgia,serif}.m{font-family:mono,monospace}.b{font-family:monob,monospace}" + css
             + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    (IMG / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
        f"<style>{style}</style>{DEFS}{body}</svg>", encoding="utf-8")


def frame(h, w=W):
    corners = (f"M12 32V12H32", f"M{w-32} 12H{w-12}V32", f"M12 {h-32}V{h-12}H32", f"M{w-32} {h-12}H{w-12}V{h-32}")
    return (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#panel)" stroke="{GOLD}" stroke-opacity=".35"/>'
            + "".join(f'<path d="{p}" fill="none" stroke="{GOLD}" stroke-width="2"/>' for p in corners))


def text(x, y, s, cls="m", size=15, fill=TEXT, **kw):
    a = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}"{a}>{esc(s)}</text>'


def chips(items, x, y, maxw, size=13, gap=8):
    out, cx = "", x
    for s in items:
        w = len(s) * size * .612 + 22
        if cx + w > x + maxw:
            cx, y = x, y + 34
        out += (f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{GLOW}" fill-opacity=".08" stroke="{GLOW}" stroke-opacity=".4"/>'
                + text(f"{cx + 11:.1f}", y + 17.5, s, "m", size, PALE))
        cx += w + gap
    return out, y + 26


# ---------- hero ----------
def loki(x, y, w, h):
    b = base64.b64encode((HERE / "loki.webp").read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/webp;base64,{b}"/>'


def hero():
    rnd, h, n, dur = random.Random(7), 400, 6, 7.2
    body = (f'<clipPath id="c"><rect width="{W}" height="{h}" rx="16"/></clipPath><g clip-path="url(#c)"><rect width="{W}" height="{h}" fill="{BG}"/>'
            '<g opacity=".4"><ellipse class="aura" cx="720" cy="200" rx="270" ry="240" fill="url(#aura)"/></g><ellipse cx="120" cy="420" rx="360" ry="150" fill="url(#aura)" opacity=".5"/>')
    trunk = "M-10 352C150 330 250 372 420 350S700 330 910 356"
    body += (f'<path d="{trunk}" fill="none" stroke="{GREEN}" stroke-width="9" opacity=".25"/>'
             f'<path class="flow" d="{trunk}" fill="none" stroke="{GLOW}" stroke-width="2.5" filter="url(#glow)"/>')
    branches = ["M110 343C190 335 210 318 330 318S470 322 520 308", "M300 357C380 362 420 392 560 384S720 380 800 394",
                "M520 345C600 335 640 312 720 318S850 300 910 306", "M610 342C700 345 760 374 910 376"]
    for i, d in enumerate(branches):
        body += f'<path class="grow" style="animation-delay:{i * .7:.1f}s" pathLength="1" d="{d}" fill="none" stroke="{GOLD if i % 2 else GLOW}" stroke-width="1.8" opacity=".8"/>'
    for _ in range(34):
        x, y, r = rnd.uniform(440, 890), rnd.uniform(140, 390), rnd.uniform(1, 2.8)
        body += (f'<circle class="p" style="animation-delay:-{rnd.uniform(0, 7):.1f}s;animation-duration:{rnd.uniform(4, 8):.1f}s" '
                 f'cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{rnd.choice([GLOW, GLOW, PALE])}"/>')
    body += '<g class="float">' + loki(524, 18, 364, 357) + "</g>"
    body += text(46, 66, C.KICKER, "b", 14, TVA, letter_spacing=2)
    # every letter cycles through six typefaces, like a shape-shifter
    cell, sizes = min(66, 462 / len(C.NAME)), [62, 56, 78, 72, 74, 66]
    for i, ch in enumerate(C.NAME):
        for k in range(n):
            delay = -((n - k) % n) * dur / n - i * .37
            body += (f'<text class="g{" first" if k == 0 else ""}" style="font-family:g{k},head,serif;animation-delay:{delay:.2f}s" '
                     f'x="{44 + cell * (i + .5):.1f}" y="150" font-size="{sizes[k] * cell / 74:.0f}" text-anchor="middle" fill="url(#title)">{esc(ch)}</text>')
    body += text(46, 196, C.ROLE, "h", 21, TEXT)
    for i, line in enumerate(C.TAGLINE):
        body += text(46, 226 + i * 22, line, "m", 15, DIM)
    body += f'<g class="stamp"><rect x="46" y="264" width="300" height="38" rx="5" fill="{TVA}"/>' + text(196, 289, C.BADGE, "b", 17, "#1c0f03", text_anchor="middle") + "</g></g>"
    body += f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="16" fill="none" stroke="{GOLD}" stroke-opacity=".5" stroke-width="2"/>'
    css = (f".g{{opacity:0;animation:g {dur}s step-end infinite}}.first{{opacity:1}}@keyframes g{{0%{{opacity:1}}{100 / n:.3f}%,100%{{opacity:0}}}}"
           ".flow{stroke-dasharray:60 14;animation:f 4s linear infinite}@keyframes f{to{stroke-dashoffset:-148}}"
           ".grow{stroke-dasharray:1;animation:gr 9s ease-in-out infinite}@keyframes gr{0%{stroke-dashoffset:1}35%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"
           ".p{animation:p 6s linear infinite}@keyframes p{0%{opacity:0;transform:translateY(30px)}40%{opacity:.9}100%{opacity:0;transform:translateY(-90px)}}"
           ".float{animation:fl 6s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-9px)}}"
           ".aura{animation:e 6s ease-in-out infinite}@keyframes e{50%{opacity:.45}}"
           ".stamp{animation:s 2.4s ease-in-out infinite}@keyframes s{50%{opacity:.8}}")
    save("hero.svg", h, body, css, [f"g{i}" for i in range(n)], label=f"{C.NAME}. {C.ROLE}. {C.BADGE}.")


# ---------- case file ----------
def terminal():
    rows = C.FILE
    h = 118 + len(rows) * 30 + 26
    body = (f'<clipPath id="t"><rect width="{W}" height="{h}" rx="18"/></clipPath>'
            f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="18" fill="#170c04" stroke="{TVA}" stroke-opacity=".6" stroke-width="2"/>'
            f'<path d="M1 48H{W - 1}" stroke="{TVA}" stroke-opacity=".35"/>')
    body += text(26, 31, C.FILE_TITLE, "b", 15, TVA, letter_spacing=1)
    body += f'<circle class="blink" cx="{W - 110}" cy="26" r="5" fill="{TVA}"/>' + text(W - 96, 31, "ON FILE", "m", 14, TVA)
    body += text(26, 84, "> open variant_file --all", "m", 15, "#ffd9ae")
    for i, (k, v) in enumerate(rows):
        y, hot = 118 + i * 30, k == "SEEKING"
        body += (f'<g class="r" style="animation-delay:{.3 + i * .35:.2f}s">' + text(26, y, k, "b", 15, TVA)
                 + text(170, y, v, "b" if hot else "m", 15, "#fff2df" if hot else "#f3cfa4") + "</g>")
    body += f'<rect class="blink" x="26" y="{105 + len(rows) * 30}" width="10" height="17" fill="{TVA}"/>'
    body += f'<g clip-path="url(#t)"><rect class="scan" width="{W}" height="50" fill="{TVA}" opacity=".06"/></g>'
    css = (".blink{animation:b 1.2s step-end infinite}@keyframes b{50%{opacity:.15}}"
           f".scan{{animation:sc 6s linear infinite}}@keyframes sc{{from{{transform:translateY(-60px)}}to{{transform:translateY({h}px)}}}}"
           ".r{animation:r .5s ease-out both}@keyframes r{from{opacity:0;transform:translateX(-10px)}}")
    save("variant-file.svg", h, body, css, label="Variant file. " + ". ".join(f"{k.title()}: {v}" for k, v in rows))


# ---------- projects ----------
ICON = {
    "moon": "M28 6A20 20 0 1 0 42 34A17 17 0 0 1 28 6Z",
    "leaf": "M8 40C4 18 18 6 44 6C44 32 30 46 12 38M6 46C12 32 20 24 32 18",
    "flame": "M25 4C28 16 40 20 40 33A15 14 0 0 1 10 33C10 25 16 22 17 14C21 17 23 20 23 24C26 18 26 11 25 4Z",
    "paw": "M24 24C32 24 40 34 36 41C33 46 28 42 24 42S15 46 12 41C8 34 16 24 24 24ZM9 25A4 5 0 1 1 9 15A4 5 0 1 1 9 25ZM18 16A4 5 0 1 1 18 6A4 5 0 1 1 18 16ZM30 16A4 5 0 1 1 30 6A4 5 0 1 1 30 16ZM39 25A4 5 0 1 1 39 15A4 5 0 1 1 39 25Z",
    "card": "M4 12H46V40H4ZM4 20H46M10 32H22",
}


def project(p):
    wide = p.get("wide")
    w, h, chars = (W, 218, 88) if wide else (440, 242, 40)
    body = frame(h, w) + (f'<g transform="translate({w - 78} 28)"><path class="ic" d="{ICON[p["icon"]]}" fill="none" stroke="{GLOW}" '
                          'stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"/></g>')
    body += text(30, 46, p["label"], "b", 13, TVA, letter_spacing=1) + text(30, 80, p["title"], "h", 26 if wide else 22, "url(#title)")
    body += (f'<path d="M30 98H{w - 30}" stroke="{GREEN}" stroke-opacity=".45" stroke-width="1.5"/>'
             f'<path class="br" pathLength="1" d="M30 98H{w * .45:.0f}C{w * .55:.0f} 98 {w * .55:.0f} 90 {w * .65:.0f} 90H{w - 95}" fill="none" stroke="{GLOW}" stroke-width="2"/>')
    y = 126
    for ln in textwrap.wrap(p["text"], chars):
        body += text(30, y, ln, "m", 15, TEXT)
        y += 22
    body += chips(p["stack"], 30, y - 4, w - 60)[0]
    css = (".br{stroke-dasharray:1;animation:d 6s ease-in-out infinite}@keyframes d{0%{stroke-dashoffset:1}45%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"
           ".ic{animation:i 3.5s ease-in-out infinite}@keyframes i{50%{opacity:.5}}")
    save(f"project-{p['id']}.svg", h, body, css, w=w, label=f"{p['title']}. {p['text']} Built with {', '.join(p['stack'])}.")


def stack():
    body, y = "", 84
    for name, items in C.STACK:
        row, bottom = chips(items, 170, y, W - 200, 14)
        body += text(32, y + 18, name, "b", 14, TVA) + row
        y = bottom + 16
    h = y + 14
    save("stack.svg", h, frame(h) + text(32, 54, C.STACK_TITLE, "h", 26, "url(#title)") + body,
         label="Skills. " + " ".join(f"{n}: {', '.join(i)}." for n, i in C.STACK))


# ---------- sacred timeline: real GitHub activity ----------
def timeline():
    page = urllib.request.urlopen(f"https://github.com/users/{C.USER}/contributions", timeout=30).read().decode()
    dates = {i: d for d, i in re.findall(r'data-date="([^"]+)" id="([^"]+)"', page)}
    tips = re.findall(r'<tool-tip[^>]*? for="([^"]+)"[^>]*>([\w,]+) contribution', page)
    days = {dates[i]: 0 if n == "No" else int(n.replace(",", "")) for i, n in tips if i in dates}
    if len(days) < 300:
        sys.exit("GitHub's contribution page changed; timeline.svg was left as it was.")
    keys = sorted(days)
    weeks = [keys[i:i + 7] for i in range(0, len(keys), 7)]
    tot = [sum(days[d] for d in wk) for wk in weeks]
    top, best = max(tot) or 1, max(keys, key=lambda d: days[d])
    h, mid, x0, dx = 290, 175, 40, (W - 80) / (len(weeks) - 1)
    pts = [(x0 + i * dx, mid + (-1) ** i * (1.5 if not t else 4 + 46 * math.sqrt(t / top))) for i, t in enumerate(tot)]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(
        f"C{(a[0] + b[0]) / 2:.1f} {a[1]:.1f} {(a[0] + b[0]) / 2:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}" for a, b in zip(pts, pts[1:]))
    active = sum(v > 0 for v in days.values())
    body = frame(h) + text(32, 54, "The Sacred Timeline", "h", 26, "url(#title)")
    body += text(32, 80, "Every pulse is a week of my commits, redrawn nightly", "m", 15, DIM)
    body += (f'<path d="M40 {mid}H{W - 40}" stroke="{GREEN}" stroke-opacity=".35" stroke-dasharray="3 6"/>'
             f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="7" opacity=".25"/>'
             f'<path class="tl" d="{d}" fill="none" stroke="{GLOW}" stroke-width="2.4" filter="url(#glow)"/>')
    if days[best]:
        px, py = pts[next(i for i, wk in enumerate(weeks) if best in wk)]
        bd = dt.date.fromisoformat(best)
        body += f'<circle class="nx" cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{TVA}"/>'
        body += text(W - 32, 80, f"Nexus event: {bd:%b} {bd.day}", "b", 14, TVA, text_anchor="end")
    seen = dt.date.fromisoformat(weeks[0][0]).month
    for i, wk in enumerate(weeks):
        m = dt.date.fromisoformat(wk[0])
        if m.month != seen:
            seen = m.month
            body += text(f"{x0 + i * dx:.0f}", h - 30, f"{m:%b}", "m", 13, DIM, text_anchor="middle")
    css = (".tl{stroke-dasharray:40 8;animation:f 3s linear infinite}@keyframes f{to{stroke-dashoffset:-96}}"
           ".nx{animation:n 1.6s ease-in-out infinite}@keyframes n{50%{opacity:.35}}")
    save("timeline.svg", h, body, css, label="GitHub activity over the last year")
    print("timeline:", sum(tot), "contributions,", active, "active days")


def button(name, label, hot=False):
    w = int(len(label) * 10.4 + 44)
    body = (f'<rect x="1.5" y="1.5" width="{w - 3}" height="43" rx="8" fill="{TVA if hot else "#10241a"}" stroke="{TVA if hot else GOLD}" stroke-width="1.5"/>'
            + text(w / 2, 29, label, "b", 17, "#1c0f03" if hot else PALE, text_anchor="middle"))
    save(f"btn-{name}.svg", 46, body, w=w, label=label)


if __name__ == "__main__":
    if "--timeline" not in sys.argv:
        hero()
        terminal()
        stack()
        for p in C.PROJECTS:
            project(p)
        for b in C.BUTTONS:
            button(*b)
    timeline()

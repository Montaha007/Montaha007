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
# Elder Futhark runes, drawn as strokes around (0, 0)
RUNE = {
    "dagaz": "M-11-13V13L11-13V13L-11-13",             # day and night
    "jera": "M2-15L-9-5L2 5M-2 15L9 5L-2-5",            # harvest
    "kenaz": "M7-14L-7 0L7 14",                         # torch, fire
    "berkano": "M-7-15V15M-7-15L7-7.5L-7 0L7 7.5L-7 15",  # care, new life
    "fehu": "M-7-15V15M-7-3L8-14M-7 6L8-5",             # wealth
}


def seal(cx, cy, rune):
    ticks = "".join(f'<path d="M0-26V{-21 if i % 3 else -18}" transform="rotate({i * 30})" stroke="{GOLD}" stroke-width="{1.5 if i % 3 else 2.5}"/>' for i in range(12))
    return (f'<g transform="translate({cx} {cy})"><circle r="30" fill="#06100b" stroke="url(#gold)" stroke-width="2.5"/>'
            f'<g class="dial">{ticks}</g><circle r="17.5" fill="{GREEN}" fill-opacity=".14"/>'
            f'<g transform="scale(.8)" fill="none" stroke-linejoin="miter" stroke-linecap="square"><path class="ic" d="{RUNE[rune]}" stroke="{GLOW}" stroke-width="6" opacity=".45" filter="url(#glow)"/>'
            f'<path d="{RUNE[rune]}" stroke="{PALE}" stroke-width="3.2"/></g></g>')


def project(p):
    wide = p.get("wide")
    w, h, chars = (W, 218, 88) if wide else (440, 242, 40)
    body = frame(h, w) + seal(w - 62, 60, p["rune"])
    body += text(30, 46, p["label"], "b", 13, TVA, letter_spacing=1) + text(30, 80, p["title"], "h", 26 if wide else 22, "url(#title)")
    body += (f'<path d="M30 98H{w - 30}" stroke="{GREEN}" stroke-opacity=".45" stroke-width="1.5"/>'
             f'<path class="br" pathLength="1" d="M30 98H{w * .45:.0f}C{w * .55:.0f} 98 {w * .55:.0f} 90 {w * .65:.0f} 90H{w - 104}" fill="none" stroke="{GLOW}" stroke-width="2"/>')
    y = 126
    for ln in textwrap.wrap(p["text"], chars):
        body += text(30, y, ln, "m", 15, TEXT)
        y += 22
    body += chips(p["stack"], 30, y - 4, w - 60)[0]
    css = (".br{stroke-dasharray:1;animation:d 6s ease-in-out infinite}@keyframes d{0%{stroke-dashoffset:1}45%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"
           ".ic{animation:i 3.5s ease-in-out infinite}@keyframes i{50%{opacity:.15}}.dial{animation:dl 40s linear infinite}@keyframes dl{to{transform:rotate(360deg)}}")
    save(f"project-{p['id']}.svg", h, body, css, w=w, label=f"{p['title']}. {p['text']} Built with {', '.join(p['stack'])}.")


# ---------- clock mascot poster ----------
INK, CREAM, RUST = "#2b1820", "#f1e3b9", "#c9591b"


def gear(cx, cy, r, teeth, color, hole, rev=False):
    t = "".join(f'<rect x="{-r * .13:.1f}" y="{-r * 1.2:.1f}" width="{r * .26:.1f}" height="{r * .4:.1f}" rx="1.5" transform="rotate({360 / teeth * i:.1f})"/>' for i in range(teeth))
    return (f'<g transform="translate({cx} {cy})"><g class="{"rev" if rev else "spin"}" fill="{color}"><circle r="{r}"/>{t}'
            f'<circle r="{r * .45:.1f}" fill="{hole}"/><path d="M{-r * .6:.1f} 0H{r * .6:.1f}M0 {-r * .6:.1f}V{r * .6:.1f}" stroke="{color}" stroke-width="{r * .14:.1f}"/></g></g>')


def limb(d, width=9):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def glove(d):
    """Rounded cartoon shape: the same strokes twice, ink first and cream on top."""
    k = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" {k} stroke="{INK}" stroke-width="14"/><path d="{d}" {k} stroke="{CREAM}" stroke-width="9.5"/>'


def mascot(cx, cy, s):
    g = gear(-84, -44, 24, 12, INK, RUST, True) + gear(82, -42, 38, 11, INK, RUST) + gear(-82, 48, 27, 16, CREAM, RUST) + gear(96, 34, 19, 14, CREAM, RUST, True)
    g += f'<ellipse cx="4" cy="153" rx="98" ry="15" fill="{INK}"/>'
    g += limb("M-22 78C-26 104-18 120-22 138") + limb("M26 78C32 104 22 120 28 138")
    g += glove("M-22 142C-30 142-38 146-44 150H-22Z") + glove("M28 142C36 142 44 146 50 150H28Z")
    g += limb("M80 18C112 22 124 36 102 50C94 56 88 58 82 60", 10) + glove("M84 58L76 66M82 60L70 60M86 62L82 72")
    g += '<g class="wave">' + limb("M-76 10C-104 4-112-22-116-46", 10) + glove("M-117-56L-117-60M-117-58L-130-70M-117-58L-120-78M-117-58L-106-74M-117-56L-102-60") + "</g>"
    g += f'<circle cx="7" cy="3" r="85" fill="{INK}"/><circle r="80" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
    for i in range(12):
        g += (f'<path d="M0-72L4-64L0-56L-4-64Z" transform="rotate({i * 30})" fill="{INK}"/>' if i % 3 == 0
              else f'<circle cy="-66" r="3" transform="rotate({i * 30})" fill="{INK}"/>')
    for x in (-24, 24):
        g += (f'<g transform="translate({x} -14)"><g class="blink"><ellipse rx="17" ry="26" fill="#fffaf0" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M-2 4L12-10A11 19 0 1 0 12 14Z" fill="{INK}"/></g>'
              f'<path d="M-13-20L-20-28M-7-26L-11-35M1-28L0-37" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/></g>')
    g += f'<path d="M-24 34Q2 56 28 32M24 29L32 33" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
    g += f'<circle cx="-44" cy="24" r="7" fill="{TVA}" opacity=".55"/><circle cx="46" cy="22" r="7" fill="{TVA}" opacity=".55"/>'
    g += (f'<g transform="translate(0 16)" stroke="{INK}" stroke-linecap="round"><path class="hour" d="M0 0L-19 9" stroke-width="4"/>'
          f'<path class="min" d="M0 0V-34" stroke-width="3"/><circle r="5" fill="{INK}"/></g>')
    return f'<g transform="translate({cx} {cy}) scale({s})"><g class="bob">{g}</g></g>'


def poster():
    rnd, h = random.Random(3), 336
    body = f'<rect width="{W}" height="{h}" rx="16" fill="{RUST}"/>'
    for _ in range(170):
        body += f'<circle cx="{rnd.uniform(8, 892):.0f}" cy="{rnd.uniform(8, h - 8):.0f}" r="{rnd.uniform(.4, 1.3):.1f}" fill="{rnd.choice([INK, CREAM])}" opacity=".35"/>'
    body += (f'<rect x="14" y="14" width="{W - 28}" height="{h - 28}" rx="4" fill="none" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="22" y="22" width="{W - 44}" height="{h - 44}" rx="2" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    p = C.POSTER
    body += text(52, 72, p["kicker"], "b", 15, CREAM, letter_spacing=2)
    body += text(50, 134, p["line1"], "dc", 50, INK) + text(52, 186, p["line2"], "ps", 45, INK)
    for i, ln in enumerate(p["body"]):
        body += text(52, 222 + i * 22, ln, "m", 16, CREAM)
    bw = len(p["cta"]) * 10.4 + 40
    body += f'<rect x="52" y="258" width="{bw:.0f}" height="40" rx="6" fill="{INK}"/>' + text(52 + bw / 2, 284, p["cta"], "b", 17, CREAM, text_anchor="middle")
    body += mascot(726, 150, .96)
    css = (".dc{font-family:deco,Georgia,serif}.ps{font-family:poster,Arial,sans-serif}"
           ".spin{animation:sp 14s linear infinite}.rev{animation:sp 9s linear infinite reverse}@keyframes sp{to{transform:rotate(360deg)}}"
           ".min{animation:sp 60s steps(60) infinite}.hour{animation:sp 720s linear infinite}"
           ".blink{animation:bl 4.5s linear infinite}@keyframes bl{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.06)}}"
           ".wave{transform-origin:-76px 10px;animation:wv 1.5s ease-in-out infinite}@keyframes wv{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(9deg)}}"
           ".bob{animation:bo 3s ease-in-out infinite}@keyframes bo{50%{transform:translateY(-4px)}}")
    save("time.svg", h, body, css, ("deco", "poster"), label=f"{p['line1']} {p['line2']} {' '.join(p['body'])}")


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
        poster()
        stack()
        for p in C.PROJECTS:
            project(p)
        for b in C.BUTTONS:
            button(*b)
    timeline()

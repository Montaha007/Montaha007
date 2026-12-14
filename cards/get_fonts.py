"""One-time helper: downloads small subsets of the (OFL) Google Fonts used by draw.py."""
import pathlib, re, urllib.parse, urllib.request
OUT = pathlib.Path(__file__).parent / "fonts"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36"}
ASCII = "".join(map(chr, range(32, 127))) + "·"
NAME = "MONTAHA"
FONTS = {"head": ("Cinzel:wght@700", ASCII), "mono": ("Space Mono", ASCII), "monob": ("Space Mono:wght@700", ASCII),
         "deco": ("Cinzel Decorative:wght@900", ASCII), "poster": ("Righteous", ASCII),
         "g0": ("Cinzel Decorative:wght@700", NAME), "g1": ("Monoton", NAME), "g2": ("UnifrakturCook:wght@700", NAME),
         "g3": ("Righteous", NAME), "g4": ("Metal Mania", NAME), "g5": ("Limelight", NAME)}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
for key, (fam, text) in FONTS.items():
    css = get("https://fonts.googleapis.com/css2?family=" + fam.replace(" ", "+") + "&text=" + urllib.parse.quote(text)).decode()
    data = get(re.search(r"url\((https://[^)]+)\)", css).group(1))
    (OUT / f"{key}.woff2").write_bytes(data); print(key, fam, data[:4], len(data))
for d in ["cinzel", "spacemono", "cinzeldecorative", "monoton", "unifrakturcook", "righteous", "metalmania", "limelight"]:
    try: (OUT / f"OFL-{d}.txt").write_bytes(get(f"https://raw.githubusercontent.com/google/fonts/main/ofl/{d}/OFL.txt"))
    except Exception as e: print("license", d, e)

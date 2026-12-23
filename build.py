"""Builds the installable Zoo Topple web app from the game in ../zoo-topple.

Run it again after changing the game:  python build.py
It copies the game page and voice files, points the page at the bundled physics
library and font, adds the app manifest, icons and offline support, and bumps the
offline cache version so phones pick up the new files.
"""
import hashlib, pathlib, re, shutil

APP = pathlib.Path(__file__).resolve().parent
SRC = APP.parent / "zoo-topple"

html = (SRC / "index.html").read_text(encoding="utf-8")

def swap(old, new):
    global html
    if old not in html:
        raise SystemExit(f"build.py: could not find {old[:60]!r} in the game page")
    html = html.replace(old, new, 1)

# head: app metadata instead of the claude.ai search tag and web-font links
html = re.sub(r'<meta name="claude:search"[^>]*>\n', "", html, count=1)
swap('<meta name="viewport" content="width=device-width,initial-scale=1">',
     '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">\n'
     '<meta name="description" content="Fling zoo animals at block towers to knock down every star. Five worlds, 250 levels, for all ages.">\n'
     '<meta name="theme-color" content="#1d2a44">\n'
     '<meta name="apple-mobile-web-app-capable" content="yes">\n'
     '<meta name="mobile-web-app-capable" content="yes">\n'
     '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
     '<meta name="apple-mobile-web-app-title" content="Zoo Topple">\n'
     '<link rel="manifest" href="manifest.webmanifest">\n'
     '<link rel="icon" type="image/png" href="icons/icon-192.png">\n'
     '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">')
html = re.sub(r'<link rel="preconnect"[^>]*>\n', "", html)
html = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', "", html, count=1)

# bundled font, phone-safe edges (notch and home bar), no long-press menus or bounce scrolling
swap("<style>\n",
     "<style>\n"
     "@font-face{font-family:'Fredoka';src:url(fonts/fredoka-latin.woff2) format('woff2');font-weight:300 700;font-display:swap}\n"
     "html,body{overscroll-behavior:none;-webkit-touch-callout:none}\n")
swap("</style>",
     ".top{padding-top:max(12px,env(safe-area-inset-top));padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right))}\n"
     ".scr{padding-left:max(16px,env(safe-area-inset-left));padding-right:max(16px,env(safe-area-inset-right));padding-bottom:max(24px,env(safe-area-inset-bottom))}\n"
     "</style>")

# bundled physics library
swap('<script src="https://cdnjs.cloudflare.com/ajax/libs/matter-js/0.19.0/matter.min.js"></script>',
     '<script src="lib/matter.min.js"></script>')

# sound plays even when the iPhone's silent switch is on (the in-game switches still turn it off),
# and the offline helper is registered once the page has loaded
swap("<script>\n",
     "<script>\n"
     "try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}\n"
     "if('serviceWorker' in navigator&&location.protocol!=='file:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));\n")
html = html.replace("Zoo Topple needs an internet connection to load. Please try again.",
                    "Zoo Topple could not load. Please close it and open it again.")

(APP / "index.html").write_text(html, encoding="utf-8")
for f in ("voice.mp3", "voice.json"):
    shutil.copy2(SRC / f, APP / f)

# offline cache: list every file, and name the cache after their contents so updates roll out
files = ["index.html", "manifest.webmanifest", "lib/matter.min.js", "fonts/fredoka-latin.woff2",
         "voice.mp3", "voice.json", "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png"]
digest = hashlib.sha256(b"".join((APP / f).read_bytes() for f in files)).hexdigest()[:10]
sw = (APP / "sw.template.js").read_text(encoding="utf-8")
sw = sw.replace("__VERSION__", digest).replace("__FILES__", ",".join(f"'{f}'" for f in files))
(APP / "sw.js").write_text(sw, encoding="utf-8")
print(f"built zoo-topple-app (cache {digest})")

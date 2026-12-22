#!/usr/bin/env python3
# Rev.Therapy Wallpapers — static site generator (stdlib only).
# Reads data/wallpapers.json, writes index.html, <slug>/index.html, sitemap.xml, robots.txt, 404.html, CNAME.
# Run:  python3 build.py
import json, os, html, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(ROOT, "data", "wallpapers.json"), encoding="utf-8"))
S = DATA["site"]
BASE = S["base_url"].rstrip("/")
WALLS = DATA["wallpapers"]

def esc(x): return html.escape(x or "", quote=True)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ogimage}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow:wght@400;600;700&display=swap" rel="stylesheet">
{jsonld}
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
:root{{--bg:#0d0d0d;--panel:#151515;--line:#2a2a2a;--red:#E03E2D;--ink:#f0f0ee;--mut:#8a8a86}}
body{{font-family:'Barlow',sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased;line-height:1.6}}
a{{color:inherit;text-decoration:none}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 20px}}
nav{{position:sticky;top:0;z-index:20;background:#111;border-bottom:1px solid var(--line);padding:14px 0}}
nav .wrap{{display:flex;align-items:center;justify-content:space-between}}
.logo{{font-family:'Bebas Neue',sans-serif;font-size:26px;letter-spacing:3px}}
.logo .dot{{color:var(--red)}}
.nav-links{{display:flex;gap:20px;font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--mut)}}
.nav-links a:hover,.nav-links a.on{{color:var(--red)}}
.burger{{display:none;background:none;border:0;color:var(--ink);font-size:26px;line-height:1;cursor:pointer;padding:4px 6px}}
@media(max-width:820px){{
.burger{{display:block}}
.nav-links{{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;gap:0;background:#0d0d0d;border-bottom:1px solid var(--line);font-size:13px}}
.nav-links.open{{display:flex}}
.nav-links a{{padding:15px 20px;border-top:1px solid var(--line)}}
}}
.vlink{{display:grid;grid-template-columns:1fr auto;gap:2px 16px;align-items:center;margin-top:26px;padding:16px 18px;max-width:520px;background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--red);text-align:left;transition:border-color .2s}}
.vlink:hover{{border-color:var(--red)}}
.vlink small{{font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--red)}}
.vlink b{{grid-column:1;font-size:18px;line-height:1.3}}
.vlink i{{grid-column:2;grid-row:1/3;font-style:normal;font-size:26px;color:var(--red)}}
@media(max-width:820px){{.vlink{{margin-left:auto;margin-right:auto}}}}
h1{{font-family:'Bebas Neue',sans-serif;font-weight:400;letter-spacing:.5px;line-height:.98}}
.eyebrow{{font-size:11px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--red)}}
footer{{border-top:1px solid var(--line);background:#111;margin-top:70px;padding:34px 0;text-align:center;color:var(--mut);font-size:13px}}
footer a{{color:var(--mut);border-bottom:1px solid var(--line)}}
footer a:hover{{color:var(--red)}}
.foot-logo{{font-family:'Bebas Neue',sans-serif;font-size:22px;letter-spacing:3px;color:var(--ink);margin-bottom:12px}}
.foot-logo .dot{{color:var(--red)}}
/* gallery grid */
.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:30px}}
@media(max-width:900px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media(max-width:520px){{.grid{{grid-template-columns:repeat(2,1fr);gap:12px}}}}
.card{{display:block;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:transform .2s,border-color .2s}}
.card:hover{{transform:translateY(-4px);border-color:var(--red)}}
.card img{{width:100%;height:clamp(300px,40vw,430px);object-fit:cover;object-position:center 42%;display:block;background:#1c1c1c}}
.card .cap{{padding:12px 14px}}
.card .cap .t{{font-family:'Bebas Neue',sans-serif;font-size:20px;letter-spacing:.5px}}
.card .cap .s{{font-size:12px;color:var(--mut)}}
/* hero on index */
.hero{{padding:48px 0 10px;text-align:center}}
.hero h1{{font-size:clamp(46px,8vw,86px)}}
.hero h1 .red{{color:var(--red)}}
.hero p{{color:var(--mut);max-width:48ch;margin:14px auto 0;font-size:16px}}
/* single wallpaper page */
.single{{display:grid;grid-template-columns:auto 1fr;gap:clamp(28px,5vw,64px);align-items:center;padding:52px 0 10px}}
@media(max-width:820px){{.single{{grid-template-columns:1fr;text-align:center;padding:34px 0 0}}}}
.shot{{position:relative}}
.shot img{{display:block;margin:0 auto;max-height:640px;width:auto;max-width:100%;border-radius:22px;box-shadow:0 30px 70px rgba(0,0,0,.6);border:1px solid #222}}
.info .eyebrow{{margin-bottom:12px}}
.info h1{{font-size:clamp(40px,7vw,68px)}}
.info h1 .red{{color:var(--red)}}
.meta{{display:flex;gap:10px 22px;flex-wrap:wrap;margin:16px 0 22px;font-size:13px;color:var(--mut);justify-content:flex-start}}
@media(max-width:820px){{.meta{{justify-content:center}}}}
.meta b{{color:var(--ink);font-weight:600}}
.dl{{display:inline-flex;align-items:center;gap:10px;background:var(--red);color:#fff;font-weight:700;font-size:14px;letter-spacing:1.5px;text-transform:uppercase;padding:16px 32px;border-radius:4px;transition:background .2s}}
.dl:hover{{background:#c0392b}}
.res{{display:block;margin-top:12px;font-size:12px;color:var(--mut)}}
.desc{{color:#bdbdba;font-size:15px;line-height:1.8;margin-top:26px;max-width:62ch}}
@media(max-width:820px){{.desc{{margin-left:auto;margin-right:auto}}}}
.section-h{{font-family:'Bebas Neue',sans-serif;font-size:30px;letter-spacing:.5px;margin:56px 0 4px}}
.back{{display:inline-block;margin-top:30px;font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--mut)}}
.back:hover{{color:var(--red)}}
</style>
</head>
<body>
<nav><div class="wrap">
  <a href="{home}" class="logo">REV<span class="dot">.</span>THERAPY</a>
  <button class="burger" type="button" aria-label="Menu" onclick="document.querySelector('.nav-links').classList.toggle('open')">&#9776;</button>
  <div class="nav-links">
    @@NAV@@
  </div>
</div></nav>
"""

FOOT = """<footer><div class="wrap">
  <div class="foot-logo">REV<span class="dot">.</span>THERAPY</div>
  <p>Free 4K car wallpapers · <a href="{home}">revtherapy.co</a></p>
</div></footer>
<script defer src="https://cloud.umami.is/script.js" data-website-id="{umami}"></script>
</body></html>
"""

HEAD = HEAD.replace("@@NAV@@", "\n    ".join([
    f'<a href="{S["cars_url"]}">Car Vault</a>', f'<a href="{S["lab_url"]}">Garage Lab</a>',
    f'<a href="{S["games_url"]}">Games</a>', '<a class="on" href="/">Wallpapers</a>',
    f'<a href="{S["videos_url"]}">Videos</a>', f'<a href="{S["blog_url"]}">Blog</a>', f'<a href="{S["gear_url"]}">Gear</a>']))

def vault_link(w):
    """Link to the car's Vault page. Only set `vault` when the wallpaper shows that exact generation."""
    v = w.get("vault")
    if not v:
        return ""
    return (f'<a class="vlink" href="{esc(v["url"])}" data-umami-event="vault-open"><small>In the Car Vault</small>'
            f'<b>{esc(v["name"])}: full specs &amp; history</b><i>&rarr;</i></a>')

def card(w):
    return (f'<a class="card" href="/{w["slug"]}/">'
            f'<img src="/img/{w["img"]}" alt="{esc(w["h1"])}" loading="lazy" width="1080" height="2340">'
            f'<div class="cap"><div class="t">{esc(w["title"])}</div>'
            f'<div class="s">{esc(w["subject"])}</div></div></a>')

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

# ---------- index ----------
def build_index():
    jsonld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": f'{S["title"]} | {S["brand"]}',
        "description": S["tagline"],
        "url": BASE + "/",
    }
    head = HEAD.format(
        title=f'{S["title"]} for iPhone & Android | {S["brand"]}',
        desc=esc(S["tagline"]),
        canonical=BASE + "/",
        ogtype="website",
        ogimage=f'{BASE}/img/{WALLS[0]["img"]}',
        jsonld='<script type="application/ld+json">' + json.dumps(jsonld) + '</script>',
        home=S["home"], umami=S["umami"],
    )
    body = ['<div class="wrap">',
            '<div class="hero"><div class="eyebrow">Rev.Therapy · Garage</div>',
            f'<h1>Free 4K Car<br><span class="red">Wallpapers</span></h1>',
            f'<p>{esc(S["tagline"])} Tap any wallpaper, download it free, done.</p></div>',
            '<div class="grid">', *[card(w) for w in WALLS], '</div>', '</div>']
    write("index.html", head + "\n".join(body) + FOOT.format(home=S["home"], umami=S["umami"]))

# ---------- single pages ----------
def build_page(w):
    canonical = f'{BASE}/{w["slug"]}/'
    img_url = f'{BASE}/img/{w["img"]}'
    title = f'{w["h1"]} — Free 4K Download | {S["brand"]}'
    jsonld = {
        "@context": "https://schema.org",
        "@type": "ImageObject",
        "name": w["h1"],
        "description": w["description"],
        "contentUrl": img_url,
        "thumbnailUrl": img_url,
        "width": 1080, "height": 2340,
        "isFamilyFriendly": True,
        "url": canonical,
    }
    if w.get("credit"):
        jsonld["creditText"] = w["credit"]
        jsonld["author"] = {"@type": "Person", "name": w["credit"].split(" / ")[0]}
    head = HEAD.format(
        title=title, desc=esc(w["description"]), canonical=canonical,
        ogtype="article", ogimage=img_url,
        jsonld='<script type="application/ld+json">' + json.dumps(jsonld) + '</script>',
        home=S["home"], umami=S["umami"],
    )
    others = [x for x in WALLS if x["slug"] != w["slug"]]
    meta = f'<span><b>Subject</b> &nbsp;{esc(w["subject"])}</span><span><b>Style</b> &nbsp;{esc(w["mood"])}</span><span><b>Resolution</b> &nbsp;1080 × 2340</span>'
    credit = f'<span><b>Photo</b> &nbsp;{esc(w["credit"])}</span>' if w.get("credit") else ""
    dl_name = f'revtherapy-{w["slug"]}.jpg'
    body = f'''<div class="wrap">
<div class="single">
  <div class="shot"><img src="/img/{w["img"]}" alt="{esc(w["h1"])}" width="1080" height="2340"></div>
  <div class="info">
    <div class="eyebrow">4K Phone Wallpaper</div>
    <h1>{esc(w["title"]).upper().replace(" ", "<br>", 0)} <span class="red">·</span></h1>
    <div class="meta">{meta}{credit}</div>
    <a class="dl" href="/img/{w["img"]}" download="{dl_name}" data-umami-event="wallpaper-download" data-umami-event-slug="{w["slug"]}">Download Free &nbsp;↓</a>
    <span class="res">Free for personal use. iPhone &amp; Android. 4K.</span>
    <p class="desc">{esc(w["description"])}</p>
    {vault_link(w)}
    <a class="back" href="/">← All wallpapers</a>
  </div>
</div>
<div class="section-h">More wallpapers</div>
<div class="grid">{"".join(card(x) for x in others)}</div>
</div>'''
    write(f'{w["slug"]}/index.html', head + body + FOOT.format(home=S["home"], umami=S["umami"]))

# ---------- sitemap / robots / 404 / CNAME ----------
def build_meta():
    urls = [BASE + "/"] + [f'{BASE}/{w["slug"]}/' for w in WALLS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f'<url><loc>{u}</loc><changefreq>weekly</changefreq></url>')
    sm.append('</urlset>')
    write("sitemap.xml", "\n".join(sm))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write("CNAME", S["domain"] + "\n")
    write("404.html", HEAD.format(title=f'Not found | {S["brand"]}', desc="Page not found",
          canonical=BASE + "/404.html", ogtype="website", ogimage=f'{BASE}/img/{WALLS[0]["img"]}',
          jsonld="", home=S["home"], umami=S["umami"])
          + '<div class="wrap"><div class="hero"><h1>404</h1><p>That wallpaper rolled off. <a style="color:var(--red)" href="/">See all wallpapers →</a></p></div></div>'
          + FOOT.format(home=S["home"], umami=S["umami"]))

if __name__ == "__main__":
    build_index()
    for w in WALLS:
        build_page(w)
    build_meta()
    print(f"Built {len(WALLS)} wallpaper pages + index, sitemap, robots, 404.")

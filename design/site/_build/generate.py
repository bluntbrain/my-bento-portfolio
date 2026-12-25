#!/usr/bin/env python3
"""Writes the static Camera Roll mockups into design/site/.

The pages it writes are plain HTML that open from disk with no build step.
This script only exists so that shared parts (rail, tabs, footer, cards) stay
identical across 30 pages. Content lives in data.py.

    python3 design/site/_build/generate.py
"""
import html, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from data import *  # noqa: E402,F403

OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
PORTRAIT = "src/assets/images/newdp.webp"
PID = SITE + "/#ishan"
e = html.escape
BY_SLUG = {p["slug"]: p for p in PROJECTS}
_MONTHS = "January February March April May June July August September October November December".split()


def post_date(p):
    """A post's publish date as the page shows it, e.g. 10 December 2026."""
    y, m, dd = p["date"].split("-")
    return f"{int(dd)} {_MONTHS[int(m) - 1]} {y}"
WRITTEN = []
CUR = ' aria-current="page"'


# ------------------------------------------------------------------ helpers
def depth_of(path):
    return len([s for s in path.split("/") if s])


def href(path, d):
    """Link to a site path that works from disk: every link names index.html."""
    return "../" * d + path + "index.html"


def asset(p, d):
    """Repo files (public/, src/) sit two levels above design/site/. Files inside design/site/ are linked
    relative to the site itself, so they also resolve when design/site is published as the site root."""
    if p.startswith("design/site/"):
        return "../" * d + p[len("design/site/"):]
    # public/ and src/ are copied into design/site by scripts/prepare-site.sh, so
    # from a published page they sit at the site root. Linking "../" * (d + 2)
    # climbed out of the site and only worked because browsers clamp the extra
    # segments; this names the file where it actually is.
    return "../" * d + p


ROOT = os.path.normpath(os.path.join(OUT, "..", ".."))


def have(p):
    """True when a repo file exists. Photos that are promised but not in the repo yet fall back to a labelled slot."""
    return os.path.exists(os.path.join(ROOT, p))


def dims(p):
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, p)) as im:
            return f' width="{im.width}" height="{im.height}"'
    except Exception:
        return ""


# Where the 4:5 phone crop sits on each wide photo, so faces stay in frame.
PHOTO_POS = {"p2_spout_marc.jpg": "22% 50%", "p1_breakpoint_kemos.jpg": "40% 50%", "p3_2025_thread.jpg": "55% 50%", "dean_little.jpg": "72% 50%"}


# Widths of the small webp variants scripts/make-image-variants.py writes beside
# each image. The story strip paints 72px circles, the camera roll paints 384px
# tiles on a phone, so a 1400px photo is never worth downloading for either.
AVATAR_W = (144, 216)
TILE_W = (288, 432, 576, 768)
PORTRAIT_W = (288, 576, 768)
SIZES_TILE = ' sizes="(min-width:900px) 320px, (min-width:700px) 45vw, 92vw"'


def vset(p, d, widths):
    """srcset built from the variants that exist for p, so the browser can pick
    one at about twice the size it paints instead of the whole photo."""
    stem = os.path.splitext(p)[0]
    stops = [f"{asset(stem + f'@{w}.webp', d)} {w}w" for w in widths
             if os.path.exists(os.path.join(ROOT, stem + f"@{w}.webp"))]
    return f' srcset="{", ".join(stops)}"' if stops else ""


def photo_tile(x, d):
    name = os.path.basename(x["file"])
    pos = f' style="--pos:{PHOTO_POS[name]}"' if name in PHOTO_POS else ""
    pic = (f'<img src="{asset(x["file"], d)}"{vset(x["file"], d, TILE_W)}{SIZES_TILE} alt="{e(x["alt"])}"{dims(x["file"])}{pos} loading="lazy" decoding="async" fetchpriority="low">' if have(x["file"])
           else ph("Photo supplied, file not in the repo yet", name, "4/3"))
    if have(x["file"]):
        pic = lb(pic, x["file"], d, title=x["credit"], gallery="camera-roll")
    return (f'<figure class="tile f people shot">{pic}<figcaption><span>{e(x["credit"])}</span>'
            f'<a href="{x["source"]}">Source: post on X</a></figcaption></figure>')


def ph(label, small="", ratio=None, cls=""):
    # A slot with no real asset behind it. Hidden unless SHOW_PLACEHOLDERS is on, so no
    # "photo needed" language ever reaches a visitor. The data stays in data.py.
    if not SHOW_PLACEHOLDERS:
        return ""
    style = f' style="aspect-ratio:{ratio}"' if ratio else ""
    sm = f"<small>{e(small)}</small>" if small else ""
    return f'<div class="ph {cls}"{style}>{e(label)}{sm}</div>'


def lb(img, src, d, title="", gallery=""):
    """Wrap an image in a link that opens the full-size file in the lightbox viewer."""
    t = f' data-title="{e(title)}"' if title else ""
    gal = f' data-gallery="{e(gallery)}"' if gallery else ""
    return f'<a class="lb" href="{asset(src, d)}"{t}{gal}>{img}</a>'


def ld_person(full=False):
    p = {"@type": "Person", "@id": PID, "name": "Ishan Lakhwani", "url": SITE + "/"}
    if full:
        p.update({
            "alternateName": "bluntbrain", "jobTitle": "Infra Lead and Staff Backend Engineer",
            "description": ROLE + ". Infrastructure and backend engineer: Terraform, AWS and Kubernetes for a Solana lending protocol. Seven years of production software, including leading mobile at Jar (10M+ users) and three apps live on the Solana Seeker dApp Store.",
            "image": SITE + "/images/ishan-lakhwani.jpg", "email": "mailto:" + EMAIL,
            "address": {"@type": "PostalAddress", "addressLocality": "Gurugram", "addressCountry": "IN"},
            "worksFor": {"@type": "Organization", "name": "SpoutFi", "sameAs": "https://x.com/SpoutFi"},
            "memberOf": {"@type": "Organization", "name": "Superteam", "sameAs": "https://x.com/superteam"},
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "Nirma University"},
            "knowsAbout": ["Terraform", "AWS", "Kubernetes", "Docker", "CI/CD", "Go", "Rust", "TypeScript", "React Native", "iOS", "Android", "Solana", "Anchor", "Solidity"],
            "knowsLanguage": ["en", "hi"],
            "sameAs": list(SOCIAL.values()),
        })
    return p


def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + p} for i, (n, p) in enumerate(trail)]}


def crumbs_html(trail, d):
    items = "".join(f'<li><a href="{href(p, d)}">{e(n)}</a></li>' for n, p in trail[:-1])
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}<li aria-current="page">{e(trail[-1][0])}</li></ol></nav>'


NAV = [("Home", ""), ("Work", "work/"), ("Hackathons", "hackathons/"), ("About", "about/"), ("Writing", "writing/"), ("Contact", "contact/")]
NAV_NOTE = {"Work": "apps and builds", "Hackathons": "5 events", "About": "7 years", "Writing": "", "Contact": "→", "Home": ""}


def rail(d, current, full):
    nav = "".join(
        f'<a href="{href(p, d)}"{CUR if n == current else ""}>{n}{f" <span>{NAV_NOTE[n]}</span>" if NAV_NOTE[n] else ""}</a>'
        for n, p in NAV if not (full and n == "Home"))
    btns = (f'<div class="btns">'
            f'<button class="btn go copy" type="button" data-copy="{EMAIL}">'
            '<svg class="ic-copy" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
            '<rect x="7.25" y="7.25" width="8.5" height="8.5" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<path d="M12.75 7.25V6a2 2 0 0 0-2-2h-5a2 2 0 0 0-2 2v5a2 2 0 0 0 2 2h1.25" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
            '<svg class="ic-tick" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
            '<path d="M4.5 10.5 8 14l7.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            '<span class="copy-label">Copy email</span></button>'
            f'<a class="btn" href="{SOCIAL["Telegram"]}">Telegram</a><a class="btn" href="{SOCIAL["GitHub"]}">GitHub</a>'
            f'<a class="mailalt" href="mailto:{EMAIL}">{EMAIL}</a></div>')
    if full:
        stats = "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in STATS)
        return f'''<header class="rail">
  <div class="me">
    <img src="{asset(PORTRAIT, d)}"{vset(PORTRAIT, d, PORTRAIT_W)} sizes="(min-width:900px) 320px, 112px" alt="Portrait of Ishan Lakhwani" width="800" height="801" fetchpriority="high">
    <div>
      <h1>Ishan Lakhwani</h1>
      <p class="role">{ROLE}</p>
      <p>{BIO}</p>
      <span class="pill">Open to remote work</span>
    </div>
  </div>
  <div class="stats" aria-label="In numbers">{stats}</div>
  {btns}
  <nav class="railnav" aria-label="Main">{nav}</nav>
</header>'''
    return f'''<header class="rail compact">
  <a class="mini" href="{href("", d)}">
    <img src="{asset(PORTRAIT, d)}"{vset(PORTRAIT, d, AVATAR_W)} sizes="64px" alt="" width="64" height="64">
    <div><b>Ishan Lakhwani</b><span>{TAGLINE}</span></div>
    <em class="here">{current}</em>
  </a>
  <nav class="railnav" aria-label="Main">{nav}</nav>
  {btns}
</header>'''


def page(path, title, desc, main, ld, current, full=False, og_type="website", og_title=None, og_image=None):
    d = depth_of(path)
    canon = SITE + "/" + path
    graph = json.dumps({"@context": "https://schema.org", "@graph": ld}, indent=1, ensure_ascii=False)
    tabs = "".join(
        f'<a href="{href(p, d)}"{CUR if n == current or (current == "Hackathons" and n == "Work") else ""}>{tab_icon(n)}<span>{n}</span></a>'
        for n, p in NAV if n != "Hackathons")
    foot_links = " · ".join([f'<a href="{href(p, d)}">{n}</a>' for n, p in NAV[1:]] +
                            [f'<a href="{SOCIAL["X"]}">X</a>', f'<a href="{SOCIAL["LinkedIn"]}">LinkedIn</a>',
                             f'<a href="{"../" * d}llms.txt">llms.txt</a>', f'<a href="{"../" * d}sitemap.xml">Sitemap</a>'])
    # og_image is (site path, width, height) for pages with a real share image
    og_img = (f'<meta property="og:image" content="{SITE}/{og_image[0][len("design/site/"):]}">\n'
              f'<meta property="og:image:width" content="{og_image[1]}">\n<meta property="og:image:height" content="{og_image[2]}">\n'
              f'<meta name="twitter:image" content="{SITE}/{og_image[0][len("design/site/"):]}">') if og_image else (
        f'<meta property="og:image" content="{SITE}/og/{(path.strip("/").replace("/", "-") or "home")}.jpg">')
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#edf1f5">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
{og_img}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@bluntbrain">
<link rel="alternate" type="application/rss+xml" title="Ishan Lakhwani: Writing" href="{SITE}/feed.xml">
<link rel="preload" as="image" href="{asset(PORTRAIT, d)}"{vset(PORTRAIT, d, PORTRAIT_W).replace('srcset=', 'imagesrcset=')} imagesizes="(min-width:900px) 320px, 112px" fetchpriority="high">
<link rel="icon" href="{"../" * d}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{"../" * d}favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{"../" * d}favicon-16.png">
<link rel="apple-touch-icon" href="{"../" * d}apple-touch-icon.png">
<link rel="manifest" href="{"../" * d}site.webmanifest">
<link rel="stylesheet" href="{"../" * d}glightbox/glightbox.min.css">
<link rel="stylesheet" href="{"../" * d}site.css">
<script src="{"../" * d}haptics.js" defer></script>
<script src="{"../" * d}glightbox/glightbox.min.js" defer></script>
<script src="{"../" * d}lightbox.js" defer></script>
<script src="{"../" * d}motion.js" defer></script>
<script src="{"../" * d}copy.js" defer></script>
<script type="application/ld+json">
{graph}
</script>
</head>
<body>
<div class="shell">
{rail(d, current, full)}
<main class="feed">
{main}
  <footer><span>© Ishan Lakhwani · bluntbrain.com</span><span>{foot_links}</span></footer>
</main>
</div>
<nav class="tabs" aria-label="Main">{tabs}</nav>
</body>
</html>
'''
    target = os.path.join(OUT, path, "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, "w").write(doc)
    WRITTEN.append(path)


# ------------------------------------------------------------------ parts
# Store listing strips: on phones only the first screenshot is shown.
# file name -> (image width as % of the box, x shift, y shift as % of the image)
STRIP_CROP = {"jardemo.webp": (833, -4.5, -59.5), "coupldemo.webp": (833, -3.1, -56.6)}


def strip_attrs(src):
    z = STRIP_CROP.get(os.path.basename(src))
    return f' class="strip" style="--zw:{z[0]}%;--zx:{z[1]}%;--zy:{z[2]}%"' if z else ""


TAB_ICON = {
    "Home": '<path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6h-6v6H5a1 1 0 0 1-1-1z"/>',
    "Work": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    "About": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
    "Writing": '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
    "Contact": '<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="M4 7l8 6 8-6"/>',
}


def tab_icon(n):
    return ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{TAB_ICON[n]}</svg>')


def thumb_html(p, d, lazy=True):
    t = p["thumb"]
    lz = ' loading="lazy"' if lazy else ""
    badge = f'<span class="badge">{e(p["badge"])}</span>' if p.get("badge") else ""
    if t[0] == "img":
        # A store banner has its own copy baked in, so phones drop the chip that would sit on it.
        banner = " banner" if strip_attrs(t[1]) else ""
        return f'<div class="thumb{banner}"><img src="{asset(t[1], d)}" alt="{e(t[4])}" width="{t[2]}" height="{t[3]}"{strip_attrs(t[1])}{lz}>{badge}</div>'
    if t[0] == "phones":
        imgs = "".join(f'<img src="{asset(s, d)}" alt="{e(a)}" width="{w}" height="{h}"{lz}>' for s, w, h, a in t[1])
        return f'<div class="thumb phones{" light" if t[2] else ""}">{imgs}{badge}</div>'
    if t[0] == "big":
        return f'<div class="thumb big" aria-hidden="true">{e(t[1])}</div>'
    label = ph("Photo needed", t[1])
    return f'<div class="thumb">{label}{badge}</div>' if label else ""


GH_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 '
           '5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52'
           '-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59'
           '.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.4 7.4 0 0 1 2-.27c.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82'
           '.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 '
           '.21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>')


def repo_url(p):
    """The GitHub repo behind a project, if it has one. Drives the icon on the card."""
    for _label, url in p.get("links", []):
        if "github.com" in url and "/pulls" not in url:
            return url
    return None


def card(p, d, lazy=True):
    cls = " ".join(p["cats"])
    thumb = thumb_html(p, d, lazy)
    # No visual yet: keep the card as text only and let it size to its text, so the
    # grid does not stretch it into a block of empty card.
    cls += "" if thumb else " noimg"
    body = (f'<div class="body"><span class="meta">{e(p["meta"])}</span><h3>{e(p["name"])}</h3><p>{e(p["line"])}</p>'
            + (f'<span class="src">Image: {e(p["src"])}</span>' if p.get("src") and p["thumb"][0] in ("img", "phones") else "") + '</div>')
    page_url = href("work/" + p["slug"] + "/", d)
    repo = repo_url(p)
    if repo:
        # Two links in one card, so the card itself cannot be the anchor: a stretched
        # link covers it and the GitHub icon sits above that.
        return (f'<div class="card f {cls}"><a class="cardlink" href="{page_url}"><span class="vh">{e(p["name"])}</span></a>'
                f'{thumb}{body}'
                f'<a class="gh" href="{repo}" aria-label="{e(p["name"])} source on GitHub" target="_blank" rel="noopener">{GH_ICON}</a></div>')
    return f'<a class="card f {cls}" href="{page_url}">{thumb}{body}</a>' 


def chips(items, label):
    out = "".join(f'<label><input type="radio" name="f" id="{i}"{" checked" if n == 0 else ""}>{e(t)}</label>' for n, (i, t) in enumerate(items))
    return f'<div class="chipwrap"><div class="chips" role="radiogroup" aria-label="{label}">{out}</div></div>'


def person(p, d=0):
    def row(label, v):
        if not v and not SHOW_PLACEHOLDERS:
            return ""
        return f"<div><dt>{label}</dt>" + (f"<dd>{e(v)}</dd>" if v else '<dd class="tbc">To confirm</dd>') + "</div>"
    name = e(p["name"]) + (f' <span class="known">({e(p["aka"])})</span>' if p["aka"] else "")
    pic = (f'<img src="{asset(p["photo"], d)}" alt="{e(p["alt"])}"{dims(p["photo"])} loading="lazy">' if p["photo"] and have(p["photo"])
           else ph(p["slot"], "4:5 portrait, 1600px wide"))
    if p["photo"] and have(p["photo"]):
        pic = lb(pic, p["photo"], d, title=p["name"] + (f' ({p["aka"]})' if p["aka"] else ""), gallery="in-the-room")
    source = f'<a class="srclink" href="{p["source"]}">Source: post on X</a>' if p.get("source") else ""
    known = e(p["known"]) if p["known"] else "<i>What they are known for: to confirm</i>"
    year = " ".join(x for x in [p["date"], p["year"]] if x) or None
    return (f'<article class="person"><figure class="pic">{pic}</figure><div class="who"><h3>{name}</h3><p class="known">{known}</p>'
            f'<dl>{row("Event", p["event"])}{row("City", p["city"])}'
            f'{row("Date" if p["date"] and not p["year"] else "Year", year)}</dl>{source}</div></article>')


def people_section(d, heading="In the room", link=True):
    more = f'<a href="{href("about/", d)}#in-the-room">All photos</a>' if link else ""
    return (f'<section class="sec" id="in-the-room" aria-labelledby="h-room"><header><h2 id="h-room">{heading}</h2>{more}</header>'
            f'<div class="people">{"".join(person(p, d) for p in PEOPLE if SHOW_PLACEHOLDERS or (p["photo"] and have(p["photo"])))}</div></section>')


COVER_CAP = "Project cover, from the ETHGlobal showcase page"


def cover_html(p, d, small="", ratio="16/9", lazy=False):
    """ETHGlobal showcase cover, saved locally. A labelled slot if the file is missing: no event photo stands in for it."""
    c = p.get("cover")
    if c and have(c[0]):
        lz = ' loading="lazy"' if lazy else ""
        return f'<img class="{"logo" if c[2] else "photo"}" src="{asset(c[0], d)}" alt="{e(c[1])}"{dims(c[0])}{lz}>'
    return ph("ETHGlobal showcase image needed", small or f'{p["name"]} cover, from its ETHGlobal showcase page', ratio)


def cover_cap(p):
    return f'{COVER_CAP}. <a href="{p["showcase"]}">See it on ETHGlobal</a>'


def media_html(p, d):
    out = []
    first = True
    if p["schema"] == "hack":
        c = p.get("cover")
        cov = cover_html(p, d)
        if cov and c and have(c[0]):
            cov = lb(cov, c[0], d, title=p["name"], gallery=p["slug"])
        if cov:
            cap = f'<figcaption>{cover_cap(p)}</figcaption>' if c and have(c[0]) else ""
            out.append(f'<div class="shots wide"><figure class="coverfig">{cov}{cap}</figure></div>')
            first = False
    for m in p["media"]:
        lz = "" if first else ' loading="lazy"'
        first = False
        if m[0] == "phones":
            imgs = "".join(lb(f'<img src="{asset(s, d)}" alt="{e(a)}" width="{w}" height="{h}"{lz}>', s, d, title=a, gallery=p["slug"])
                           for s, w, h, a in m[1])
            cap = f'<figcaption>{e(p["src"])}</figcaption>' if p.get("src") else ""
            out.append(f'<figure class="shotfig"><div class="shots phones{" light" if m[2] else ""}">{imgs}</div>{cap}</figure>')
        elif m[0] == "wide":
            s, w, h, a, c = m[1]
            out.append(f'<div class="shots wide"><figure>{lb(f"""<img src="{asset(s, d)}" alt="{e(a)}" width="{w}" height="{h}"{lz}>""", s, d, title=a, gallery=p["slug"])}<figcaption>{e(c)}{" " + e(p["src"]) + "." if p.get("src") else ""}</figcaption></figure></div>')
        elif m[0] == "slots":
            slots = "".join(ph("Screenshot needed", t) for t in m[1])
            if slots:
                out.append('<div class="shots phones">' + slots + "</div>")
        elif m[0] == "video":
            out.append(f'<figure class="vid"><video controls preload="none" playsinline src="{asset(m[1], d)}"></video><figcaption>{e(m[2])} Video loads when you press play.</figcaption></figure>')
        else:
            out.append(ph("Photo needed", m[1], m[2]))
    return "\n".join(x for x in out if x)


def project_ld(p):
    url = f'{SITE}/work/{p["slug"]}/'
    base = {"@id": url + "#project", "name": p["name"], "description": p["lede"], "url": url, "author": {"@id": PID}}
    k = p["schema"]
    if k == "app":
        base.update({"@type": "SoftwareApplication", "operatingSystem": p["os"]})
        if p.get("appcat"):
            base["applicationCategory"] = p["appcat"]
        if p.get("rating"):
            base["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": p["rating"][0], "ratingCount": p["rating"][1]}
    elif k == "code":
        base.update({"@type": "SoftwareSourceCode", "programmingLanguage": p["lang"]})
        if p.get("repo"):
            base["codeRepository"] = p["repo"]
    elif k == "hack":
        base.update({"@type": "CreativeWork", "award": p["award"]})
    else:
        base.update({"@type": "CreativeWork"})
    return base


# ------------------------------------------------------------------ pages
def work_index():
    d = 1
    cards = "".join(card(p, d, lazy=i > 2) for i, p in enumerate(PROJECTS))
    repos = "".join(f'<a class="li link" href="{u}"><i>{e(n[0].upper())}</i><div><b>{e(n)}</b><span>{e(t)}</span></div><time>GitHub</time></a>' for n, t, u in REPOS)
    clients = "".join(f'<div class="li"><i>{e(n[0])}</i><div><b>{e(n)}</b><span>{e(t)}</span></div><time>Krane Apps</time></div>' for n, t in CLIENTS)
    trail = [("Home", ""), ("Work", "work/")]
    main = f'''  {crumbs_html(trail, d)}
  <header class="hero">
    <span class="kicker">Work</span>
    <h1>Infrastructure, apps and open source</h1>
    <p class="lede">{len(PROJECTS)} projects with a page each, from production infrastructure for a Solana lending protocol to a savings app with 10 million users. Filter by type.</p>
  </header>
  <section class="sec" aria-labelledby="h-all">
    <header><h2 id="h-all">Projects</h2><a href="{href("hackathons/", d)}">Hackathons page</a></header>
    {chips([("f-all", "All"), ("f-apps", "Apps"), ("f-hack", "Hackathons"), ("f-oss", "Open source"), ("f-infra", "Infrastructure")], "Filter projects")}
    <div class="cards">{cards}</div>
  </section>
  <div class="two">
    <section class="sec" aria-labelledby="h-clients">
      <header><h2 id="h-clients">Client work</h2></header>
      <div class="list">{clients}</div>
    </section>
    <section class="sec" aria-labelledby="h-repos">
      <header><h2 id="h-repos">More on GitHub</h2><a href="{SOCIAL["GitHub"]}">Profile</a></header>
      <div class="list">{repos}</div>
    </section>
  </div>'''
    ld = [{"@type": "CollectionPage", "@id": SITE + "/work/", "url": SITE + "/work/", "name": "Work by Ishan Lakhwani", "about": {"@id": PID},
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(PROJECTS), "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": p["name"], "url": f'{SITE}/work/{p["slug"]}/'} for i, p in enumerate(PROJECTS)]}},
          crumbs_ld(trail), ld_person()]
    page("work/", "Work: infrastructure, apps and open source | Ishan Lakhwani",
         f"{len(PROJECTS)} projects by Ishan Lakhwani: production infrastructure at SpoutFi on AWS, Kubernetes and Terraform, React Native apps like Jar and NearMe, five winning ETHGlobal builds, and open source work on IntentKit.", main, ld, "Work")


def project_page(i, p):
    d = 2
    trail = [("Home", ""), ("Work", "work/"), (p["name"], f'work/{p["slug"]}/')]
    facts = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in p["facts"])
    stats = ('<div class="bigstats" aria-label="Results">' + "".join(f"<div><b>{e(v)}</b><span>{e(l)}</span></div>" for v, l in p["stats"]) + "</div>") if p["stats"] else ""
    what = "".join(f"<p>{e(t)}</p>" for t in p["what"])
    what_block = f'<div class="prose"><h2>What it is</h2>{what}</div>' if what else '<div class="prose"><h2>What it is</h2><p><i>Description to come. See the list below.</i></p></div>'
    did = "".join(f"<li>{e(t)}</li>" for t in p["did"])
    links = "".join(f'<a class="btn{" go" if n == 0 else ""}" href="{u}">{e(t)}</a>' for n, (t, u) in enumerate(p["links"]))
    links = f'<div class="actions">{links}</div>' if links else ""
    need = ('<aside class="panel need" aria-label="Still needed for this page"><h2>Still needed for this page</h2><ul>' +
            "".join(f"<li>{e(t)}</li>" for t in p["need"]) + "</ul></aside>") if p["need"] and SHOW_PLACEHOLDERS else ""
    related = "".join(card(BY_SLUG[s], d) for s in p["related"])
    prizes = ""
    if p.get("prizes"):
        rows = "".join(f'<li><b>{e(a)}</b>: {e(b)}{", " + e(c) if c else ""}</li>' for a, b, c in p["prizes"])
        prizes = (f'<section class="panel" aria-labelledby="h-prizes"><h2 id="h-prizes">Prizes, as listed on ETHGlobal</h2><ul>{rows}</ul>'
                  f'<p class="srcnote">Wording from the <a href="{p["showcase"]}">ETHGlobal showcase page</a>. The dollar amount is from my own records. The showcase page does not list amounts.</p></section>')
    icon = f'<img class="appicon" src="{asset(p["icon"], d)}" alt="{e(p["name"])} app icon" width="256" height="256">' if p.get("icon") else ""
    prv, nxt = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    rel = [x for x in POSTS if x.get("project") == p["slug"]]
    wrote = "".join(
        f'<p>Related writing: <a href="{href("writing/" + x["slug"] + "/", d)}">{e(x["title"])}</a> · {e(post_date(x))}</p>'
        for x in reversed(rel))
    hack = (f'<p>One of five winning ETHGlobal builds. <a href="{href("hackathons/", d)}">See all five</a>.</p>') if "hack" in p["cats"] else ""
    extra = f'<div class="prose">{wrote}{hack}</div>' if (wrote or hack) else ""
    main = f'''  {crumbs_html(trail, d)}
  <article class="feed">
  <header class="hero">
    <span class="kicker">{e(p["meta"])}</span>
    {icon}
    <h1>{e(p["name"])}</h1>
    <p class="lede">{e(p["lede"])}</p>
    {links}
  </header>
  <dl class="facts">{facts}</dl>
  {media_html(p, d)}
  {stats}
  {prizes}
  <div class="cols">
    {what_block}
    <section class="panel" aria-labelledby="h-did"><h2 id="h-did">What I did</h2><ul>{did}</ul></section>
  </div>
  {extra}
  {need}
  </article>
  <section class="sec" aria-labelledby="h-rel">
    <header><h2 id="h-rel">Related work</h2><a href="{href("work/", d)}">All work</a></header>
    <div class="cards">{related}</div>
  </section>
  <nav class="pager" aria-label="More projects">
    <a href="{href("work/" + prv["slug"] + "/", d)}"><span>Previous</span><b>{e(prv["name"])}</b></a>
    <a href="{href("work/" + nxt["slug"] + "/", d)}"><span>Next</span><b>{e(nxt["name"])}</b></a>
  </nav>'''
    ld = [project_ld(p), crumbs_ld(trail), ld_person()]
    page(f'work/{p["slug"]}/', f'{p["name"]}: {p["line"].rstrip(".")} | Ishan Lakhwani', p["lede"], main, ld, "Work", og_type="article")


def build():
    work_index()
    for i, p in enumerate(PROJECTS):
        project_page(i, p)
    try:
        import rest
        rest.build(sys.modules[__name__])
    except ModuleNotFoundError:
        pass
    print(len(WRITTEN), "pages")


if __name__ == "__main__":
    build()

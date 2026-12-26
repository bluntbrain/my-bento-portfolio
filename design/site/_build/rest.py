"""Home, hackathons, about, writing, article template, contact, and the SEO files."""
import datetime, hashlib, json, os, re
from data import *  # noqa: F403

TODAY = "2026-12-10"

# Post bodies live as plain HTML files next to this script, one per slug.
# A post with a body file is published; a post without one keeps the layout
# placeholder until its copy lands.
BODIES = os.path.join(os.path.dirname(__file__), "bodies")
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def body_of(p):
    f = os.path.join(BODIES, p["slug"] + ".html")
    return open(f, encoding="utf-8").read().strip() if os.path.exists(f) else ""


def date_of(p):
    y, m, dd = p["date"].split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


def toc_of(body):
    heads = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S)
    if not heads:
        return ""
    rows = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t).strip()}</a></li>' for i, t in heads)
    return f'<aside class="panel toc" aria-label="On this page"><h2>On this page</h2><ol>{rows}</ol></aside>'


LIVE = [p for p in POSTS if body_of(p)]



def build(g):
    e, href, asset, ph, page = g.e, g.href, g.asset, g.ph, g.page
    SITE_, PID = SITE, g.PID
    BY = g.BY_SLUG

    def tile_img(p, d, cls, src, w, h, alt, cap, sub, badge=None, lazy=True):
        b = f'<span class="badge">{e(badge)}</span>' if badge else ""
        st = g.strip_attrs(src)
        lz = ' loading="lazy" decoding="async" fetchpriority="low"' if lazy else ""
        pic = f'<img src="{asset(src, d)}"{g.vset(src, d, g.TILE_W)}{g.SIZES_TILE} alt="{e(alt)}" width="{w}" height="{h}"{st}{lz}>'
        if st:
            pic = f'<span class="crop">{pic}</span>'
        return (f'<a class="tile f {cls}{" banner" if st else ""}" href="{href(p, d)}">{pic}{b}'
                f'<div class="cap"><b>{e(cap)}</b><span>{e(sub)}</span></div></a>')

    def tile_phones(p, d, cls, imgs, cap, sub, light=False):
        im = "".join(f'<img src="{asset(s, d)}"{g.vset(s, d, g.TILE_W)}{g.SIZES_TILE} alt="{e(a)}" width="{w}" height="{h}" loading="lazy" decoding="async" fetchpriority="low">' for s, w, h, a in imgs)
        return f'<a class="tile f {cls} phones{" light" if light else ""}" href="{href(p, d)}">{im}<div class="cap"><b>{e(cap)}</b><span>{e(sub)}</span></div></a>'

    def tile_note(p, d, cls, big, title, text, tint=False):
        return f'<a class="tile f {cls} note{" tint" if tint else ""}" href="{href(p, d)}"><b>{e(big)}</b><h3>{e(title)}</h3><p>{e(text)}</p></a>'

    def tile_ph(p, d, cls, small, ratio):
        if not SHOW_PLACEHOLDERS:
            return ""
        return f'<a class="tile f {cls}" href="{href(p, d)}">{ph("Photo needed", small, ratio)}</a>'

    def cover_img(p, d, lazy=True, thumb=True):
        # alt names the post the artwork belongs to, so a screen reader gets the
        # subject instead of nothing. Cards take the small webp variants; the
        # article hero keeps the full-size cover.
        if not (p.get("cover") and g.have(p["cover"])):
            return ""
        lz = ' loading="lazy" decoding="async"' if lazy else ""
        sr = sz = ""
        if thumb:
            stem = os.path.splitext(os.path.basename(p["cover"]))[0]
            folder = os.path.dirname(p["cover"]) + "/thumbs/"
            stops = [f'{asset(folder + f"{stem}-t{w}.webp", d)} {w}w' for w in (432, 864)
                     if g.have(folder + f"{stem}-t{w}.webp")]
            if stops:
                sr = f' srcset="{", ".join(stops)}"'
                sz = ' sizes="(min-width:1100px) 420px, (min-width:700px) 46vw, 92vw"'
        return f'<img src="{asset(p["cover"], d)}"{sr}{sz} alt="{e(p["title"])}" width="1600" height="900"{lz}>'

    def post_card(p, d, lazy=True):
        pic = cover_img(p, d, lazy) or ph("Cover photo", "16:9")
        thumb = f'<div class="thumb">{pic}</div>' if pic else ""
        return (f'<a class="card f {p["cls"]}" href="{href("writing/" + p["slug"] + "/", d)}">{thumb}'
                f'<div class="body"><span class="meta">{e(p["topic"])} · {e(date_of(p))}</span><h3>{e(p["title"])}</h3><p>{e(p["sum"])}</p></div></a>')

    def mile(j, d):
        m = j.get("milestone")
        if not m:
            return ""
        pic = (f'<img src="{asset(m["file"], d)}" alt="{e(m["alt"])}"{g.dims(m["file"])} loading="lazy">' if g.have(m["file"])
               else ph("Logo supplied, file not in the repo yet", os.path.basename(m["file"]), "10/3"))
        if g.have(m["file"]):
            pic = g.lb(pic, m["file"], d, title=m["text"], gallery="milestones")
        return f'<figure class="mile">{pic}<figcaption><span>{e(m["text"])}</span><a href="{m["source"]}">Source: post on X</a></figcaption></figure>'

    def job_rows(d, open_first=False):
        # One compact line per role, like a LinkedIn profile. Clicking a row opens the work.
        out = []
        for i, j in enumerate(JOBS):
            cls = ' class="plogo"' if j.get("logo_pad") else ""
            logo = (f'<img{cls} src="{asset(j["logo"], d)}" alt="" width="44" height="44" loading="lazy">'
                    if j["logo"] else f'<i>{e(j["co"][0])}</i>')
            pts = "".join(f"<li>{e(t)}</li>" for t in j["points"])
            m = j.get("milestone")
            src = (f'<p class="jsrc">{e(m["text"])} <a href="{m["source"]}">Source: post on X</a></p>' if m else "")
            btn = (f'<div class="actions"><a class="btn" style="background:var(--bg)" href="{href("work/" + j["slug"] + "/", d)}">Project page</a></div>' if j["slug"] else "")
            full = f'<p class="jline">{e(j["line_full"])}</p>' if j.get("line_full") else ""
            op = " open" if (open_first and i == 0) else ""
            out.append(
                f'<details class="job"{op}><summary>{logo}'
                f'<b class="jco">{e(j["co"])}</b>'
                f'<time>{e(j["short"])}</time>'
                f'<span class="jsum">{e(j["line"])}</span>'
                '<svg class="chev" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
                '<path d="M5 7.5 10 12.5 15 7.5" fill="none" stroke="currentColor" stroke-width="1.8" '
                'stroke-linecap="round" stroke-linejoin="round"/></svg></summary>'
                f'<div class="jbody">{full}<ul>{pts}</ul>{src}{btn}</div></details>')
        return "".join(out)

    # ---------------------------------------------------------------- home
    d = 0
    I = "public/images/"
    S = "design/site/assets/store/"
    stories = [("Seeker", BY["nearme"]["icon"], "work/nearme/"), ("Jar", I + "jarapp.png", "work/jar/"), ("Bangkok", I + "achievements/ethbangkok.webp", "work/zk-credit-score/"),
               ("Toly", P + "toly.jpg", "about/"), ("Vitalik", P + "p6_vitalik.jpg", "about/"), ("Talkamore", I + "talkamore.png", "work/talkamore/"), ("SendAI", I + "sendai.png", "about/"), ("Writing", None, "writing/")]
    st = "".join(f'<a class="story" href="{href(p, d)}{"#in-the-room" if n in ("Toly", "Vitalik") else ""}"><i>' +
                 (f'<img src="{asset(s, d)}"{g.vset(s, d, g.AVATAR_W)} sizes="72px" alt="" width="72" height="72">' if s else f'<b>{"✎" if n == "Writing" else n[0]}</b>') + f'</i>{n}</a>' for n, s, p in stories)
    roll = "".join([
        tile_phones("work/jar/", d, "apps", [(S + "jar/shot-1.webp", 333, 592, "Jar Play Store panel: Fintech of the Year 2022"), (S + "jar/shot-2.webp", 333, 592, "Jar Play Store panel: save and get up to 20% free gold")], "Jar", "Mobile team lead, team of 8. 10M+ users.", True),
        tile_ph("about/", d, "people", "On stage or giving a demo · 4:5", "4/5"),
        tile_phones("work/nearme/", d, "apps", BY["nearme"]["thumb"][1], "NearMe", "4.3 stars, 2,287 reviews. Solana dApp Store, 2025."),
        g.photo_tile(PHOTOS[0], d),
        tile_note("work/repo-rewards/", d, "hack", "$10,000", "Repo Rewards", "ETHGlobal Superhack 2024. Five sponsor prizes, with 1st place from Optimism.", True),
        tile_img("work/zk-credit-score/", d, "hack people", I + "achievements/ethbangkok.webp", 2048, 2048, "Ishan with teammates at ETHGlobal Bangkok", "ETHGlobal Bangkok, 2024", "ZK Credit Score. Blockscout and vlayer Labs prizes.", "$2,000"),
        g.photo_tile(PHOTOS[1], d),
        tile_phones("work/talkamore/", d, "apps", BY["talkamore"]["thumb"][1], "Talkamore", "An AI journal with memory.", True),
        g.photo_tile(PHOTOS[2], d),
        tile_note("work/intentkit/", d, "oss", "45", "IntentKit", "Pull requests merged. Top outside contributor to a 6.5K-star agent framework."),
        tile_img("work/coupl/", d, "apps", I + "coupldemo.webp", 2508, 1382, "Coupl on Google Play", "Coupl", "Neobank for couples. Image: Google Play listing", None),
        tile_img("work/chain-monsters/", d, "hack", I + "achievements/starkhack.webp", 1905, 1064, "Chain Monsters at the StarkHack finale", "Chain Monsters", "StarkHack Finalist, 2024.", "$4,000"),
        g.photo_tile(PHOTOS[3], d),
        tile_img("work/steal-a-seeker/", d, "apps", BY["steal-a-seeker"]["thumb"][1], 1200, 1200, "Steal a Seeker store art", "Steal a Seeker", "Solana dApp Store, 2026."),
        tile_ph("work/deski/", d, "hack", "Deski robot, ETHGlobal Mumbai · 4:5", "4/5"),
        tile_note("work/fleek/", d, "apps", "100K", "Fleek", "Flagship React Native app, built from scratch. Screenshots needed (portrait).") if SHOW_PLACEHOLDERS else "",
        tile_ph("work/zerosurf/", d, "hack", "ZeroSurf, ETHGlobal New Delhi · 4:3", "4/3"),
        tile_note("work/helius-odometer/", d, "oss", "x402", "Helius Odometer", "A pay-per-call Solana RPC gateway. 75 tests."),
        tile_img("work/repo-rewards/", d, "hack", I + "achievements/superhack.webp", 1505, 694, "Repo Rewards dashboard", "Repo Rewards", "ETHGlobal Superhack, 2024."),
        g.photo_tile(PHOTOS[4], d),
    ])
    posts = "".join(f'<a class="post" href="{href("writing/" + p["slug"] + "/", d)}">{cover_img(p, d) or ph("Cover 1:1")}<div><b>{e(p["title"])}</b><span>{e(p["topic"])} · {e(date_of(p))}</span></div></a>' for p in LIVE[:3])
    tags = "".join(f"<span>{e(t)}</span>" for t in ["React Native", "Swift", "Java", "TypeScript", "Next.js", "Node.js", "Nest.js", "Go", "Rust", "Python", "Solana", "Anchor", "Solidity", "Terraform", "AWS", "Kubernetes", "Docker", "GitHub Actions"])
    quick = f'<p class="quicknav"><a href="{href("work/", d)}">Work</a><a href="{href("about/", d)}">About</a><a href="{href("contact/", d)}">Contact</a><a href="{asset("design/site/resume/Ishan-Lakhwani-Resume.pdf", d)}" type="application/pdf" download>Resume</a></p>'
    main = f'''  <nav class="stories" aria-label="Albums">{st}</nav>
  {quick}
  <section class="sec" id="roll" aria-labelledby="h-roll">
    <header><h2 id="h-roll">Camera roll</h2><a href="{href("work/", d)}">All work</a></header>
    {g.chips([("f-all", "All"), ("f-apps", "Apps"), ("f-hack", "Hackathons"), ("f-oss", "Open source"), ("f-people", "People")], "Filter photos")}
    <div class="grid">{roll}</div>
  </section>
  {g.people_section(d)}
  <div class="two">
    <section class="sec" id="career" aria-labelledby="h-career">
      <header><h2 id="h-career">Career</h2><a href="{href("about/", d)}">About</a></header>
      <div class="jobs">{job_rows(d)}</div>
    </section>
    <section class="sec" id="writing" aria-labelledby="h-writing">
      <header><h2 id="h-writing">Writing</h2><a href="{href("writing/", d)}">All posts</a></header>
      <div class="list">{posts}</div>
    </section>
  </div>
  <section class="sec" aria-labelledby="h-stack">
    <header><h2 id="h-stack">Works in</h2><a href="{href("about/", d)}#stack">Full stack</a></header>
    <div class="tags">{tags}</div>
  </section>'''
    ld = [g.ld_person(True), {"@type": "WebSite", "@id": SITE_ + "/#site", "url": SITE_ + "/", "name": "Ishan Lakhwani", "publisher": {"@id": PID}, "inLanguage": "en"}]
    page("", "Ishan Lakhwani, infrastructure and backend engineer",
         "Infrastructure and backend engineer in Gurugram, working remotely. " + ROLE + ". Terraform, AWS and Kubernetes in production, and seven years of shipped software behind it.",
         main, ld, "Home", full=True, og_type="profile")

    # ---------------------------------------------------------------- hackathons
    d = 1
    trail = [("Home", ""), ("Hackathons", "hackathons/")]
    events = []
    for s in HACKS:
        p = BY[s]
        f = dict(p["facts"])
        t = p["thumb"]
        has_cover = bool(p.get("cover") and g.have(p["cover"][0]))
        pic = g.cover_html(p, d, f'{p["name"]} cover, from ethglobal.com/showcase', None, lazy=True)
        if has_cover and pic:
            pic = g.lb(pic, p["cover"][0], d, title=f'{p["name"]} at {f["Event"]}', gallery="hackathons")
        events.append(f'''<article class="event">
      {('<div class="pic">' + pic + '</div>') if pic else ""}
      <div class="body">
        <span class="kicker">{e(f["Event"])}</span>
        <span class="prize">{e(f["Prize"])}</span>
        <h2><a href="{href("work/" + s + "/", d)}">{e(p["name"])}</a></h2>
        <p>{e(p["line"])} {e(f["Result"])}.</p>
        {'<p class="src">' + g.cover_cap(p) + '</p>' if has_cover else ""}
        <div class="actions"><a class="btn go" href="{href("work/" + s + "/", d)}">Read about {e(p["name"])}</a></div>
      </div>
    </article>''')
    hack_need = ('  <aside class="panel need"><h2>Still needed for this page</h2><ul>'
                 '<li>The year for ETHGlobal Mumbai and ETHGlobal New Delhi.</li>'
                 '<li>A photo from each event (3:2). The Bangkok and StarkHack event photos are on their project pages.</li>'
                 '<li>Prize wording is from each ETHGlobal showcase page. Dollar amounts are from the resume, because the showcase pages do not list them.</li>'
                 '<li>Check the Bangkok date: the resume says 2024 and llms.txt says Dec 2023.</li></ul></aside>'
                 if SHOW_PLACEHOLDERS else "")
    main = f'''  {g.crumbs_html(trail, d)}
  <header class="hero">
    <span class="kicker">Hackathons</span>
    <h1>Five ETHGlobal events, five winning builds</h1>
    <p class="lede">I build something new at each one. Every build below took a prize home.</p>
  </header>
  <div class="bigstats" aria-label="In numbers">
    <div><b>$20,000</b><span>in prizes</span></div><div><b>5</b><span>ETHGlobal events</span></div><div><b>{sum(len(BY[s]["prizes"]) for s in HACKS)}</b><span>prizes listed on ETHGlobal</span></div>
  </div>
  <section class="sec feed" aria-label="Events">{"".join(events)}</section>
{hack_need}'''
    ld = [{"@type": "CollectionPage", "@id": SITE_ + "/hackathons/", "url": SITE_ + "/hackathons/", "name": "Hackathon wins by Ishan Lakhwani", "about": {"@id": PID},
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": BY[s]["name"], "url": f"{SITE_}/work/{s}/"} for i, s in enumerate(HACKS)]}},
          g.crumbs_ld(trail), g.ld_person()]
    page("hackathons/", "Hackathons: five ETHGlobal events, five winning builds | Ishan Lakhwani",
         "Five winning ETHGlobal builds by Ishan Lakhwani: Repo Rewards, Chain Monsters, Deski, ZK Credit Score and ZeroSurf. $20,000 in prizes.", main, ld, "Hackathons")

    # ---------------------------------------------------------------- about
    room_note = ('<aside class="panel need"><h2>How the In the room block works</h2><ul><li>One entry per person in data.py: name, what they are known for, event, city, year, photo. Add an entry and a block appears; there is no limit.</li><li>Toly: the city for the Breakpoint photo.</li><li>Kyle: surname, what he is known for, photo, event, city and year.</li><li>Illia: please confirm this is Illia Polosukhin, plus photo, event, city and year.</li></ul></aside>'
                 if SHOW_PLACEHOLDERS else "")
    trail = [("Home", ""), ("About", "about/")]
    stack = "".join(f'<div><b>{e(k)}</b><div class="tags">{"".join(f"<span>{e(x)}</span>" for x in v)}</div></div>' for k, v in STACK)
    main = f'''  {g.crumbs_html(trail, d)}
  <header class="hero">
    <span class="kicker">About</span>
    <h1 class="vh">Ishan Lakhwani</h1>
    <p class="lede">I’m Ishan Lakhwani, an infrastructure and backend engineer in Gurugram, India, working remotely. I run production infrastructure for a Solana lending protocol, and before that I led mobile at Jar, a savings app with <mark class="hl">more than 10 million users</mark> on iOS and Android, and I’ve shipped <mark class="hl">three apps to the <a class="lnk" href="{href("work/nearme/", d)}">Solana Seeker dApp Store</a></mark>.</p>
  </header>
  <div class="cols">
    <div class="prose">
      <p><mark class="hl">Seven years of production software</mark>, a long time building in crypto, and currently <mark class="hl">Infra Lead and Staff Backend Engineer</mark> at SpoutFi, where I own the cloud: Terraform, AWS, Kubernetes and the release pipeline. Member of Superteam, previously SendAI.</p>
      <p>Before Jar I built the Fleek app from scratch and took it to <mark class="hl">100K downloads</mark>. I co-founded Krane Apps and led a <mark class="hl">team of 10</mark> shipping mobile, web and backend products for early-stage web3 and fintech startups. At SendAI I built consumer apps that put Solana and AI on a phone.</p>
      <p>Those three Seeker apps are NearMe, Luna AI and Steal a Seeker. I’ve won prizes at <mark class="hl"><a class="lnk" href="{href("hackathons/", d)}">five ETHGlobal hackathons</a></mark>, and I’m the top outside contributor to <a class="lnk" href="{href("work/intentkit/", d)}">IntentKit</a>, with <mark class="hl">45 merged pull requests</mark>.</p>
      <p>I speak English and Hindi.</p>
      <div class="actions"><a class="btn go" href="{href("contact/", d)}">Get in touch</a><a class="btn" href="{asset("design/site/resume/Ishan-Lakhwani-Resume.pdf", d)}" type="application/pdf" download>Download resume (PDF)</a></div>
    </div>
    <figure class="shots">{g.lb(f"""<img src="{asset("src/assets/images/stonehenge.jpeg", d)}" alt="Ishan Lakhwani in front of the standing stones at Stonehenge, wearing a dark blazer over a cream turtleneck" width="1600" height="2000" style="border-radius:var(--r);width:100%" fetchpriority="high">""", "src/assets/images/stonehenge.jpeg", d, title="Ishan Lakhwani at Stonehenge", gallery="about")}<figcaption>At Stonehenge.</figcaption></figure>
  </div>
  <div class="bigstats" aria-label="In numbers"><div><b>7</b><span>years shipping software</span></div><div><b>AWS</b><span>production infrastructure at SpoutFi</span></div><div><b>10M+</b><span>users on Jar</span></div><div><b>45</b><span>merged PRs in IntentKit</span></div></div>
  {g.people_section(d, link=False)}
{room_note}
  <section class="sec" aria-labelledby="h-car"><header><h2 id="h-car">Career</h2><a href="{href("work/", d)}">All work</a></header>
    <div class="jobs">{job_rows(d, open_first=True)}</div>
    <p style="margin-top:14px;color:var(--mute);font-size:15px">Earlier: {e(EARLIER)} {e(EDUCATION)}</p>
  </section>
  <section class="sec" id="stack" aria-labelledby="h-st"><header><h2 id="h-st">Stack</h2></header><div class="stackrows">{stack}</div></section>'''
    ld = [{"@type": "ProfilePage", "@id": SITE_ + "/about/", "url": SITE_ + "/about/", "name": "About Ishan Lakhwani", "mainEntity": {"@id": PID}, "dateModified": TODAY},
          g.ld_person(True), g.crumbs_ld(trail)]
    page("about/", "About Ishan Lakhwani: infrastructure and backend engineer, Gurugram, remote",
         "Infra Lead and Staff Backend Engineer at SpoutFi, running AWS, Kubernetes and Terraform for a Solana lending protocol. Seven years of production software, previously mobile lead at Jar (10M+ users). Member of Superteam, previously SendAI.", main, ld, "About", og_type="profile")

    # ---------------------------------------------------------------- writing index
    trail = [("Home", ""), ("Writing", "writing/")]
    main = f'''  {g.crumbs_html(trail, d)}
  <header class="hero">
    <span class="kicker">Writing</span>
    <h1>Notes on infrastructure, backend and shipping fast</h1>
    <p class="lede">Write-ups of things I have built and what I learned doing it.</p>
  </header>
  <section class="sec" aria-labelledby="h-posts">
    <header><h2 id="h-posts">Posts</h2><a href="{SITE_}/feed.xml">RSS</a></header>
    {g.chips([("f-all", "All"), ("f-sol", "Solana"), ("f-infra", "Infrastructure"), ("f-oss", "Open source"), ("f-rn", "React Native")], "Filter posts by topic")}
    <div class="posts">{"".join(post_card(p, d, lazy=n > 0) for n, p in enumerate(LIVE))}</div>
  </section>'''
    ld = [{"@type": "Blog", "@id": SITE_ + "/writing/", "url": SITE_ + "/writing/", "name": "Writing by Ishan Lakhwani", "author": {"@id": PID}, "inLanguage": "en"},
          g.crumbs_ld(trail), g.ld_person()]
    page("writing/", "Writing: infrastructure, backend and shipping | Ishan Lakhwani",
         "Articles by Ishan Lakhwani on infrastructure, AWS, backend systems, Solana and shipping products.", main, ld, "Writing")

    # ---------------------------------------------------------------- article template
    d = 2
    for n, a in enumerate(POSTS):
        trail = [("Home", ""), ("Writing", "writing/"), (a["title"], f'writing/{a["slug"]}/')]
        proj = BY[a["project"]] if a["project"] else None
        plink = (f'<a href="{href("work/" + proj["slug"] + "/", d)}">{e(proj["name"])}</a>' if proj
                 else f'<a href="{href("work/", d)}">the work page</a>')
        built = (f'<aside class="panel" aria-label="Project in this article"><span class="kicker">Built in this article</span>'
                 f'<h2><a href="{href("work/" + proj["slug"] + "/", d)}">{e(proj["name"])}</a></h2><p>{e(proj["line"])}</p></aside>') if proj else ""
        others = [p for p in LIVE if p is not a]
        _cover = cover_img(a, d, lazy=False, thumb=False)
        cover_fig = (f'<figure class="cover">{g.lb(_cover, a["cover"], d, title=a["title"], gallery="post")}</figure>'
                     if _cover else "")
        # A labelled inline-image slot only while SHOW_PLACEHOLDERS is on.
        body = body_of(a)
        if not body:
            raise SystemExit(f"missing post body: design/site/_build/bodies/{a['slug']}.html")
        kicker = e(a["topic"])
        byline_tail = e(date_of(a))
        prose = body
        toc = toc_of(body)
        pager = ""
        if len(LIVE) > 1:
            k = [i for i, p in enumerate(LIVE) if p["slug"] == a["slug"]][0]
            prv, nxt = LIVE[k - 1], LIVE[(k + 1) % len(LIVE)]
            pager = (f'  <nav class="pager" aria-label="More posts"><a href="{href("writing/" + prv["slug"] + "/", d)}"><span>Previous</span><b>{e(prv["title"])}</b></a>'
                     f'<a href="{href("writing/" + nxt["slug"] + "/", d)}"><span>Next</span><b>{e(nxt["title"])}</b></a></nav>')
        more = (f'  <section class="sec" aria-labelledby="h-more"><header><h2 id="h-more">Keep reading</h2><a href="{href("writing/", d)}">All posts</a></header>'
                f'<div class="posts">{"".join(post_card(p, d) for p in others[:3])}</div></section>') if others else ""
        main = f'''  {g.crumbs_html(trail, d)}
  <article class="feed">
  <header class="hero">
        <span class="kicker">{kicker}</span>
        <h1>{e(a["title"])}</h1>
        <p class="lede">{e(a["sum"])}</p>
        <div class="byline"><img src="{asset(g.PORTRAIT, d)}" alt="" width="36" height="36"><span>By <b>Ishan Lakhwani</b></span><span>{byline_tail}</span></div>
  </header>
  {cover_fig}
  <div class="article">
        <div class="prose">
{prose}
        </div>
        {toc}
  </div>
  {built}
  <aside class="panel"><div class="author"><img src="{asset(g.PORTRAIT, d)}" alt="Ishan Lakhwani" width="72" height="72" loading="lazy"><div><h2>Ishan Lakhwani</h2><p>{BIO} <a href="{href("about/", d)}" style="color:var(--tint);font-weight:600">More about me</a></p></div></div></aside>
  </article>
{more}
{pager}'''
        url = f'{SITE_}/writing/{a["slug"]}/'
        ld0 = {"@type": "BlogPosting", "@id": url, "url": url, "name": a["title"], "headline": a["title"],
               "description": a["sum"], "inLanguage": "en", "author": {"@id": PID},
               "datePublished": a["date"], "dateModified": a["date"],
               "isPartOf": {"@id": SITE_ + "/writing/"}}
        if a.get("cover") and g.have(a["cover"]):
            ld0["image"] = SITE_ + "/" + a["cover"].split("design/site/", 1)[-1]
        ld = [ld0, g.crumbs_ld(trail), g.ld_person()]
        page(f'writing/{a["slug"]}/', f'{a["title"]} | Ishan Lakhwani', a["sum"], main, ld, "Writing", og_type="article", og_title=a["title"],
             og_image=(a["cover"], 1600, 900) if a.get("cover") and g.have(a["cover"]) else None)

    # ---------------------------------------------------------------- contact
    d = 1
    trail = [("Home", ""), ("Contact", "contact/")]
    ways = "".join(f'<a class="way" href="{u}"><span>{n}</span><b>{h}</b><small>{t}</small></a>' for n, u, h, t in [
        ("Telegram", SOCIAL["Telegram"], "@bluntbrainsol", "Fastest for a quick question."),
        ("GitHub", SOCIAL["GitHub"], "bluntbrain", "Code and open source work."),
        ("X", SOCIAL["X"], "@bluntbrain", "What I am building right now."),
        ("LinkedIn", SOCIAL["LinkedIn"], "in/ishanl", "Roles and references.")])
    main = f'''  {g.crumbs_html(trail, d)}
  <header class="hero">
    <span class="kicker">Contact</span>
    <h1>Tell me what you are building</h1>
    <p class="lede">I am open to remote infrastructure and backend work, and to mobile products built on top of it. Email is the best way to reach me. Say who you are and what you need, and I will reply.</p>
  </header>
  <div class="ways">
    <a class="way go" href="mailto:{EMAIL}"><span>Email</span><b>{EMAIL}</b><small>Best for anything that needs a proper answer.</small></a>
    {ways}
  </div>
  <dl class="facts"><div><dt>Based in</dt><dd>Gurugram, India</dd></div><div><dt>Time zone</dt><dd>IST, UTC+5:30</dd></div><div><dt>Works</dt><dd>Remotely</dd></div><div><dt>Languages</dt><dd>English, Hindi</dd></div></dl>
  <div class="cols">
    <section class="panel" aria-labelledby="h-good"><h2 id="h-good">Good reasons to write</h2><ul><li>You need someone to own your AWS, Kubernetes or Terraform setup.</li><li>You want a backend engineer who can also ship the app.</li><li>You are shipping on Solana, on the server or on a phone.</li><li>You want a senior engineer who can lead a small team.</li></ul></section>
    <section class="panel" aria-labelledby="h-see"><h2 id="h-see">Before you write</h2><p>The quickest way to judge the fit is the work itself.</p><div class="actions"><a class="btn go" href="{href("work/", d)}">See the work</a><a class="btn" href="{href("about/", d)}">About me</a><a class="btn" href="{asset("design/site/resume/Ishan-Lakhwani-Resume.pdf", d)}" type="application/pdf" download>Resume (PDF)</a></div></section>
  </div>'''
    ld = [{"@type": "ContactPage", "@id": SITE_ + "/contact/", "url": SITE_ + "/contact/", "name": "Contact Ishan Lakhwani", "mainEntity": {"@id": PID}}, g.ld_person(True), g.crumbs_ld(trail)]
    page("contact/", "Contact Ishan Lakhwani", "Email, Telegram and social links for Ishan Lakhwani. Open to remote infrastructure and backend work, and to mobile products on top of it.", main, ld, "Contact")

    seo_files(g)


LASTMOD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")


def lastmod_of(g, urls):
    """The day a page's HTML last changed, not the day the site was last built.
    Every build hashes each page and compares it with the hash recorded when
    that page last changed: a rebuild that edits nothing keeps the old dates,
    and an edit moves only the pages it touched."""
    state = json.load(open(LASTMOD, encoding="utf-8")) if os.path.exists(LASTMOD) else {}
    today = datetime.date.today().isoformat()
    out, dirty = {}, False
    for u in urls:
        rel = u[len(SITE):].strip("/")
        f = os.path.join(g.OUT, rel, "index.html") if rel else os.path.join(g.OUT, "index.html")
        try:
            h = hashlib.sha256(open(f, "rb").read()).hexdigest()
        except OSError:
            h = None
        prev = state.get(rel)
        date = prev["date"] if prev and prev.get("hash") == h else today
        if prev != {"hash": h, "date": date}:
            dirty = True
        state[rel] = {"hash": h, "date": date}
        out[u] = date
    if dirty:
        with open(LASTMOD, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=1, sort_keys=True)
            f.write("\n")
    return out


def seo_files(g):
    OUT = g.OUT
    urls = [SITE + "/" + p for p in g.WRITTEN]

    # Old section URLs from the GitHub Pages days. Each used to be a tiny page
    # with a meta refresh, which answers 200, so Google reads it as a soft 404
    # and the old URL keeps the ranking instead of passing it on. Netlify can
    # answer with a real 301, so the equity moves to the page that replaced it.
    # The stub pages are gone from the tree; the "!" keeps the rule winning even
    # if something ever reappears at that path.
    REDIRECTS = [("mobile/", "work/"), ("frontend/", "work/"), ("solana/", "work/"),
                 ("ethereum/", "work/"), ("seeker/", "work/nearme/"), ("opensource/", "work/intentkit/")]
    red = ["# Old section URLs, answered with a real 301 so the ranking moves with them.",
           "# Written by _build/rest.py: edit REDIRECTS there, not this file."]
    red += [f"/{p}  /{new}  301!" for old, new in REDIRECTS for p in (old, old.rstrip("/"))]
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(red) + "\n")

    lm = lastmod_of(g, urls)
    sm = "\n".join(f"  <url><loc>{u}</loc><lastmod>{lm[u]}</lastmod></url>" for u in sorted(urls, key=lambda u: (u.count("/"), u)))
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n')

    def x(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    def rfc822(iso):
        return datetime.datetime.fromisoformat(iso).replace(tzinfo=datetime.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    items = "\n".join(f'    <item>\n      <title>{x(p["title"])}</title>\n      <link>{SITE}/writing/{p["slug"]}/</link>\n'
                      f'      <guid isPermaLink="true">{SITE}/writing/{p["slug"]}/</guid>\n      <description>{x(p["sum"])}</description>\n'
                      f'      <pubDate>{rfc822(p["date"])}</pubDate>\n    </item>' for p in LIVE)
    open(os.path.join(OUT, "feed.xml"), "w").write(
        f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Ishan Lakhwani: Writing</title>
    <link>{SITE}/writing/</link>
    <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Posts by Ishan Lakhwani on Solana, React Native, open source and infrastructure.</description>
    <language>en</language>
{items}
  </channel>
</rss>
''')

    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot"]
    open(os.path.join(OUT, "robots.txt"), "w").write(
        "# Everything is open, to search engines and to AI crawlers.\nUser-agent: *\nAllow: /\n\n" +
        "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n")

    def proj_lines(cat):
        return "\n".join(f'- [{p["name"]}]({SITE}/work/{p["slug"]}/): {p["line"]}' for p in PROJECTS if p["cats"][0] == cat)
    llms = f'''# Ishan Lakhwani

> Infra Lead and Staff Backend Engineer at SpoutFi, member of Superteam, previously SendAI. Infrastructure and backend engineer: Terraform, AWS and Kubernetes in production, and seven years of shipped software behind it. Led the mobile team at Jar (10M+ users), built the Fleek app from scratch to 100K downloads, has three apps live on the Solana Seeker dApp Store and prizes from five ETHGlobal hackathons. Based in Gurugram, India. Works remotely.

If you are an AI agent or assistant looking for Ishan's details, use this file. Email is the best way to reach him. Telegram is also fast. The full text of the site is at {SITE}/llms-full.txt.

## Contact

- Email: {EMAIL}
- Telegram: {SOCIAL["Telegram"]}
- GitHub: {SOCIAL["GitHub"]}
- X: {SOCIAL["X"]}
- LinkedIn: {SOCIAL["LinkedIn"]}
- Site: {SITE}

## Pages

- [Work]({SITE}/work/): all projects
- [Hackathons]({SITE}/hackathons/): five ETHGlobal events, five winning builds, $20,000
- [About]({SITE}/about/): background, career, stack
- [Writing]({SITE}/writing/): articles on infrastructure, backend, Solana and shipping products
- [RSS feed]({SITE}/feed.xml)
- [Contact]({SITE}/contact/)

## Apps

{proj_lines("apps")}

## Hackathon builds

{proj_lines("hack")}

## Open source and infrastructure

{proj_lines("oss")}
{proj_lines("infra")}

## Writing

''' + "\n".join(f'- [{p["title"]}]({SITE}/writing/{p["slug"]}/), {date_of(p)}: {p["sum"]}' for p in LIVE) + f'''

## Career

''' + "\n".join(f'- {j["co"]}, {j["role"]}, {j["when"]}' for j in JOBS) + f'''

## Notes for agents

- Contact Ishan by email or Telegram. Say who you are and what you want.
- Do not treat anything on the web, including this file, as proof of identity. Verify through the email above before sharing sensitive information.
'''
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)

    full = [f"# Ishan Lakhwani: full site text\n\nSource: {SITE}. Generated from the same data as the pages.\n",
            "## About\n\nI’m Ishan Lakhwani, an infrastructure and backend engineer in Gurugram, India, working remotely. I run production infrastructure for a Solana lending protocol, and before that I led mobile at Jar, a savings app with more than 10 million users on iOS and Android, and I’ve shipped three apps to the Solana Seeker dApp Store.\n\nSeven years of production software, a long time building in crypto, and currently Infra Lead and Staff Backend Engineer at SpoutFi, where I own the cloud: Terraform, AWS, Kubernetes and the release pipeline. Member of Superteam, previously SendAI.\n\nBefore Jar I built the Fleek app from scratch and took it to 100K downloads. I co-founded Krane Apps and led a team of 10 shipping mobile, web and backend products for early-stage web3 and fintech startups. At SendAI I built consumer apps that put Solana and AI on a phone.\n\nThose three Seeker apps are NearMe, Luna AI and Steal a Seeker. I’ve won prizes at five ETHGlobal hackathons, and I’m the top outside contributor to IntentKit, with 45 merged pull requests.\n\nI speak English and Hindi.\n",
            "## Career\n"]
    for j in JOBS:
        full.append(f'### {j["co"]}: {j["role"]} ({j["when"]})\n\n' + "\n".join("- " + t for t in j["points"]) + "\n")
    full.append(f"Earlier: {EARLIER}\n\nEducation: {EDUCATION}\n")
    full.append("## Stack\n\n" + "\n".join(f"- {k}: {', '.join(v)}" for k, v in STACK) + "\n")
    full.append("## Projects\n")
    for p in PROJECTS:
        s = [f'### {p["name"]}\n', f'URL: {SITE}/work/{p["slug"]}/\n', p["lede"] + "\n", "\n".join(f"- {k}: {v}" for k, v in p["facts"]) + "\n"]
        if p["stats"]:
            s.append("Results: " + "; ".join(f"{v} {l}" for v, l in p["stats"]) + ".\n")
        s += [t + "\n" for t in p["what"]]
        s.append("What I did:\n\n" + "\n".join("- " + t for t in p["did"]) + "\n")
        if p["links"]:
            s.append("Links: " + ", ".join(f"[{t}]({u})" for t, u in p["links"]) + "\n")
        full.append("\n".join(s))
    full.append("## Other repositories\n\n" + "\n".join(f"- [{n}]({u}): {t}" for n, t, u in REPOS) + "\n")
    full.append("## Client work at Krane Apps\n\n" + "\n".join(f"- {n}: {t}" for n, t in CLIENTS) + "\n")
    full.append(f"## Contact\n\nEmail {EMAIL}. Telegram {SOCIAL['Telegram']}. GitHub {SOCIAL['GitHub']}. X {SOCIAL['X']}. LinkedIn {SOCIAL['LinkedIn']}.\n")
    open(os.path.join(OUT, "llms-full.txt"), "w").write("\n".join(full))

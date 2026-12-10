# Camera Roll site mockups (Harbour palette)

Every page of the redesign as static HTML. Open any `index.html` from disk; no
build step, no JavaScript. The live site in `src/` is untouched.

## Pages

| Page | File |
|---|---|
| Home | `index.html` |
| Work index, with filter chips | `work/index.html` |
| 16 project pages | `work/<slug>/index.html` |
| Hackathons | `hackathons/index.html` |
| About, with the full In the room block | `about/index.html` |
| Writing index, with topic chips | `writing/index.html` |
| Article template | `writing/ship-a-seeker-dapp-in-two-days/index.html` |
| Contact | `contact/index.html` |

Project slugs: `jar`, `fleek`, `coupl`, `nearme`, `luna`, `steal-a-seeker`,
`talkamore`, `spout-finance`, `repo-rewards`, `chain-monsters`, `deski`,
`zk-credit-score`, `zerosurf`, `intentkit`, `helius-odometer`,
`react-messenger-library`.

## One CSS file, one palette

`site.css` is the only stylesheet. The `:root` block at the top holds every
colour as a token (Harbour: cool light, navy ink, one cobalt). No page and no
rule below that block contains a colour, so changing the palette is an edit to
that block and nothing else. System fonts only, so there is no font download.

## In the room

One block per person: portrait, name, what they are known for, event, city,
year. It is a grid that wraps, so it takes any number of people. Each person is
one entry in `_build/data.py` under `PEOPLE`. A person with no photo yet gets a
labelled placeholder slot, and any missing detail prints as "To confirm".

It appears on the home page and, in full, on the about page.

## Changing content

The HTML files are the deliverable and can be edited by hand. To keep the rail,
tabs, footer and cards identical across pages they were written by a small
script:

```bash
python3 design/site/_build/generate.py
```

Content is in `_build/data.py` (people, jobs, projects, posts). The script is a
convenience for the mockups only. The real build will be Next.js.

## SEO pieces

| Piece | Where |
|---|---|
| Semantic markup | One `<h1>` per page, `<main>`, `<nav>`, `<article>`, `<section>` with headings, `<figure>` and `<figcaption>`, `<time>`, breadcrumb `<ol>` |
| Titles and descriptions | Unique per page, plus canonical, Open Graph and Twitter card tags |
| JSON-LD | In every page head, one `@graph` per page (table below) |
| Sitemap | `sitemap.xml`, 23 URLs |
| Robots | `robots.txt`, open to all, AI crawlers named, sitemap linked |
| llms.txt | `llms.txt`, rebuilt from the same data, now on `bluntbrain.com` and leading with mobile |
| llms-full.txt | `llms-full.txt`, the full text of about, career and every project in Markdown |
| Redirects | `mobile/`, `frontend/`, `solana/`, `ethereum/` → `/work/`; `seeker/` → `/work/nearme/`; `opensource/` → `/work/intentkit/`. Each is a stub with a canonical tag, `noindex` and a meta refresh, because GitHub Pages has no server redirects |
| Internal links | Every project page links to three related projects, its hackathon page or article where one exists, and the previous and next project. Breadcrumbs on every inner page |

JSON-LD by page type:

| Page | Types |
|---|---|
| Home | `Person` (full), `WebSite` |
| About | `ProfilePage`, `Person` (full), `BreadcrumbList` |
| Work, Hackathons | `CollectionPage` with `ItemList`, `BreadcrumbList` |
| App project pages | `SoftwareApplication` (NearMe carries its store rating) |
| Hackathon project pages | `CreativeWork` with `award` |
| Open source project pages | `SoftwareSourceCode` |
| Writing | `Blog` |
| Article | `BlogPosting`, `BreadcrumbList` |
| Contact | `ContactPage`, `Person` (full) |

All of them point at one person, `https://bluntbrain.com/#ishan`.

Not built yet, because there is nothing to put in them: the RSS feed, topic hub
pages, Markdown copies of articles, and `ImageObject` data for the In the room
photos.

## Image budget

The mockups load the repo's current images as they are, and some are heavy.
For the real build:

| Rule | Target |
|---|---|
| Format | AVIF with a WebP fallback |
| Widths | 480, 960, 1600, 2400 with `srcset` and `sizes` |
| Hero portrait | under 120KB, preloaded, `fetchpriority="high"` |
| Card and tile images | under 80KB each |
| Full-width project images | under 200KB each |
| Phone screenshots | under 90KB each |
| Home page, first screen | under 400KB of images |
| Video | never autoloaded: `preload="none"` and a poster frame |

Already in place in the mockups: `width` and `height` on every image so nothing
shifts, `loading="lazy"` below the first screen, and `preload="none"` on video.

Files to shrink first: `jardemo.png` (1.6MB), `starkhack.png` (1.5MB),
`coupldemo.png` (1.2MB), `newdp.png` (830KB), `ethbangkok.png` (750KB) and the
three Talkamore screens (490 to 830KB each).

## What each page still needs

Pages that are thin show a dashed "Still needed for this page" box listing the
photos and facts to supply. Luna and Steal a Seeker have almost no copy because
the resume only names them.

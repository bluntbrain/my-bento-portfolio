# Portfolio redesign: style directions, sitemap, SEO plan, photo list

> Decided since this was written: style 05 Camera Roll, in the Harbour palette.
> The full page set is in `design/site/` (start with `design/site/README.md`).

Step 1 of the redesign. Five home page mockups to choose from, plus the plan
that applies whichever one you pick. Nothing in `src/` or on `main` has changed.

Open each mockup straight from disk (no build step):

- `design/style-01-front-page/index.html`
- `design/style-02-widescreen/index.html`
- `design/style-03-gallery-wall/index.html`
- `design/style-04-poster/index.html`
- `design/style-05-camera-roll/index.html`

All five carry the same content so you are comparing design, not copy. Each one
was checked at 1440px and 390px wide with no sideways scroll.

## 1. The five styles

### 01 Front Page

- **Positioning:** your career as a newspaper front page, with you as the lead story.
- **Look:** off-white paper, black ink, one red. Heavy serif headlines (Newsreader), small sans labels. Ruled columns, no cards or shadows. Photos run in full colour with press-style captions. Almost no motion.
- **Why it fits you:** photos with Vitalik or Toly read as news photos with a caption and a date, which is the most credible way to show them. Hackathon wins become a results table. It is also the only style where a blog looks like the main product, not an add-on.
- **SEO and speed:** the most text-rich layout, so the home page ranks for more phrases. Real `<article>`, `<figure>`, `<figcaption>` and `<table>` markup. No JavaScript. Two font families, which is the main cost; self-host and subset them.
- **Watch out for:** it is the least "tech" looking of the five.

### 02 Widescreen

- **Positioning:** a film about your work: full-bleed stills, subtitles and end credits.
- **Look:** near-black, tall condensed caps (Big Shoulders Display), yellow subtitle lines, mono slate labels. A full-height portrait hero, 16:9 and 21:9 stills, work as a sideways reel, career as centred credits. Slow push-in on the hero, scroll-snap on the reel.
- **Why it fits you:** the most photo-led of the five. One strong photo with Vitalik fills the screen. It matches the crypto and hackathon world, and your video work.
- **SEO and speed:** every still has a real caption and alt text, and prize rows are links to project pages. The risk is image weight: big stills need AVIF, `srcset` and a preloaded hero or LCP suffers. The reel is CSS only.
- **Watch out for:** it needs good photos. Weak or small photos look worse here than anywhere else.

### 03 Gallery Wall

- **Positioning:** an exhibition of your work: framed pieces, museum labels, lots of space.
- **Look:** pale grey wall, thin black frames with white mats, one light geometric sans (Jost). Pieces hang at uneven heights. Each has a label with title, year, medium and one line. A green dot marks apps that are live in a store. Frames lift slowly on hover.
- **Why it fits you:** it makes app screenshots look like finished objects, and handles mixed shapes (phone screens, store listings, event photos) better than any other style. Calm and senior.
- **SEO and speed:** every piece is a `<figure>` with a caption that names the project, year and stack, which is exactly the text Google wants next to an image. One font family, no JavaScript, light CSS.
- **Watch out for:** it is the quietest. Numbers and prizes do not shout.

### 04 Poster

- **Positioning:** a gig poster for an engineer: loud, flat colour and type that crops.
- **Look:** cobalt, yellow, black and pink blocks. One variable face (Archivo) pushed to its narrowest and heaviest. Photos print as two-colour duotones inside the blocks. A stats ticker, hard hover offsets, no easing.
- **Why it fits you:** it puts the numbers first ($10,000, 10M+, 5 for 5) and has hackathon energy. Duotone also hides uneven photo quality, so phone snaps from events look deliberate.
- **SEO and speed:** one variable font file. Duotones are CSS blend modes over normal images, so photos stay indexable and can be small greyscale files. Ticker is CSS and is hidden from screen readers; the same facts sit in real text.
- **Watch out for:** duotone hides faces a little. A photo with Vitalik is worth more in full colour, so that one could stay untreated.

### 05 Camera Roll

- **Positioning:** your site as a photos app: a profile, albums and a grid where every photo is a link.
- **Look:** soft grey, white rounded tiles, system fonts, one violet. Profile rail on desktop, masonry grid with filter chips, story-style album row, and a floating tab bar on phones. Springy presses.
- **Why it fits you:** you are a mobile engineer and the site feels like a well-made app. It is the easiest to keep fresh: add a photo, add a tile.
- **SEO and speed:** fastest of the five. No web fonts at all, no JavaScript (the filter is CSS `:has()`). Every tile is an `<a>` with alt text pointing at a project page, which is strong internal linking.
- **Watch out for:** less text on the home page, so the project pages and blog have to carry the ranking. Long-form articles need a calmer template than the grid.

### Quick comparison

| | Layout | Type | Colour | Photo treatment | Motion |
|---|---|---|---|---|---|
| 01 Front Page | Ruled columns | Heavy serif | Paper, ink, red | Colour, captioned | None |
| 02 Widescreen | Full-bleed scenes | Condensed caps | Black, yellow | Full-bleed stills | Slow, cinematic |
| 03 Gallery Wall | Uneven salon hang | Light geometric sans | Pale grey, black | Framed and matted | Slow lift |
| 04 Poster | Colour blocks | Ultra-condensed black | Cobalt, yellow, pink | Duotone | Hard and fast |
| 05 Camera Roll | Rail plus masonry | System UI | Soft grey, violet | Rounded tiles | Springy |

My pick: **02 Widescreen** if you can supply 6 to 8 strong photos, **03 Gallery
Wall** if most of what you have is screenshots.

## 2. Sitemap

```
/                         Home
/work                     All projects, filterable: Apps, Hackathons, Open source, Infrastructure
/work/jar                 One page per project (list below)
/about                    Story, career, stack, photos with people, resume download
/writing                  Blog index
/writing/<slug>           Article
/writing/topic/<topic>    Topic hubs: react-native, solana, hackathons, infrastructure
/contact                  Email, Telegram, socials
/seeker/onesol/*          Keep as is (store legal pages, linked from the dApp Store)
```

Project pages for launch:

| URL | Project | Source |
|---|---|---|
| `/work/jar` | Jar | resume |
| `/work/fleek` | Fleek | resume |
| `/work/coupl` | Coupl | resume, site |
| `/work/nearme` | NearMe | resume, site |
| `/work/luna` | Luna | resume |
| `/work/steal-a-seeker` | Steal a Seeker | resume |
| `/work/talkamore` | Talkamore | site |
| `/work/spout-finance` | Spout Finance infrastructure | resume |
| `/work/repo-rewards` | Repo Rewards (Superhack) | resume |
| `/work/chain-monsters` | Chain Monsters (StarkHack) | resume |
| `/work/deski` | Deski (Mumbai) | resume |
| `/work/zk-credit-score` | ZK Credit Score (Bangkok) | resume |
| `/work/zerosurf` | ZeroSurf (New Delhi) | resume |
| `/work/intentkit` | IntentKit contributions | resume |
| `/work/helius-odometer` | Helius Odometer | resume |
| `/work/react-messenger-library` | React Messenger Library | resume |

Smaller repos (Solscan for React Native, Phantom perps clone, lending protocol,
stablecoin, and so on) get a card on `/work` linking to GitHub, not their own page.

Redirects from the current site so no links break:
`/mobile`, `/frontend`, `/solana`, `/ethereum` → `/work` with the matching filter;
`/seeker` → `/work/nearme`; `/opensource` → `/work/intentkit`. GitHub Pages has
no server redirects, so each old path keeps a tiny page with a canonical tag and
a meta refresh.

## 3. SEO plan

### Technical base

- Stay on Next.js static export. Every page is plain HTML at build time.
- Server components by default. The home page is currently one big client
  component; in the rebuild only small interactive parts ship JavaScript.
- One `<h1>` per page, sections as `<section>` with headings in order, photos as
  `<figure>` with `<figcaption>`, dates as `<time datetime>`.
- Unique `<title>` and meta description per page, canonical URL, Open Graph and
  Twitter card tags, and one 1200×630 share image per page.
- `sitemap.xml` and `robots.txt` generated from `app/sitemap.ts` and
  `app/robots.ts`. `robots.txt` allows everything and points at the sitemap.
- Clean lowercase URLs with hyphens. Pick trailing slash or none and keep to it.
- Fix the canonical domain. `llms.txt` currently says the portfolio is
  `bluntbrain.vercel.app` while the site deploys to `bluntbrain.com`. Use
  `bluntbrain.com` everywhere and redirect the Vercel domain.

### Speed

- Images are the whole budget on a photo-led site. Export AVIF with a WebP
  fallback at 480, 960, 1600 and 2400 wide, and use `srcset` and `sizes`.
  `next/image` cannot optimise on a static export, so run a build script
  (sharp) or add a static loader.
- Always set `width` and `height` so nothing shifts while loading.
- Preload the hero photo with `fetchpriority="high"`. Lazy-load the rest.
- Current files to fix: `jardemo.png` is 1.6MB, `coupldemo.png` 1.2MB,
  `starkhack.png` 1.5MB. Each should be under 200KB.
- Self-host fonts with `next/font`, two families at most, subset to Latin.
- Videos: poster image first, load the video on click.
- Target: LCP under 2 seconds on 4G, CLS under 0.05, under 100KB of JavaScript
  on the home page.

### Structured data (JSON-LD)

| Page | Schema |
|---|---|
| Home, About | `Person` (name, alternateName "bluntbrain", jobTitle, worksFor, alumniOf, knowsAbout, image, sameAs for GitHub, X, LinkedIn, Telegram) plus `WebSite` |
| About | `ProfilePage` wrapping the `Person` |
| `/work` | `CollectionPage` with an `ItemList` of projects |
| App project pages | `SoftwareApplication` (operatingSystem, applicationCategory, aggregateRating only where a real store rating exists, such as NearMe's 4.2) |
| Other project pages | `CreativeWork` or `SoftwareSourceCode` (codeRepository, programmingLanguage), with `award` for hackathon prizes |
| `/writing` | `Blog` |
| Articles | `BlogPosting` (headline, description, image, datePublished, dateModified, author pointing at the `Person` by `@id`, wordCount) |
| Every page below home | `BreadcrumbList` |
| Photos | `ImageObject` with caption and, for event photos, `contentLocation` |

Schema.org has no `Project` type for this kind of work, so project pages use
`SoftwareApplication`, `SoftwareSourceCode` or `CreativeWork` as above. All
nodes link to one `Person` with the id `https://bluntbrain.com/#ishan`.

### llms.txt and AI crawlers

- Keep `/llms.txt` and rebuild it from the same data file as the site so it
  never goes stale. Sections: summary, contact, work with one line and a link
  per project, writing with one line per post.
- Add `/llms-full.txt` with the full text of the about page, every project page
  and every article in Markdown.
- Serve a Markdown copy of each article at `/writing/<slug>.md`.
- `robots.txt` explicitly allows GPTBot, ClaudeBot, PerplexityBot and
  Google-Extended.
- Two things to settle in the current file: it leads with "fullstack and
  infrastructure engineer" while the resume leads with mobile, and it lists the
  Vercel URL. Both should match the site.

### Blog structure

- Articles are MDX files in `content/writing/`, one per post, with front
  matter: title, description, date, updated, topic, cover, cover alt.
- Four topics to start, each a hub page: React Native, Solana, Hackathons,
  Infrastructure. Each article has one topic.
- Index page: newest first, cover photo, title, one-line summary, date, topic.
- Article template: title, date and reading time, cover photo, table of
  contents for long posts, body at about 65 characters wide, code blocks with
  copy buttons, a "built this in" box linking to the related project page,
  author card with portrait, three related posts, previous and next links.
- RSS feed at `/writing/feed.xml`.
- First posts should target searches you can win with real experience:
  shipping to the Solana Seeker dApp Store, offline-first React Native with
  Realm, React Native performance at 10M users, x402 pay-per-call APIs, how to
  win an ETHGlobal hackathon. The titles in the mockups are samples.

### Internal linking

- Home links to every top-level page and to six to eight project pages.
- Every project page links to: its hackathon or employer, two related
  projects, any article written about it, and back to `/work`.
- Every article links to at least one project page and its topic hub, and the
  project page links back.
- About links every employer and project name to its page.
- Use descriptive link text ("NearMe, a Solana Seeker dApp"), never "click here".
- Footer on every page: Work, About, Writing, Contact, llms.txt, RSS.
- Breadcrumbs on project pages and articles.

## 4. Photos I need from you

Send the largest originals you have. I will crop and compress. Ratios below are
the crop each slot uses; if a photo does not suit a crop, send it anyway.

### Must have

| # | Photo | Ratio | Min width | Used for |
|---|---|---|---|---|
| 1 | New portrait, head and shoulders, plain background | 4:5 | 1600px | Hero in every style, about page, author card |
| 2 | Wide portrait with empty space on the left | 16:9 | 2560px | Hero in Widescreen, share image |
| 3 | You with Vitalik Buterin | 3:2 | 2400px | Home and about |
| 4 | You with Anatoly Yakovenko (Toly) | 4:5 or 3:2 | 1600px | Home and about |
| 5 | You on stage, pitching or giving a demo | 4:5 and 16:9 | 1600px | Home, about |
| 6 | ETHGlobal Mumbai: Deski on the table, or the prize moment | 3:2 | 2000px | Home, `/work/deski` |
| 7 | ETHGlobal New Delhi: ZeroSurf demo or prize moment | 3:2 | 2000px | Home, `/work/zerosurf` |
| 8 | Fleek app screens, three or more | 9:19.5 | 1170px | Home, `/work/fleek` |
| 9 | Luna and Steal a Seeker screens, three each | 9:19.5 | 1170px | `/work/luna`, `/work/steal-a-seeker` |
| 10 | Spout Finance: a product shot or a dashboard you are allowed to show | 16:10 | 2000px | Home, `/work/spout-finance` |

For 3, 4 and any other photo with a well-known person, also send the event,
city and year for the caption.

### Nice to have

| # | Photo | Ratio | Used for |
|---|---|---|---|
| 11 | Other well-known people in the space, two or three | 3:2 or 1:1 | About page photo wall |
| 12 | Superhack and StarkHack: a photo of you or the team (I only have screenshots) | 3:2 | Project pages |
| 13 | A Seeker phone in your hand with NearMe open | 4:5 | Home, `/work/nearme` |
| 14 | Deski robot on its own, clean background | 1:1 | `/work/deski` |
| 15 | You working: desk, laptop, whiteboard | 16:9 | About, contact |
| 16 | The Jar team or office | 3:2 | `/work/jar` |
| 17 | Original app screenshots for Jar and Coupl (I have store listing screenshots) | 9:19.5 | Project pages |
| 18 | The ETHGlobal Bangkok team photo at full size (the current one is square) | 3:2 or 21:9 | Home in Widescreen |

### Already in the repo and used in the mockups

- `src/assets/images/newdp.png` (800px portrait, fine as a stand-in, too small for a hero)
- `src/assets/images/face.jpeg` (event portrait on an orange wall, 666px)
- `public/images/jardemo.png`, `coupldemo.png` (store listing screenshots)
- `public/images/nearme1.jpeg`, `nearme2.jpeg`
- `public/images/talkamore/6406.png`, `6407.png`, `6408.png`
- `public/images/achievements/ethbangkok.png`, `starkhack.png`, `superhack.png`
- Company logos: `jarapp.png`, `sendai.png`, `kraneapps.png`, `fleek.png`, `dxsale.png`, `logos/spout-mark.svg`

## 5. Things to confirm before we build

1. **Which story leads.** The resume says senior mobile engineer. The live site
   and `llms.txt` say fullstack and infrastructure. The mockups lead with mobile
   and crypto and mention infrastructure as the current role.
2. **Krane Apps and DxSale dates.** The resume has Krane Apps from Feb 2023 to
   Aug 2025. The live site ends Krane in Mar 2024 and lists DxSale Network as a
   separate job from Mar 2024 to Aug 2025. The mockups follow the resume and
   list DxSale as Krane client work.
3. **Numbers that are on the site but not the resume:** NearMe 20K+ downloads,
   10K+ merchants and 4.2 stars; Coupl 10,000+ users in two months; DxSale 500+
   token sales. The mockups use the NearMe and Coupl figures.
4. **Talkamore.** It is a featured project on the site but not on the resume.
   The mockups include it as your own product.
5. **Hackathon dates.** The resume has no year for Mumbai and New Delhi, and
   `llms.txt` dates ZK Credit Score to Dec 2023 while the resume says Bangkok 2024.
6. **Dark mode.** Each mockup is one theme by design. Say if you want the
   chosen style in both.

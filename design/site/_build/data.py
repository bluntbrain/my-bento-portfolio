"""Content for the Camera Roll mockups. Edit here, then run generate.py.

Everything on the pages comes from this file, so a new person, project or
post is one entry. Facts come from the resume and the live site only.
"""

SITE = "https://bluntbrain.com"
EMAIL = "ishan.lakhwani@gmail.com"
SOCIAL = {
    "Telegram": "https://t.me/bluntbrainsol",
    "GitHub": "https://github.com/bluntbrain",
    "X": "https://x.com/bluntbrain",
    "LinkedIn": "https://linkedin.com/in/ishanl",
}
TAGLINE = "Infrastructure and backend engineer"
BIO = "Infrastructure and backend engineer. AWS, Kubernetes, and the systems underneath the apps."

STATS = [("7 yrs", "production software"), ("10M+", "users at Jar"), ("45", "IntentKit PRs"), ("3", "apps on Seeker")]

# ---------------------------------------------------------------- people
# "In the room". One entry per person. Leave photo as None until the file
# lands; the block shows a labelled placeholder slot. Use None for any detail
# that is not confirmed yet and the page prints "To confirm".
P = "design/site/assets/photos/"
# Labelled placeholder slots that wait on a photo or detail from Ishan.
# False hides them on the built pages: the empty camera roll tiles, the Fleek
# "screenshots needed" tile, people in "In the room" with no photo yet, any
# "To confirm" row on a person card, and every "Photo needed" slot in a card,
# project page or article. The data stays below. Set True and run generate.py to
# bring all of them back at once.
SHOW_PLACEHOLDERS = False

ROLE = "Infra Lead and Staff Backend Engineer at SpoutFi, member of Superteam, previously SendAI"
PEOPLE = [
    dict(name="Anatoly Yakovenko", aka="Toly", known="Co-founder of Solana and CEO of Solana Labs",
         event="Solana Breakpoint", city=None, year="2026", date="November", photo=P + "toly.jpg",
         alt="Ishan Lakhwani with Anatoly Yakovenko at Solana Breakpoint, 2026",
         source="https://x.com/bluntbrain/status/2122456347396517924", slot="Photo needed: with Toly"),
    dict(name="Vitalik Buterin", aka=None, known="Co-founder of Ethereum",
         event="Devcon", city="Bangkok", year="2024", date="November", photo=P + "p6_vitalik.jpg",
         alt="Ishan Lakhwani with Vitalik Buterin at Devcon, Bangkok, 2024",
         source="https://x.com/bluntbrain/status/1857478409896751583", slot="Photo supplied: p6_vitalik.jpg. File not in the repo yet."),
    dict(name="Kyle", aka=None, known=None,
         event=None, city=None, year=None, date=None, photo=None, slot="Photo needed: with Kyle"),
    dict(name="Illia Polosukhin", aka=None, known="Co-founder of NEAR Protocol and co-author of the transformer paper",
         event=None, city=None, year=None, date=None, photo=None, slot="Photo needed: with Illia"),
]

# Camera roll photo cards. Credit lines are Ishan's wording: do not add names,
# roles or numbers. Each card keeps its source link.
PHOTOS = [
    dict(file=P + "p4_harkirat.jpg", credit="Harkirat Singh (@kirat_tw), 100xDevs. Dinner before OnlyDevs by Superteam India, October 2025.",
         alt="Ishan Lakhwani with Harkirat Singh at a dinner before OnlyDevs by Superteam India, 2025",
         source="https://x.com/bluntbrain/status/1974325986687918581"),
    dict(file=P + "p2_spout_marc.jpg", credit="Marc Ryan, founder of Spout, with the Spout team at Solana Breakpoint, November 2026.",
         alt="Ishan Lakhwani with Marc Ryan and the Spout team at Solana Breakpoint, 2026",
         source="https://x.com/spoutfi/status/2122337388995440866/photo/2"),
    dict(file=P + "p1_breakpoint_kemos.jpg", credit="With @KEMOS4BE at Solana Breakpoint, November 2026.",
         alt="Ishan Lakhwani with @KEMOS4BE at Solana Breakpoint, 2026",
         source="https://x.com/bluntbrain/status/2122357300669333800"),
    dict(file=P + "p3_2025_thread.jpg", credit="SendAI team, 2025 - with Yash (@yashhsm).",
         alt="Ishan Lakhwani with the SendAI team, including Yash (@yashhsm), 2025",
         source="https://x.com/bluntbrain/status/2006837371787161733"),
    dict(file=P + "dean_little.jpg", credit="Dean Little (@deanmlittle), Solana Summit, Da Nang, September 2025.",
         alt="Ishan Lakhwani with Dean Little at Solana Summit, Da Nang, 2025",
         source="https://x.com/bluntbrain/status/1967094981577109817"),
]

# ---------------------------------------------------------------- career
JOBS = [
    dict(co="SpoutFi", role="Infra Lead and Staff Backend Engineer", when="Apr 2026 to now", short="2026 – now", logo="public/images/spoutfi.png", logo_pad=True, slug="spout-finance",
         line="Infra Lead and Staff Backend Engineer.", line_full="Terraform, AWS, Kubernetes.",
         points=["Lead production infrastructure for a Solana lending protocol.", "Terraform, AWS, Kubernetes and CI/CD.", "Remote contract role."]),
    dict(co="SendAI", role="Senior Software Engineer", when="Sep 2025 to Mar 2026", short="2025 – 26", logo="public/images/sendai.png", slug=None,
         milestone=dict(file=P + "p5_dean.jpg", text="Joined SendAI as senior software engineer, September 2025.", alt="SendAI logo, from the post announcing the move to SendAI, 2025",
                        source="https://x.com/bluntbrain/status/1967094981577109817"),
         line="Senior Software Engineer. Solana and AI.",
         points=["Built consumer mobile apps combining Solana and AI.", "Covered the app, the backend and the blockchain integrations."]),
    dict(co="Krane Apps", role="Co-founder and Engineer", when="Feb 2023 to Aug 2025", short="2023 – 25", logo="public/images/kraneapps.png", slug="coupl",
         line="Co-founder, team of 10.",
         points=["Led a team of 10 building mobile, web and backend products for early-stage web3 and fintech startups.",
                 "Coupl: led the React Native app from inception to launch.",
                 "WizCommerce: built offline support with Realm, improving usability by 30% on poor connections.",
                 "Rigi: built webinar features with the Zoom API.",
                 "Glitter Finance: multi-axis token charts that raised session time by 70%."]),
    dict(co="Jar", role="Team Lead, Mobile (React Native)", when="Feb 2022 to Feb 2023", short="2022 – 23", logo="public/images/jarapp.png", slug="jar",
         line="Team Lead, Mobile. 10M+ users.",
         points=["Led a team of 8 on a consumer savings app with 10M+ users, live on iOS and Android.", "Improved app performance by 60%.",
                 "Ran 100+ code reviews and mentored 7+ engineers.", "Employee of the Month."]),
    dict(co="Fleek", role="Software Engineer", when="Jan 2020 to Feb 2022", short="2020 – 22", logo="public/images/fleek.png", slug="fleek",
         line="Software Engineer. 100K downloads.",
         points=["Built the flagship React Native app from scratch, UI and Redux state.", "It reached 100K downloads within months of launch.", "Also built a PWA."]),
]
EARLIER = "System Engineer at Infosys, and internships at Perpule and Snaxsmart."
EDUCATION = "B.Tech, Electronics and Communication, Nirma University, 2016 to 2020."

STACK = [
    ("Infrastructure", ["Terraform", "AWS", "Kubernetes", "Docker", "Fargate", "RDS", "GitHub Actions", "CI/CD", "Environments and releases"]),
    ("Backend and languages", ["Go", "Rust", "TypeScript", "Node.js", "Nest.js", "Python", "JavaScript", "React", "Next.js"]),
    ("Blockchain", ["Solana", "Anchor", "Wallet and dApp integrations", "Ethereum and EVM", "Ethers.js", "Web3.js", "Solidity"]),
    ("Mobile", ["React Native", "Android (Java)", "iOS (Swift)", "Redux", "CodePush", "Realm", "Mapbox", "Jest", "Offline-first design"]),
]

# ---------------------------------------------------------------- projects
# thumb: ("img", path, w, h, alt) | ("phones", [(path, w, h, alt)...], light) | ("big", text) | ("ph", label)
# media: ("phones", [...], light) | ("wide", (path, w, h, alt, caption)) | ("video", path, caption) | ("ph", label, ratio)
I = "public/images/"
S = "design/site/assets/store/"
E = "design/site/assets/ethglobal/"
PROJECTS = [
    dict(slug="jar", name="Jar", cats=["apps"], meta="Team lead · 2022 to 2023", badge="10M+ users",
         line="Savings app with 10M+ users. Led mobile, team of 8, 60% faster.",
         lede="A consumer savings app with more than 10 million users, live on iOS and Android. I led its mobile team for a year.",
         facts=[("Role", "Team Lead, Mobile"), ("When", "Feb 2022 to Feb 2023"), ("Stack", "React Native, Redux, CI/CD"), ("Platforms", "iOS and Android")],
         stats=[("10M+", "users on the app"), ("60%", "faster after the performance work"), ("8", "engineers on the team"), ("100+", "code reviews")],
         what=["Jar lets people save small amounts into digital gold from their phone."],
         did=["Led a team of 8 React Native engineers.", "Improved app performance by 60%.", "Ran 100+ code reviews and mentored 7+ engineers.", "Set up CI/CD for the mobile releases.", "Named Employee of the Month."],
         src="Google Play listing",
         thumb=("img", I + "jardemo.webp", 2244, 1370, "Jar on Google Play"),
         media=[("slots", ["Home screen · 9:19.5", "Savings flow · 9:19.5", "Gold balance · 9:19.5"])],
         links=[("Google Play", "https://play.google.com/store/apps/details?id=com.jar.app")],
         need=["App screenshots, three or more (9:19.5). The Google Play listing image is only used on cards for now.", "A photo of the Jar team or office (3:2).", "One or two lines on what the performance work was."],
         related=["fleek", "coupl", "nearme"], schema="app", os="iOS, Android", appcat="FinanceApplication"),
    dict(slug="fleek", name="Fleek", cats=["apps"], meta="Software engineer · 2020 to 2022", badge="100K downloads",
         line="Flagship React Native app, built from scratch to 100K downloads.",
         lede="I built Fleek's flagship React Native app from the first commit. It reached 100K downloads within months of launch.",
         facts=[("Role", "Software Engineer"), ("When", "Jan 2020 to Feb 2022"), ("Stack", "React Native, Redux, React"), ("Also", "A PWA")],
         stats=[("100K", "downloads within months"), ("45%", "smaller bundle through code splitting")],
         what=["Fleek was my first full-time product. I owned the app's UI and its Redux state from an empty repository to the store."],
         did=["Built the flagship React Native app from scratch.", "Built the UI and the Redux state layer.", "Built a PWA in React.", "Cut bundle size by 45% through code splitting."],
         thumb=("ph", "Fleek screens needed"), media=[("ph", "Fleek app screens · three or more · 9:19.5 each", "16/9")], links=[],
         need=["App screenshots, three or more (9:19.5).", "One line on what Fleek does, in your words.", "Store link if the app is still listed."],
         related=["jar", "coupl", "react-messenger-library"], schema="app", os="iOS, Android"),
    dict(slug="coupl", name="Coupl", cats=["apps"], meta="Krane Apps · 2023", badge="10,000+ users",
         line="A neobank for couples. Inception to launch, 10,000+ users in two months.",
         lede="A neobank built for couples in India. I led the React Native app from inception to launch.",
         facts=[("Role", "Lead mobile engineer, via Krane Apps"), ("When", "2023"), ("Stack", "React Native"), ("Platforms", "Android")],
         stats=[("10,000+", "users in the first two months")],
         what=["Coupl gives two people a joint account they can open in a minute, with a shared card and rewards for spending together."],
         did=["Led the React Native app end to end, from the first screen to the store release.", "Built it at Krane Apps, the studio I co-founded."],
         src="Google Play listing",
         thumb=("img", I + "coupldemo.webp", 2508, 1382, "Coupl on Google Play"),
         media=[("slots", ["Joint account · 9:19.5", "Shared card · 9:19.5", "Rewards · 9:19.5"]),
                ("video", "public/videos/couple_demo.mp4", "A walk through the app.")],
         links=[("Google Play", "https://play.google.com/store/apps/details?id=com.couplapp")],
         need=["Original app screenshots (9:19.5).", "A poster frame for the demo video."],
         related=["jar", "fleek", "talkamore"], schema="app", os="Android", appcat="FinanceApplication"),
    dict(slug="nearme", name="NearMe", cats=["apps"], meta="Solana Seeker · 2025", badge="4.3 stars · 2,287 reviews",
         line="A map of merchants that take SOL. Built in two days.",
         lede="Google Maps for Solana. Find merchants near you that take crypto and pay them from your phone. I built and published it in two days.",
         facts=[("Role", "Built and published it"), ("Store rating", "4.3 from 2,287 reviews"), ("Version", "1.0.2, updated Aug 2025"), ("Stack", "React Native, Mobile Wallet Adapter, Firebase"), ("Status", "Live on the Solana dApp Store")],
         stats=[("4.3", "stars on the Solana dApp Store"), ("2,287", "store reviews"), ("7,000+", "merchants live at launch"), ("2 days", "from idea to store")],
         what=["NearMe shows Solana-friendly businesses around you on a map and lets you pay them in SOL or USDC from a mobile wallet.",
               "Merchants sign up with a Google Maps link, and payers get referral rewards."],
         did=["Built and published the app on the Solana Seeker dApp Store in two days.", "Launched with 7,000+ merchants on the map.", "Wired up payments in SOL and USDC through Mobile Wallet Adapter, with live exchange rates."],
         icon=S + "nearme/icon.png", src="Solana dApp Store listing, 2025",
         thumb=("phones", [(S + "nearme/shot-2.jpg", 720, 1280, "NearMe map of merchants"), (S + "nearme/shot-4.jpg", 720, 1280, "NearMe rewards screen")], False),
         media=[("phones", [(S + "nearme/shot-1.jpg", 720, 1280, "NearMe welcome screen"), (S + "nearme/shot-2.jpg", 720, 1280, "NearMe map with a merchant selected"),
                            (S + "nearme/shot-3.jpg", 720, 1280, "NearMe map of merchants"), (S + "nearme/shot-4.jpg", 720, 1280, "NearMe network rewards"),
                            (S + "nearme/shot-5.jpg", 720, 1280, "NearMe merchant sign-up")], False)],
         links=[("Store listing on Seeker Tracker", "https://seekertracker.com/dapps/com.bluntbrain.NearMe")],
         need=["A download count with a source. The store listing does not show one, so the old 20K+ downloads and 10K+ merchants figures are off the page for now.",
               "A photo of a Seeker phone in your hand with NearMe open (4:5)."],
         related=["luna", "steal-a-seeker", "helius-odometer"], schema="app", os="Android (Solana Seeker)", appcat="FinanceApplication", rating=("4.3", "2287")),
    dict(slug="luna", name="Luna AI", cats=["apps"], meta="Solana Seeker · 2026", badge="Live",
         line="An AI companion with voice, a video avatar and SOL payments.",
         lede="An AI companion app on the Solana dApp Store. You talk to Luna by voice or text and pay for sessions in SOL.",
         facts=[("Store rating", "3.4 from 185 reviews"), ("Version", "1.0.2, updated Jan 2026"), ("Listed by", "Ritik Lakhwani, Krane Apps"), ("Status", "Live on the Solana dApp Store")],
         stats=[], what=["Luna AI is a chat companion with text-to-speech, a video avatar that responds to your messages, and paid conversation sessions in SOL. The store lists it as 18+."],
         did=["Built and published the app on the Solana Seeker dApp Store."],
         icon=S + "luna/icon.png", src="Solana dApp Store listing, 2026",
         thumb=("img", S + "luna/graphic.jpg", 1200, 600, "Luna AI store banner"),
         media=[("phones", [(S + "luna/shot-1.jpg", 720, 1606, "Luna AI unlock screen"), (S + "luna/shot-2.jpg", 720, 1606, "Luna AI session price in SOL"),
                            (S + "luna/shot-3.jpg", 720, 1560, "Luna AI chat with the avatar")], False)],
         links=[("Store listing on Seeker Tracker", "https://seekertracker.com/dapps/com.lunaai.app")],
         need=["Your role, in a line. The store lists Ritik Lakhwani as the publisher.", "The stack.", "A download count with a source. The listing does not show one.",
               "Say if you would rather not show the 3.4 rating."],
         related=["nearme", "steal-a-seeker", "talkamore"], schema="app", os="Android (Solana Seeker)", rating=("3.4", "185")),
    dict(slug="steal-a-seeker", name="Steal a Seeker", cats=["apps"], meta="Solana Seeker · 2026", badge="Live",
         line="A stealth game: sneak past guards, take the phone, escape.",
         lede="A tap-to-move stealth game for the Seeker phone. Find a path through the guards, grab the phone and reach the exit.",
         facts=[("Store rating", "3.8 from 5 reviews"), ("Version", "1.1.8, updated Oct 2026"), ("Payments", "SOL or SKR via Mobile Wallet Adapter"), ("Status", "Live on the Solana dApp Store, early access")],
         stats=[], what=["The game starts with 12 free missions across warehouses, rooftops and powerworks. Each week adds three shared missions with a ranked score.",
                         "An optional Game Pass and credits are bought in SOL or SKR from an Android wallet."],
         did=["Built and published the game on the Solana Seeker dApp Store."],
         icon=S + "steal-a-seeker/icon.png", src="Solana dApp Store listing, 2026",
         thumb=("img", S + "steal-a-seeker/graphic.jpg", 1200, 1200, "Steal a Seeker store art"),
         media=[("phones", [(S + "steal-a-seeker/shot-1.jpg", 360, 640, "Steal a Seeker district map"), (S + "steal-a-seeker/shot-2.jpg", 360, 640, "Steal a Seeker mission in play"),
                            (S + "steal-a-seeker/shot-3.jpg", 360, 640, "Steal a Seeker hideout outfits"), (S + "steal-a-seeker/shot-4.jpg", 360, 640, "Steal a Seeker phone collection")], False)],
         links=[("Store listing on Seeker Tracker", "https://seekertracker.com/dapps/com.bluntbrain.stealaseeker")],
         need=["The stack.", "A download count with a source. The listing does not show one.", "Larger screenshots if you have them. The store ones are 360px wide."],
         related=["nearme", "luna", "chain-monsters"], schema="app", os="Android (Solana Seeker)", appcat="GameApplication", rating=("3.8", "5")),
    dict(slug="talkamore", name="Talkamore", cats=["apps"], meta="Own product", badge="Live",
         line="An AI journal with memory.",
         lede="A wiki about your life that writes itself. You talk about your day and Talkamore turns it into a journal that remembers.",
         facts=[("Role", "Founder and engineer"), ("Stack", "React Native, MCP server with OAuth"), ("Status", "Live at talkamore.com")],
         stats=[], what=["Talkamore is an AI journaling app with memory. It also runs as a remote MCP server with OAuth, so other AI assistants can connect to the same memory."],
         did=["Built the mobile app.", "Built the server, including the remote MCP server with OAuth.", "Built the release pipeline."],
         src="Talkamore app screenshots",
         thumb=("phones", [(I + "talkamore/6406.webp", 1170, 2532, "Talkamore home"), (I + "talkamore/6408.webp", 1170, 2532, "Talkamore collection")], True),
         media=[("phones", [(I + "talkamore/6406.webp", 1170, 2532, "Talkamore home screen"), (I + "talkamore/6407.webp", 1170, 2532, "Talkamore chat"), (I + "talkamore/6408.webp", 1170, 2532, "Talkamore journal collection")], True)],
         links=[("talkamore.com", "https://talkamore.com")], need=["When it launched, and any numbers you want to share."],
         related=["nearme", "coupl", "intentkit"], schema="app", os="iOS", appcat="LifestyleApplication"),
    dict(slug="spout-finance", name="SpoutFi", cats=["infra"], meta="Infra Lead and Staff Backend Engineer · 2026 to now", badge="Now",
         line="Production infrastructure for a Solana lending protocol.",
         lede="I lead production infrastructure for a Solana lending protocol. The protocol handles real money, so the infrastructure has to hold.",
         facts=[("Role", "Infra Lead and Staff Backend Engineer"), ("When", "Apr 2026 to now"), ("Stack", "Terraform, AWS, Kubernetes, CI/CD"), ("Terms", "Remote contract")],
         stats=[], what=["SpoutFi is a lending protocol on Solana built around tokenised real-world assets."],
         did=["Own the cloud setup: Terraform, AWS, Fargate, RDS and Kubernetes.", "Run CI/CD, environments and release pipelines for the engineering team."],
         thumb=("ph", "Spout image needed"), media=[("ph", "SpoutFi product shot or a dashboard you can show · 16:10", "16/10")], links=[],
         need=["A product shot or dashboard you are allowed to show (16:10).", "One or two results with numbers: deploy time, uptime, cost."],
         related=["helius-odometer", "intentkit", "nearme"], schema="work"),
    dict(slug="repo-rewards", name="Repo Rewards", cats=["hack"], meta="ETHGlobal Superhack 2024", badge="$10,000",
         line="Rewards for open source work on GitHub, paid on-chain.",
         lede="A platform that rewards open source developers for their contributions on GitHub. It won five sponsor prizes at ETHGlobal Superhack 2024.",
         facts=[("Event", "ETHGlobal Superhack 2024"), ("Result", "Five sponsor prizes, including 1st place from Optimism"), ("Prize", "$10,000"), ("Chain", "Base")],
         stats=[("$10,000", "in prizes"), ("5", "sponsor prizes"), ("1st", "Optimism: Vote!")],
         prizes=[("Optimism", "Vote!", "1st place"), ("Ethereum Attestation Service", "Best Attestation Developer Tool", "2nd place"), ("Worldcoin", "Best Use of World ID", "2nd Prize"),
                 ("Base", "Best apps built for social on Base", None), ("Blockscout", "Use Blockscout Block Explorer!", "Prize Pool")],
         cover=(E + "repo-rewards.png", "Repo Rewards logo, project cover from ETHGlobal Superhack 2024", True),
         showcase="https://ethglobal.com/showcase/repo-rewards-su0bh",
         what=["Organisations fund rewards on their repositories and contributors get paid for their work, across more than one chain."],
         did=["Built it during the hackathon."], src="ETHGlobal Superhack, 2024",
         thumb=("img", I + "achievements/superhack.webp", 1505, 694, "Repo Rewards dashboard"),
         media=[("wide", (I + "achievements/superhack.webp", 1505, 694, "Repo Rewards dashboard showing funded repositories", "The Repo Rewards dashboard, from my own files."))],
         links=[("ETHGlobal showcase", "https://ethglobal.com/showcase/repo-rewards-su0bh")], need=["Repo and demo links.", "Who you built it with."],
         related=["chain-monsters", "zk-credit-score", "intentkit"], schema="hack",
         award="ETHGlobal Superhack 2024: Optimism, Vote!, 1st place; EAS, Best Attestation Developer Tool, 2nd place; Worldcoin, Best Use of World ID, 2nd Prize; Base, Best apps built for social on Base; Blockscout prize pool"),
    dict(slug="chain-monsters", name="Chain Monsters", cats=["hack"], meta="ETHGlobal StarkHack 2024", badge="$4,000",
         line="A turn-based monster battle game on-chain.",
         lede="A turn-based RPG on StarkNet where two players battle monsters on a 5x8 grid. StarkHack finalist, with Cartridge's Starkware General Dojo Prize.",
         facts=[("Event", "ETHGlobal StarkHack 2024"), ("Result", "StarkHack Finalist, plus Cartridge's Starkware General Dojo Prize"), ("Prize", "$4,000"), ("Stack", "Cairo, StarkNet")],
         stats=[("$4,000", "in prizes"), ("Finalist", "StarkHack")],
         prizes=[("ETHGlobal", "StarkHack Finalist", None), ("Cartridge", "Starkware General Dojo Prize!", None)],
         cover=(E + "chain-monsters.png", "Chain Monsters logo, project cover from ETHGlobal StarkHack 2024", True),
         showcase="https://ethglobal.com/showcase/chain-monsters-o26dw",
         what=["Each player picks a team of monsters, moves them on a 5x8 grid and attacks to build mana and cut the other side's health. The last monster standing wins."],
         did=["Built it during the hackathon with a team."], src="ETHGlobal StarkHack, 2024",
         thumb=("img", I + "achievements/starkhack.webp", 1905, 1064, "Chain Monsters at the StarkHack finale"),
         media=[("wide", (I + "achievements/starkhack.webp", 1905, 1064, "Chain Monsters being presented at the StarkHack 2024 finale", "Event photo: presenting at the StarkHack finale."))],
         links=[("ETHGlobal showcase", "https://ethglobal.com/showcase/chain-monsters-o26dw")], need=["Repo and demo links."],
         related=["repo-rewards", "deski", "steal-a-seeker"], schema="hack", award="ETHGlobal StarkHack 2024: StarkHack Finalist; Cartridge, Starkware General Dojo Prize"),
    dict(slug="deski", name="Deski", cats=["hack"], meta="ETHGlobal Mumbai", badge="$2,500",
         line="A Tamagotchi-style desk robot that keeps you focused, with your stake on the line.",
         lede="A small desk robot that holds you to your focus time with your own stake on the line. It won 1st place from Hedera at ETHGlobal Mumbai.",
         facts=[("Event", "ETHGlobal Mumbai"), ("Result", "Hedera: Tokenize Anything with Hedera Studios, 1st place"), ("Prize", "$2,500"), ("Stack", "ESP32, 0G, Hedera, ENS")],
         stats=[("$2,500", "prize"), ("1st", "Hedera: Tokenize Anything")],
         prizes=[("Hedera", "Tokenize Anything with Hedera Studios", "1st place")],
         cover=(E + "deski.jpg", "The Deski hardware with its face on screen, project cover from ETHGlobal Mumbai", False),
         showcase="https://ethglobal.com/showcase/deski-fc8z7",
         what=["You hold a button and talk to Deski, and its face changes with its mood. Start a focus session and it locks up a small stake.",
               "Every 10 seconds it takes a photo and checks whether you are still working. Lose focus once and it warns you. Lose it twice and it slashes the stake."],
         did=["Built it during the hackathon."],
         thumb=("ph", "Deski photo needed"), media=[("ph", "Deski on the table at ETHGlobal Mumbai · 3:2", "3/2"), ("ph", "Deski on its own, clean background · 1:1", "1/1")],
         links=[("ETHGlobal showcase", "https://ethglobal.com/showcase/deski-fc8z7"), ("Live demo", "https://deski.bluntbrain.com/"), ("Source code", "https://github.com/bluntbrain/deski-eth-mumbai")],
         need=["A photo of Deski at the event (3:2) and one on a clean background (1:1).", "The year."],
         related=["zerosurf", "repo-rewards", "chain-monsters"], schema="hack", award="ETHGlobal Mumbai: Hedera, Tokenize Anything with Hedera Studios, 1st place"),
    dict(slug="zk-credit-score", name="ZK Credit Score", cats=["hack"], meta="ETHGlobal Bangkok 2024", badge="$2,000",
         line="Prove you are creditworthy without showing your balances.",
         lede="A credit score built on zero-knowledge proofs: you prove you are creditworthy without revealing your balances. It won two sponsor prizes at ETHGlobal Bangkok.",
         facts=[("Event", "ETHGlobal Bangkok 2024"), ("Result", "Blockscout Explorer Big Pool Prize, plus a vlayer Labs prize"), ("Prize", "$2,000"), ("Stack", "ZK proofs, EVM")],
         stats=[("$2,000", "in prizes"), ("300–850", "score range")],
         prizes=[("Blockscout", "Blockscout Explorer Big Pool Prize", "Prize Pool"), ("vlayer Labs", "Best use of Time Travel OR Teleport", None)],
         cover=(E + "zk-credit-score.png", "ZK Credit Score title card, project cover from ETHGlobal Bangkok 2024", True),
         showcase="https://ethglobal.com/showcase/zk-credit-score-pa7r4",
         what=["It checks a wallet's token holdings across several chains with a zero-knowledge proof, then turns that and its on-chain activity into a score from 300 to 850.",
               "A lender can check the proof without ever seeing the balances behind it."], did=["Built it during the hackathon with a team."], src="ETHGlobal Bangkok, 2024",
         thumb=("img", I + "achievements/ethbangkok.webp", 2048, 2048, "The team at ETHGlobal Bangkok"),
         media=[("wide", (I + "achievements/ethbangkok.webp", 2048, 2048, "Ishan with two teammates on the hacking floor at ETHGlobal Bangkok", "Event photo: on the hacking floor in Bangkok."))],
         links=[("ETHGlobal showcase", "https://ethglobal.com/showcase/zk-credit-score-pa7r4"), ("Source code", "https://github.com/ritiklakhwani/zk-credit-score-eth-global-bangkok")],
         need=["The team photo at full size (3:2).", "A demo link, if there is one."],
         related=["zerosurf", "repo-rewards", "deski"], schema="hack", award="ETHGlobal Bangkok 2024: Blockscout Explorer Big Pool Prize; vlayer Labs, Best use of Time Travel OR Teleport"),
    dict(slug="zerosurf", name="ZeroSurf", cats=["hack", "apps"], meta="ETHGlobal New Delhi", badge="$1,500",
         line="A privacy browser with on-device ZK age proofs.",
         lede="A privacy-first mobile browser that proves your age on the device with zero-knowledge proofs. 3rd place from the Ethereum Foundation at ETHGlobal New Delhi.",
         facts=[("Event", "ETHGlobal New Delhi"), ("Result", "Ethereum Foundation: Best Applications on General Privacy, 3rd place"), ("Prize", "$1,500"), ("Stack", "React Native, Expo, Mopro, Anon Aadhaar")],
         stats=[("$1,500", "prize"), ("3rd", "Ethereum Foundation: General Privacy")],
         prizes=[("Ethereum Foundation", "Best Applications on General Privacy", "3rd place")],
         cover=(E + "zerosurf.png", "ZeroSurf logo, project cover from ETHGlobal New Delhi", True),
         showcase="https://ethglobal.com/showcase/zerosurf-9988k",
         what=["You scan your Aadhaar QR code once and the app builds a zero-knowledge proof on the phone. A site that needs your age gets proof you are over 18. It does not get your ID or your date of birth.",
               "An npm package gives any website a verify button that deep-links into the app."], did=["Built it during the hackathon."],
         thumb=("ph", "ZeroSurf photo needed"), media=[("ph", "ZeroSurf demo or prize moment at ETHGlobal New Delhi · 3:2", "3/2")],
         links=[("ETHGlobal showcase", "https://ethglobal.com/showcase/zerosurf-9988k"), ("Source code", "https://github.com/Krane-Apps/zerosurf-anon-aadhaar"), ("npm package", "https://www.npmjs.com/package/zerosurf-age-verify-button")],
         need=["A photo from the event (3:2).", "App screens (portrait).", "The year."],
         related=["zk-credit-score", "deski", "nearme"], schema="hack", award="ETHGlobal New Delhi: Ethereum Foundation, Best Applications on General Privacy, 3rd place"),
    dict(slug="intentkit", name="IntentKit", cats=["oss"], meta="Open source", badge="45 PRs",
         line="45 merged pull requests. Top outside contributor.",
         lede="IntentKit is an AI agent framework with 6.5K stars. I am its top outside contributor, with 45 merged pull requests.",
         facts=[("Role", "Outside contributor"), ("Stack", "Python, LangChain"), ("Repo", "crestalnetwork/intentkit")],
         stats=[("45", "pull requests merged"), ("6.5K", "stars on the repo"), ("#1", "outside contributor")],
         what=["Most of my work was agent tools: the skills an agent can call."],
         did=["#760: a casino skill for card games.", "#655: autonomous task generation.", "#543: token skills for DeFi and NFTs.", "45+ agent tools in total."],
         thumb=("big", "45"), media=[],
         links=[("My pull requests", "https://github.com/crestalnetwork/intentkit/pulls?q=is%3Apr+author%3Abluntbrain"), ("The repo", "https://github.com/crestalnetwork/intentkit")],
         need=["A screenshot of the contributors page or your PR list (16:10)."],
         related=["helius-odometer", "repo-rewards", "react-messenger-library"], schema="code", lang="Python", repo="https://github.com/crestalnetwork/intentkit"),
    dict(slug="helius-odometer", name="Helius Odometer", cats=["oss", "infra"], meta="Open source", badge="75 tests",
         line="A pay-per-call Solana RPC gateway.",
         lede="A Solana RPC gateway you pay for by the call. It uses x402 and keeps a prepaid USDC ledger for each caller.",
         facts=[("Role", "Author"), ("Stack", "TypeScript, x402"), ("Tests", "75 unit and integration tests")],
         stats=[("75", "unit and integration tests")],
         what=["Callers prepay in USDC and each RPC call is charged against that balance."],
         did=["Built the gateway and the prepaid ledger.", "Covered it with 75 unit and integration tests."],
         thumb=("big", "x402"), media=[], links=[], need=["The repo link.", "A diagram or terminal screenshot (16:10)."],
         related=["spout-finance", "intentkit", "nearme"], schema="code", lang="TypeScript", repo=None),
    dict(slug="react-messenger-library", name="React Messenger Library", cats=["oss", "apps"], meta="Open source", badge="SDK",
         line="Real-time chat on a map, as a drop-in React Native SDK.",
         lede="Location-based real-time chat on a map, built as an SDK that drops into any React Native app.",
         facts=[("Role", "Author"), ("Stack", "React Native, Mapbox"), ("Type", "SDK")],
         stats=[], what=["You see other people as markers on a map and start a conversation by tapping one."], did=["Built the map, the chat and the SDK wrapper."],
         thumb=("ph", "Poster frame needed"), media=[("video", "public/videos/locationdemo.mp4", "The demo app.")],
         links=[("Source on GitHub", "https://github.com/bluntbrain/react-native-messenger-library")], need=["A poster frame for the demo video (9:16)."],
         related=["fleek", "intentkit", "nearme"], schema="code", lang="TypeScript", repo="https://github.com/bluntbrain/react-native-messenger-library"),
]

# smaller things that get a row on /work but no page of their own
REPOS = [
    ("Swipeable News Headlines", "Swipe to pin or delete, pull to refresh, offline headlines.", "https://github.com/bluntbrain/swipeable-news-app"),
    ("Solscan for React Native", "Explore any Solana wallet from a phone.", "https://github.com/bluntbrain/solscan-react-native"),
    ("Phantom perps interface", "The Phantom perpetuals screen rebuilt in React Native.", "https://github.com/bluntbrain/phantom-app-perps-clone"),
    ("SuiSage", "An AI portfolio assistant for Sui, with voice.", "https://github.com/bluntbrain/SuiSage-AI-Powered-Web3-Portfolio-Assistant"),
    ("solana-programs", "Vaults, escrow, an AMM and staking, in Anchor and in Pinocchio.", "https://github.com/bluntbrain/solana-projects"),
    ("solana-lending-protocol", "Deposit, borrow and liquidate, in Rust.", "https://github.com/bluntbrain/solana-lending-protocol"),
    ("stable-coin-foundry", "A collateralised stablecoin with Chainlink oracles.", "https://github.com/bluntbrain/stable-coin-foundry"),
    ("invariant-testing-foundry", "Stateful fuzzing and invariant tests for Solidity.", "https://github.com/bluntbrain/invariant-testing-foundry"),
    ("rag-supabase-ts", "Retrieval-augmented generation on Supabase vectors.", "https://github.com/bluntbrain/rag-supabase-ts"),
    ("AI component builder", "Describe a React component, get working code.", "https://github.com/bluntbrain/ai-component-builder-react-js"),
]
CLIENTS = [
    ("WizCommerce", "Offline support with Realm in their React Native app. Usability up 30% on poor connections."),
    ("Rigi", "Webinar features in the app with the Zoom API."),
    ("Glitter Finance", "Multi-axis token charts that raised session time by 70%."),
    ("DxSale", "Frontend for a DeFi launchpad in Next.js."),
]

# hackathons, in the order the resume lists them
HACKS = ["deski", "zerosurf", "repo-rewards", "zk-credit-score", "chain-monsters"]

# ---------------------------------------------------------------- writing
W = "design/site/assets/writing/"  # post covers, 1600x900, named by slug; also the share image
# Titles, slugs and descriptions approved by Ishan. The bodies are plain HTML files in
# _build/bodies/, one per slug. Every post carries the same provisional date for now.
POSTS = [
    dict(slug="solana-rpc-cost-design-problem", cover=W + "solana-rpc-cost-design-problem.png", title="Why your Solana RPC bill is a design problem", topic="Infrastructure", cls="infra",
         sum="A pay-per-call Solana RPC gateway showed me that most RPC cost is a read-pattern problem, not a pricing one. What I changed and what it saved.", project="helius-odometer", date="2026-12-10"),
    dict(slug="ship-a-seeker-dapp-in-two-days", cover=W + "ship-a-seeker-dapp-in-two-days.png", title="How I shipped a Solana Seeker dApp in two days", topic="Solana", cls="sol",
         sum="What actually fits into 48 hours of a Solana Seeker dApp build, what eats the time, and the parts I would skip next time.", project="nearme", date="2026-12-10"),
    dict(slug="open-source-contributor", cover=W + "open-source-contributor.png", title="How to become a top contributor to someone else's repo", topic="Open source", cls="oss",
         sum="How 45 merged pull requests made me the top outside contributor to a 6.5k-star agent framework, and the pattern behind them.", project="intentkit", date="2026-12-10"),
    dict(slug="read-a-solana-wallet", cover=W + "read-a-solana-wallet.png", title="How to read a Solana wallet before you buy", topic="Solana", cls="sol",
         sum="Holder concentration, pool age and liquidity tell you more than a price chart. How to read a Solana wallet in about a minute.", project=None, date="2026-12-10"),
    dict(slug="react-native-at-scale", cover=W + "react-native-at-scale.png", title="What 10M users changed in our React Native app", topic="React Native", cls="rn",
         sum="The decisions that actually changed when our React Native app passed 10 million users, and the ones that did not matter at all.", project="jar", date="2026-12-10"),
    dict(slug="verifiable-ethereum-state-on-another-chain", cover=W + "verifiable-ethereum-state-on-another-chain.png", title="Verifying Ethereum state on a chain that is not Ethereum", topic="Infrastructure", cls="infra",
         sum="A light client that verifies Ethereum account, storage and log proofs on Logos LEZ, and what the gas actually looks like when you run it.", project=None, date="2026-12-10"),
    dict(slug="pay-per-call-rpc-for-ai-agents", cover=W + "pay-per-call-rpc-for-ai-agents.png", title="What if an AI agent paid for its own RPC calls", topic="Infrastructure", cls="infra",
         sum="An agent tops up once in USDC, then pays per RPC call from a ledger. What it takes to bill something you cannot send an invoice to.", project="helius-odometer", date="2026-12-10"),
    dict(slug="desk-robot-that-stakes-attention", cover=W + "desk-robot-that-stakes-attention.png", title="A desk robot that charges you for getting distracted", topic="Open source", cls="oss",
         sum="An ESP32-S3 robot that stakes money on your focus, warns you before it takes it, and refuses to guess when its model is offline.", project="deski", date="2026-12-10"),
    dict(slug="ai-memory-with-receipts", cover=W + "ai-memory-with-receipts.png", title="Giving an AI a memory it cannot lie about", topic="Open source", cls="oss",
         sum="An MCP server that keeps a personal wiki for an AI to read, where every claim carries a dated receipt and nothing gets silently deleted.", project=None, date="2026-12-10"),
    dict(slug="rag-that-knows-when-not-to-answer", cover=W + "rag-that-knows-when-not-to-answer.png", title="The hard part of RAG is knowing when not to answer", topic="Open source", cls="oss",
         sum="A support agent that routes between vector search, live web search and a direct answer, and why the routing decision matters more than the embeddings.", project=None, date="2026-12-10"),
]

# ---------------------------------------------------------------- order
# INFRA_FIRST: the current infrastructure work leads the work grid and the
# home camera roll. Stable sort, so every other project keeps its order.
for _p in PROJECTS:
    if _p["slug"] in ("intentkit", "helius-odometer") and "infra" not in _p["cats"]:
        _p["cats"].append("infra")
PROJECTS.sort(key=lambda _p: 0 if _p["slug"] == "spout-finance" else 1)

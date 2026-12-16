"""Generates jeremye.dev pages matching the original Squarespace layout."""
import os, time
VER = time.strftime("%Y%m%d%H%M")

OUT = "/home/claude/jeremye-site"
BUTTONDOWN = "YOUR-BUTTONDOWN-USERNAME"

ICONS = {
    "twitch": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.3 2 3 5.4v14h4.8V22h2.7l2.6-2.6H17l5-5V2H4.3Zm15.9 11.5-3 3h-4.8l-2.6 2.6v-2.6H5.8V3.8h14.4v9.7ZM17.2 7.2h-1.8v5.2h1.8V7.2Zm-4.8 0h-1.8v5.2h1.8V7.2Z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8ZM9.6 15.6V8.4l6.3 3.6-6.3 3.6Z"/></svg>',
    "link": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.995C2.566.944 1.561 1.266.902 1.565.139 1.908 0 3.08 0 3.768c0 .69.378 5.65.624 6.479.815 2.736 3.713 3.66 6.383 3.364.136-.02.275-.039.415-.056-.138.022-.276.04-.415.056-3.912.58-7.387 2.005-2.83 7.078 5.013 5.19 6.87-1.113 7.823-4.308.953 3.195 2.05 9.271 7.733 4.308 4.267-4.308 1.172-6.498-2.74-7.078a8.741 8.741 0 0 1-.415-.056c.14.017.279.036.415.056 2.67.297 5.568-.628 6.383-3.364.246-.828.624-5.79.624-6.478 0-.69-.139-1.861-.902-2.206-.659-.298-1.664-.62-4.3 1.24C16.046 4.748 13.087 8.687 12 10.8Z"/></svg>',
}

SOCIALS = f"""<div class="socials">
        <a href="https://www.twitch.tv/dinusty" aria-label="Twitch">{ICONS['twitch']}</a>
        <a href="https://www.youtube.com/@JeremyEstrellado" aria-label="YouTube">{ICONS['youtube']}</a>
        <a href="https://bsky.app/profile/dinusty.bsky.social" aria-label="Bluesky">{ICONS['link']}</a>
      </div>"""


def page(path, title, body, current="", desc="Jeremy Estrellado, Associate Art Director. Game art, art direction and the DiNusty Empire art community."):
    r = "../" * path.count("/")
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{r}{href}"{cur}>{label}</a>'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noai, noimageai">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:ital,wght@0,400;0,500;0,700;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/style.css?v={VER}">
<link rel="alternate" type="application/rss+xml" title="Jeremy Estrellado" href="https://dinusty.github.io/jeremye-site/feed.xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="logo" href="{r}index.html"><img src="{r}images/site/MainBanner.png" alt="Jeremy, est. 1985"></a>
  <div class="header-right">
    <nav class="nav" aria-label="Main">
      {nav("about/index.html", "About", "about")}
      {nav("blog-news/index.html", "Blog", "blog")}
      {nav("stream/index.html", "Stream", "stream")}
      <a href="https://www.thedinustyempire.com/">Art Community</a>
    </nav>
    {SOCIALS}
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer" id="subscribe">
  <h2>Subscribe</h2>
  <p>Sign up with your email address to receive news and updates. This will not be often.</p>
  <form class="signup" action="https://buttondown.com/api/emails/embed-subscribe/{BUTTONDOWN}" method="post" target="_blank">
    <label class="sr-only" for="bd-email">Email address</label>
    <input type="email" name="email" id="bd-email" placeholder="Email Address" autocomplete="email" required>
    <button type="submit">Sign up</button>
  </form>
  <div>Jeremiah Estrellado 2026</div>
  {SOCIALS}
</footer>
<script src="{r}js/lightbox.js?v={VER}" defer></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, "w").write(html)


def banner(img, title, sub="", cls=""):
    s = f'\n    <p class="sub">{sub}</p>' if sub else ""
    return f"""<section class="banner {cls}">
  <img src="{img}" alt="">
  <div class="inner">
    <h1>{title}</h1>{s}
  </div>
</section>""" + ("" if "home" in cls else f"""
<div class="m-title" aria-hidden="true"><p class="m-h">{title}</p>{f'<p class="m-sub">{sub}</p>' if sub else ""}</div>""")


# ---------------- Home ----------------
projects = [
    ("Star Wars Outlaws: APF", "2025", "OutlawsDLC2.jpg", "swo-a-pirates-fortune/index.html"),
    ("Star Wars: Outlaws", "2024", "SWOutlaws.jpg", "starwars-outlaws/index.html"),
    ("The Division 2: WoNY", "2020", "Wony.jpg", "the-division-2-warlords-of-new-york/index.html"),
    ("The Division 2", "2019", "Div2.jpg", "the-division-2/index.html"),
    ("The Division: Survival", "2016", "Survival.jpg", "the-division-survival/index.html"),
    ("The Division: Underground", "2016", "Underground.jpg", "the-division-underground/index.html"),
    ("Tom Clancy's The Division", "2015", "Thedivision.jpg", "the-division/index.html"),
    ("LotR: Shadow of Mordor", "2014", "ShadowofMordor.jpg", "shadow-of-mordor/index.html"),
    ("Forza Motorsport 5", "2013", "Forza5.jpg", "forza-motorsport-5/index.html"),
    ("Skrillex Live at Ultra", "2012", "Skrillex.jpg", "skrillex-live-at-ultra/index.html"),
    ("Gotham City Impostors", "2012", "Gotham.jpg", "gotham-city-impostors/index.html"),
    ("LotR: War in the North", "2011", "WarintheNorth.png", "war-in-the-north/index.html"),
    ("SAW: The Video Game", "2009", "Saw.jpg", "saw/index.html"),
    ("Pirates of the Burning Sea", "2008", "Pirate.jpg", "pirates-of-the-burning-sea/index.html"),
]
cards = []
for n, (t, y, img, link) in enumerate(projects):
    lazy = ' loading="lazy"' if n >= 6 else ''

    if link:
        pic = f'<a href="{link}"><img src="images/home/{img}" alt="{t} cover"{lazy}></a>'
        btn = ''
        t = f'<a href="{link}" style="text-decoration:none">{t}</a>'
    else:
        pic = f'<img src="images/home/{img}" alt="{t} cover"{lazy}>'
        btn = ''
    cards.append(f'      <li class="card">{pic}<h3>{t}</h3><p class="year">{y}</p>{btn}</li>')
cards.insert(0, '      <li class="card soon"><div class="soon-box" aria-hidden="true"></div><h3>Coming Soon</h3><p class="year">&nbsp;</p></li>')
cards = "\n".join(cards)

HOME_ROTATION = [
    "site/unsplash-image-zpxKdH_xNSI.jpg",
]
_slides = "".join(
    f'<img class="slide{" on" if n == 0 else ""}" src="images/{f}" alt=""{"" if n == 0 else " loading=\"lazy\""}>'
    for n, f in enumerate(HOME_ROTATION)
)
home = f"""<section class="banner home">
  {_slides}
  <div class="inner"><h1>Jeremy Estrellado</h1></div>
</section>
<script>
  (function () {{
    const s = [...document.querySelectorAll('.banner.home .slide')];
    if (s.length < 2 || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let i = 0;
    setInterval(() => {{
      if (document.hidden) return;
      s[i].classList.remove('on'); i = (i + 1) % s.length; s[i].classList.add('on');
    }}, 5000);
  }})();
</script>""" + f"""
<section class="projects">
  <h2>Projects</h2>
  <ul class="shelf">
{cards}
  </ul>
</section>"""
page("index.html", "JEREMY ESTRELLADO", home)

# ---------------- Project pages ----------------
def project(path, title, sub, hero, video, blurb, release, duties, gallery, artists, d, press=None,
            role="Lead Quest Artist", studio="Massive Entertainment / Ubisoft", platforms=None, hero_pos="center", gallery_title="Our Team’s Work", progressions=None, sections=None):
    r = "../" * path.count("/")
    duty_html = "\n".join(
        f"      <h3>{h}</h3>\n      <ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
        for h, items in duties
    )
    gal = "\n".join(
        f'      <a href="{r}images/{d}/{f}" target="_blank" rel="noopener"><img src="{r}images/{d}/{f}" alt="{alt}" loading="lazy"></a>'
        for f, alt in gallery
    )
    two_col = ""
    if duties or gallery:
        left = f'<div class="duties">\n      <h2 class="big">My Responsibilities</h2>\n{duty_html}\n    </div>' if duties else "<div></div>"
        right = f'<div>\n      <h2 class="big">{gallery_title}</h2>\n      <div class="masonry">\n{gal}\n      </div>\n    </div>' if gallery else "<div></div>"
        if duties and not gallery:
            two_col = f'\n  <section class="two-col full duties-only">\n    {left}\n  </section>'
        elif duties:
            two_col = f'\n  <section class="two-col">\n    {left}\n    {right}\n  </section>'
        else:
            two_col = f'\n  <section class="two-col full">\n    {right}\n  </section>'
    artists_html = ""
    if artists:
        names = " | ".join(f'<a href="{u}">{n}</a>' for n, u in artists)
        artists_html = f'\n  <section class="artists">\n    <h3>The Level Artists</h3>\n    <p>{names}</p>\n  </section>'
    press_html = ""
    if press:
        press_html = '\n<section class="press">\n' + "\n".join(
            f'  <a href="{r}images/{d}/{f}" target="_blank" rel="noopener"><img src="{r}images/{d}/{f}" alt="{alt}" loading="lazy"></a>'
            for f, alt in press
        ) + "\n</section>"
    plat = f'\n  <p class="platforms">{platforms}</p>' if platforms else ""
    sec_html = ""
    for stitle, lead, files, credit in (sections or []):
        imgs = "\n".join(f'      <a href="{r}images/{d}/{f}" target="_blank" rel="noopener"><img src="{r}images/{d}/{f}" alt="{alt}" loading="lazy"></a>' for f, alt in files)
        cr = f'\n  <p class="credit">{credit}</p>' if credit else ""
        ld = f'\n  <p class="lead">{lead}</p>' if lead else ""
        sec_html += f'\n<section class="area">\n  <h2 class="big">{stitle}</h2>{ld}{cr}\n  <div class="masonry">\n{imgs}\n  </div>\n</section>'
    prog_html = ""
    if progressions:
        blocks = []
        for ptitle, ar, files in progressions:
            imgs = "".join(f'<img src="{r}images/{d}/{f}" alt="{ptitle}, stage {n+1}"{"" if n == 0 else " loading=\"lazy\""}>' for n, f in enumerate(files))
            dots = "".join(f'<button type="button">Stage {n+1}</button>' for n in range(len(files)))
            blocks.append(f'''  <div class="prog">
    <h3>{ptitle}</h3>
    <div class="prog-stage" style="--ar:{ar}">{imgs}</div>
    <div class="prog-bar"><div class="prog-dots">{dots}</div><button class="prog-toggle" type="button">Pause</button></div>
  </div>''')
        prog_html = '\n<section class="progs">\n  <h2 class="big">Transformations</h2>\n' + "\n".join(blocks) + '\n</section>\n<script src="' + r + 'js/progression.js" defer></script>'
    video_html = (f'<iframe class="video" src="https://www.youtube-nocookie.com/embed/{video}" title="{title} trailer" '
                  f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen loading="lazy"></iframe>') if video else "<div></div>"
    hb = banner(f"{r}images/{d}/{hero}", title, sub, "short").replace('<img src=', f'<img style="object-position:{hero_pos}" src=', 1)
    body = hb + f"""
<section class="intro">
  <div>
    <h2 class="big">{role}</h2>
    <p class="studio"><strong>{studio}</strong></p>
    <p class="release">Release Date: {release}</p>
    <p class="blurb">{blurb}</p>
  </div>
  {video_html}
</section>
<div class="project-body">{prog_html}{two_col}{sec_html}{artists_html}{press_html}{plat}
</div>"""
    page(path, f"{title.title()} — JEREMY ESTRELLADO", body, desc=f"{title.title()}: Jeremy Estrellado, {role} at {studio.split(' / ')[0]}.")


SWO_PLAT = 'PC, Xbox Series X|S, PlayStation 5 / On <a href="https://store.steampowered.com/app/2842040/Star_Wars_Outlaws/">Steam</a>, <a href="https://www.starwars.com/games-apps/star-wars-outlaws">StarWars.com</a>'

AD = "Art Team &amp; Development"
PD = "Production &amp; Documentation"

project(
    "swo-a-pirates-fortune/index.html", "Star Wars: Outlaws", "A Pirates Fortune",
    "joel-westman-dlc2-starwarsoutlaws-portfolio-nebula-joel-westman-04.jpg", "c27kWaF7umo",
    "In Star Wars Outlaws: A Pirate's Fortune, keep exploring the world of Star Wars Outlaws with an all-new story, quests, and areas to discover. The Trailblazer's reputation precedes Kay as she runs into veteran pirate Hondo Ohnaka, who is looking to settle old scores with a ruthless gang of pirates.",
    "15 May, 2025",
    [
        (AD, [
            "Work with the art team to realize the art direction we are presented from concept to engine.",
            "Create example visuals as in engine guides to better help the team answer bigger thematic visuals when needed.",
            "Continued reviewing and meetings with art direction to align our goals.",
            "Organizing feedback to the team through verbal and red pen feedback.",
        ]),
        (PD, [
            "Work with production to estimate accurately a backlog for the creation of entire quest locations.",
            "Manage asset requests from the art team to be ready for reviewing with leads before being handed to the props team to prioritize and deliver based on request specifications.",
            "Work with production on risk mitigations if we are sensing a future scenario.",
            "Play testing with my counterpart leads, reacting to the entire experience for the benefit of the quest teams.",
            "Take on director feedback and triage it with leads and production to make sure we focus our energy on the biggest impact changes requested.",
        ]),
    ],
    [
        ("joel-westman-dlc2-starwarsoutlaws-portfolio-nebula-joel-westman-04.jpg", "Nebula environment by Joel Westman"),
        ("wouter-gillioen-dlc2-starwarsoutlaws-asteroid-02-min.jpg", "Asteroid base by Wouter Gillioen"),
        ("joel-westman-dlc2-starwarsoutlaws-portfolio-nebula-joel-westman-05.jpg", "Nebula environment by Joel Westman"),
        ("wouter-gillioen-dlc2-starwarsoutlaws-asteroid-07-min.jpg", "Asteroid base by Wouter Gillioen"),
        ("wouter-gillioen-dlc2-starwarsoutlaws-burialchamber-07-min.jpg", "Burial chamber by Wouter Gillioen"),
        ("wouter-gillioen-dlc2-starwarsoutlaws-burialchamber-08-min.jpg", "Burial chamber by Wouter Gillioen"),
        ("wouter-gillioen-dlc2-starwarsoutlaws-asteroid-03-min.jpg", "Asteroid base by Wouter Gillioen"),
    ],
    [
        ("Rodrigo Lloret Crespo", "https://www.artstation.com/rlloret"),
        ("Clotilde Moussier", "https://www.artstation.com/clotilde"),
        ("Catherine Jonsson", "https://www.artstation.com/catherinejonsson"),
        ("Keyla Meijer", "https://www.artstation.com/keylameijer"),
        ("Peter Kostov", "https://www.artstation.com/pekay"),
        ("Raphael Tavares", "https://www.artstation.com/turtleraph"),
        ("Wouter Gillioen", "https://www.artstation.com/woutergillioen"),
        ("Joel Westman", "https://joelwestman.se/"),
    ],
    "pirates-fortune",
    platforms=SWO_PLAT,
)

project(
    "starwars-outlaws/index.html", "Star Wars: Outlaws", "The galaxy is full of opportunity",
    "james-rinere-gameinformercover-final-nologo.jpg", "ymcpwq1ltQc",
    "Experience the first-ever open world Star Wars™ action-adventure game and explore distinct locations across the galaxy, both iconic and new. Risk it all as scoundrel Kay Vess, seeking freedom and the means to start a new life.",
    "21 Nov, 2024",
    [
        (AD, [
            "Work with the art team to realize the art direction we are presented from concept to engine.",
            "Create example visuals as in engine guides to better help the team answer bigger thematic visuals when needed.",
            "Continued reviewing and meetings with art direction to align our goals.",
            "Organizing feedback to the team through verbal and red pen feedback.",
            "Play testing with my counterpart leads, reacting to the entire experience for the benefit of the quest cell.",
            "Help identify areas an artist can improve on individually to be a stronger artist as well as a more well rounded developer.",
        ]),
        (PD, [
            "Develop and utilize pipelines for large scale production for quest creation, cinematics, and realizations with all the teams who are involved in the process.",
            "Build onboarding and other forms of documentation to help from an art production perspective.",
            "Work with production to estimate accurately a backlog for the creation of entire quest locations.",
            "Manage asset requests from the art team to be ready for reviewing with leads before being handed to the props team to prioritize and deliver based on request specifications.",
            "Work with production on risk mitigations if we are sensing a future scenario.",
            "Play testing with my counterpart leads, reacting to the entire experience for the benefit of the quest teams.",
            "Take on director feedback and triage it with leads and production to make sure we focus our energy on the biggest impact changes requested.",
        ]),
        ("Lead Studio &amp; Co-Development", [
            "Support co-developers with weekly meetings and act as a direct line to the main studio for any and all topics.",
            "Identify blockers with the art teams and or leads to come to solutions by exercises and or brainstorm meetings.",
            "Review and red pen cut scenes and dialog sequences. Feedback is presented and delivered to the relevant teams.",
        ]),
    ],
    [
        ("wouter-gillioen-starwarsoutlaws-portfolio-shipwreck-01.jpg", "Shipwreck by Wouter Gillioen"),
        ("rodrigo-lloret-crespo-starwarsoutlaws-portfolio-rodrigo-lloret-26.jpg", "Environment by Rodrigo Lloret Crespo"),
        ("melodie-delamourd-melodiedelamourd-starwarsoutlaws-portfolio-tos-cantina-entrance03.jpg", "Cantina entrance by Melodie Delamourd"),
        ("zack-parkinson-starwarsoutlaws-moseisley-cantina-01.jpg", "Mos Eisley cantina by Zack Parkinson"),
        ("wouter-gillioen-starwarsoutlaws-portfolio-substation-10.jpg", "Substation by Wouter Gillioen"),
        ("raphael-tavares-starwarsoutlaws-portfolio-raphaeltavares-01.jpg", "Environment by Raphael Tavares"),
        ("alberto-viapiano-starwarsoutlaws-portfolio-palace-04.jpg", "Palace by Alberto Viapiano"),
        ("maarten-hof-trailblazer-02.jpg", "The Trailblazer by Maarten Hof"),
        ("zack-parkinson-starwarsoutlaws-mq-050-06.jpg", "Main quest location by Zack Parkinson"),
    ],
    [
        ("Rodrigo Lloret Crespo", "https://www.artstation.com/rlloret"),
        ("Melodie Delamourd", "https://www.artstation.com/melocube"),
        ("Maarten Hof", "https://www.artstation.com/maartenhof"),
        ("Zack Parkinson", "https://www.artstation.com/zackparkinson"),
        ("Adrian Sitek", "https://www.artstation.com/adrian_sitek"),
        ("Raphael Tavares", "https://www.artstation.com/turtleraph"),
        ("Alberto Viapiano", "https://www.artstation.com/alby12"),
        ("Wouter Gillioen", "https://www.artstation.com/woutergillioen"),
    ],
    "outlaws",
    platforms=SWO_PLAT,
    press=[
        ("20004938-8f0cd3c2.jpg", "Star Wars Outlaws press coverage"),
        ("EDGE-Mag-Cover-Top-100-games-to-watch-number-1.jpg", "EDGE magazine cover"),
        ("GWOy2wiWkAA4iUt.jpg", "Star Wars Outlaws press coverage"),
        ("GWOzy1jWIAAAw98.jpg", "Star Wars Outlaws press coverage"),
        ("IMG_0462.png", "Star Wars Outlaws press coverage"),
        ("457524813_8744308285583229_8689598404828727925_n.jpg", "Star Wars Outlaws press coverage"),
    ],
)


MASSIVE = "Massive Entertainment / Ubisoft"
UBI_PLAT = "PC, PlayStation 4, Xbox One"
for slug, title, sub, video, blurb, release, role, studio, plat, img, duties in [
    ("the-division-2-warlords-of-new-york", "The Division 2", "Warlords of New York", "CPtkU789LYc",
     "The first expansion for The Division 2 takes agents back to New York City and into the open world of Lower Manhattan, hunting down rogue agent Aaron Keener and the four lieutenants he has recruited.",
     "3 Mar, 2020", "Environment Artist", MASSIVE, UBI_PLAT, "Wony.jpg", []),
    ("the-division-2", "The Division 2", "Washington, D.C.", "jF9OG_2NH4M",
     "Seven months after a deadly virus struck New York, agents of The Division head to a fractured and collapsing Washington, D.C. to take back the nation's capital in this online open-world action RPG shooter.",
     "15 Mar, 2019", "Environment Artist", MASSIVE, UBI_PLAT, "Div2.jpg", []),
    ("the-division-survival", "The Division", "Expansion II: Survival", "V_NjwtVYlM4",
     "A brutal snowstorm buries Manhattan in the second expansion for The Division. Agents start with almost nothing and must battle the cold, hunger and each other to reach the extraction point.",
     "22 Nov, 2016", "Environment Artist", MASSIVE, UBI_PLAT, "Survival.jpg", []),
    ("the-division", "The Division", "When society falls, we rise", "uElsBflqgYw",
     "A pandemic spread on Black Friday has brought New York City to its knees. As an agent of The Division, players fight to restore order in a dense, persistent open-world Manhattan.",
     "8 Mar, 2016", "Environment Artist", MASSIVE, UBI_PLAT, "Thedivision.jpg", []),
    ("forza-motorsport-5", "Forza Motorsport 5", "Xbox One launch title", "YLcjfALaQh0",
     "Turn 10's flagship racer launched alongside the Xbox One, bringing the series to a new console generation with hand-built cars and real-world tracks.",
     "22 Nov, 2013", "3D Environment Artist", "Turn 10 Studios / Microsoft", "Xbox One", "Forza5.jpg",
     [("Art Team &amp; Development", ["Worked on the full production of Forza 5 for the next-gen Xbox One console."])]),
    ("shadow-of-mordor", "Shadow of Mordor", "Middle-earth", "CRLglREYEDs",
     "Talion, a ranger of Gondor, is bound to a vengeful wraith on the night Sauron returns. Players hunt down and dominate the orc army of Mordor through the Nemesis System.",
     "30 Sep, 2014", "World Artist", "Monolith Productions / Warner Bros.", "PC, PlayStation 4, Xbox One, PlayStation 3, Xbox 360", "ShadowofMordor.jpg", []),
    ("gotham-city-impostors", "Gotham City Impostors", "Bats vs. Jokerz", "bnVi0SgQol0",
     "A fast, chaotic team shooter where ordinary Gotham citizens dress up as Batman and the Joker and fight it out with homemade gadgets, wild costumes and deep customization.",
     "Feb, 2012", "World Artist", "Monolith Productions / Warner Bros.", "PC, PlayStation 3, Xbox 360", "Gotham.jpg", []),
    ("war-in-the-north", "War in the North", "The Lord of the Rings", "Ds2zCmDsJeM",
     "A co-op action RPG set in the unexplored north of Middle-earth, where three heroes fight Sauron's forces while the Fellowship heads east.",
     "1 Nov, 2011", "World Artist", "Snowblind Studios / Warner Bros.", "PC, PlayStation 3, Xbox 360", "WarintheNorth.png",
     [("Art Team &amp; Development", ["Environment artist creating props, art passes, and lighting studies and passes."])]),
    ("saw", "SAW", "The Video Game", "jf3GUpq6080",
     "A survival horror game set between the first two films. Detective David Tapp wakes up in an abandoned asylum and has to solve Jigsaw's deadly traps to escape.",
     "6 Oct, 2009", "Environment Artist", "Zombie Studios / Konami", "PC, PlayStation 3, Xbox 360", "Saw.jpg",
     [("Art Team &amp; Development", ["Created environments and props in Unreal Engine 3.0 for this AAA Xbox 360 and PS3 title."])]),
    ("pirates-of-the-burning-sea", "Pirates of the Burning Sea", "The Caribbean, 1720", "zn7iuuRHaE8",
     "An MMORPG set in the golden age of piracy, with ship-to-ship naval battles, swordplay and a player-driven economy across the Caribbean.",
     "22 Jan, 2008", "Environment Artist Intern", "Flying Lab Software", "PC", "Pirate.jpg",
     [("Art Team &amp; Development", ["Created everything from props all the way to entire level design and execution for ship and avatar rooms."])]),
]:
    project(f"{slug}/index.html", title, sub, img, video, blurb, release, duties, [], [], "home",
            role=role, studio=studio, platforms=plat, hero_pos="center 30%")

# Warlords of New York: Jeremy's own Haven shots
WONY = [
    ("jeremy-estrellado-tctd2-portfolio-haven-0092.jpg", "The Haven exterior, Lower Manhattan"),
    ("jeremy-estrellado-tctd2-portfolio-haven-0082.jpg", "The Haven main hall"),
    ("jeremy-estrellado-tctd2-portfolio-haven-0062.jpg", "The Haven supply storage"),
    ("jeremy-estrellado-tctd2-portfolio-haven-0052.jpg", "The Haven courtyard market"),
    ("jeremy-estrellado-tctd2-portfolio-haven-0072.jpg", "The Haven atrium with mural"),
    ("jeremy-estrellado-tctd2-portfolio-haven-0101.jpg", "The Haven operations room"),
]
project("the-division-2-warlords-of-new-york/index.html", "The Division 2", "Warlords of New York",
        WONY[0][0], "CPtkU789LYc",
        "The first expansion for The Division 2 takes agents back to New York City and into the open world of Lower Manhattan, hunting down rogue agent Aaron Keener and the four lieutenants he has recruited.",
        "3 Mar, 2020", [], WONY, [], "wony", role="Environment Artist", studio=MASSIVE,
        platforms=UBI_PLAT, hero_pos="center 55%", gallery_title="My Work")

# The Division 2: Jeremy's own shots (White House, Situation Room, Tidal Basin)
DIV2 = [
    ("jeremy-estrellado-4k002.jpg", "The White House, front lawn and fountain"),
    ("jeremy-estrellado-4k001.jpg", "The White House North Portico"),
    ("jeremy-estrellado-4k003.jpg", "The White House South Portico and base of operations"),
    ("jeremy-estrellado-4k004.jpg", "Base of operations south gate"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation1.jpg", "Situation room, early stage"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation2.jpg", "Situation room, upgraded"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation3.jpg", "Situation room, further upgraded"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation4.jpg", "Situation room, fully staffed"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation5.jpg", "Situation room at night"),
    ("jeremy-estrellado-tctd2-portfolio-wh-situation6.jpg", "Situation room command desk"),
    ("jeremy-estrellado-tctd2-portfolio-wh-basement.jpg", "White House basement corridor, early stage"),
    ("jeremy-estrellado-tctd2-portfolio-wh-basement2.jpg", "White House basement corridor, cleared"),
    ("jeremy-estrellado-tctd2-portfolio-wh-basement3.jpg", "White House basement corridor, under construction"),
    ("jeremy-estrellado-tctd2-portfolio-wh-basement4.jpg", "White House basement corridor, upgraded"),
    ("jeremy-estrellado-tctd2-portfolio-wh-basement5.jpg", "White House basement tech room"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby1.jpg", "White House lobby, early stage"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby2.jpg", "White House lobby, supplies arriving"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby3.jpg", "White House lobby, organized"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby4.jpg", "White House hallway, early stage"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby5.jpg", "White House hallway, in use"),
    ("jeremy-estrellado-tctd2-portfolio-wh-lobby6.jpg", "White House hallway to the Situation Room"),
    ("jeremy-estrellado-jeremiahe-boo-021.jpg", "Base of operations nodes"),
    ("jeremy-estrellado-jeremiahe-boo-022.jpg", "Base of operations nodes with maps"),
    ("jeremy-estrellado-jeremiahe-boo-023.jpg", "Base of operations server room"),
    ("jeremy-estrellado-jeremiahe-boo-026.jpg", "Base of operations planning room"),
    ("jeremy-estrellado-tctd2-portfolio-wh-extra-003.jpg", "Crafting bench"),
    ("jeremy-estrellado-tctd2-portfolio-wh-extra-006.jpg", "White House grounds shelter"),
    ("jeremy-estrellado-tctd2-portfolio-wh-extra-004.jpg", "The Green Room"),
    ("jeremy-estrellado-tctd2-portfolio-wh-extra-005.jpg", "The Red Room"),
    ("jeremy-estrellado-tctd2-portfolio-wh-extra-007.jpg", "The Cabinet Room"),
    ("jeremy-estrellado-tctd2-portfolio-template-tidal-000.jpg", "Tidal Basin, collapsed tunnel"),
    ("jeremy-estrellado-tctd2-portfolio-template-tidal-002.jpg", "Tidal Basin, refueling station"),
    ("jeremy-estrellado-tctd2-portfolio-template-tidal-001.jpg", "Tidal Basin, flooded memorial grounds"),
    ("jeremy-estrellado-tctd2-portfolio-template-tidal-003.jpg", "Tidal Basin at night"),
    ("jeremy-estrellado-tctd2-portfolio-template-tidal-005.jpg", "Tidal Basin in fog"),
]
DIV2_PROG = [
    ("The Situation Room", "1920 / 966", [f"jeremy-estrellado-tctd2-portfolio-wh-situation{n}.jpg" for n in range(1, 7)]),
    ("Basement Corridor", "1920 / 966", ["jeremy-estrellado-tctd2-portfolio-wh-basement.jpg"] + [f"jeremy-estrellado-tctd2-portfolio-wh-basement{n}.jpg" for n in (2, 3, 4)]),
    ("The Lobby", "1920 / 966", [f"jeremy-estrellado-tctd2-portfolio-wh-lobby{n}.jpg" for n in (1, 2, 3)]),
    ("Hallway to the Situation Room", "1920 / 966", [f"jeremy-estrellado-tctd2-portfolio-wh-lobby{n}.jpg" for n in (4, 5, 6)]),
    ("Base of Operations Nodes", "16 / 9", ["jeremy-estrellado-jeremiahe-boo-021.jpg", "jeremy-estrellado-jeremiahe-boo-022.jpg"]),
]
_prog_files = {f for _, _, fs in DIV2_PROG for f in fs}
DIV2 = [g for g in DIV2 if g[0] not in _prog_files]
project("the-division-2/index.html", "The Division 2", "Washington, D.C.",
        DIV2[0][0], "jF9OG_2NH4M",
        "Seven months after a deadly virus struck New York, agents of The Division head to a fractured and collapsing Washington, D.C. to take back the nation's capital in this online open-world action RPG shooter.",
        "15 Mar, 2019", [], DIV2, [], "div2", role="Environment Artist", studio=MASSIVE,
        platforms=UBI_PLAT, hero_pos="center 40%", gallery_title="My Work", progressions=DIV2_PROG)

SURV = [
    ("jeremy-estrellado-survival-005.jpg", "Blizzard-swept avenue at night"),
    ("jeremy-estrellado-survival-001.jpg", "Snowed-in back alley"),
    ("jeremy-estrellado-survival-007.jpg", "Barricaded intersection in the storm"),
    ("jeremy-estrellado-survival-0012.jpg", "Buried streets and parking lot"),
    ("jeremy-estrellado-survival-0011.jpg", "Frozen plaza and street"),
    ("jeremy-estrellado-survival-009.jpg", "CERA supply warehouse"),
    ("jeremy-estrellado-survival-008.jpg", "Fire station garage"),
    ("jeremy-estrellado-survival-0010.jpg", "Cinema storage room"),
]
project("the-division-survival/index.html", "The Division", "Expansion II: Survival",
        SURV[0][0], "V_NjwtVYlM4",
        "A brutal snowstorm buries Manhattan in the second expansion for The Division. Agents start with almost nothing and must battle the cold, hunger and each other to reach the extraction point.",
        "22 Nov, 2016", [], SURV, [], "survival", role="Environment Artist", studio=MASSIVE,
        platforms=UBI_PLAT, hero_pos="center 50%", gallery_title="My Work")

DIV1_SECTIONS = [
    ("The Security Wing",
     "Some of my work designing and propping the Security Wing inside the Base of Operations for The Division. I worked with level designers as well as gameplay designers to work out placements and functions of the upgrades, and assisted with lighting and mood. My personal favorite part of a game I've worked on since I started making games. Job well done by everyone involved.",
     [("jeremy-estrellado-security-001.jpg", "Security Wing operations room"),
      ("jeremy-estrellado-security-003.jpg", "Security Wing operations, before and after upgrade"),
      ("jeremy-estrellado-security-004.jpg", "Security Wing barracks"),
      ("jeremy-estrellado-security-002.jpg", "Security Wing barracks, before and after upgrade"),
      ("jeremy-estrellado-security-005.jpg", "Security Wing armory"),
      ("jeremy-estrellado-security-006.jpg", "Security Wing entrance and lobby")], None),
    ("The Medical Wing",
     "Some of my work designing and propping the Medical Wing inside the Base of Operations for The Division. I worked with level designers as well as gameplay designers to work out placements and functions of the upgrades, and assisted with lighting and mood.",
     [("jeremy-estrellado-medical-006.jpg", "Medical Wing lab"),
      ("jeremy-estrellado-medical-001.jpg", "Medical Wing main floor, before and after upgrade"),
      ("jeremy-estrellado-medical-005.jpg", "Medical Wing triage station"),
      ("jeremy-estrellado-medical-002.jpg", "Medical Wing supply area, before and after upgrade"),
      ("jeremy-estrellado-medical-004.jpg", "Medical Wing hazmat lockers"),
      ("jeremy-estrellado-medical-003.jpg", "Medical Wing lab, before and after upgrade")], None),
    ("The Tech Wing",
     "Some of my work designing and propping the Tech Wing inside the Base of Operations for The Division. I worked with level designers as well as gameplay designers to work out placements and functions of the upgrades, and assisted with lighting and mood.",
     [("jeremy-estrellado-tech-001.jpg", "Tech Wing workshop"),
      ("jeremy-estrellado-tech-002.jpg", "Tech Wing main floor, before and after upgrade"),
      ("jeremy-estrellado-tech-003.jpg", "Tech Wing surveillance room"),
      ("jeremy-estrellado-tech-005.jpg", "Tech Wing workbench, before and after upgrade"),
      ("jeremy-estrellado-tech-004.jpg", "Tech Wing operations desks"),
      ("jeremy-estrellado-tech-006.jpg", "Tech Wing server area, before and after upgrade")], None),
]
DIV1_DUTIES = [
    ("Base of Operations", [
        "Focused on the Base of Operations, developing the central hub for the narrative experience with spaces that upgrade over time from the player's actions.",
        "Came up with technical solutions for an evolving space that connected with the narrative and expanded with the social aspects of late and endgame content.",
        "Worked closely with a team focused on how the Base of Operations would function and stay useful for the long-term needs of the player base.",
    ]),
    ("World Art &amp; Narrative", [
        "Worked on world modules, architecture, modular sets, set dressing and lighting.",
        "Built out layouts and supported all major and minor narrative beats and in-game cutscenes within the Base of Operations.",
    ]),
]
project("the-division/index.html", "The Division", "When society falls, we rise",
        "jeremy-estrellado-security-001.jpg", "uElsBflqgYw",
        "A pandemic spread on Black Friday has brought New York City to its knees. As an agent of The Division, players fight to restore order in a dense, persistent open-world Manhattan.",
        "8 Mar, 2016", DIV1_DUTIES, [], [], "div1", role="Environment Artist", studio=MASSIVE,
        platforms=UBI_PLAT, hero_pos="center 40%", sections=DIV1_SECTIONS)

SKRILLEX_SECTIONS = [
    ("The Show", "", [("jeremy-estrellado-ultra-3.jpg", "Skrillex on the main stage at Ultra"),
                      ("jeremy-estrellado-show-02.jpg", "Skrillex stage screens at Ultra")], None),
    ("Alien Coral", "", [("jeremy-estrellado-aliencoral-04.jpg", "Alien coral sculpt, rock with shells"),
                         ("jeremy-estrellado-aliencoral-01.jpg", "Alien coral sculpt, star creature"),
                         ("jeremy-estrellado-aliencoral-02.jpg", "Alien coral sculpt, layered fan coral"),
                         ("jeremy-estrellado-aliencoral-03.jpg", "Alien coral sculpt, branching coral"),
                         ("jeremy-estrellado-aliencoral-05.jpg", "Alien coral sculpt, shells")], None),
    ("Rock Set", "", [("jeremy-estrellado-rockset-03.jpg", "Rock set sculpt"),
                      ("jeremy-estrellado-rockset-04.jpg", "Rock set, individual rocks"),
                      ("jeremy-estrellado-rockset-01.jpg", "Rock set sculpt on sand"),
                      ("jeremy-estrellado-rockset-02.jpg", "Rock set sculpt, close-up")], None),
]
project("skrillex-live-at-ultra/index.html", "Skrillex", "Ultra Music Festival 2012",
        "jeremy-estrellado-ultra-3.jpg", None,
        "Assets created for the Skrillex 2012 Ultra Music Festival visuals in Miami.",
        "Mar, 2012", [], [], [], "skrillex", role="3D Artist", studio="Skrillex / Ultra Music Festival, Miami",
        hero_pos="center 45%", sections=SKRILLEX_SECTIONS)

WITN = [
    ("jeremy-estrellado-010-fornost-02.jpg", "Fornost ruins"),
    ("jeremy-estrellado-009-fornost-01.jpg", "Fornost courtyard and stairs"),
    ("jeremy-estrellado-013-mirk4.jpg", "Mirkwood forest path"),
    ("jeremy-estrellado-015-mirk7.jpg", "Mirkwood, spider-webbed path"),
    ("jeremy-estrellado-016-etten-01.jpg", "Ettenmoors valley"),
    ("jeremy-estrellado-018-gundabx.jpg", "Gundabad snowstorm"),
    ("jeremy-estrellado-snowblind.jpg", "Elven pillar sculpt"),
    ("jeremy-estrellado-020-pillar-01.jpg", "Elven pillar, textured in engine"),
]
project("war-in-the-north/index.html", "War in the North", "The Lord of the Rings",
        "jeremy-estrellado-010-fornost-02.jpg", "Ds2zCmDsJeM",
        "Some of my earliest work in the industry. I had the opportunity to grow with an amazing environment art team as a junior environment artist. A co-op action RPG set in the unexplored north of Middle-earth.",
        "1 Nov, 2011", [("Art Team &amp; Development", ["Environment artist creating props, art passes, and lighting studies and passes."])],
        WITN, [], "witn", role="Junior Environment Artist", studio="Snowblind Studios / Warner Bros.",
        platforms="PC, PlayStation 3, Xbox 360", hero_pos="center 40%", gallery_title="My Work")

FORZA_SECTIONS = [
    ("Prague", "", [
      ("forza5-prague-017.jpg", "Old Town Square, Old Town Hall and St. Nicholas Church"),
      ("forza5-prague-000.jpg", "Old Town Hall and the Astronomical Clock"),
      ("forza5-prague-001.jpg", "The Prague Astronomical Clock"),
      ("forza5-prague-004.jpg", "Astronomical Clock from above"),
      ("forza5-prague-003.jpg", "Old Town Hall tower"),
      ("forza5-prague-015.jpg", "Old Town Hall tower down the track"),
      ("forza5-prague-016.jpg", "Old Town Square grandstands"),
      ("forza5-prague-018.jpg", "St. Nicholas Church across the square"),
      ("forza5-prague-005.jpg", "St. Nicholas Church"),
      ("forza5-prague-002.jpg", "Týn Church behind the grandstands"),
      ("forza5-prague-007.jpg", "Týn Church spires"),
      ("forza5-prague-020.jpg", "Týn Church over the crowd"),
      ("forza5-prague-019.jpg", "Grandstands and Old Town houses"),
      ("forza5-prague-006.jpg", "Old Town street corner"),
      ("forza5-prague-014.jpg", "Old Town house facades"),
      ("forza5-prague-012.jpg", "Renaissance palace and Týn Church"),
      ("forza5-prague-013.jpg", "Renaissance palace corner"),
      ("forza5-prague-009.jpg", "Palace above the track"),
      ("forza5-prague-010.jpg", "Arcaded street section"),
      ("forza5-prague-008.jpg", "Prague skyline from the park section")], None),
    ("Yas Marina", "", [
      ("forza5-yasmarina-002.jpg", "Yas Marina hotel section and grandstands"),
      ("forza5-yasmarina-003.jpg", "Yas Marina grandstand view"),
      ("forza5-yasmarina-001.jpg", "Yas Marina grandstand roofs"),
      ("forza5-yasmarina-004.jpg", "Yas Marina main straight"),
      ("forza5-yasmarina-000.jpg", "Yas Marina pit straight")], None),
]
project("forza-motorsport-5/index.html", "Forza Motorsport 5", "Xbox One launch title",
        "forza5-prague-017.jpg", "YLcjfALaQh0",
        "Turn 10's flagship racer launched alongside the Xbox One, bringing the series to a new console generation with hand-built cars and real-world tracks.",
        "22 Nov, 2013", [("Art Team &amp; Development", ["Worked on the full production of Forza 5 for the next-gen Xbox One console."])],
        [], [], "forza", role="3D Environment Artist", studio="Turn 10 Studios / Microsoft",
        platforms="Xbox One", hero_pos="center 55%", sections=FORZA_SECTIONS)

UG_SECTIONS = [
    ("The Terminal",
     "The Terminal is part of an old rail line that was under the post office. With the post office being brought back online as the Base of Operations during the second wave activation of agents, it was a logical step to use the rail line as a means to get around the city and act quickly on situations as they unfold.",
     [("terminal-001.jpg", "The Terminal concourse and train information boards"),
      ("terminal-002.jpg", "The Terminal workbench and missing persons wall"),
      ("terminal-003.jpg", "The Terminal ticket booth and concourse"),
      ("terminal-004.jpg", "The Terminal entrance and benches"),
      ("terminal-005.jpg", "The Terminal stairs down to the trains"),
      ("terminal-006.jpg", "The Terminal workbench, low angle"),
      ("terminal-007.jpg", "The Terminal turnstiles")], None),
    ("Dragon's Nest",
     "Dragon's Nest is an Incursion for The Division. The Joint Task Force (JTF) are investigating a massing of Cleaner forces in the Port Control Transit Terminal. A squad of Division agents join the investigation and ultimately uncover the Cleaners' new secret weapon: a fire truck mounted with a flamethrower and incendiary mortar launcher, christened the \"Dragon.\" The agents must destroy \"Dragon One\" before it ever sees the light of day and wreaks havoc upon New York City.",
     [("dragons-nest-001.jpg", "Dragon's Nest garage with sanitation trucks"),
      ("dragons-nest-002.jpg", "Dragon's Nest escalator to the rooftop car park"),
      ("dragons-nest-003.jpg", "Dragon's Nest burnt-out buses"),
      ("dragons-nest-004.jpg", "Dragon's Nest rooftop barricades"),
      ("dragons-nest-005.jpg", "Dragon's Nest rooftop encounter at night"),
      ("dragons-nest-006.jpg", "Dragon's Nest rooftop encounter in fog")],
     "Thanks to Chris Radsby, who assisted and helped me finish out some of the starting areas so I could focus on the rooftop encounter."),
]
project("the-division-underground/index.html", "The Division", "Expansion I: Underground",
        "dragons-nest-006.jpg", "VgEVEzsauxI",
        "The first expansion for The Division opens up the unexplored tunnels, subways and sewers beneath New York City, where agents take on procedurally generated operations from a new base under the post office.",
        "28 Jun, 2016", [], [], [], "underground", role="Environment Artist", studio=MASSIVE,
        platforms=UBI_PLAT, hero_pos="center 50%", sections=UG_SECTIONS)


# ---------------- About / CV ----------------
CAREER = [
    ("2025 – Present", "Associate Art Director", "Massive Entertainment / Ubisoft", "Malmö, Sweden"),
    ("2020 – 2025", "Lead Environment Artist", "Massive Entertainment / Ubisoft", "Star Wars Outlaws, A Pirate's Fortune, The Division 2: Warlords of New York"),
    ("2014 – 2020", "Environment Artist", "Massive Entertainment / Ubisoft", "The Division, Underground, Survival, The Division 2"),
    ("2013 – 2014", "3D Environment Artist", "Turn 10 Studios / Microsoft", "Forza Motorsport 5"),
    ("2009 – 2013", "World Artist", "Warner Bros. Games", "Shadow of Mordor, Gotham City Impostors, War in the North"),
    ("2008", "Environment Artist", "Zombie Studios", "SAW: The Video Game"),
    ("2007 – 2008", "Environment Artist Intern", "Flying Lab Software", "Pirates of the Burning Sea"),
]

HARD_SKILLS = [
    "Art Direction", "Environment Art", "Level Art &amp; Layout", "Modular Sets &amp; Architecture",
    "Set Dressing &amp; Environmental Storytelling", "Lighting &amp; Mood", "Narrative Scene Creation", "Player Social Hubs",
    "Digital Sculpting", "Props &amp; Asset Creation",
]
SOFT_SKILLS = [
    "Team Leadership", "Giving Clear Feedback", "Mentoring &amp; Teaching", "Cross-Discipline Collaboration",
    "Community Building", "Communication", "Problem Solving",
]
PROD_SKILLS = [
    "Production Planning &amp; Pipelines", "Backlog Estimation &amp; Scoping", "Asset Request Management",
    "Risk Mitigation", "Feedback Triage &amp; Prioritization", "Co-Development Management",
    "Onboarding &amp; Documentation", "Playtesting &amp; Experience Review", "Cross-Team Coordination",
]
TOOLS = ["Unreal Engine", "Snowdrop", "ZBrush", "Maya", "3ds Max", "Modo", "Substance Painter", "Substance Designer", "Photoshop", "Perforce", "Plastic SCM", "Jira", "Confluence", "Miro"]

career_html = "\n".join(
    f'''    <li><span class="when">{w}</span><div><h3>{role}</h3><p class="where">{co}</p><p class="what">{note}</p></div></li>'''
    for w, role, co, note in CAREER
)
skills_html = (
    '<h3 class="skill-group">Hard skills</h3>\n      <ul class="chips">' + "".join(f"<li>{k}</li>" for k in HARD_SKILLS) + '</ul>\n'
    '      <h3 class="skill-group">Soft skills</h3>\n      <ul class="chips">' + "".join(f"<li>{k}</li>" for k in SOFT_SKILLS) + '</ul>'
    + '\n      <h3 class="skill-group">Production skills</h3>\n      <ul class="chips">' + "".join(f"<li>{k}</li>" for k in PROD_SKILLS) + '</ul>'
)
tools_html = "".join(f"<li>{t}</li>" for t in TOOLS)

about = banner("../images/site/unsplash-image-zpxKdH_xNSI.jpg", "About", "", "short") + f"""
<section class="page cv">
  <div class="cv-top">
    <div class="avatar"><img src="../images/site/profile.jpg" alt="Jeremy Estrellado" onerror="this.parentNode.classList.add('empty');this.remove()"></div>
    <div>
      <h2>Jeremy Estrellado</h2>
      <p class="cv-role">Associate Art Director, Massive Entertainment / Ubisoft</p>
      <p>I've worked in games since 2007, starting as an environment artist and growing into leading quest art teams and now art direction. I care about worlds that make sense: places built with logic and story, not just good looks.</p>
      <p>Outside the studio I run the DiNusty Empire, a 3D art community built on one idea: we get better together. I also mentor environment artists and make courses through Academia of Talent.</p>
      <p class="cv-meta">Based in Malmö, Sweden · BFA, Media Arts &amp; Animation</p>
    </div>
  </div>

  <div class="cv-grid">
    <div>
      <h2>Experience</h2>
      <ul class="timeline">
{career_html}
      </ul>
    </div>
    <div>
      <h2>Skills</h2>
      {skills_html}
      <h2 class="tools-h">Tools</h2>
      <ul class="chips">{tools_html}</ul>
    </div>
  </div>
</section>"""
page("about/index.html", "About — JEREMY ESTRELLADO", about, "about",
     desc="About Jeremy Estrellado: Associate Art Director at Massive Entertainment, career history and skills.")

# ---------------- Stream ----------------
stream = banner("../images/site/unsplash-image-zpxKdH_xNSI.jpg", "Streaming", "Information on my streaming", "short") + """
<section class="page">
  <h2>Twitch Stream</h2>
  <p>Streaming schedule and project information</p>
  <iframe class="video" src="https://player.twitch.tv/?channel=dinusty&amp;parent=jeremye.dev&amp;parent=www.jeremye.dev&amp;parent=dinusty.github.io&amp;muted=true&amp;autoplay=false" title="DiNusty on Twitch" allowfullscreen loading="lazy"></iframe>
  <div class="stream-grid">
    <div>
      <h2>Current Project</h2>
      <p>I’m currently working on my own envisioning of the main temple in one of my favorite games, Shadow of the Colossus. It has been a long project but I have been really enjoying it.</p>
    </div>
    <div>
      <h2>Other Content</h2>
      <h3>Portfolio Reviews</h3>
      <p>Currently closed, but I will drop a link here to sign up to the queue for getting your portfolio reviewed.</p>
      <h3>Discord Critiques</h3>
      <p>During these streams we look at your work on Discord. The goal is to bring visibility to our community and its artists.</p>
    </div>
  </div>
</section>"""
page("stream/index.html", "Stream — JEREMY ESTRELLADO", stream, "stream")

# ---------------- Blog ----------------
blog = banner("../images/site/unsplash-image-zpxKdH_xNSI.jpg", "Blog", "", "short") + """
<section class="page">
  <a class="post-card" href="websitelaunch/index.html">
    <img src="../images/blog/Communities.png" alt="">
    <div>
      <p class="meta">News · Jeremy Estrellado · 3/6/25</p>
      <h3>Launch of my personal website / HUB</h3>
      <p>Hey everyone! I’m excited to announce the launch of my new website, Jeremye.dev. This platform brings together all my projects and activities in one place, making it easier for you to follow along and engage with my work.</p>
      <span class="more">Read More</span>
    </div>
  </a>
</section>"""
page("blog-news/index.html", "Blog — JEREMY ESTRELLADO", blog, "blog")

post = banner("../../images/site/unsplash-image-zpxKdH_xNSI.jpg", "Blog", "", "short") + """
<article class="page post">
  <h1>Launch of my personal website / HUB</h1>
  <p class="meta">News · Mar 6, 2025 · Written by Jeremy Estrellado</p>
  <p>Hey everyone! I’m excited to announce the launch of my new website, Jeremye.dev. This platform brings together all my projects and activities in one place, making it easier for you to follow along and engage with my work.</p>
  <img src="../../images/blog/Communities.png" alt="The communities and projects Jeremy is part of">
  <h2>What to find here</h2>
  <p><strong>Game Development &amp; Art Direction:</strong> I share updates on my latest projects, insights into my creative process, and lessons learned from my experience in the industry since joining in 2007. Art Direction is something new that I’m diving into professionally and I would like to take you along for the journey.</p>
  <p><strong>World-Building &amp; Design Thinking:</strong> Explore articles and resources focused on creating immersive, logically driven worlds for interactive experiences. While short right now, I plan to explore this type of content and this is where I would like to post it.</p>
  <p><strong>Educational Initiatives:</strong> Learn about my collaborations with various communities, including:</p>
  <ul>
    <li><strong>The DiNusty Empire:</strong> A 3D artist community dedicated to fostering continuous learning and improvement among artists. I created this quite a while back now. This is my main source of happiness when it comes to growing not just me but others. We become better together.</li>
    <li><strong>Projects:</strong> Discover other educational resources and programs I'm developing to support aspiring artists and developers. To touch on lightly right now, Academia of Talent with the owner of Lighting Bot, recently posting an Intro to Unreal Engine course.</li>
    <li><strong>Collaborations:</strong> Browse showcases of my past and ongoing projects, including new ventures and partnerships.</li>
  </ul>
  <h2>Stay Updated</h2>
  <p>For those interested in receiving occasional updates, I’ve introduced a newsletter you can subscribe to. Rest assured, I won't be posting excessively; updates will be rare but valuable. You can sign up with your email address in the Subscribe section at the bottom of the page.</p>
  <p>I invite you to visit Jeremye.dev and explore the content. Whether you're a fellow developer, artist, educator, or simply curious about my work, I hope you'll find something of interest.</p>
  <p>Thank you for your continued support, and I look forward to sharing more with you in the future.</p>
</article>"""
page("blog-news/websitelaunch/index.html", "Launch of my personal website — JEREMY ESTRELLADO", post, "blog")

# ---------------- 404 ----------------
nf = """<section class="banner short">
  <img src="/images/site/unsplash-image-zpxKdH_xNSI.jpg" alt="">
  <div class="inner"><h1>Page not found</h1><p class="sub"><a href="/">Go to the homepage</a></p></div>
</section>"""
page("404.html", "Page not found — JEREMY ESTRELLADO", nf)
p404 = os.path.join(OUT, "404.html")
t = open(p404).read()
for a, b in [('href="css/', 'href="/css/'), ('src="images/', 'src="/images/'), ('href="index.html', 'href="/index.html'), ('href="blog-news/', 'href="/blog-news/'), ('href="stream/', 'href="/stream/')]:
    t = t.replace(a, b)
open(p404, "w").write(t)
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built")

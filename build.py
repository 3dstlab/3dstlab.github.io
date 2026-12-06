from hashlib import sha256
from html import escape
from pathlib import Path

from content import NEWS, PUBLICATIONS, RESEARCH
from sections import ARCHIVE_SLUG, PRESENTATIONS_SLUG, SECTIONS, TEAM_SLUG


ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
NAVIGATION = (
    ("research", "Research"),
    ("professor", "Professor"),
    (TEAM_SLUG, "Team"),
    ("publications", "Publications"),
    (PRESENTATIONS_SLUG, "Presentations"),
    (ARCHIVE_SLUG, "Archive"),
    ("contact", "Contact"),
)
LAB = "3-Dimensional Stellarator and Tokamak Laboratory"


def header(prefix, page):
    links = []
    for slug, label in NAVIGATION:
        current = ' aria-current="page"' if page == slug else ""
        if page.startswith(f"{slug}/"):
            current = ' aria-current="location"'
        style = ' class="nav-contact"' if slug == "contact" else ""
        links.append(f'<a href="{prefix}{slug}/"{style}{current}>{label}</a>')

    return f"""
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="site-header">
      <div class="shell header-row">
        <a class="brand" href="{prefix}" aria-label="3DST Laboratory home">
          <img class="brand-emblem" src="{prefix}assets/3dst-mark.webp" width="192" height="192" alt="" decoding="async">
          <span class="brand-word">3DST<span>.</span></span>
          <span class="brand-caption">3 Dimensional Stellarator<br>&amp; Tokamak Laboratory</span>
        </a>
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" hidden>
          Menu <span class="menu-icon" aria-hidden="true"></span>
        </button>
        <nav class="main-nav" id="main-nav" aria-label="Main navigation">
          {"".join(links)}
        </nav>
      </div>
    </header>"""


def footer(prefix):
    return f"""
    <footer class="site-footer">
      <div class="shell footer-inner">
        <div>
          <a class="brand footer-brand" href="{prefix}" aria-label="3DST Laboratory home">
            <span class="brand-word">3DST<span>.</span></span>
          </a>
          <p>{escape(LAB)}<br>
          Department of Nuclear Engineering, Seoul National University</p>
        </div>
        <div class="footer-links">
          <a href="{prefix}contact/">Contact the lab</a>
        </div>
      </div>
    </footer>"""


def layout(title, description, body, page, asset_version):
    prefix = "../" * (page.count("/") + 1) if page else "./"
    body_class = ' class="home-page"' if not page else ""
    if page.startswith("research/"):
        body_class = ' class="research-topic"'
    full_title = f"{title} | 3DST Laboratory" if page else f"3DST Laboratory | {LAB}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#09101a">
  <title>{escape(full_title)}</title>
  <link rel="icon" href="{prefix}assets/favicon.png" type="image/png">
  <link rel="stylesheet" href="{prefix}assets/site.css?v={asset_version}">
  <script src="{prefix}assets/site.js?v={asset_version}" defer></script>
</head>
<body{body_class}>
  {header(prefix, page)}
  <main id="main-content" tabindex="-1">
    {body}
  </main>
  {footer(prefix)}
</body>
</html>
"""


def research_tile(item):
    slug = escape(item["id"])
    return f"""
    <article class="research-tile">
      <a href="./research/#{slug}">
        <div class="tile-image">
          <img src="./assets/{slug}.webp" alt="" width="920" height="520" loading="lazy">
        </div>
        <h3 class="tile-copy">{escape(item["title"])}</h3>
      </a>
      <p>{escape(item["summary"])}</p>
    </article>"""


def home():
    news = "".join(
        f'<li><time datetime="{escape(item["date"])}">{escape(item["date"].replace("-", "."))}</time>'
        f'<a href="./{ARCHIVE_SLUG}/#news-{escape(item["date"])}">{escape(item["title"])}</a></li>'
        for item in NEWS[:2]
    )
    publications = "".join(
        f'<li><span>{escape(str(item["year"]))} · {escape(item["journal"])}</span>'
        f'<a href="./publications/#paper-{number}">{escape(item["title"])}</a></li>'
        for number, item in enumerate(PUBLICATIONS[:2], start=1)
    )
    return f"""
    <section class="hero" aria-labelledby="home-title">
      <div class="shell hero-inner">
        <div class="hero-copy">
          <p class="eyebrow hero-kicker">Seoul National University</p>
          <h1 id="home-title">3DST LAB</h1>
          <p class="hero-description">We study how three-dimensional magnetic fields shape plasmas and use that understanding to design better stellarators and tokamaks.</p>
          <a class="primary-button" href="./research/">Explore our research</a>
        </div>
      </div>
      <figure class="hero-figure">
        <video class="hero-video" id="hero-video" width="1920" height="1080" loop muted playsinline preload="none"
               poster="./assets/lab-hero-poster.webp?v=1080p" aria-label="Stellarator research video">
          <source src="./assets/lab-hero.mp4?v=1080p" type="video/mp4">
        </video>
        <button class="hero-video-surface" type="button" aria-controls="hero-video"
                aria-label="Play background video" hidden></button>
      </figure>
    </section>

    <section class="home-research" aria-labelledby="research-overview-title">
      <div class="shell">
        <h2 id="research-overview-title">Research</h2>
        <div class="research-grid">{"".join(research_tile(item) for item in RESEARCH)}</div>
      </div>
    </section>

    <section class="home-about" aria-labelledby="about-title">
      <div class="shell about-grid">
        <div>
          <h2 id="about-title">About the lab</h2>
          <p>At the {escape(LAB)} (3DST), we develop models of magnetically confined plasmas that connect equilibrium, stability, and transport. We use experiments and collaborations to test those predictions and guide the design and operation of fusion devices.</p>
          <a class="text-link" href="./{TEAM_SLUG}/">Meet the team</a>
        </div>
        <img class="about-emblem" src="./assets/3dst-emblem-satin-v2.webp" width="768" height="768"
             alt="3DST laboratory emblem" loading="lazy" decoding="async">
      </div>
    </section>

    <section class="home-updates" aria-label="Publications and archive">
      <div class="shell updates-grid">
        <section aria-labelledby="home-publications">
          <div class="updates-heading">
            <h2 id="home-publications">Publications</h2>
            <a class="text-link" href="./publications/">Browse papers</a>
          </div>
          <ul class="updates-list">{publications}</ul>
        </section>
        <section aria-labelledby="home-news">
          <div class="updates-heading">
            <h2 id="home-news">Archive</h2>
            <a class="text-link" href="./{ARCHIVE_SLUG}/">View archive</a>
          </div>
          <ul class="updates-list">{news}</ul>
        </section>
      </div>
    </section>"""


def write_page(destination, html):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html, encoding="utf-8")


def write_redirect(source, destination, title, link_label):
    url = f"../{destination}/"
    write_page(
        DOCS / source / "index.html",
        f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | 3DST Laboratory</title>
  <link rel="canonical" href="{url}">
  <script>location.replace("{url}" + location.search + location.hash);</script>
  <noscript><meta http-equiv="refresh" content="0; url={url}"></noscript>
</head>
<body>
  <p><a href="{url}">{escape(link_label)}</a></p>
</body>
</html>
""",
    )


def main():
    assets = DOCS / "assets"
    asset_contents = b"\0".join((assets / name).read_bytes() for name in ("site.css", "site.js"))
    asset_version = sha256(asset_contents).hexdigest()[:12]
    write_page(
        DOCS / "index.html",
        layout(
            "Home",
            "The 3DST Laboratory at Seoul National University studies three-dimensional "
            "magnetic fields, plasma physics, and fusion reactor design.",
            home(),
            "",
            asset_version,
        ),
    )
    for slug, title, description, body in SECTIONS:
        write_page(DOCS / slug / "index.html", layout(title, description, body, slug, asset_version))
    write_redirect("news", ARCHIVE_SLUG, "Archive", "Open the Archive")
    write_redirect("family", TEAM_SLUG, "Team", "Open the Team page")
    write_redirect("people", TEAM_SLUG, "Team", "Open the Team page")
    (DOCS / ".nojekyll").touch()


if __name__ == "__main__":
    main()

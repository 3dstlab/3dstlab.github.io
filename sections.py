from datetime import date
from html import escape
from itertools import groupby
from pathlib import Path
from urllib.parse import quote

from content import (
    ALUMNI_GROUPS,
    NEWS,
    PEOPLE_GROUPS,
    PRESENTATION_CONFERENCES,
    PRESENTATIONS,
    PROFESSOR,
    PUBLICATIONS,
    RESEARCH,
)


ARCHIVE_SLUG = "archives"
PRESENTATIONS_SLUG = "presentations"
TEAM_SLUG = "team"
RESEARCH_AREAS = {area["id"]: area for area in RESEARCH}
TEAM_PROFILES = [
    (person, section)
    for section, groups in (("members", PEOPLE_GROUPS), ("alumni", ALUMNI_GROUPS))
    for group in groups
    for person in group["people"]
]
ALUMNI_PHOTOS = {
    path.stem.casefold().replace("_", "-").replace(" ", "-"): f"alumni/{path.name}"
    for path in sorted((Path(__file__).parent / "docs/assets/portraits/alumni").glob("*"))
    if path.is_file() and path.suffix.lower() in {".avif", ".jpeg", ".jpg", ".png", ".webp"}
}


def intro(title, eyebrow, description, *, portrait="", details=""):
    heading = f"""
        <p class="eyebrow">{escape(eyebrow)}</p>
        <h1>{escape(title)}</h1>
        <p class="lede">{escape(description)}</p>
    """
    hero_class = "interior-hero"
    shell_class = "shell"
    if portrait or details:
        hero_class += " professor-hero"
        shell_class += " professor-intro"
        heading = f'<div class="professor-heading">{heading}</div>{portrait}{details}'

    return f"""
    <header class="{hero_class}">
      <div class="{shell_class}">{heading}</div>
    </header>
    """


def body(content):
    return f'<div class="interior-body"><div class="shell">{content}</div></div>'


def anchor_nav(label, anchors):
    links = "".join(
        f'<a href="#{escape(anchor)}">{escape(title)}</a>' for anchor, title in anchors
    )
    return f'<nav class="anchor-nav" aria-label="{escape(label)}">{links}</nav>'


def research_card(area):
    identifier = escape(area["id"])
    title = escape(area["title"])
    topics = "".join(f"<li>{escape(topic)}</li>" for topic in area["topics"])
    return f"""
    <article class="detail-card" id="{identifier}" aria-labelledby="{identifier}-title">
      <div class="detail-art">
        <img src="../assets/{identifier}.webp" width="920" height="520"
             alt="" loading="lazy" decoding="async">
      </div>
      <div class="detail-copy">
        <h2 id="{identifier}-title"><a href="./{identifier}/">{title}</a></h2>
        <p>{escape(area["overview"])}</p>
        <ul class="topic-list" aria-label="Research topics">{topics}</ul>
      </div>
    </article>
    """


def research_page():
    description = (
        "We study how three-dimensional magnetic fields shape plasmas and use that understanding "
        "to design, control, and optimize fusion devices."
    )
    anchors = [(area["id"], area["title"]) for area in RESEARCH]
    cards = "".join(research_card(area) for area in RESEARCH)
    content = f"""
    {anchor_nav('Research areas', anchors)}
    <div class="detail-grid">{cards}</div>
    <p class="interior-note">Research artwork is conceptual.</p>
    """
    return description, intro("Research", "Magnetic confinement fusion", description) + body(content)


def research_topic_page(area):
    identifier = escape(area["id"])
    description = area["description"]
    focus = "".join(
        f'<section class="page-section"><h2>{escape(heading)}</h2><p>{escape(explanation)}</p></section>'
        for heading, explanation in area["focus"]
    )
    reading = "".join(
        f'<li><a class="text-link" href="{escape(url)}">{escape(label)}</a></li>'
        for label, url in area["reading"]
    )
    content = f"""
    <nav class="anchor-nav" aria-label="Research navigation">
      <a href="../#{identifier}"><span aria-hidden="true">←</span> Back to Research</a>
    </nav>
    <div class="topic-layout">
      <figure class="topic-art">
        <img src="../../assets/{identifier}.webp" width="920" height="520" alt="" decoding="async">
        <figcaption>Conceptual illustration</figcaption>
      </figure>
      <div class="topic-sections section-stack">
        {focus}
        <section class="page-section" aria-labelledby="related-research">
          <h2 id="related-research">Related research</h2>
          <ul class="topic-reading" role="list">{reading}</ul>
        </section>
      </div>
    </div>
    """
    return description, intro(area["title"], "Research", description) + body(content)


def contact_link(email):
    return f'<a class="text-link" href="mailto:{escape(email)}">{escape(email)}</a>'


def professor_portrait():
    filename = PROFESSOR.get("photo")
    if not filename:
        return ""
    source = quote(filename, safe="")
    return (
        f'<img class="professor-portrait" src="../assets/portraits/{source}" '
        'width="520" height="728" alt="" decoding="async">'
    )


def portrait_filename(person):
    return person.get("photo") or ALUMNI_PHOTOS.get(person["slug"])


def member_metadata(person, *, research_prefix=None):
    items = []
    if email := person.get("email"):
        address = escape(email)
        items.append(f'<a class="member-email" href="mailto:{address}">{address}</a>')
    if group := person.get("research_group"):
        area = RESEARCH_AREAS[group]
        label = escape(area["group_label"])
        if research_prefix is None:
            items.append(f'<span class="member-group-badge">{label}</span>')
        else:
            items.append(
                f'<a class="member-group-badge" href="{research_prefix}research/{escape(group)}/" '
                f'title="{escape(area["title"])}">{label}</a>'
            )
    return f'<div class="member-meta">{"".join(items)}</div>' if items else ""


def people_grid(people):
    cards = []
    for person in people:
        name = escape(person["name"])
        slug = escape(person["slug"])
        role = person.get("role") or person.get("degree_summary")
        detail = person.get("thesis_summary") or person.get("current_institution")
        photo = quote(portrait_filename(person) or "placeholder.webp")
        role_text = f'<p class="person-role">{escape(role)}</p>' if role else ""
        detail_text = f"<p>{escape(detail)}</p>" if detail else ""
        cards.append(f"""
        <li class="person">
          <img class="person-photo" src="../assets/portraits/{photo}" width="540" height="405"
               alt="" loading="lazy" decoding="async">
          <div class="person-copy">
            <h4 id="person-{slug}"><a class="person-link" href="./{slug}/">{name}</a></h4>
            {member_metadata(person)}
            {role_text}
            {detail_text}
          </div>
          <span class="person-arrow" aria-hidden="true">→</span>
        </li>
        """)
    return '<ul class="people-grid">' + "".join(cards) + "</ul>"


def people_groups(groups):
    return "".join(
        f"""
        <div class="people-group">
          <h3>{escape(group['title'])}</h3>
          {people_grid(group['people'])}
        </div>
        """
        for group in groups
    )


def team_page():
    description = "Meet the researchers advancing three-dimensional plasma physics at 3DST."
    anchors = [("members", "Members"), ("alumni", "Alumni")]
    photo_note = (
        '<p class="roster-note">A sample image marks profiles without a photo.</p>'
        if any(not portrait_filename(person) for person, _ in TEAM_PROFILES)
        else ""
    )
    content = f"""
    <div class="section-stack">
      <section class="page-section" id="members" aria-labelledby="members-title">
        {anchor_nav('Roster sections', anchors)}
        <h2 id="members-title">Members</h2>
        {photo_note}
        {people_groups(PEOPLE_GROUPS)}
      </section>
      <section class="page-section" id="alumni" aria-labelledby="alumni-title">
        <h2 id="alumni-title">Alumni</h2>
        {people_groups(ALUMNI_GROUPS)}
      </section>
    </div>
    """
    return description, intro("Team", "Laboratory team", description) + body(content)


def professor_page():
    description = f"Professor {PROFESSOR['name']} studies magnetic confinement fusion at Seoul National University."
    research = "".join(f"<p>{escape(paragraph)}</p>" for paragraph in PROFESSOR["bio"])
    appointments = "".join(
        f'<li><strong>{escape(role)}</strong><span>{escape(institution)} · {escape(years)}</span></li>'
        for role, institution, years in PROFESSOR["appointments"]
    )
    degrees = "".join(
        f'<li><time datetime="{escape(year)}">{escape(year)}</time>'
        f'<strong>{escape(degree)}</strong><span>{escape(institution)}</span></li>'
        for degree, institution, year in PROFESSOR["education"]
    )
    education = f"""
    <section class="professor-education" aria-labelledby="professor-education">
      <h2 id="professor-education">Education</h2>
      <ol role="list">{degrees}</ol>
    </section>
    """
    awards = "".join(professor_award(award) for award in PROFESSOR["awards"])
    papers = "".join(
        publication_card(number, paper, heading_level=3, highlighted_authors=(PROFESSOR["name"], "J.-K. Park"))
        for number, paper in enumerate(PROFESSOR["selected_publications"], start=1)
    )
    content = f"""
    <nav class="anchor-nav" aria-label="Professor profile">
      <a href="#honors">Awards &amp; Honors</a>
      <a href="#selected-publications">Selected Publications</a>
    </nav>
    <div class="section-stack">
      <div class="professor-layout">
        <section class="page-section" aria-labelledby="professor-research">
          <h2 id="professor-research">Research and Career</h2>
          <div class="professor-bio">{research}</div>
          <div class="contact-links">{contact_link(PROFESSOR['email'])}</div>
        </section>
        <section class="page-section" aria-labelledby="professor-appointments">
          <h2 id="professor-appointments">Appointments</h2>
          <ul class="professor-appointments">{appointments}</ul>
        </section>
      </div>
      <section class="page-section" id="honors" aria-labelledby="professor-honors">
        <h2 id="professor-honors">Awards &amp; Honors</h2>
        <ol class="professor-awards" role="list">{awards}</ol>
      </section>
      <section class="page-section" id="selected-publications" aria-labelledby="professor-publications">
        <h2 id="professor-publications">Selected Publications</h2>
        <div class="publication-list">{papers}</div>
      </section>
    </div>
    """
    hero = intro(
        PROFESSOR["name"],
        "Professor",
        PROFESSOR["affiliation"],
        portrait=professor_portrait(),
        details=education,
    )
    return description, hero + body(content)


def professor_award(award):
    note = award.get("description")
    description = f'<p class="award-description">{escape(note)}</p>' if note else ""
    year = escape(award["year"])
    return f"""
    <li>
      <time datetime="{year}">{year}</time>
      <div>
        <h3>{escape(award['title'])}</h3>
        <p>{escape(award['organization'])}</p>
        {description}
      </div>
    </li>
    """


def publication_card(number, publication, *, heading_level=2, highlighted_authors=()):
    citation = publication.get("citation")
    if citation is None:
        citation = f"{publication['year']} · {publication['journal']}"
    authors = []
    for name in publication["authors"].split(", "):
        credit = name.removeprefix("and ")
        if credit in highlighted_authors:
            conjunction = "and " if name.startswith("and ") else ""
            authors.append(f"{conjunction}<strong>{escape(credit)}</strong>")
        else:
            authors.append(escape(name))
    return f"""
    <article class="publication-item" id="paper-{number}" data-publication-entry>
      <p class="publication-meta">{escape(citation)}</p>
      <h{heading_level}><a href="{escape(publication['source'])}">{escape(publication['title'])}</a></h{heading_level}>
      <p class="publication-byline">{', '.join(authors)}</p>
    </article>
    """


def publications_page():
    description = "Browse selected papers from the laboratory on plasma physics and fusion research."
    papers = "".join(publication_card(number, paper) for number, paper in enumerate(PUBLICATIONS, start=1))
    count = len(PUBLICATIONS)
    content = f"""
    <form class="publication-search" role="search" aria-label="Search publications" data-publication-form hidden>
      <label for="publication-query">Filter publications</label>
      <div class="search-controls">
        <input type="search" id="publication-query" name="q" placeholder="Title, author, journal, or year"
          aria-controls="publication-results" data-publication-search>
        <button type="button" data-publication-reset>Clear</button>
      </div>
      <p class="publication-count" data-publication-count aria-live="polite">{count} publications</p>
    </form>
    <div class="publication-list" id="publication-results" data-publication-list>{papers}</div>
    <p class="interior-note" data-publication-empty hidden>No publications match your search.</p>
    """
    return description, intro("Publications", "Research output", description) + body(content)


def presentation_item(item, conference, highlighted_authors, *, heading_level, author_links, highlight_group):
    start = date.fromisoformat(conference["start_date"])
    timing = f'<time datetime="{start.isoformat()}">{start.day} {start:%b}</time>'
    if end_date := conference.get("end_date"):
        end = date.fromisoformat(end_date)
        first_day = f"{start.day}" if start.month == end.month else f"{start.day} {start:%b}"
        timing = (
            f'<time datetime="{start.isoformat()}">{first_day}</time>–'
            f'<time datetime="{end.isoformat()}">{end.day} {end:%b}</time>'
        )
    badges = " ".join(f'<span class="presentation-format">{escape(label)}</span>' for label in item["formats"])

    authors = []
    for name in item["authors"]:
        author = escape(name)
        if href := author_links.get(name):
            author = f'<a class="presentation-author-link" href="{escape(href)}">{author}</a>'
        if name in highlighted_authors:
            author = f"<strong>{author}</strong>"
        authors.append(author)
    byline = ", ".join(authors)
    if group := item.get("represented_group"):
        group_credit = f"on behalf of {escape(group)}"
        byline += f" <strong>{group_credit}</strong>" if highlight_group else f" {group_credit}"
    if note := item.get("author_note"):
        byline += f" {escape(note)}"

    return f"""
    <li class="presentation-item">
      <p class="presentation-meta">
        <span class="presentation-date">{timing}</span>
        <span class="presentation-formats">{badges}</span>
        <span class="presentation-event">
          <span class="presentation-conference">{escape(conference['name'])}</span> ·&nbsp;<span class="presentation-location">{escape(conference['location'])}</span>
        </span>
      </p>
      <h{heading_level}>{escape(item['title'])}</h{heading_level}>
      <p class="presentation-context">{byline}</p>
    </li>
    """


def presentation_archive(presentations, *, author_links=None, profile_author=None):
    links = author_links or {}
    is_profile = profile_author is not None
    highlighted_authors = {profile_author} if is_profile else set(links)
    year_heading_level = 3 if is_profile else 2
    entries = [(PRESENTATION_CONFERENCES[item["conference"]], item) for item in presentations]
    entries.sort(key=lambda entry: entry[0]["start_date"], reverse=True)
    sections = []
    for year, items in groupby(entries, key=lambda entry: entry[0]["start_date"][:4]):
        records = "".join(
            presentation_item(
                item, conference, highlighted_authors,
                heading_level=year_heading_level + 1, author_links=links, highlight_group=not is_profile,
            )
            for conference, item in items
        )
        sections.append(f"""
        <section class="presentation-year" aria-labelledby="presentations-{year}">
          <h{year_heading_level} id="presentations-{year}">{year}</h{year_heading_level}>
          <ul class="presentation-list">{records}</ul>
        </section>
        """)
    return f'<div class="presentation-archive">{"".join(sections)}</div>'


def presentations_page():
    description = "Selected research presentations by the 3DST Laboratory at conferences and symposia."
    author_links = {
        person["name"].removeprefix("Dr. "): f"../{TEAM_SLUG}/{person['slug']}/"
        for person, _ in TEAM_PROFILES
    }
    author_links[PROFESSOR["name"]] = "../professor/"
    highlighted_authors = set(author_links)
    talks_by_conference = {}
    for item in PRESENTATIONS:
        talks_by_conference.setdefault(item["conference"], []).append(item)

    ordered_conferences = sorted(
        ((key, PRESENTATION_CONFERENCES[key]) for key in talks_by_conference),
        key=lambda entry: entry[1]["start_date"], reverse=True,
    )
    years = []
    for year, entries in groupby(ordered_conferences, key=lambda entry: entry[1]["start_date"][:4]):
        conferences = []
        for key, conference in entries:
            talks = talks_by_conference[key]
            records = "".join(
                presentation_item(
                    item, conference, highlighted_authors,
                    heading_level=4, author_links=author_links, highlight_group=True,
                )
                for item in talks
            )
            presentation_count = f"{len(talks)} {'presentation' if len(talks) == 1 else 'presentations'}"
            conferences.append(f"""
            <details class="presentation-conference-disclosure">
              <summary>
                <h3 class="presentation-disclosure-heading">
                  <span>{escape(conference['name'])} <span class="presentation-disclosure-location">·&nbsp;{escape(conference['location'])}</span></span>
                  <span class="presentation-disclosure-count">{presentation_count}</span>
                </h3>
              </summary>
              <ul class="presentation-list">{records}</ul>
            </details>
            """)

        conference_count = f"{len(conferences)} {'conference' if len(conferences) == 1 else 'conferences'}"
        years.append(f"""
        <details class="presentation-year-disclosure" id="presentations-{year}">
          <summary>
            <h2 class="presentation-disclosure-heading">
              <span>{year}</span>
              <span class="presentation-disclosure-count">{conference_count}</span>
            </h2>
          </summary>
          <div class="presentation-conference-list">{"".join(conferences)}</div>
        </details>
        """)

    content = f'<div class="presentation-index">{"".join(years)}</div>'
    return description, intro("Presentations", "Talks and posters", description) + body(content)


def member_page(person, roster_section):
    name = person["name"]
    author = name.removeprefix("Dr. ")
    photo = quote(portrait_filename(person) or "placeholder.webp")
    degree_summary = ""
    if roster_section == "alumni":
        thesis = person.get("thesis")
        thesis_subject = "thesis, " if thesis else ""
        description = f"Current institution, {thesis_subject}research publications, and conference presentations for {name}, a 3DST graduate."
        publications_heading, presentations_heading = "Research Publications", "Conference Presentations"
        institution = escape(person["current_institution"])
        if position := person.get("current_position"):
            institution += f"<br>{escape(position)}"
        profile_details = f"""<section class="page-section" aria-labelledby="alumni-institution">
          <h2 id="alumni-institution">Current Institution</h2>
          <p class="member-profile-note">{institution}</p>
        </section>"""
        if thesis:
            profile_details += f"""
        <section class="page-section" aria-labelledby="alumni-thesis">
          <h2 id="alumni-thesis">Thesis</h2>
          <p class="member-profile-note">{escape(thesis)}</p>
        </section>"""
        if degree := person.get("degree_summary"):
            degree_summary = escape(degree)
            if note := person.get("degree_note"):
                degree_summary += f"<br>{escape(note)}"
            degree_summary = f'\n          <p class="lede member-degree">{degree_summary}</p>'
    else:
        description = f"Research interests, education, publications, and presentations for {name} at the 3DST Laboratory."
        publications_heading, presentations_heading = "Publications", "Presentations"
        education = "".join(
            f'<li><strong>{escape(program)}</strong><span>{escape(institution)}</span>'
            + (f'<span class="member-education-period">{escape(period)}</span>' if period else "")
            + "</li>"
            for program, institution, period in person.get("education", [])
        )
        education_content = (
            f'<ul class="member-education">{education}</ul>' if education
            else '<p class="member-profile-note">Education details pending.</p>'
        )
        profile_details = f"""<section class="page-section" aria-labelledby="member-interests">
          <h2 id="member-interests">Research Interests</h2>
          <p class="member-profile-note">{escape(person['interest'])}</p>
        </section>
        <section class="page-section" aria-labelledby="member-education">
          <h2 id="member-education">Education</h2>
          {education_content}
        </section>"""
    papers = "".join(
        publication_card(number, paper, heading_level=3, highlighted_authors=(author_credit,))
        for number, paper in enumerate(PUBLICATIONS, start=1)
        if (author_credit := paper.get("member_authors", {}).get(person["slug"]))
    )
    publication_content = (
        f'<div class="publication-list">{papers}</div>' if papers
        else '<p class="member-profile-note">No publications listed in the lab catalog.</p>'
    )
    presentations = [item for item in PRESENTATIONS if author in item["authors"]]
    presentation_content = (
        presentation_archive(presentations, profile_author=author) if presentations
        else '<p class="member-profile-note">No presentations listed in the lab catalog.</p>'
    )
    identity = f"""
    <header class="interior-hero member-hero">
      <div class="shell member-intro">
        <div>
          <a class="member-back" href="../#{roster_section}">← Team</a>
          <h1>{escape(name)}</h1>{degree_summary}{member_metadata(person, research_prefix='../../')}
        </div>
        <img class="member-portrait" src="../../assets/portraits/{photo}" width="540" height="405"
             alt="" decoding="async">
      </div>
    </header>
    """
    content = f"""
    <div class="member-profile">
      <div class="member-profile-column">
        {profile_details}
      </div>
      <div class="member-profile-column">
        <section class="page-section" aria-labelledby="member-publications">
          <h2 id="member-publications">{publications_heading}</h2>
          {publication_content}
        </section>
        <section class="page-section" aria-labelledby="member-presentations">
          <h2 id="member-presentations">{presentations_heading}</h2>
          {presentation_content}
        </section>
      </div>
    </div>
    """
    return description, identity + body(content)


def news_gallery(gallery):
    photos = []
    for filename, alt, width, height in gallery["photos"]:
        url = f'../assets/news/{quote(filename, safe="")}'
        photos.append(f"""
          <a href="{url}">
            <img src="{url}" alt="{escape(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async">
          </a>
        """)
    column_style = ""
    if 2 <= len(photos) <= 3:
        columns = " ".join(f"minmax(0, {width / height:.5f}fr)" for _, _, width, height in gallery["photos"])
        column_style = f' style="--news-photo-columns: {columns}"'
    return f"""
        <figure class="news-gallery">
          <div class="news-gallery-photos"{column_style}>{"".join(photos)}</div>
          <figcaption>{escape(gallery["caption"])}</figcaption>
        </figure>
    """


def news_item(item):
    item_date = date.fromisoformat(item["date"])
    title = escape(item["title"])
    summary = item.get("summary")
    summary_text = f"<p>{escape(summary)}</p>" if summary else ""
    link_text = ""
    if link := item.get("link"):
        label, url = link
        link_text = f'<p><a class="text-link" href="{escape(url)}">{escape(label)}</a></p>'
    copy = f"""<h2>{title}</h2>
        {summary_text}
        {link_text}"""
    if gallery := item.get("gallery"):
        copy = f"""<details class="news-disclosure">
          <summary>
            <h2>{title} <span class="news-photo-label">Photos</span></h2>
          </summary>
          {summary_text}
          {link_text}{news_gallery(gallery)}
        </details>"""
    return f"""
    <article class="news-item" id="news-{item_date.isoformat()}">
      <time class="news-date" datetime="{item_date.isoformat()}">{item_date:%d %b %Y}</time>
      <div class="news-copy">
        {copy}
      </div>
    </article>
    """


def news_page():
    description = "Conference news, awards, lab events, and videos from 3DST."
    items = "".join(news_item(item) for item in NEWS)
    content = f"""
    <div class="news-list">{items}</div>
    """
    return description, intro("Archive", "Lab updates", description) + body(content)


def contact_page():
    description = "Get in touch or find the lab on Seoul National University's Gwanak campus."
    map_url = "https://www.google.com/maps/search/?api=1&amp;query=Seoul+National+University+Building+36"
    content = f"""
    <div class="contact-grid">
      <section class="contact-card" aria-labelledby="visit-title">
        <h2 id="visit-title">Visit the lab</h2>
        <address>
          Department of Nuclear Engineering<br>
          Seoul National University<br>
          Building 36, Rooms 205 and 201<br>
          1 Gwanak-ro, Gwanak-gu, Seoul, South Korea
        </address>
        <div class="contact-links">
          <a class="text-link" href="{map_url}">View campus map</a>
        </div>
      </section>
      <section class="contact-card" aria-labelledby="email-title">
        <h2 id="email-title">Write to us</h2>
        <dl>
          <dt>Professor {escape(PROFESSOR['name'])}</dt>
          <dd>{contact_link(PROFESSOR['email'])}</dd>
          <dt>Lab representative</dt>
          <dd>{contact_link('goraering@snu.ac.kr')}</dd>
        </dl>
      </section>
    </div>
    """
    return description, intro("Contact", "Seoul National University", description) + body(content)


SECTIONS = [
    ("research", "Research", *research_page()),
    *((f"research/{area['id']}", area["title"], *research_topic_page(area)) for area in RESEARCH),
    (TEAM_SLUG, "Team", *team_page()),
    *((f"{TEAM_SLUG}/{person['slug']}", person["name"], *member_page(person, roster_section))
      for person, roster_section in TEAM_PROFILES),
    ("professor", "Professor Jong-Kyu Park", *professor_page()),
    ("publications", "Publications", *publications_page()),
    (PRESENTATIONS_SLUG, "Presentations", *presentations_page()),
    (ARCHIVE_SLUG, "Archive", *news_page()),
    ("contact", "Contact", *contact_page()),
]

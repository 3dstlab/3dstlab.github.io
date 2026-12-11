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
PROFESSOR_PUBLICATION_NAMES = (PROFESSOR["name"], "J.-K. Park")
PRESENTATION_FORMAT_ORDER = {"Oral": 0, "Poster": 1}
FIRST_AUTHOR_BADGE = '<span class="first-author-badge">First author</span>'
TEAM_PROFILES = [
    (person, section)
    for section, groups in (("members", PEOPLE_GROUPS), ("alumni", ALUMNI_GROUPS))
    for group in groups
    for person in group["people"]
]
MEMBER_SLUGS = {person["slug"] for person, section in TEAM_PROFILES if section == "members"}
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


def member_metadata(person, *, profile_prefix=None):
    items = []
    if email := person.get("email"):
        address = escape(email)
        if profile_prefix is None:
            items.append(f'<span class="member-email">{address}</span>')
        else:
            items.append(f'<a class="member-email" href="mailto:{address}">{address}</a>')
    primary_group = person.get("research_group")
    groups = person.get("research_groups", (primary_group,) if primary_group else ())
    badges = []
    for group in groups:
        area = RESEARCH_AREAS[group]
        label = escape(area["group_label"])
        if profile_prefix is None:
            badges.append(f'<span class="member-group-badge">{label}</span>')
        else:
            badges.append(
                f'<a class="member-group-badge" href="{profile_prefix}research/{escape(group)}/" '
                f'title="{escape(area["title"])}">{label}</a>'
            )
    if len(badges) > 1:
        items.append(f'<div class="member-group-badges">{"".join(badges)}</div>')
    elif badges:
        items.extend(badges)
    elif person["slug"] in MEMBER_SLUGS:
        items.append('<span class="member-group-badge">TBD</span>')
    return f'<div class="member-meta">{"".join(items)}</div>' if items else ""


def member_profile_links(person):
    links = []
    for field, label in (("orcid", "ORCID"), ("scholar", "Google Scholar")):
        if url := person.get(field):
            links.append(f'<a href="{escape(url)}">{label}</a>')
    return f'<div class="member-profile-links">{"".join(links)}</div>' if links else ""


def people_grid(people):
    cards = []
    for person in people:
        name = escape(person["name"])
        slug = escape(person["slug"])
        degree = person.get("roster_degree")
        position = person.get("roster_position")
        photo = quote(portrait_filename(person) or "placeholder.webp")
        degree_text = f'<p class="person-role">{escape(degree)}</p>' if degree else ""
        position_text = f"<p>{escape(position)}</p>" if position else ""
        cards.append(f"""
        <li class="person">
          <img class="person-photo" src="../assets/portraits/{photo}" width="540" height="405"
               alt="" loading="lazy" decoding="async">
          <div class="person-copy">
            <h4 id="person-{slug}"><a class="person-link" href="./{slug}/">{name}</a></h4>
            {member_metadata(person)}
            {degree_text}
            {position_text}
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
        publication_card(number, paper, heading_level=3, highlighted_authors=PROFESSOR_PUBLICATION_NAMES)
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


def publication_card(number, publication, *, heading_level=2, highlighted_authors=(), author_links=None, first_author=False):
    citation = publication.get("citation")
    if citation is None:
        citation = f"{publication['year']} · {publication['journal']}"
    authors = []
    links = author_links or {}
    for name in publication["authors"].split(", "):
        credit = name.removeprefix("and ")
        author = escape(credit)
        href = links.get(credit)
        if href:
            author = f'<a class="publication-author-link" href="{escape(href)}">{author}</a>'
        if href or credit in highlighted_authors:
            author = f"<strong>{author}</strong>"
        conjunction = "and " if name.startswith("and ") else ""
        authors.append(f"{conjunction}{author}")
    badge = f" {FIRST_AUTHOR_BADGE}" if first_author else ""
    return f"""
    <article class="publication-item" id="paper-{number}" data-publication-entry>
      <p class="publication-meta">{escape(citation)}{badge}</p>
      <h{heading_level}><a href="{escape(publication['source'])}">{escape(publication['title'])}</a></h{heading_level}>
      <p class="publication-byline">{', '.join(authors)}</p>
    </article>
    """


def publication_author_links(paper):
    links = {
        credit: f"../{TEAM_SLUG}/{slug}/"
        for slug, credit in paper.get("member_authors", {}).items()
    }
    links.update(dict.fromkeys(PROFESSOR_PUBLICATION_NAMES, "../professor/"))
    return links


def publication_archive(publications, *, member_slug=None):
    is_profile = member_slug is not None
    entries = []
    for number, paper in enumerate(publications, start=1):
        author_credit = paper.get("member_authors", {}).get(member_slug)
        if not is_profile or author_credit:
            entries.append((number, paper, author_credit))
    if is_profile and not entries:
        return ""

    year_heading_level = 3 if is_profile else 2
    list_attributes = '' if is_profile else ' id="publication-results" data-publication-list'
    year_attributes = '' if is_profile else ' data-publication-year'
    entries.sort(key=lambda entry: entry[1]["year"], reverse=True)
    years = []
    for year, items in groupby(entries, key=lambda entry: entry[1]["year"]):
        papers = "".join(
            publication_card(
                number, paper, heading_level=year_heading_level + 1,
                highlighted_authors=(author_credit,) if author_credit else (),
                author_links=None if is_profile else publication_author_links(paper),
                first_author=is_profile and paper["authors"].split(", ", 1)[0] == author_credit,
            )
            for number, paper, author_credit in items
        )
        years.append(f"""
        <details class="publication-year-disclosure" id="publications-{escape(year)}"{year_attributes}>
          <summary><h{year_heading_level}>{escape(year)}</h{year_heading_level}></summary>
          <div class="publication-year-list">{papers}</div>
        </details>
        """)
    return f'<div class="publication-index"{list_attributes}>{"".join(years)}</div>'


def publications_page():
    description = "Browse selected papers from the laboratory on plasma physics and fusion research."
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
    {publication_archive(PUBLICATIONS)}
    <p class="interior-note" data-publication-empty hidden>No publications match your search.</p>
    """
    return description, intro("Publications", "Research output", description) + body(content)


def presentation_format_rank(label):
    return PRESENTATION_FORMAT_ORDER.get(label, len(PRESENTATION_FORMAT_ORDER))


def presentation_sort_key(item):
    given_name, _, surname = item["authors"][0].casefold().rpartition(" ")
    format_rank = min(map(presentation_format_rank, item["formats"]), default=len(PRESENTATION_FORMAT_ORDER))
    return format_rank, surname, given_name


def presentation_date(conference):
    start = date.fromisoformat(conference["start_date"])
    timing = f'<time datetime="{start.isoformat()}">{start.day} {start:%b}</time>'
    if end_date := conference.get("end_date"):
        end = date.fromisoformat(end_date)
        first_day = f"{start.day}" if start.month == end.month else f"{start.day} {start:%b}"
        timing = (
            f'<time datetime="{start.isoformat()}">{first_day}</time>–'
            f'<time datetime="{end.isoformat()}">{end.day} {end:%b}</time>'
        )
    return timing


def presentation_item(item, conference, highlighted_authors, *, heading_level, author_links, profile_author=None):
    badges = " ".join(
        f'<span class="presentation-format">{escape(label)}</span>'
        for label in sorted(item["formats"], key=presentation_format_rank)
    )
    if profile_author == item["authors"][0]:
        badges = f"{badges} {FIRST_AUTHOR_BADGE}"
    formats = f'<span class="presentation-formats">{badges}</span>'
    metadata = formats
    if profile_author is None:
        metadata = f"""
        <span class="presentation-date">{presentation_date(conference)}</span>
        {formats}
        <span class="presentation-event">
          <span class="presentation-conference">{escape(conference['name'])}</span> ·&nbsp;<span class="presentation-location">{escape(conference['location'])}</span>
        </span>"""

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
        byline += f" <strong>{group_credit}</strong>" if profile_author is None else f" {group_credit}"
    if note := item.get("author_note"):
        byline += f" {escape(note)}"

    return f"""
    <li class="presentation-item">
      <p class="presentation-meta">{metadata}</p>
      <h{heading_level} class="presentation-title">{escape(item['title'])}</h{heading_level}>
      <p class="presentation-context">{byline}</p>
    </li>
    """


def presentation_archive(presentations, *, author_links=None, profile_author=None):
    is_profile = profile_author is not None
    links = {} if is_profile else author_links or {}
    highlighted_authors = {profile_author} if is_profile else set(links)
    year_heading_level = 3 if is_profile else 2
    conference_heading_level = year_heading_level + 1
    talks_by_conference = {}
    for item in presentations:
        talks_by_conference.setdefault(item["conference"], []).append(item)

    ordered_conferences = sorted(
        ((key, PRESENTATION_CONFERENCES[key]) for key in talks_by_conference),
        key=lambda entry: entry[1]["start_date"], reverse=True,
    )
    years = []
    for year, entries in groupby(ordered_conferences, key=lambda entry: entry[1]["start_date"][:4]):
        conferences = []
        for key, conference in entries:
            records = "".join(
                presentation_item(
                    item, conference, highlighted_authors,
                    heading_level=conference_heading_level + 1,
                    author_links=links, profile_author=profile_author,
                )
                for item in sorted(talks_by_conference[key], key=presentation_sort_key)
            )
            timing = (
                f'<span class="presentation-disclosure-location">·&nbsp;'
                f'<span class="presentation-date">{presentation_date(conference)}</span></span>'
                if is_profile else ""
            )
            heading = f"""<h{conference_heading_level}>
                {escape(conference['name'])}
                <span class="presentation-disclosure-location">·&nbsp;{escape(conference['location'])}</span>
                {timing}
              </h{conference_heading_level}>"""
            if is_profile:
                conferences.append(f"""
            <section class="profile-conference">
              {heading}
              <ul class="presentation-list">{records}</ul>
            </section>
            """)
            else:
                conferences.append(f"""
            <details class="presentation-conference-disclosure">
              <summary>{heading}</summary>
              <ul class="presentation-list">{records}</ul>
            </details>
            """)

        years.append(f"""
        <details class="presentation-year-disclosure" id="presentations-{year}">
          <summary>
            <h{year_heading_level}>{year}</h{year_heading_level}>
          </summary>
          <div class="presentation-conference-list">{"".join(conferences)}</div>
        </details>
        """)

    return f'<div class="presentation-index">{"".join(years)}</div>'


def presentations_page():
    description = "Selected research presentations by the 3DST Laboratory at conferences and symposia."
    author_links = {
        person["name"].removeprefix("Dr. "): f"../{TEAM_SLUG}/{person['slug']}/"
        for person, _ in TEAM_PROFILES
    }
    author_links[PROFESSOR["name"]] = "../professor/"
    content = presentation_archive(PRESENTATIONS, author_links=author_links)
    return description, intro("Presentations", "Talks and posters", description) + body(content)


def member_page(person, roster_section):
    name = person["name"]
    author = name.removeprefix("Dr. ")
    photo = quote(portrait_filename(person) or "placeholder.webp")
    profile_summary = ""
    profile_details = ""
    profile_class = "member-profile"
    if roster_section == "alumni":
        profile_class += " alumni-profile"
        thesis = person.get("thesis")
        thesis_subject = "thesis, " if thesis else ""
        description = f"Current institution, {thesis_subject}research publications, and conference presentations for {name}, a 3DST graduate."
        publications_heading, presentations_heading = "Research Publications", "Conference Presentations"
        degree = person.get("profile_degree", person["roster_degree"])
        profile_summary = f"""
          <div class="alumni-summary">
            <p class="alumni-degree">{escape(degree)}</p>
            <p>{escape(person['current_affiliation'])}</p>
          </div>"""
        if thesis:
            profile_details = f"""<section class="page-section" aria-labelledby="alumni-thesis">
          <h2 id="alumni-thesis">Thesis</h2>
          <p class="alumni-thesis-title">{escape(thesis)}</p>
        </section>"""
    else:
        description = f"Research interests, education, publications, and presentations for {name} at the 3DST Laboratory."
        publications_heading, presentations_heading = "Publications", "Presentations"
        education = "".join(
            f'<li><strong>{escape(program)}</strong>'
            + (f'<span>{escape(institution)}</span>' if institution else "")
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
    papers = publication_archive(PUBLICATIONS, member_slug=person["slug"])
    work_sections = []
    if papers:
        work_sections.append(f"""
        <section class="page-section" aria-labelledby="member-publications">
          <h2 id="member-publications">{publications_heading}</h2>
          {papers}
        </section>""")
    presentations = [item for item in PRESENTATIONS if author in item["authors"]]
    if presentations:
        work_sections.append(f"""
        <section class="page-section" aria-labelledby="member-presentations">
          <h2 id="member-presentations">{presentations_heading}</h2>
          {presentation_archive(presentations, profile_author=author)}
        </section>""")
    identity = f"""
    <header class="interior-hero member-hero">
      <div class="shell member-intro">
        <div>
          <a class="member-back" href="../#{roster_section}">← Team</a>
          <h1>{escape(name)}</h1>{profile_summary}{member_metadata(person, profile_prefix='../../')}
          {member_profile_links(person)}
        </div>
        <img class="member-portrait" src="../../assets/portraits/{photo}" width="540" height="405"
             alt="" decoding="async">
      </div>
    </header>
    """
    details_column = ""
    if profile_details:
        details_column = f"""
      <div class="member-profile-column">
        {profile_details}
      </div>"""
    content = details_column
    if work_sections:
        content = f"""
    <div class="{profile_class}">{details_column}
      <div class="member-profile-column">{"".join(work_sections)}
      </div>
    </div>
    """
    return description, identity + (body(content) if content else "")


def news_gallery(gallery):
    aside = gallery.get("aside_photo")
    photos = []
    for filename, alt, width, height in gallery["photos"]:
        url = f'../assets/news/{quote(filename, safe="")}'
        photo = f"""
          <a href="{url}">
            <img src="{url}" alt="{escape(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async">
          </a>
        """
        if aside and filename == aside[0]:
            photo = f'<figure class="news-gallery-aside">{photo}<figcaption>{escape(aside[1])}</figcaption></figure>'
        photos.append(photo)
    column_style = ""
    if 2 <= len(photos) <= 3:
        columns = " ".join(f"minmax(0, {width / height:.5f}fr)" for _, _, width, height in gallery["photos"])
        column_style = f' style="--news-photo-columns: {columns}"'
    caption = gallery.get("caption")
    caption_markup = f"<figcaption>{escape(caption)}</figcaption>" if caption else ""
    return f"""
        <figure class="news-gallery">
          <div class="news-gallery-photos"{column_style}>{"".join(photos)}</div>
          {caption_markup}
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

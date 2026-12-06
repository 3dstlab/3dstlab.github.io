const menu = document.querySelector(".menu-toggle");
const nav = document.querySelector("#main-nav");

if (menu && nav) {
  const mobile = window.matchMedia("(max-width: 1000px)");

  function setMenu(open) {
    menu.setAttribute("aria-expanded", String(open));
    nav.hidden = mobile.matches && !open;
  }

  function syncMenu() {
    menu.hidden = !mobile.matches;
    setMenu(false);
  }

  menu.addEventListener("click", () => {
    setMenu(menu.getAttribute("aria-expanded") === "false");
  });

  nav.addEventListener("click", (event) => {
    if (event.target.closest("a") && mobile.matches) {
      setMenu(false);
    }
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      menu.focus();
    }
  });

  mobile.addEventListener("change", syncMenu);
  syncMenu();
}

const heroVideo = document.querySelector(".hero-video");
const heroVideoSurface = document.querySelector(".hero-video-surface");
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

if (heroVideo && heroVideoSurface) {
  function syncVideoSurface() {
    heroVideoSurface.setAttribute("aria-label", heroVideo.paused ? "Play background video" : "Pause background video");
  }

  heroVideo.addEventListener("play", syncVideoSurface);
  heroVideo.addEventListener("pause", syncVideoSurface);
  heroVideoSurface.addEventListener("click", () => {
    if (heroVideo.paused) {
      heroVideo.play().catch(syncVideoSurface);
    } else {
      heroVideo.pause();
    }
  });
  reducedMotion.addEventListener("change", (event) => {
    if (event.matches) {
      heroVideo.pause();
    }
  });

  syncVideoSurface();
  heroVideoSurface.hidden = false;

  if (!reducedMotion.matches && !navigator.connection?.saveData) {
    heroVideo.play().catch(syncVideoSurface);
  }
}

if (document.body.classList.contains("home-page") && !reducedMotion.matches &&
    "IntersectionObserver" in window && typeof Element.prototype.animate === "function") {
  const homeSections = document.querySelectorAll(".research-grid, .about-grid");
  const enter = new IntersectionObserver((entries, observer) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      if (reducedMotion.matches || target.matches(":focus-within")) continue;
      target.animate(
        [{ opacity: 0.82, transform: "translateY(9px)" }, { opacity: 1, transform: "translateY(0)" }],
        { duration: 460, easing: "cubic-bezier(.22, 1, .36, 1)" },
      );
    }
  }, { rootMargin: "0px 0px 16px" });

  for (const section of homeSections) enter.observe(section);
  reducedMotion.addEventListener("change", ({ matches }) => {
    if (!matches) return;
    enter.disconnect();
    for (const section of homeSections) {
      for (const animation of section.getAnimations()) animation.cancel();
    }
  });
}

const search = document.querySelector("[data-publication-search]");
const publicationForm = document.querySelector("[data-publication-form]");
const publicationList = document.querySelector("[data-publication-list]");

if (search && publicationForm && publicationList) {
  const reset = publicationForm.querySelector("[data-publication-reset]");
  const entrySelector = "[data-publication-entry]";
  const yearSelector = "details[data-publication-year]";
  const entries = [...publicationList.querySelectorAll(entrySelector)];
  const years = [...publicationList.querySelectorAll(yearSelector)];
  const count = document.querySelector("[data-publication-count]");
  const empty = document.querySelector("[data-publication-empty]");
  let openYearsBeforeSearch = null;

  function normalized(value) {
    return value.normalize("NFKD").toLowerCase().replace(/[\u0300-\u036f]/g, "");
  }

  const indexed = entries.map((entry) => ({
    entry,
    text: normalized(entry.textContent),
    year: entry.closest(yearSelector),
  }));

  function filterPublications() {
    const terms = normalized(search.value).trim().split(/\s+/).filter(Boolean);
    const filtering = terms.length > 0;
    if (filtering && !openYearsBeforeSearch) {
      openYearsBeforeSearch = new Set(years.filter((year) => year.open));
    }

    const matchingYears = new Set();
    let visible = 0;

    for (const { entry, text, year } of indexed) {
      const matches = terms.every((term) => text.includes(term));
      entry.hidden = !matches;
      visible += Number(matches);
      if (matches) matchingYears.add(year);
    }

    for (const year of years) {
      const matches = matchingYears.has(year);
      year.hidden = filtering && !matches;
      if (filtering) {
        year.open = matches;
      } else if (openYearsBeforeSearch) {
        year.open = openYearsBeforeSearch.has(year);
      }
    }

    if (!filtering) openYearsBeforeSearch = null;
    count.textContent = `${visible} ${visible === 1 ? "publication" : "publications"}`;
    empty.hidden = visible !== 0;
    reset.disabled = search.value.length === 0;
  }

  function openLinkedPublication() {
    const hash = location.hash;
    const item = document.getElementById(hash.slice(1));
    if (!item?.matches(entrySelector) || !publicationList.contains(item)) return;

    const year = item.closest(yearSelector);
    if (item.hidden || year?.hidden) {
      search.value = "";
      filterPublications();
    }
    if (year) year.open = true;

    requestAnimationFrame(() => {
      if (location.hash === hash) item.scrollIntoView({ block: "start" });
    });
  }

  publicationForm.addEventListener("submit", (event) => event.preventDefault());
  search.addEventListener("input", filterPublications);
  reset.addEventListener("click", () => {
    search.value = "";
    filterPublications();
    search.focus();
  });
  publicationForm.hidden = false;
  filterPublications();
  openLinkedPublication();
  window.addEventListener("hashchange", openLinkedPublication);
}

if (document.querySelector(".news-list")) {
  function openLinkedNews() {
    const item = document.getElementById(location.hash.slice(1));
    const disclosure = item?.querySelector(".news-disclosure");
    if (disclosure) {
      disclosure.open = true;
    }
  }

  openLinkedNews();
  window.addEventListener("hashchange", openLinkedNews);
}

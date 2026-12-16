"use strict";

const pages = Array.from(document.querySelectorAll(".book-page[id]"));
const menu = document.querySelector(".reading-menu");
if (menu) {
  const onSmallScreen = window.matchMedia("(max-width: 920px)");
  menu.open = !onSmallScreen.matches;
  onSmallScreen.addEventListener("change", event => { menu.open = !event.matches; });

  const jump = document.getElementById("page-jump");
  if (pages.length) {
    for (const page of pages) {
      const label = page.querySelector(".page-marker > span")?.textContent || page.getAttribute("aria-label") || page.id;
      jump.add(new Option(label, page.id));
    }
    jump.parentElement.hidden = false;
    jump.addEventListener("change", () => {
      if (jump.value) {
        if (onSmallScreen.matches) menu.open = false;
        location.hash = jump.value;
      }
    });
  }
  menu.addEventListener("click", event => {
    if (event.target.closest(".section-nav a") && onSmallScreen.matches) menu.open = false;
  });
}

const progress = document.getElementById("reading-progress");
if (progress) {
  const masthead = document.querySelector(".masthead");
  const languageLink = document.querySelector(".language-switch");
  const alternatePage = languageLink?.getAttribute("href");
  const contents = document.querySelector(".home #contents");
  const html = document.documentElement;
  const directionThreshold = 6;
  let mastheadHeight = 0;
  let directionStart = window.scrollY;
  let frame = 0;

  function showMasthead() {
    html.classList.remove("masthead-hidden");
    directionStart = window.scrollY;
    scheduleUpdate();
  }

  function updateMasthead(scrollTop) {
    const hidden = html.classList.contains("masthead-hidden");
    if (scrollTop <= mastheadHeight || masthead.querySelector(":focus-visible")) {
      html.classList.remove("masthead-hidden");
      directionStart = scrollTop;
      return;
    }
    // Measure reversals from the latest peak or trough so tiny scrolls accumulate.
    directionStart = hidden ? Math.max(directionStart, scrollTop) : Math.min(directionStart, scrollTop);
    if (Math.abs(scrollTop - directionStart) >= directionThreshold) {
      html.classList.toggle("masthead-hidden", !hidden);
      directionStart = scrollTop;
    }
  }

  function readingAnchor(readingLine, atEnd) {
    // Retain an explicit section or index jump while it is still in view.
    const target = document.getElementById(location.hash.slice(1));
    if (target && (target.closest(".book-page") || target === contents)) {
      const top = target.getBoundingClientRect().top;
      if (Math.abs(top - readingLine) <= 22 || (atEnd && top >= readingLine && top < innerHeight)) {
        return target.id;
      }
    }
    if (contents) return contents.getBoundingClientRect().top <= readingLine || atEnd ? contents.id : "";
    // Both editions share physical page IDs, even when their typeset heights differ.
    let low = 0;
    let high = pages.length;
    while (low < high) {
      const middle = Math.floor((low + high) / 2);
      if (pages[middle].getBoundingClientRect().top <= readingLine) low = middle + 1;
      else high = middle;
    }
    return low > 0 ? pages[low - 1].id : "";
  }

  function updateReadingPosition() {
    frame = 0;
    const bounds = masthead.getBoundingClientRect();
    if (bounds.height !== mastheadHeight) {
      mastheadHeight = bounds.height;
      html.style.setProperty("--masthead-height", mastheadHeight + "px");
    }
    const root = document.scrollingElement;
    const distance = root.scrollHeight - root.clientHeight;
    updateMasthead(Math.max(0, Math.min(root.scrollTop, distance)));
    const atEnd = root.scrollTop > 0 && root.scrollTop >= distance - 1;
    const fraction = distance > 0 && !atEnd ? Math.max(0, Math.min(1, root.scrollTop / distance)) : 1;
    progress.value = 100 * fraction;
    progress.hidden = false;
    if (alternatePage) {
      const visibleBottom = html.classList.contains("masthead-hidden") ? 2 : mastheadHeight + 2;
      const anchor = readingAnchor(visibleBottom + 18, atEnd);
      const href = anchor ? alternatePage + "#" + anchor : alternatePage;
      if (languageLink.getAttribute("href") !== href) languageLink.setAttribute("href", href);
    }
  }

  function scheduleUpdate() {
    if (!frame) frame = requestAnimationFrame(updateReadingPosition);
  }
  window.addEventListener("scroll", scheduleUpdate, { passive: true });
  window.addEventListener("resize", scheduleUpdate);
  window.addEventListener("hashchange", showMasthead);
  window.addEventListener("pageshow", showMasthead);
  masthead.addEventListener("focusin", showMasthead);
  if ("ResizeObserver" in window) {
    const observer = new ResizeObserver(scheduleUpdate);
    observer.observe(masthead);
    observer.observe(document.body);
  }
  updateReadingPosition();
}

const viewer = document.getElementById("image-viewer");
if (viewer && typeof viewer.showModal === "function") {
  const image = document.createElement("img");
  const title = viewer.querySelector("#viewer-title");
  const size = viewer.querySelector("#viewer-size");
  const close = viewer.querySelector("#viewer-close");
  const stage = viewer.querySelector(".image-stage");
  let trigger, focusBounds;
  const focusOption = size.querySelector('option[value="focus"]');
  const applyZoom = () => {
    viewer.classList.toggle("expanded-image", size.value !== "fit");
    image.style.width = "";
    if (size.value === "focus" && focusBounds && image.naturalWidth && stage.clientWidth) {
      const [left, top, right, bottom] = focusBounds;
      const expressionWidth = (right - left) * image.naturalWidth;
      const scale = Math.min(.40, stage.clientWidth / (expressionWidth + 110));
      image.style.width = Math.round(image.naturalWidth * scale) + "px";
      const x = image.offsetLeft + image.clientWidth * (left + right) / 2;
      const y = image.offsetTop + image.clientHeight * (top + bottom) / 2;
      stage.scrollTo(x - stage.clientWidth / 2, y - stage.clientHeight / 2);
    } else if (size.value === "double" && image.naturalWidth) {
      const fit = Math.min(stage.clientWidth / image.naturalWidth, stage.clientHeight / image.naturalHeight);
      image.style.width = Math.round(2 * fit * image.naturalWidth) + "px";
    }
  };
  image.addEventListener("load", applyZoom);
  window.addEventListener("resize", () => { if (viewer.open) applyZoom(); });

  document.addEventListener("click", event => {
    const link = event.target.closest(".scan-band a, .page-marker a, .figure-zoom, .formula-context");
    if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (!/\.(?:png|jpe?g|webp|gif|avif)$/i.test(new URL(link.href).pathname)) return;
    event.preventDefault();
    trigger = link;
    const pageLabel = link.closest(".book-page")?.querySelector(".page-marker > span")?.textContent;
    const description = link.querySelector("img")?.alt || link.getAttribute("aria-label") || pageLabel;
    title.textContent = link.closest(".hero-plate")?.querySelector("figcaption > span")?.textContent.trim() || pageLabel || description;
    image.alt = description || "";
    image.src = link.href;
    stage.replaceChildren(image);
    focusBounds = link.dataset.focus?.split(",").map(Number);
    const canFocus = focusOption && focusBounds?.length === 4 && focusBounds.every(Number.isFinite);
    if (focusOption) focusOption.hidden = !canFocus;
    size.value = canFocus ? "focus" : "fit";
    viewer.showModal();
    applyZoom();
    close.focus({ preventScroll: true });
    document.body.style.overflow = "hidden";
  });
  size.addEventListener("change", () => {
    applyZoom();
    if (size.value !== "focus") stage.scrollTo(0, 0);
  });
  close.addEventListener("click", () => viewer.close());
  viewer.addEventListener("click", event => {
    if (event.target !== viewer) return;
    const bounds = viewer.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) viewer.close();
  });
  viewer.addEventListener("close", () => {
    document.body.style.overflow = "";
    image.remove();
    image.removeAttribute("src");
    trigger?.focus({ preventScroll: true });
  });
}

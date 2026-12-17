import "./studies.js";
import "./values.js";

const header = document.querySelector(".mast");
const menu = document.querySelector("#menu");
const nav = document.querySelector("#nav");
const narrow = matchMedia("(max-width: 900px)");

function setMenu(open) {
  if (!open && narrow.matches && nav.contains(document.activeElement)) menu.focus();
  menu.hidden = !narrow.matches;
  nav.hidden = narrow.matches && !open;
  menu.setAttribute("aria-expanded", String(open));
  menu.textContent = open ? "Close" : "Menu";
  header.classList.toggle("expanded", open);
}

setMenu(document.querySelector(".fallback-menu").open && narrow.matches);
document.querySelector(".fallback-menu").hidden = true;
menu.onclick = () => setMenu(nav.hidden);
narrow.addEventListener("change", () => setMenu(false));
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && header.classList.contains("expanded")) {
    setMenu(false);
    menu.focus();
  }
});
for (const type of ["focusin", "click"]) {
  document.addEventListener(type, event => {
    if (header.classList.contains("expanded") && !header.contains(event.target)) setMenu(false);
  });
}

const filters = document.querySelector(".filters");
if (filters) {
  filters.hidden = false;
  const buttons = filters.querySelectorAll("button");
  const items = document.querySelectorAll("[data-category]");
  const preview = document.querySelector(".service-preview");
  for (const summary of filters.parentElement.querySelectorAll("summary")) {
    const show = () => {
      if (preview && !summary.parentElement.open) preview.textContent = summary.dataset.preview;
    };
    const clear = () => { if (preview) preview.textContent = ""; };
    summary.onpointerenter = show;
    summary.onfocus = show;
    summary.onpointerleave = summary.onblur = summary.onclick = clear;
  }
  const guide = filters.nextElementSibling;
  for (const shortcut of document.querySelectorAll("[data-need]")) {
    shortcut.onclick = event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const button = [...buttons].find(item => item.dataset.group === shortcut.dataset.need);
      if (!button) return;
      event.preventDefault();
      button.click();
      button.focus({preventScroll:true});
      document.getElementById("expertise").scrollIntoView();
    };
  }
  buttons.forEach(button => {
    button.onclick = () => {
      if (preview) preview.textContent = "";
      buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
      items.forEach(item => {
        item.hidden = !!button.dataset.group && item.dataset.category !== button.dataset.group;
      });
      guide.textContent = button.dataset.guide || "";
    };
  });
}

const gallery = document.querySelector("dialog");
if (gallery?.showModal) {
  const links = Array.from(document.querySelectorAll(".gallery a[data-caption]"));
  const [close, prev, next] = gallery.querySelectorAll("button");
  const image = gallery.querySelector("img");
  image.onload = () => {
    if (gallery.open && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
      image.getAnimations().forEach(animation => animation.cancel());
      image.animate([{opacity: .72, transform: "scale(.992)"}, {opacity: 1, transform: "none"}],
        {duration: 230, easing: "ease-out"});
    }
  };
  let index;
  function display(position) {
    index = (position + links.length) % links.length;
    const link = links[index];
    image.src = link.href;
    image.alt = link.querySelector("img").alt;
    gallery.querySelector("[aria-live]").textContent =
      (index + 1) + " / " + links.length + " · " + link.dataset.caption;
  }
  links.forEach((link, position) => {
    link.onclick = event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey) return;
      event.preventDefault();
      display(position);
      gallery.showModal();
    };
  });
  prev.onclick = () => display(index - 1);
  next.onclick = () => display(index + 1);
  close.onclick = () => gallery.close();
  // Only take a single horizontal gesture, leaving vertical pans and pinch zoom native.
  let start;
  image.addEventListener("touchstart", event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive:true});
  image.addEventListener("touchcancel", () => {start = null;});
  image.addEventListener("touchend", event => {
    if (!start || event.touches.length) return;
    const point = event.changedTouches[0];
    const dx = point.clientX - start.clientX;
    const dy = point.clientY - start.clientY;
    start = null;
    if (Math.abs(dx) > Math.max(48, Math.abs(dy)*2)) display(index + (dx < 0 ? 1 : -1));
  }, {passive:true});
  gallery.onkeydown = event => {
    if (event.key === "ArrowRight") next.click();
    if (event.key === "ArrowLeft") prev.click();
  };
  gallery.onclick = event => {
    if (event.target === gallery) gallery.close();
  };
}

const result = document.querySelector("#result");
if (result && location.hash === "#result") result.focus();

// Leave core controls independent of the optional desktop effects bundle.
const motionURL = document.currentScript.dataset.motion;
const desktopMotion = matchMedia("(min-width: 901px) and (prefers-reduced-motion: no-preference)");
const target = document.querySelector("#expertise .drawing, .cover, .gallery, .study, .process");
if (target && "IntersectionObserver" in window && !navigator.connection?.saveData) {
  const observer = new IntersectionObserver(entries => {
    if (!entries.some(entry => entry.isIntersecting) || !desktopMotion.matches) return;
    observer.disconnect();
    desktopMotion.removeEventListener("change", observe);
    const script = document.createElement("script");
    script.src = motionURL;
    document.head.append(script);
  }, {rootMargin: "180px"});
  function observe() {
    observer.disconnect();
    if (desktopMotion.matches) observer.observe(target);
  }
  desktopMotion.addEventListener("change", observe);
  observe();
}
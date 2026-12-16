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
    if (!header.contains(event.target)) setMenu(false);
  });
}

const slides = Array.from(document.querySelectorAll(".slide"));
if (slides.length > 1) {
  const controls = document.querySelector(".controls");
  controls.hidden = false;
  controls.style.setProperty("--slides", slides.length);
  let index = 0;
  controls.querySelectorAll("button").forEach((button, position) => {
    button.onclick = () => {
      slides[index].classList.remove("active");
      index = (index + slides.length + (position ? 1 : -1)) % slides.length;
      controls.style.setProperty("--selected", index);
      const slide = slides[index];
      const deferred = slide.querySelector("template");
      if (deferred) deferred.replaceWith(deferred.content);
      slide.classList.add("active");
      document.querySelector("#count").textContent = String(index + 1).padStart(2, "0");
      document.querySelector(".rail small").textContent =
        slide.dataset.caption;
    };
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
  buttons.forEach((button, index) => {
    button.onclick = () => {
      if (preview) preview.textContent = "";
      buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
      items.forEach(item => {
        item.hidden = index !== 0 && item.dataset.category !== button.textContent;
      });
    };
  });
}

const gallery = document.querySelector("dialog");
if (gallery?.showModal) {
  const links = Array.from(document.querySelectorAll(".gallery a"));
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
const target = document.querySelector(".cover, .gallery, .study, .process");
if (target && "IntersectionObserver" in window && !navigator.connection?.saveData) {
  const observer = new IntersectionObserver(entries => {
    if (!entries.some(entry => entry.isIntersecting) || !desktopMotion.matches) return;
    observer.disconnect();
    desktopMotion.removeEventListener("change", observe);
    const script = document.createElement("script");
    script.src = motionURL;
    document.head.append(script);
  }, {rootMargin: "400px"});
  function observe() {
    observer.disconnect();
    if (desktopMotion.matches) observer.observe(target);
  }
  desktopMotion.addEventListener("change", observe);
  observe();
}
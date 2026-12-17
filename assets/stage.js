// Scroll-driven services, card highlights and the cover's opening sweep.
// Every section is complete without this file.
const calm = matchMedia("(prefers-reduced-motion: reduce)");

const stage = document.querySelector("[data-stage]");
if (stage) {
  const wide = matchMedia("(min-width: 901px) and (min-height: 600px)");
  const slides = [...stage.querySelectorAll("article")];
  const names = [...stage.querySelectorAll("button")];
  stage.classList.add("live");
  stage.style.setProperty("--n", slides.length);
  const span = () => stage.offsetHeight - innerHeight;
  let current;
  const show = () => {
    const passed = wide.matches ? -stage.getBoundingClientRect().top / span() : 0;
    const at = Math.max(0, Math.min(slides.length - 1, Math.floor(passed * slides.length)));
    const key = `${at} ${wide.matches}`;
    if (key === current) return;
    current = key;
    slides.forEach((slide, i) => {
      slide.classList.toggle("on", i === at);
      // Hidden drawings leave the tab order. In the swipeable row all ten stay reachable.
      slide.inert = wide.matches && i !== at;
    });
    names.forEach((name, i) => name.setAttribute("aria-pressed", String(i === at)));
  };
  addEventListener("scroll", show, {passive: true});
  addEventListener("resize", show);
  names.forEach((name, i) => {
    name.onclick = () => scrollTo({
      top: stage.getBoundingClientRect().top + scrollY + span() * (i + .5) / slides.length,
      behavior: calm.matches ? "auto" : "smooth",
    });
  });
  show();
}

for (const card of document.querySelectorAll(".glow")) {
  card.addEventListener("pointermove", event => {
    const box = card.getBoundingClientRect();
    card.style.setProperty("--x", event.clientX - box.left + "px");
    card.style.setProperty("--y", event.clientY - box.top + "px");
  });
}

const cover = document.querySelector(".cinema");
if (cover?.querySelector(".cantilever") && !calm.matches) {
  const stop = () => cover.classList.remove("scanning");
  cover.classList.add("scanning");
  cover.addEventListener("animationend", event => event.target === cover && stop());
  // The visitor's own use of the comparison always wins over the sweep.
  for (const type of ["pointerdown", "keydown", "input"]) cover.addEventListener(type, stop);
}
if (cover && matchMedia("(hover: hover)").matches) {
  cover.addEventListener("pointermove", event => {
    const box = cover.getBoundingClientRect();
    cover.style.setProperty("--lean-x", ((event.clientX - box.left) / box.width * 2 - 1).toFixed(3));
    cover.style.setProperty("--lean-y", ((event.clientY - box.top) / box.height * 2 - 1).toFixed(3));
  });
}

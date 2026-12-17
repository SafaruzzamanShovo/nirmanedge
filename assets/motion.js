import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

function revealProposal(svg) {
  const cover = svg.parentElement;
  const image = cover.querySelector("img");
  // Never obscure a rendering the visitor has already reached.
  if (!image || cover.matches(":focus") || cover.getBoundingClientRect().top < innerHeight * .78) return;
  gsap.set(svg, {visibility: "visible"});
  const sequence = gsap.timeline({
    scrollTrigger: {trigger: cover, start: "top 78%", once: true, fastScrollEnd: true},
    defaults: {ease: "power2.out"},
  });
  sequence.from(svg.querySelector(".guides"), {opacity: 0, duration: .28})
    .fromTo(svg.querySelectorAll("path[pathLength]"),
      {strokeDasharray: 1, strokeDashoffset: 1},
      {strokeDashoffset: 0, duration: .55, stagger: .075}, .09)
    .to(svg, {clipPath: "inset(0% 0% 100% 0%)", duration: .65, ease: "power2.inOut"}, .87)
    .set(svg, {visibility: "hidden"});
  const finish = () => sequence.progress(1);
  cover.addEventListener("focus", finish);
  return () => cover.removeEventListener("focus", finish);
}

gsap.matchMedia().add("(min-width: 901px) and (prefers-reduced-motion: no-preference)", () => {
  const cleanups = Array.from(document.querySelectorAll(".elevation"), revealProposal);

  for (const image of document.querySelectorAll(".study img")) {
    gsap.fromTo(image, {yPercent: -2, scale: 1.05}, {
      yPercent: 2, ease: "none",
      scrollTrigger: {trigger: image.parentElement, start: "top bottom", end: "bottom top", scrub: true},
    });
  }
  for (const image of document.querySelectorAll(".gallery img, .cover:not(:has(.elevation)) img")) {
    if (image.getBoundingClientRect().top < innerHeight) continue;
    gsap.fromTo(image, {clipPath: "inset(0% 0% 13% 0%)"}, {
      clipPath: "inset(0% 0% 0% 0%)", duration: .55, ease: "power2.out", clearProps: "clipPath",
      scrollTrigger: {trigger: image, start: "top 95%", once: true},
    });
  }
  for (const step of document.querySelectorAll(".process li")) {
    gsap.fromTo(step, {"--draw": 0}, {
      "--draw": 1, ease: "none",
      scrollTrigger: {trigger: step, start: "top 78%", end: "bottom 62%", scrub: true},
    });
  }
  // The service index above the project can change height after filters or disclosure.
  const index = document.querySelector(".service-index");
  let observer;
  if (index && "ResizeObserver" in window) {
    let height = index.offsetHeight;
    observer = new ResizeObserver(() => {
      if (index.offsetHeight === height) return;
      height = index.offsetHeight;
      ScrollTrigger.refresh(true);
    });
    observer.observe(index);
  }
  return () => {
    observer?.disconnect();
    cleanups.forEach(cleanup => cleanup?.());
  };
});
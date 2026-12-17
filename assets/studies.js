// Secondary studies stay inert until requested. Keep the current image in place
// while the browser decodes the next one, even on a slow connection.
const slides = Array.from(document.querySelectorAll(".slide"));
if (slides.length > 1) {
  const controls = document.querySelector(".controls");
  const trace = document.querySelector(".trace-switch");
  const caption = document.querySelector(".rail small");
  const counter = document.querySelector("#count");
  controls.hidden = false;
  controls.style.setProperty("--slides", slides.length);
  document.querySelector("#total").textContent = String(slides.length).padStart(2, "0");
  if (trace) {
    trace.hidden = false;
    const section = trace.closest(".cinema");
    const comparison = section.querySelector(".comparison");
    const range = comparison.querySelector("input");
    const move = () => section.style.setProperty("--fraction", range.valueAsNumber / 100);
    const compare = enabled => {
      slides[0].classList.toggle("tracing", enabled);
      trace.setAttribute("aria-expanded", String(enabled));
      trace.querySelector("span").textContent = enabled ? "Hide drawing" : "Show drawing";
      comparison.hidden = !enabled;
    };
    range.oninput = move;
    move();
    compare(true);
    trace.onclick = () => compare(comparison.hidden);
    comparison.onkeydown = event => {
      if (event.key === "Escape") {
        compare(false);
        trace.focus();
      }
    };
    slides[0].addEventListener("studychange", () => compare(false));
  }

  let selected = 0;
  let current = 0;
  const indicate = () => {
    controls.style.setProperty("--selected", selected);
    counter.textContent = String(selected + 1).padStart(2, "0");
  };
  async function select(direction) {
    selected = (selected + slides.length + direction) % slides.length;
    indicate();
    const slide = slides[selected];
    const deferred = slide.querySelector("template");
    if (deferred) {
      const image = deferred.content.querySelector("img");
      if (image) image.loading = "eager";
      deferred.replaceWith(deferred.content);
    }
    const image = slide.querySelector("img");
    try {
      if (image) await image.decode();
    } catch {
      if (slides[selected] !== slide) return;
      selected = current;
      indicate();
      caption.textContent = slides[current].dataset.caption + " · Next view unavailable";
      return;
    }
    if (slides[selected] !== slide) return;
    if (current !== selected) slides[current].dispatchEvent(new Event("studychange"));
    slides[current].classList.remove("active");
    slides[current].setAttribute("aria-hidden", "true");
    slide.classList.add("active");
    slide.removeAttribute("aria-hidden");
    current = selected;
    if (trace) trace.hidden = current !== 0;
    caption.textContent = slide.dataset.caption;
  }
  const [prev, next] = controls.querySelectorAll("button");
  prev.onclick = () => select(-1);
  next.onclick = () => select(1);
}
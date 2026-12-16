const menu = document.querySelector(".menu");
const header = document.querySelector("header");
const narrow = matchMedia("(max-width: 800px)");
function toggleMenu(open) {
  menu.hidden = !narrow.matches;
  menu.setAttribute("aria-expanded", String(open));
  menu.textContent = open ? "Close" : "Menu";
  header.classList.toggle("collapsed", narrow.matches && !open);
}
toggleMenu(false);
narrow.addEventListener("change", () => toggleMenu(false));
menu.onclick = () => toggleMenu(header.classList.contains("collapsed"));
header.querySelectorAll("a").forEach(link => link.onclick = () => toggleMenu(false));
header.addEventListener("keydown", event => {
  if (event.key === "Escape" && narrow.matches) {
    toggleMenu(false);
    menu.focus();
  }
});
header.addEventListener("focusout", event => {
  if (!header.contains(event.relatedTarget)) toggleMenu(false);
});

const cinema = document.querySelector(".cinema");
if (cinema) {
  cinema.querySelector(".pager").hidden = false;
  cinema.querySelectorAll("button").forEach(button => {
    button.onclick = () => {
      const second = cinema.classList.toggle("second");
      document.querySelector("#counter").textContent = second ? "02" : "01";
      cinema.querySelector("small").textContent =
        "Temporary AI study · " + (second ? "Concrete" : "Dusk");
    };
  });
}

document.documentElement.classList.add("ready");
const sort = document.querySelector(".sort");
if (sort) {
  const list = document.querySelector("#list");
  const original = Array.from(list.children);
  const title = row => row.querySelector("summary").lastChild.textContent;
  const alphabetical = [...original].sort((a,b) => title(a).localeCompare(title(b),"en"));
  let sorted = false;
  sort.hidden = false;
  sort.onclick = () => {
    sorted = !sorted;
    list.append(...(sorted ? alphabetical : original));
    sort.textContent = sorted ? "Restore order ↑" : "Sort A–Z ↓";
  };
}

// The mark has four pieces and the practice names four values. Reading a value
// puts its piece in place. Without this script the mark is simply complete.
const section = document.querySelector(".principles");
const pieces = section ? Array.from(section.querySelectorAll(".mark path")) : [];
const values = section ? Array.from(section.querySelectorAll("li")) : [];
if (values.length === pieces.length && pieces.length && "IntersectionObserver" in window) {
  section.classList.add("assembling");
  const place = count => {
    pieces.forEach((piece, i) => piece.classList.toggle("placed", i < count));
    values.forEach((value, i) => value.classList.toggle("current", i === count - 1));
  };
  // A line at 70% of the viewport decides how many values have been reached.
  const update = () => place(values.filter(
    value => value.getBoundingClientRect().top < innerHeight * .7).length);
  const observer = new IntersectionObserver(update, {rootMargin: "0px 0px -30% 0px", threshold: [0, 1]});
  values.forEach(value => observer.observe(value));
  update();
}

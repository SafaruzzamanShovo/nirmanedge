const drawing = document.querySelector(".drawing, .blueprint figure");
if (drawing) {
  document.querySelector("#note").textContent = "Select a marker to inspect the drawing.";
  const reveal = drawing.querySelector("button");
  reveal.hidden = false;
  reveal.onclick = () => {
    const built = drawing.classList.toggle("built");
    reveal.textContent = built ? "Show blueprint" : "Reveal building";
    
  };
  drawing.querySelectorAll("[data-note]").forEach(marker => {
    marker.setAttribute("role", "button");
    marker.setAttribute("tabindex", "0");
    for (const radius of [48, 15, 5]) {
      const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      circle.setAttribute("r", radius);
      if (radius === 48) circle.setAttribute("opacity", "0");
      if (radius === 5) circle.setAttribute("fill", "#7dffed");
      marker.append(circle);
    }
    marker.onclick = () => {
      drawing.querySelector(".selected")?.classList.remove("selected");
      marker.classList.add("selected");
      document.querySelector("#note").textContent = marker.dataset.note;
    };
    marker.onkeydown = event => {
      if (["Enter", " "].includes(event.key)) {
        event.preventDefault();
        marker.onclick();
      }
    };
  });
}

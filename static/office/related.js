// Unfold 0.112 renders the related actions trigger as a clickable div.
window.addEventListener("load", () => {
  for (const wrapper of document.querySelectorAll(".related-widget-wrapper[data-id]")) {
    const trigger = wrapper.querySelector('[x-ref^="relatedWidgetWrapper"]');
    if (!trigger || trigger.tagName !== "DIV") continue;
    const control = wrapper.querySelector("select, input");
    const label = control?.labels?.[0]?.textContent.trim() || control?.name || "record";
    trigger.setAttribute("role", "button");
    trigger.tabIndex = 0;
    trigger.setAttribute("aria-label", "Related actions for " + label);
    trigger.setAttribute("aria-controls", wrapper.dataset.id);
    trigger.setAttribute("aria-expanded", "false");
    let pendingFocus = false;
    trigger.addEventListener("keydown", event => {
      if (event.key !== "Enter" && event.key !== " ") return;
      event.preventDefault();
      pendingFocus = true;
      trigger.click();
    });
    const menu = document.getElementById(wrapper.dataset.id);
    if (!menu) continue;
    const sync = () => {
      const open = menu.style.display !== "none";
      trigger.setAttribute("aria-expanded", String(open));
      if (open && pendingFocus) {
        pendingFocus = false;
        menu.querySelector("a[href]")?.focus();
      }
    };
    new MutationObserver(sync).observe(menu, {attributes:true, attributeFilter:["style"]});
    sync();
    menu.addEventListener("keydown", event => {
      if (event.key === "Escape") trigger.focus();
    });
  }
});

// The order boxes in a list have no label of their own.
window.addEventListener("load", () => {
  for (const input of document.querySelectorAll('#result_list input[name$="-position"]')) {
    const name = input.closest("tr")?.querySelector(".field-title, th")?.textContent.trim();
    input.setAttribute("aria-label", "Order for " + (name || "this item"));
  }
});

// Unfold opens a folded photo row by mouse only. Make its title a button, with a small picture.
window.addEventListener("load", () => {
  const prepare = row => {
    const title = row.querySelector("h3.cursor-pointer strong");
    const body = row.querySelector('[x-show="openRow"]');
    if (!title || !body || title.hasAttribute("role")) return null;
    title.setAttribute("role", "button");
    title.tabIndex = 0;
    title.addEventListener("keydown", event => {
      if (event.key !== "Enter" && event.key !== " ") return;
      event.preventDefault();
      title.click();
    });
    const sync = () => title.setAttribute("aria-expanded", String(body.style.display !== "none"));
    new MutationObserver(sync).observe(body, {attributes:true, attributeFilter:["style"]});
    sync();
    const picture = body.querySelector(".ne-thumb");
    if (picture) {
      const small = picture.cloneNode();
      small.className = "ne-row-thumb";
      small.alt = "";
      title.prepend(small);
    }
    return title;
  };
  document.querySelectorAll("[data-inline-type] .form-group:not(.empty-form)").forEach(prepare);
  document.addEventListener("formset:added", event => {
    const row = event.target;
    const title = prepare(row) || row.querySelector?.("h3 strong");
    setTimeout(() => {
      if (title?.getAttribute("aria-expanded") === "false") title.click();
    });
  });
});

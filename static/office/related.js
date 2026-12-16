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

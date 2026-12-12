"use strict";
document.addEventListener("DOMContentLoaded", () => {
  const filter = document.getElementById("filter");
  if (!filter) return;
  const entries = Array.from(document.querySelectorAll("[data-search]"));
  const count = document.getElementById("result-count");
  const update = () => {
    const terms = filter.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    let visible = 0;
    entries.forEach((entry) => {
      entry.hidden = !terms.every(term => entry.dataset.search.toLowerCase().includes(term));
      if (!entry.hidden) visible++;
    });
    count.textContent = visible + " of " + entries.length + " entries";
  };
  filter.addEventListener("input", update);
  update();
});

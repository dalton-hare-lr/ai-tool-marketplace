document.querySelectorAll("[data-timeline]").forEach((timeline) => {
  const track = timeline.querySelector(".timeline-track");
  const points = Array.from(track.querySelectorAll(".timeline-point"));
  const panels = points.map((point) => document.getElementById(point.hash.slice(1)));
  const controls = timeline.querySelector(".timeline-controls");
  const previous = controls.querySelector("[data-previous]");
  const next = controls.querySelector("[data-next]");
  const status = controls.querySelector(".timeline-status");
  if (panels.some((panel) => !panel || !timeline.contains(panel))) return;

  function indexForHash(hash) {
    return points.findIndex((point, index) =>
      point.hash === hash || panels[index].dataset?.alias === hash.slice(1)
    );
  }

  let current = Math.max(0, indexForHash(location.hash));
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function select(index, scroll) {
    current = index;
    points.forEach((point, i) => {
      if (i === current) point.setAttribute("aria-current", "step");
      else point.removeAttribute("aria-current");
      panels[i].hidden = i !== current;
    });
    status.textContent = `Step ${current + 1} of ${points.length}`;
    previous.disabled = current === 0;
    next.disabled = current === points.length - 1;
    if (scroll) {
      const item = points[current].parentElement;
      track.scrollTo({
        left: item.offsetLeft - (track.clientWidth - item.offsetWidth) / 2,
        behavior: reducedMotion.matches ? "instant" : "smooth"
      });
    }
  }

  function navigate(index) {
    history.replaceState(null, "", points[index].hash);
    select(index, true);
  }

  points.forEach((point, index) => {
    point.setAttribute("aria-controls", panels[index].id);
    point.addEventListener("click", (event) => {
      event.preventDefault();
      navigate(index);
    });
  });
  previous.addEventListener("click", () => navigate(current - 1));
  next.addEventListener("click", () => navigate(current + 1));
  window.addEventListener("hashchange", () => {
    const index = indexForHash(location.hash);
    if (index !== -1) select(index, true);
  });
  controls.hidden = false;
  select(current, indexForHash(location.hash) !== -1);
});

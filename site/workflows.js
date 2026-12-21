document.querySelectorAll("[data-timeline]").forEach((timeline) => {
  const track = timeline.querySelector(".timeline-track");
  const scroller = timeline.querySelector(".timeline-scroll");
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
  let branch = location.hash.startsWith("#import-") ? "import" : "create";
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function select(index, scroll) {
    current = index;
    branch = points[current].dataset.branch || branch;
    points.forEach((point, i) => {
      if (i === current) point.setAttribute("aria-current", "step");
      else point.removeAttribute("aria-current");
      panels[i].hidden = i !== current;
    });
    const step = Number(points[current].dataset.step);
    status.textContent = `Step ${step} of 6${step < 4 ? (branch === "create" ? " · Writing new" : " · Importing") : " · Shared"}`;
    previous.disabled = step === 1;
    next.disabled = step === 6;
    if (scroll) {
      const item = points[current].parentElement;
      scroller.scrollTo({
        left: item.offsetLeft - (scroller.clientWidth - item.offsetWidth) / 2,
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
  function move(delta) {
    const step = Number(points[current].dataset.step) + delta;
    const index = points.findIndex((point) =>
      Number(point.dataset.step) === step && (!point.dataset.branch || point.dataset.branch === branch)
    );
    if (index !== -1) navigate(index);
  }

  previous.addEventListener("click", () => move(-1));
  next.addEventListener("click", () => move(1));
  window.addEventListener("hashchange", () => {
    const index = indexForHash(location.hash);
    if (index !== -1) {
      if (location.hash.startsWith("#import-")) branch = "import";
      select(index, true);
    }
  });
  controls.hidden = false;
  select(current, indexForHash(location.hash) !== -1);
});

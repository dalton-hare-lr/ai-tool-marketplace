const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const script = fs.readFileSync(path.join(__dirname, "../site/workflows.js"), "utf8");

function setup({ hash = "", reducedMotion = false } = {}) {
  function element() {
    return {
      attributes: {},
      listeners: {},
      setAttribute(name, value) { this.attributes[name] = value; },
      removeAttribute(name) { delete this.attributes[name]; },
      addEventListener(name, callback) { this.listeners[name] = callback; },
      click() { this.listeners.click({ preventDefault() {} }); }
    };
  }
  const steps = [
    ["create-one", 1, "create"], ["create-two", 2, "create"], ["create-three", 3, "create"],
    ["import-one", 1, "import"], ["import-two", 2, "import"], ["import-three", 3, "import"],
    ["shared-four", 4], ["shared-five", 5], ["shared-six", 6]
  ];
  const panels = steps.map(([id]) => ({ id, hidden: false }));
  panels[6].dataset = { alias: "import-four" };
  const points = steps.map(([id, step, branch]) => ({
    ...element(),
    hash: `#${id}`,
    dataset: { step: String(step), branch },
    parentElement: { offsetLeft: (step - 1) * 240, offsetWidth: 240 }
  }));
  const track = {
    querySelectorAll: () => points
  };
  const scroller = {
    clientWidth: 300,
    scrollTo(options) { this.lastScroll = options; }
  };
  const previous = element();
  const next = element();
  const status = {};
  const controls = {
    hidden: true,
    querySelector: (selector) => ({
      "[data-previous]": previous,
      "[data-next]": next,
      ".timeline-status": status
    })[selector]
  };
  const timeline = {
    querySelector: (selector) => ({
      ".timeline-track": track,
      ".timeline-scroll": scroller,
      ".timeline-controls": controls
    })[selector],
    contains: (panel) => panels.includes(panel)
  };
  const location = { hash };
  const window = {
    matchMedia: () => ({ matches: reducedMotion }),
    addEventListener() {}
  };
  vm.runInNewContext(script, {
    document: {
      querySelectorAll: () => [timeline],
      getElementById: (id) => panels.find((panel) => panel.id === id)
    },
    location,
    history: { replaceState: (state, title, value) => { location.hash = value; } },
    window
  });
  return {
    panels, points, scroller, previous, next, status, controls, location,
    visible: () => panels.filter((panel) => !panel.hidden).map((panel) => panel.id),
    point: (id) => points.find((point) => point.hash === `#${id}`)
  };
}

test("starts at the first step and exposes controls", () => {
  const ui = setup();
  assert.deepEqual(ui.visible(), ["create-one"]);
  assert.equal(ui.points[0].attributes["aria-current"], "step");
  assert.equal(ui.controls.hidden, false);
  assert.equal(ui.previous.disabled, true);
  assert.equal(ui.next.disabled, false);
});

test("import branch merges at step four and returns to the selected branch", () => {
  const ui = setup();
  ui.point("import-three").click();
  assert.deepEqual(ui.visible(), ["import-three"]);
  assert.equal(ui.location.hash, "#import-three");
  ui.next.click();
  assert.deepEqual(ui.visible(), ["shared-four"]);
  assert.equal(ui.status.textContent, "Step 4 of 6 · Shared");
  assert.equal(ui.scroller.lastScroll.left, 690);
  ui.previous.click();
  assert.deepEqual(ui.visible(), ["import-three"]);
  assert.equal(ui.status.textContent, "Step 3 of 6 · Importing");
  assert.equal(ui.location.hash, "#import-three");
  ui.point("create-three").click();
  ui.next.click();
  ui.previous.click();
  assert.deepEqual(ui.visible(), ["create-three"]);
});

test("opens a linked step and respects reduced motion", () => {
  const ui = setup({ hash: "#import-two", reducedMotion: true });
  assert.deepEqual(ui.visible(), ["import-two"]);
  assert.equal(ui.scroller.lastScroll.behavior, "instant");
  ui.next.click();
  assert.deepEqual(ui.visible(), ["import-three"]);
  assert.equal(ui.scroller.lastScroll.behavior, "instant");
});

test("opens an earlier import link at its corresponding shared step", () => {
  const ui = setup({ hash: "#import-four" });
  assert.deepEqual(ui.visible(), ["shared-four"]);
  assert.equal(ui.point("shared-four").attributes["aria-current"], "step");
  assert.equal(ui.scroller.lastScroll.behavior, "smooth");
  ui.previous.click();
  assert.deepEqual(ui.visible(), ["import-three"]);
});

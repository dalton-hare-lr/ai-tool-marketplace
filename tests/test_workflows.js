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
  const panels = ["one", "two", "three"].map((id) => ({ id, hidden: false }));
  panels[1].dataset = { alias: "old-two" };
  const points = panels.map((panel, index) => ({
    ...element(),
    hash: `#${panel.id}`,
    parentElement: { offsetLeft: index * 240, offsetWidth: 240 }
  }));
  const track = {
    clientWidth: 300,
    querySelectorAll: () => points,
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
    querySelector: (selector) => selector === ".timeline-track" ? track : controls,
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
  return { panels, points, track, previous, next, status, controls, location };
}

test("starts at the first step and exposes controls", () => {
  const ui = setup();
  assert.deepEqual(ui.panels.map((panel) => panel.hidden), [false, true, true]);
  assert.equal(ui.points[0].attributes["aria-current"], "step");
  assert.equal(ui.controls.hidden, false);
  assert.equal(ui.previous.disabled, true);
  assert.equal(ui.next.disabled, false);
});

test("selecting points and arrows updates the panel, position, and link", () => {
  const ui = setup();
  ui.points[2].click();
  assert.deepEqual(ui.panels.map((panel) => panel.hidden), [true, true, false]);
  assert.equal(ui.next.disabled, true);
  assert.equal(ui.location.hash, "#three");
  assert.equal(ui.track.lastScroll.left, 450);
  ui.previous.click();
  assert.equal(ui.panels[1].hidden, false);
  assert.equal(ui.points[2].attributes["aria-current"], undefined);
  assert.equal(ui.status.textContent, "Step 2 of 3");
  assert.equal(ui.location.hash, "#two");
});

test("opens a linked step and respects reduced motion", () => {
  const ui = setup({ hash: "#two", reducedMotion: true });
  assert.deepEqual(ui.panels.map((panel) => panel.hidden), [true, false, true]);
  assert.equal(ui.track.lastScroll.behavior, "instant");
  ui.next.click();
  assert.equal(ui.track.lastScroll.behavior, "instant");
});

test("opens an earlier import link at its corresponding shared step", () => {
  const ui = setup({ hash: "#old-two" });
  assert.deepEqual(ui.panels.map((panel) => panel.hidden), [true, false, true]);
  assert.equal(ui.points[1].attributes["aria-current"], "step");
  assert.equal(ui.track.lastScroll.behavior, "smooth");
});

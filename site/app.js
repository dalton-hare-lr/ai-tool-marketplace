"use strict";

const list = document.querySelector("#tool-list");
const status = document.querySelector("#results-status");
const search = document.querySelector("#search");
const typeFilter = document.querySelector("#type-filter");
const repositoryUrl = "https://github.com/dalton-hare-lr/ai-tool-marketplace";
const typeLabels = {
  skill: "Agent skill",
  agent: "Agent",
  instruction: "Instruction",
  prompt: "Prompt",
  mcp: "MCP server",
  extension: "Extension",
  workflow: "Workflow",
  hook: "Hook",
  script: "Script",
  integration: "Integration",
  knowledge: "Knowledge",
  evaluation: "Evaluation",
  provider: "Provider"
};
let tools = [];

function render() {
  const query = search.value.trim().toLowerCase();
  const matching = tools.filter((tool) => {
    const text = `${tool.name} ${tool.description} ${tool.type}`.toLowerCase();
    return text.includes(query) && (!typeFilter.value || tool.type === typeFilter.value);
  });

  list.replaceChildren();
  status.textContent = `${matching.length} ${matching.length === 1 ? "tool" : "tools"} found`;
  if (!matching.length) {
    const empty = document.createElement("p");
    empty.className = "notice";
    empty.textContent = "No tools match those filters. Try another search or type.";
    list.append(empty);
    return;
  }

  for (const tool of matching) {
    const card = document.createElement("article");
    card.className = "tool-card";
    const top = document.createElement("div");
    top.className = "card-top";
    const icon = document.createElement("span");
    icon.className = "card-icon";
    icon.setAttribute("aria-hidden", "true");
    icon.textContent = "✳";
    const category = document.createElement("span");
    category.className = "category";
    category.textContent = `${typeLabels[tool.type] || tool.type} · v${tool.version}`;
    top.append(icon, category);

    const title = document.createElement("h3");
    title.textContent = tool.name;
    const description = document.createElement("p");
    description.className = "card-description";
    description.textContent = tool.description;
    const link = document.createElement("a");
    link.className = "card-link";
    link.href = `${repositoryUrl}/tree/main/${tool.path.split("/").map(encodeURIComponent).join("/")}`;
    link.textContent = "View tool ↗";
    const bottom = document.createElement("div");
    bottom.className = "card-bottom";
    bottom.append(link);
    card.append(top, title, description, bottom);
    list.append(card);
  }
}

function isValidTool(tool) {
  return tool && ["name", "description", "type", "path", "version"].every(
    (field) => typeof tool[field] === "string" && tool[field].trim()
  ) && tool.path.split("/").every((part) => part && part !== "." && part !== "..");
}

async function loadCatalog() {
  try {
    const response = await fetch("catalog.json");
    if (!response.ok) throw new Error(`Catalog request failed (${response.status})`);
    const catalog = await response.json();
    if (catalog.version !== 1 || !Array.isArray(catalog.tools) || !catalog.tools.every(isValidTool)) {
      throw new Error("Unsupported or invalid catalog");
    }
    tools = catalog.tools;
    for (const type of [...new Set(tools.map((tool) => tool.type))].sort()) {
      const option = document.createElement("option");
      option.value = type;
      option.textContent = typeLabels[type] || type;
      typeFilter.append(option);
    }
    search.disabled = false;
    typeFilter.disabled = false;
    render();
  } catch (error) {
    console.error("Could not load catalog:", error);
    status.textContent = "The catalog could not be loaded. Please try again later.";
  }
}

search.addEventListener("input", render);
typeFilter.addEventListener("change", render);
loadCatalog();

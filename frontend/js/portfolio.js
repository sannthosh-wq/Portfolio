const API_BASE = "http://127.0.0.1:8000";

const fallbackProjects = [
  {
    id: 1,
    title: "Aurum Bistro",
    category: "Restaurant Website",
    description: "A high-end dining website with reservation-first flows, local SEO, cinematic menu sections, and elegant mobile booking.",
    image_url: "",
    technologies: ["HTML", "CSS", "JavaScript", "FastAPI"],
    live_url: "https://example.com"
  },
  {
    id: 2,
    title: "Nexa Realty",
    category: "Real Estate Website",
    description: "A premium real estate presence with polished listings, inquiry capture, neighborhood proof, and fast property discovery.",
    image_url: "",
    technologies: ["SEO", "JavaScript", "PostgreSQL"],
    live_url: "https://example.com"
  },
  {
    id: 3,
    title: "VoltEdge",
    category: "Startup Landing Page",
    description: "A conversion-focused startup launch page built for positioning, pricing, waitlist capture, and investor-grade confidence.",
    image_url: "",
    technologies: ["HTML", "CSS", "Analytics"],
    live_url: "https://example.com"
  },
  {
    id: 4,
    title: "PrimeOps",
    category: "Business Website",
    description: "A lead-generation business site with services, trust proof, performance-first code, and a polished contact journey.",
    image_url: "",
    technologies: ["FastAPI", "PostgreSQL", "CSS"],
    live_url: "https://example.com"
  },
  {
    id: 5,
    title: "LuxeBuild Studio",
    category: "Agency Website",
    description: "A boutique agency website with premium animations, service architecture, case-study proof, and persuasive CTAs.",
    image_url: "",
    technologies: ["HTML", "CSS", "Motion"],
    live_url: "https://example.com"
  }
];

let projectState = fallbackProjects;

function projectMatches(project, filter) {
  return filter === "all" || project.category.toLowerCase().includes(filter.toLowerCase());
}

function renderProjects(filter = "all") {
  const grid = document.getElementById("projectGrid");
  if (!grid) return;
  const projects = projectState.filter((project) => projectMatches(project, filter));
  grid.innerHTML = projects.map((project) => `
    <article class="project-card reveal in-view" data-project-id="${project.id}">
      <div class="project-art" role="img" aria-label="${project.title} preview"></div>
      <div class="project-info">
        <p class="eyebrow">${project.category}</p>
        <h3>${project.title}</h3>
        <p>${project.description}</p>
        <div class="badges">${project.technologies.map((tech) => `<span>${tech}</span>`).join("")}</div>
      </div>
    </article>
  `).join("");

  grid.querySelectorAll(".project-card").forEach((card) => {
    card.addEventListener("click", () => openProjectModal(Number(card.dataset.projectId)));
  });
}

function openProjectModal(projectId) {
  const project = projectState.find((item) => item.id === projectId);
  const modal = document.getElementById("projectModal");
  const content = document.getElementById("modalContent");
  if (!project || !modal || !content) return;
  content.innerHTML = `
    <p class="eyebrow">${project.category}</p>
    <h2>${project.title}</h2>
    <p>${project.description}</p>
    <div class="badges">${project.technologies.map((tech) => `<span>${tech}</span>`).join("")}</div>
    <br>
    <a class="btn btn-primary" href="${project.live_url || "#"}" target="_blank" rel="noreferrer">Live Preview</a>
  `;
  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
}

async function loadProjects() {
  try {
    const response = await fetch(`${API_BASE}/projects`);
    if (!response.ok) throw new Error("Project API unavailable");
    const projects = await response.json();
    if (projects.length) projectState = projects;
  } catch (error) {
    projectState = fallbackProjects;
  }
  renderProjects();
}

window.addEventListener("DOMContentLoaded", () => {
  loadProjects();
  const filters = document.getElementById("filters");
  const modal = document.getElementById("projectModal");
  const closeModal = document.getElementById("closeModal");

  filters?.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    filters.querySelectorAll("button").forEach((item) => item.classList.remove("active"));
    button.classList.add("active");
    renderProjects(button.dataset.filter);
  });

  closeModal?.addEventListener("click", () => {
    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
  });
});

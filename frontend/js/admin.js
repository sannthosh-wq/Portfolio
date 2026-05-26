const ADMIN_API_BASE = "http://127.0.0.1:8000";

async function request(path, options = {}) {
  const response = await fetch(`${ADMIN_API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options
  });
  if (!response.ok) throw new Error("API request failed");
  if (response.status === 204) return null;
  return response.json();
}

async function loadAdmin() {
  const stats = await request("/admin/stats");
  document.getElementById("leadCount").textContent = stats.total_contacts;
  document.getElementById("projectCount").textContent = stats.total_projects;
  renderProjects(stats.latest_projects);
  renderContacts(stats.latest_contacts);
}

function renderProjects(projects) {
  const table = document.getElementById("adminProjects");
  table.innerHTML = projects.map((project) => `
    <tr>
      <td>${project.title}</td>
      <td>${project.category}</td>
      <td><button data-delete="${project.id}">Delete</button></td>
    </tr>
  `).join("");
}

function renderContacts(contacts) {
  const table = document.getElementById("adminContacts");
  table.innerHTML = contacts.map((contact) => `
    <tr>
      <td>${contact.name}</td>
      <td>${contact.email}</td>
      <td>${contact.project_type}</td>
      <td>${contact.budget}</td>
    </tr>
  `).join("");
}

window.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("projectForm");
  const status = document.getElementById("adminStatus");
  const projectsTable = document.getElementById("adminProjects");

  loadAdmin().catch(() => {
    status.textContent = "Start the FastAPI backend to load dashboard data.";
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    data.technologies = data.technologies.split(",").map((item) => item.trim()).filter(Boolean);
    data.live_url = data.live_url || null;

    try {
      await request("/projects", { method: "POST", body: JSON.stringify(data) });
      form.reset();
      status.textContent = "Project added.";
      await loadAdmin();
    } catch (error) {
      status.textContent = "Could not add project. Check required fields and backend.";
    }
  });

  projectsTable.addEventListener("click", async (event) => {
    const button = event.target.closest("[data-delete]");
    if (!button) return;
    await request(`/projects/${button.dataset.delete}`, { method: "DELETE" });
    await loadAdmin();
  });
});

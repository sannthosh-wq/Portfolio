(function () {
  const root = document.documentElement;
  const saved = localStorage.getItem("santweb-theme");
  const preferred = window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
  root.dataset.theme = saved || preferred;

  function toggleTheme() {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    localStorage.setItem("santweb-theme", next);
  }

  window.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("#themeToggle").forEach((button) => {
      button.addEventListener("click", toggleTheme);
    });
  });
})();

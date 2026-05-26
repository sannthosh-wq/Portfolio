window.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("contactForm");
  const status = document.getElementById("formStatus");
  if (!form || !status) return;

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    status.textContent = "Sending inquiry...";

    const payload = Object.fromEntries(new FormData(form).entries());

    try {
      const response = await fetch(`${API_BASE}/contact`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      if (!response.ok) throw new Error("Please check the form and try again.");
      form.reset();
      status.textContent = "Inquiry sent. SantWeb will get back to you soon.";
    } catch (error) {
      status.textContent = "Could not send right now. Make sure the backend is running.";
    }
  });
});

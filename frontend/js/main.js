const testimonials = [
  { quote: "SantWeb made our business look instantly more premium. Leads started coming from the new site in the first week.", name: "Arjun M, Local Founder" },
  { quote: "The design felt expensive, but the process was clean and fast. Exactly what our launch needed.", name: "Priya S, Startup Operator" },
  { quote: "Fast website, clear message, and a backend we can actually use. Strong work from start to launch.", name: "Rahul K, Agency Owner" }
];

window.addEventListener("DOMContentLoaded", () => {
  const navbar = document.getElementById("navbar");
  const menuToggle = document.getElementById("menuToggle");
  const navLinks = document.getElementById("navLinks");
  const testimonialCard = document.getElementById("testimonialCard");
  let testimonialIndex = 0;

  window.addEventListener("scroll", () => {
    navbar?.classList.toggle("scrolled", window.scrollY > 20);
    const sections = [...document.querySelectorAll("main section[id]")];
    const active = sections.findLast((section) => window.scrollY >= section.offsetTop - 160);
    document.querySelectorAll(".nav-links a").forEach((link) => {
      link.classList.toggle("active", active && link.getAttribute("href") === `#${active.id}`);
    });
  });

  menuToggle?.addEventListener("click", () => navLinks?.classList.toggle("open"));
  navLinks?.addEventListener("click", () => navLinks.classList.remove("open"));

  function renderTestimonial() {
    if (!testimonialCard) return;
    const item = testimonials[testimonialIndex % testimonials.length];
    testimonialCard.innerHTML = `<p>★★★★★</p><h3>“${item.quote}”</h3><strong>${item.name}</strong>`;
    testimonialIndex += 1;
  }

  renderTestimonial();
  setInterval(renderTestimonial, 4300);

  document.querySelectorAll(".faq-item").forEach((item) => {
    item.addEventListener("click", () => item.classList.toggle("open"));
  });
});

document.addEventListener("DOMContentLoaded", () => {
  // Smooth scroll for internal navigation
  document.querySelectorAll('a[href^="#"]').forEach((link) => {
    link.addEventListener("click", (event) => {
      const target = document.querySelector(link.getAttribute("href"));

      if (!target) return;

      event.preventDefault();

      target.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    });
  });

  // Small visual feedback on CTA buttons
  document.querySelectorAll(".primary-btn, .nav-cta").forEach((button) => {
    button.addEventListener("click", () => {
      button.classList.add("clicked");
    });
  });
});

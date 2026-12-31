// Shared behaviour: theme toggle, mobile menu, scroll reveal. No dependencies.
(function () {
  const root = document.documentElement;
  const KEY = "mc-theme";
  root.classList.add("js"); // site.css hides .reveal items only when this script runs

  try {
    const saved = localStorage.getItem(KEY);
    if (saved === "light" || saved === "dark") root.dataset.theme = saved;
  } catch (e) {
    console.debug("Could not read saved theme; using system preference.", e);
  }

  function currentTheme() {
    if (root.dataset.theme) return root.dataset.theme;
    return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  document.addEventListener("DOMContentLoaded", function () {
    const themeBtn = document.querySelector("[data-theme-toggle]");
    if (themeBtn) {
      const label = () => themeBtn.setAttribute("aria-label",
        currentTheme() === "dark" ? "Switch to light theme" : "Switch to dark theme");
      label();
      themeBtn.addEventListener("click", function () {
        const next = currentTheme() === "dark" ? "light" : "dark";
        root.dataset.theme = next;
        try { localStorage.setItem(KEY, next); } catch (e) {
          console.debug("Could not save theme choice.", e);
        }
        label();
      });
    }

    const menuBtn = document.querySelector("[data-menu-toggle]");
    const menu = document.getElementById("mobile-nav");
    if (menuBtn && menu) {
      menuBtn.addEventListener("click", function () {
        const open = menu.classList.toggle("open");
        menuBtn.setAttribute("aria-expanded", String(open));
      });
    }

    const items = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) {
      items.forEach((el) => el.classList.add("in"));
      return;
    }
    const io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("in"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    items.forEach((el) => io.observe(el));
  });
})();

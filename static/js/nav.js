(function () {
    "use strict";

    const header = document.getElementById("site-header");
    const toggle = document.querySelector(".navbar-toggle");
    const menu = document.getElementById("navbar-menu");
    const links = document.querySelectorAll(".nav-link[href^='#']");

    function setMenuOpen(open) {
        toggle?.classList.toggle("is-active", open);
        menu?.classList.toggle("is-open", open);
        toggle?.setAttribute("aria-expanded", String(open));
        document.body.style.overflow = open ? "hidden" : "";
    }

    toggle?.addEventListener("click", () => setMenuOpen(!menu?.classList.contains("is-open")));
    links.forEach((link) => link.addEventListener("click", () => setMenuOpen(false)));

    document.addEventListener("click", (event) => {
        if (menu?.classList.contains("is-open") && !menu.contains(event.target) && !toggle?.contains(event.target)) {
            setMenuOpen(false);
        }
    });

    window.addEventListener("resize", () => {
        if (window.innerWidth > 768) setMenuOpen(false);
    });

    window.addEventListener("scroll", () => {
        header?.classList.toggle("is-scrolled", window.scrollY > 20);
    }, { passive: true });

    const sectionObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            const id = entry.target.id;
            links.forEach((link) => link.classList.toggle("is-active", link.getAttribute("href") === "#" + id));
        });
    }, { rootMargin: "-45% 0px -50% 0px" });

    document.querySelectorAll("section[id]").forEach((section) => sectionObserver.observe(section));
})();

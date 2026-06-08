/* =========================================================
   Jaya Vishwakarma — Portfolio · interactions
   ========================================================= */
(function () {
  "use strict";

  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const prefersReduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Preloader ---------- */
  const preloader = $("#preloader");
  const bar = $("#preloaderBar");
  let p = 0;
  const tick = setInterval(() => {
    p = Math.min(100, p + Math.random() * 26);
    if (bar) bar.style.width = p + "%";
    if (p >= 100) {
      clearInterval(tick);
      setTimeout(() => preloader && preloader.classList.add("is-done"), 250);
    }
  }, 130);
  window.addEventListener("load", () => {
    p = 100; if (bar) bar.style.width = "100%";
    setTimeout(() => preloader && preloader.classList.add("is-done"), 300);
  });

  /* ---------- Theme toggle ---------- */
  const root = document.documentElement;
  const themeToggle = $("#themeToggle");
  const saved = localStorage.getItem("theme");
  if (saved) root.setAttribute("data-theme", saved);
  else if (matchMedia("(prefers-color-scheme: light)").matches) root.setAttribute("data-theme", "light");

  themeToggle && themeToggle.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
    root.setAttribute("data-theme", next);
    localStorage.setItem("theme", next);
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", next === "light" ? "#eef1f8" : "#070a14");
  });

  /* ---------- Year ---------- */
  const yearEl = $("#year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- Navbar: scroll state + mobile menu ---------- */
  const nav = $("#nav");
  const burger = $("#navBurger");
  const navLinks = $("#navLinks");

  const onScroll = () => {
    nav && nav.classList.toggle("is-scrolled", window.scrollY > 20);
    // scroll progress
    const sp = $("#scrollProgress");
    if (sp) {
      const h = document.documentElement.scrollHeight - window.innerHeight;
      sp.style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + "%";
    }
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const closeMenu = () => {
    burger && burger.classList.remove("is-open");
    navLinks && navLinks.classList.remove("is-open");
    burger && burger.setAttribute("aria-expanded", "false");
  };
  burger && burger.addEventListener("click", () => {
    const open = burger.classList.toggle("is-open");
    navLinks && navLinks.classList.toggle("is-open", open);
    burger.setAttribute("aria-expanded", String(open));
  });
  $$("#navLinks a").forEach((a) => a.addEventListener("click", closeMenu));

  /* ---------- Active link on scroll (scroll-spy) ---------- */
  const sections = $$("main section[id]");
  const linkMap = new Map($$("#navLinks a").map((a) => [a.getAttribute("href").slice(1), a]));
  const spy = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          linkMap.forEach((a) => a.classList.remove("is-active"));
          const link = linkMap.get(e.target.id);
          link && link.classList.add("is-active");
        }
      });
    },
    { rootMargin: "-45% 0px -50% 0px" }
  );
  sections.forEach((s) => spy.observe(s));

  /* ---------- Reveal on scroll ---------- */
  const revealEls = $$(".reveal");
  if (prefersReduced) {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  } else {
    const ro = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            const delay = parseInt(e.target.dataset.delay || "0", 10);
            setTimeout(() => e.target.classList.add("is-visible"), delay);
            obs.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revealEls.forEach((el) => ro.observe(el));
  }

  /* ---------- Typewriter ---------- */
  const typed = $("#typed");
  if (typed && !prefersReduced) {
    const words = ["scalable backends.", "fast REST APIs.", "reliable systems.", "clean Java code.", "high-performance engines."];
    let wi = 0, ci = 0, deleting = false;
    const type = () => {
      const w = words[wi];
      typed.textContent = w.slice(0, ci);
      if (!deleting && ci < w.length) { ci++; setTimeout(type, 70); }
      else if (!deleting && ci === w.length) { deleting = true; setTimeout(type, 1500); }
      else if (deleting && ci > 0) { ci--; setTimeout(type, 35); }
      else { deleting = false; wi = (wi + 1) % words.length; setTimeout(type, 350); }
    };
    type();
  } else if (typed) {
    typed.textContent = "scalable backends.";
  }

  /* ---------- Animated counters ---------- */
  const counters = $$(".stat__num");
  const animateCount = (el) => {
    const target = parseFloat(el.dataset.count);
    const decimals = parseInt(el.dataset.decimals || "0", 10);
    const suffix = el.dataset.suffix || "";
    const dur = 1600;
    const start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / dur);
      const eased = 1 - Math.pow(1 - t, 3);
      const val = target * eased;
      el.textContent =
        (decimals ? val.toFixed(decimals) : Math.round(val).toLocaleString()) + suffix;
      if (t < 1) requestAnimationFrame(step);
      else el.textContent = (decimals ? target.toFixed(decimals) : target.toLocaleString()) + suffix;
    };
    requestAnimationFrame(step);
  };
  const countObs = new IntersectionObserver(
    (entries, obs) => entries.forEach((e) => {
      if (e.isIntersecting) { animateCount(e.target); obs.unobserve(e.target); }
    }),
    { threshold: 0.5 }
  );
  counters.forEach((c) => countObs.observe(c));

  /* ---------- Project filtering ---------- */
  const filters = $$(".filter");
  const projects = $$("#projects-grid .project");
  filters.forEach((btn) => {
    btn.addEventListener("click", () => {
      filters.forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      const f = btn.dataset.filter;
      projects.forEach((card) => {
        const tags = (card.dataset.tags || "").split(" ");
        const show = f === "all" || tags.includes(f) || tags.includes("all");
        card.classList.toggle("is-hidden", !show);
      });
    });
  });

  /* ---------- Toast helper ---------- */
  const toast = $("#toast");
  let toastTimer;
  const showToast = (msg, type = "") => {
    if (!toast) return;
    toast.textContent = msg;
    toast.className = "toast is-show " + (type ? "is-" + type : "");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => (toast.className = "toast"), 3800);
  };

  /* ---------- Contact form ---------- */
  const form = $("#contactForm");
  if (form) {
    const submitBtn = $("#submitBtn");
    const setError = (name, msg) => {
      const field = form.querySelector(`[name="${name}"]`).closest(".field");
      field.classList.toggle("has-error", !!msg);
      const err = field.querySelector(".field__err");
      if (err) err.textContent = msg || "";
    };
    const validEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const data = Object.fromEntries(new FormData(form));
      let ok = true;
      if (!data.name || data.name.trim().length < 2) { setError("name", "Please enter your name."); ok = false; } else setError("name");
      if (!validEmail(data.email || "")) { setError("email", "Enter a valid email."); ok = false; } else setError("email");
      if (!data.message || data.message.trim().length < 10) { setError("message", "Message is a bit short (10+ chars)."); ok = false; } else setError("message");
      if (data.botcheck) return; // honeypot
      if (!ok) return;

      const key = form.querySelector('[name="access_key"]').value;
      // If Web3Forms key not configured, gracefully fall back to mailto.
      if (!key || key === "YOUR_WEB3FORMS_ACCESS_KEY") {
        const subject = encodeURIComponent("Portfolio message from " + data.name);
        const body = encodeURIComponent(`${data.message}\n\n— ${data.name} (${data.email})`);
        window.location.href = `mailto:jayas9239@gmail.com?subject=${subject}&body=${body}`;
        showToast("Opening your email app…", "ok");
        return;
      }

      submitBtn.classList.add("is-loading");
      submitBtn.disabled = true;
      try {
        const res = await fetch("https://api.web3forms.com/submit", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(data),
        });
        const json = await res.json();
        if (json.success) { showToast("Message sent — thank you! 🎉", "ok"); form.reset(); }
        else showToast("Something went wrong. Try email instead.", "err");
      } catch {
        showToast("Network error. Please email me directly.", "err");
      } finally {
        submitBtn.classList.remove("is-loading");
        submitBtn.disabled = false;
      }
    });
  }
})();

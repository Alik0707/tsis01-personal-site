/* Progressive enhancement only: every page works without this file.
   1) mobile menu toggle, 2) reveal animation, 3) contact form validation + mailto. */
(function () {
  "use strict";

  // 1. Mobile menu
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("main-nav");
  if (toggle && nav) {
    nav.setAttribute("data-open", "false");
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.setAttribute("data-open", String(!open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        toggle.setAttribute("aria-expanded", "false");
        nav.setAttribute("data-open", "false");
        toggle.focus();
      }
    });
  }

  // 2. Reveal animation. Content is hidden only after this script has run,
  //    so a failed script load can never leave the page blank.
  var items = document.querySelectorAll(".reveal");
  document.documentElement.classList.add("motion");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -5% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  // 3. Contact form
  var form = document.getElementById("contact-form");
  if (!form) return;

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var status = form.querySelector(".form-status");
  var rules = {
    name: function (v) { return v.length >= 2 && v.length <= 80 ? "" : form.dataset.errName; },
    email: function (v) { return v.length <= 254 && EMAIL_RE.test(v) ? "" : form.dataset.errEmail; },
    message: function (v) { return v.length >= 10 && v.length <= 2000 ? "" : form.dataset.errMessage; }
  };

  function check(field) {
    var msg = rules[field.name](field.value.trim());
    var out = document.getElementById(field.id + "-err");
    out.textContent = msg;
    if (msg) { field.setAttribute("aria-invalid", "true"); }
    else { field.removeAttribute("aria-invalid"); }
    return !msg;
  }

  Object.keys(rules).forEach(function (name) {
    var field = form.elements[name];
    field.addEventListener("blur", function () { if (field.value) check(field); });
    field.addEventListener("input", function () {
      if (field.getAttribute("aria-invalid") === "true") check(field);
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var firstBad = null;
    Object.keys(rules).forEach(function (name) {
      var field = form.elements[name];
      if (!check(field) && !firstBad) firstBad = field;
    });
    if (firstBad) {
      status.textContent = form.dataset.errSummary;
      status.className = "form-status is-error";
      firstBad.focus();
      return;
    }
    var v = function (n) { return form.elements[n].value.trim(); };
    var body = v("message") + "\n\n— " + v("name") + " <" + v("email") + ">";
    var href = "mailto:" + encodeURIComponent(form.dataset.to).replace("%40", "@") +
      "?subject=" + encodeURIComponent(form.dataset.subject) +
      "&body=" + encodeURIComponent(body);
    status.textContent = form.dataset.success;
    status.className = "form-status";
    window.location.href = href;
  });
})();

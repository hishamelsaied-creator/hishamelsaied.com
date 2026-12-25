(function () {
  // Old single-page links (hishamelsaied.com/#coaching) go to the new pages.
  var AR = document.documentElement.lang === "ar";
  var T = AR ? {
    copied: "تم النسخ.",
    copyFail: "تعذّر النسخ. يرجى تحديد النص ونسخه.",
    missing: "يرجى كتابة اسمك وبريدك الإلكتروني وبضعة أسطر عما تريده.",
    badEmail: "يبدو أن البريد الإلكتروني غير صحيح. يرجى التحقق منه.",
    sending: "جارٍ الإرسال...",
    sent: "شكراً لك. وصلني استفسارك وسأرد عليك شخصياً.",
    notSent: "تعذّر إرسال استفسارك. يرجى مراسلتي مباشرة على hisham@hishamelsaied.com.",
    photo: "صورة "
  } : {
    copied: "Copied.",
    copyFail: "Couldn't copy. Please select the text and copy it.",
    missing: "Please add your name, your email and a few lines about what you'd like.",
    badEmail: "That email address doesn't look right. Please check it.",
    sending: "Sending...",
    sent: "Thank you. Your enquiry has reached me and I will reply personally.",
    notSent: "Your enquiry could not be sent. Please email me directly at hisham@hishamelsaied.com.",
    photo: "Photo "
  };
  var legacy = { about: "/about/", coaching: "/coaching/", articles: "/speaking/", speaking: "/speaking/", media: "/media/", contact: "/contact/" };
  var h = (location.hash || "").replace("#", "");
  if (location.pathname === "/" && legacy[h]) { location.replace(legacy[h]); return; }

  var nav = document.getElementById("nav");
  var toggle = document.getElementById("menu-toggle");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest("a[href*='#']")) { nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }


  // Home page testimonials
  var xq = Array.prototype.slice.call(document.querySelectorAll("#x-quotes .x-q"));
  var xd = document.getElementById("x-dots");
  if (xq.length && xd) {
    var xi = 0, xt = null;
    var xgo = function (n) {
      xq[xi].classList.remove("on"); xd.children[xi].classList.remove("on");
      xi = n; xq[xi].classList.add("on"); xd.children[xi].classList.add("on");
    };
    xq.forEach(function (_, n) {
      var b = document.createElement("button");
      b.type = "button"; b.setAttribute("aria-label", (AR ? "الشهادة " + (n + 1) + " من " + xq.length : "Testimonial " + (n + 1) + " of " + xq.length));
      if (!n) b.className = "on";
      b.addEventListener("click", function () { clearInterval(xt); xgo(n); });
      xd.appendChild(b);
    });
    var xstart = function () { clearInterval(xt); if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) xt = setInterval(function () { xgo((xi + 1) % xq.length); }, 10000); };
    var xbox = xd.parentNode;
    xbox.addEventListener("mouseenter", function () { clearInterval(xt); });
    xbox.addEventListener("mouseleave", xstart);
    xbox.addEventListener("focusin", function () { clearInterval(xt); });
    xstart();
  }

  // Home page photo slideshow
  var slides = Array.prototype.slice.call(document.querySelectorAll("#show .slide"));
  var dots = document.getElementById("dots");
  if (slides.length && dots) {
    var current = 0, timer = null;
    var go = function (i) {
      current = (i + slides.length) % slides.length;
      slides.forEach(function (sl, n) { sl.classList.toggle("on", n === current); });
      Array.prototype.forEach.call(dots.children, function (d, n) { d.setAttribute("aria-current", n === current ? "true" : "false"); });
    };
    var play = function () {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      clearInterval(timer);
      timer = setInterval(function () { go(current + 1); }, 5000);
    };
    slides.forEach(function (sl, n) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", T.photo + (n + 1));
      b.addEventListener("click", function () { go(n); play(); });
      dots.appendChild(b);
    });
    go(0); play();
  }

  // Speaker kit: copy buttons
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var note = b.nextElementSibling, text = [].map.call(document.getElementById(b.dataset.copy).querySelectorAll("p"), function (p) { return p.textContent; }).join("\n\n");
      try { navigator.clipboard.writeText(text).then(function () { note.textContent = T.copied; }, function () { note.textContent = T.copyFail; }); } catch (e) { note.textContent = T.copyFail; }
    });
  });
  // About page: copy biography
  var copyBtn = document.getElementById("copy-bio");
  if (copyBtn) {
    var copyNote = document.getElementById("copy-note");
    copyBtn.addEventListener("click", function () {
      var text = document.getElementById("bio-text").textContent;
      try {
        navigator.clipboard.writeText(text).then(function () {
          copyNote.textContent = T.copied;
        }, function () {
          copyNote.textContent = T.copyFail;
        });
      } catch (e) {
        copyNote.textContent = T.copyFail;
      }
    });
  }

  // Invitation to the self-check: once per visitor, after 30 seconds or a scroll
  (function () {
    if (/self-check|contact|session-booked|shop|newsletter|speaker-kit|\/books\/[^/]+\/|\/resources\/[^/]+\//.test(location.pathname)) return;
    var seen = false;
    try { seen = !!localStorage.getItem("sc-invite") || !!sessionStorage.getItem("pop-shown"); } catch (e) {}
    if (seen) return;
    var P = AR ? { l: "تقييم ذاتي مجاني", h: "كيف يرى رئيسك التنفيذي الموارد البشرية؟", p: "١٥ سؤالاً عن مواقف حقيقية في نحو ٣ دقائق. يصلك تقريرك على بريدك الإلكتروني خلال ٣ دقائق.", g: ["درجتك في خمسة مجالات، مع خريطة حرارية لإجاباتك", "خطة ٩٠ يوماً لمجالي الأولوية، بصيغة PDF", "خمسة أسئلة تطرحها على رئيسك التنفيذي", "اختياري: قارن رؤيتك برؤيته"], b: "ابدأ التقييم", n: "ليس الآن", x: "إغلاق", u: "/ar/hr-self-check/" }
      : { l: "Free self-check", h: "How does your CEO see HR?", p: "15 questions about real situations, about 3 minutes. Your report reaches you by email within 3 minutes.", g: ["Your score in five areas, with a heat map of your answers", "A 90-day plan for your two priority areas, as a PDF", "Five questions to ask your CEO", "Optional: compare your view with your CEO's"], b: "Start the self-check", n: "Not now", x: "Close", u: "/hr-self-check/" };
    var shown = false, show = function () {
      if (shown) return; shown = true;
      window.removeEventListener("scroll", onScroll);
      var bg = document.createElement("div");
      bg.className = "pop-bg";
      var cells = ["#4f8f72","#c9ae82","#b9783c","#c9ae82","#8f3b34","#4f8f72","#b9783c","#4f8f72","#c9ae82"].map(function (c) { return '<i style="background:' + c + '"></i>'; }).join("");
      bg.innerHTML = '<div class="pop" role="dialog" aria-modal="true" aria-label="' + P.h + '"><button type="button" class="pop-x" aria-label="' + P.x + '">&times;</button><span class="label">' + P.l + '</span><h2>' + P.h + '</h2><p>' + P.p + '</p><div class="pop-map" aria-hidden="true">' + cells + '</div><ul>' + P.g.map(function (x) { return "<li>" + x + "</li>"; }).join("") + '</ul><a class="btn" href="' + P.u + '">' + P.b + '</a><button type="button" class="pop-no">' + P.n + '</button></div>';
      document.body.appendChild(bg);
      var onKey = function (e) {
        if (e.key === "Escape") close();
        if (e.key === "Tab") { var f = bg.querySelectorAll("a, button"), a = f[0], z = f[f.length - 1];
          if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
          else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
      };
      var close = function () { document.removeEventListener("keydown", onKey); bg.parentNode && bg.parentNode.removeChild(bg); };
      bg.querySelector(".pop-x").onclick = close;
      bg.querySelector(".pop-no").onclick = close;
      bg.addEventListener("click", function (e) { if (e.target === bg) close(); });
      document.addEventListener("keydown", onKey);
      try { localStorage.setItem("sc-invite", "1"); sessionStorage.setItem("pop-shown", "1"); } catch (e) {}
      setTimeout(function () { bg.classList.add("in"); bg.querySelector(".btn").focus(); }, 30);
    };
    var onScroll = function () {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      if (h > 0 && window.scrollY / h >= 0.4) show();
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    var t0 = Date.now();
    if (window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
      document.addEventListener("mouseout", function (e) {
        if (!e.relatedTarget && e.clientY <= 0 && Date.now() - t0 > 5000) show();
      });
    }
    setTimeout(show, 30000);
  })();

  // Second invitation: a single paid session, for visitors who stay longer
  (function () {
    if (/self-check|contact|session-booked|shop|newsletter|speaker-kit|\/books\/[^/]+\/|\/resources\/[^/]+\//.test(location.pathname)) return;
    var start = Date.now();
    try {
      if (localStorage.getItem("ss-invite")) return;
      var s0 = parseInt(sessionStorage.getItem("visit-start"), 10);
      if (s0) start = s0; else sessionStorage.setItem("visit-start", String(start));
    } catch (e) {}
    var P = AR ? { l: "جلسة واحدة", h: "هل يشغلك أمر ما الآن؟", p: "احجز جلسة واحدة معي مدتها ٦٠ دقيقة حول موضوع حقيقي واحد. عبر الإنترنت، بالعربية أو الإنجليزية. تدفع بأمان، ثم تختار وقتك.", g: ["محادثة صعبة قادمة", "قرار ترقية أو مسار مهني", "دور جديد، أو مدير لا تفهم ما يريده"], b: "احجز جلسة واحدة", n: "ليس الآن", x: "إغلاق" }
      : { l: "One session", h: "Something on your mind right now?", p: "Book a single 60-minute session with me on one real issue. Online, in Arabic or English. Pay securely, then choose your time.", g: ["A difficult conversation coming up", "A promotion or career decision", "A new role, or a manager you can't read"], b: "Book a single session", n: "Not now", x: "Close" };
    var show = function () {
      if (document.querySelector(".pop-bg")) { setTimeout(show, 20000); return; }
      try { if (!localStorage.getItem("sc-invite") || sessionStorage.getItem("pop-shown")) return; localStorage.setItem("ss-invite", "1"); sessionStorage.setItem("pop-shown", "1"); } catch (e) {}
      var bg = document.createElement("div");
      bg.className = "pop-bg";
      bg.innerHTML = '<div class="pop pop-split" role="dialog" aria-modal="true" aria-label="' + P.h + '"><button type="button" class="pop-x" aria-label="' + P.x + '">&times;</button><img class="pop-face" src="/img/hisham-closeup.jpg" alt="' + (AR ? "هشام السعيد" : "Hisham Elsaied") + '" width="483" height="724"><div class="pop-body"><span class="label">' + P.l + '</span><h2>' + P.h + '</h2><p>' + P.p + '</p><ul>' + P.g.map(function (x) { return "<li>" + x + "</li>"; }).join("") + '</ul><a class="btn" href="https://buy.stripe.com/3cIfZh2dR7u1g8xfaM6Vq01" rel="noopener">' + P.b + '</a><button type="button" class="pop-no">' + P.n + '</button></div></div>';
      document.body.appendChild(bg);
      var onKey = function (e) {
        if (e.key === "Escape") close();
        if (e.key === "Tab") { var f = bg.querySelectorAll("a, button"), a = f[0], z = f[f.length - 1];
          if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
          else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
      };
      var close = function () { document.removeEventListener("keydown", onKey); bg.parentNode && bg.parentNode.removeChild(bg); };
      bg.querySelector(".pop-x").onclick = close;
      bg.querySelector(".pop-no").onclick = close;
      bg.addEventListener("click", function (e) { if (e.target === bg) close(); });
      document.addEventListener("keydown", onKey);
      setTimeout(function () { bg.classList.add("in"); bg.querySelector(".btn").focus(); }, 30);
    };
    setTimeout(show, Math.max(5000, 120000 - (Date.now() - start)));
  })();

  // Contact page: enquiry form, delivered by email
  var form = document.getElementById("enquiry-form");
  if (form) {
    if (/[?&]interest=ask-hisham/.test(location.search)) {
      var ft = document.getElementById("f-type");
      if (ft) ft.value = "Ask Hisham waiting list";
    }
    var msg = document.getElementById("form-msg");
    var val = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = val("f-name"), email = val("f-email"), text = val("f-msg");
      var waitlist = val("f-type") === "Ask Hisham waiting list";
      if (waitlist && !text) text = "Please tell me when Ask Hisham launches.";
      msg.classList.add("show");
      if (!name || !email || !text) { msg.textContent = T.missing; return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { msg.textContent = T.badEmail; return; }
      if (val("f-hp")) { msg.textContent = T.sent; return; }
      var btn = form.querySelector("button[type=submit]");
      btn.disabled = true;
      msg.textContent = T.sending;
      fetch("https://formsubmit.co/ajax/hisham@hishamelsaied.com", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify({
          _subject: (waitlist ? "Ask Hisham waiting list: " : "Website enquiry from ") + name,
          _template: "table",
          _captcha: "false",
          Name: name,
          "Job title and organisation": val("f-role"),
          email: email,
          "Preferred language": val("f-lang"),
          About: val("f-type"),
          Message: text,
          Page: location.href
        })
      }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          if (res.ok && String(res.d.success) !== "false") { msg.textContent = T.sent; form.reset(); }
          else { msg.textContent = T.notSent; }
        })
        .catch(function () { msg.textContent = T.notSent; })
        .then(function () { btn.disabled = false; });
    });
  }
})();

document.addEventListener("click", function (e) {
  var b = e.target.closest ? e.target.closest(".yt") : null;
  if (!b) return;
  var f = document.createElement("iframe");
  f.src = "https://www.youtube-nocookie.com/embed/" + b.getAttribute("data-id") + "?autoplay=1&rel=0&start=" + (b.getAttribute("data-t") || 0);
  f.title = b.getAttribute("aria-label") || "Video";
  f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
  f.allowFullscreen = true;
  b.parentNode.replaceChild(f, b);
});

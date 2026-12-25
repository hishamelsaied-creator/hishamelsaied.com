// The buyer's library. The part of the link after # is never sent to a server: it names the order and holds the key that opens it, here in the browser.
(function () {
  var T = window.LIB, root = document.getElementById("lib"), msg = document.getElementById("dl-msg"), say = function (s) { msg.textContent = s; };
  var m = location.hash.slice(1).match(/^([a-z-]+)\.([A-Za-z0-9_-]{43})$/), copy = document.getElementById("dl-copy");
  addEventListener("hashchange", function () { location.reload(); });
  if (!m) { say(T.nokey); copy.hidden = true; return; }
  document.querySelectorAll('a[href="/shop/library/"], a[href="/ar/shop/library/"]').forEach(function (a) { a.href += location.hash; });
  var raw = function (k) { return Uint8Array.from(atob(k.replace(/-/g, "+").replace(/_/g, "/") + "="), function (c) { return c.charCodeAt(0); }); };
  var open = async function (f, k) {
    var r = await fetch("/shop/files/" + f + ".bin"); if (!r.ok) throw 0;
    var d = new Uint8Array(await r.arrayBuffer()), key = await crypto.subtle.importKey("raw", raw(k), "AES-GCM", false, ["decrypt"]);
    return crypto.subtle.decrypt({ name: "AES-GCM", iv: d.subarray(0, 12) }, key, d.subarray(12));
  };
  var el = function (t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
  var busy = false, lock = function (b) { busy = b; root.querySelectorAll("button[data-d]").forEach(function (x) { x.disabled = b; }); };
  var save = function (parts, type, name) {
    var a = el("a"), u = URL.createObjectURL(new Blob(parts, { type: type })); a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(u); }, 300000);
  };
  var btn = function (label, cls, note, go) {
    var d = el("div"), b = el("button", cls, label), n = el("small", "", note); b.type = "button"; b.dataset.d = 1; d.append(b, n);
    b.addEventListener("click", async function () { if (busy) return; lock(true); n.textContent = T.busy; try { await go(function (s) { n.textContent = s; }); n.textContent = T.done; } catch (e) { n.textContent = T.fail; } lock(false); b.focus(); });
    return d;
  };
  var current = null, book = function (b) {
    var s = el("section", "lib-book"), im = el("img"), w = el("div", "stack"), acts = el("div", "dl-acts"), h = el("h2", "", b.title);
    im.src = "/img/book-" + b.slug + ".jpg"; im.alt = ""; im.width = 800; im.height = 1200; h.dir = "ltr"; w.append(h, acts); s.append(im, w);
    [["pdf", "application/pdf", "btn"], ["epub", "application/epub+zip", "btn line"]].forEach(function (x) {
      acts.append(btn(T[x[0]], x[2], T[x[0] + "n"] + " " + T.mb.replace("%", T.num(b[x[0]].mb)), async function () { save([await open(b[x[0]].f, b.k)], x[1], b.file + " - Hisham Elsaied." + x[0]); }));
    });
    if (b.audio) {
      var A = b.audio, now = el("p", "lib-now"), au = el("audio"), ol = el("ol", "lib-ch"), url = null, seq = 0, det = el("details"), key = "lib-" + b.slug;
      acts.append(btn(T.mp3, "btn line", T.mp3n + " " + T.mb.replace("%", T.num(A.mb)), async function (st) {
        var ps = [await open(A.head, A.k)]; for (var i = 0; i < A.ch.length; i++) { st(T.part.replace("%", T.num(i + 1)).replace("%", T.num(A.ch.length))); ps.push(new Blob([await open(A.ch[i].f, A.k)])); }
        save(ps, "audio/mpeg", b.file + " - Audiobook - Hisham Elsaied.mp3");
      }));
      au.controls = true; au.setAttribute("aria-label", b.title); au.preload = "none";
      var play = async function (i, at) {
        var me = ++seq; now.textContent = T.load; if (current && current !== au) current.pause(); current = au; au.pause();
        [].forEach.call(ol.querySelectorAll("button"), function (x, j) { j === i ? x.setAttribute("aria-current", "true") : x.removeAttribute("aria-current"); });
        try {
          var d = await open(A.ch[i].f, A.k); if (me !== seq) return; if (url) URL.revokeObjectURL(url);
          url = URL.createObjectURL(new Blob([d], { type: "audio/mpeg" })); au.src = url; au.dataset.i = i; now.textContent = A.ch[i].t;
          if (at) au.addEventListener("loadedmetadata", function () { au.currentTime = at; }, { once: true });
          au.hidden = false; au.play().catch(function () {});
        } catch (e) { if (me === seq) now.textContent = T.fail; }
      };
      au.hidden = true;
      au.addEventListener("ended", function () { var i = +au.dataset.i + 1; if (i < A.ch.length) play(i); });
      au.addEventListener("timeupdate", function () { try { localStorage.setItem(key, au.dataset.i + "|" + Math.floor(au.currentTime)); } catch (e) {} });
      A.ch.forEach(function (c, i) { var li = el("li"), q = el("button", "", c.t), t = el("span", "", T.num(Math.floor(c.s / 60)) + ":" + T.num(String(c.s % 60).padStart(2, "0"))); q.type = "button"; q.dir = "ltr"; q.addEventListener("click", function () { play(i); }); li.append(q, t); ol.append(li); });
      var go = el("button", "btn", T.listen), was = null; go.type = "button"; try { was = (localStorage.getItem(key) || "").match(/^(\d+)\|(\d+)$/); } catch (e) {}
      if (was && A.ch[+was[1]]) go.textContent = T.resume; else was = null;
      go.addEventListener("click", function () { go.hidden = true; play(was ? +was[1] : 0, was ? +was[2] : 0); });
      now.dir = "ltr"; det.append(el("summary", "", T.chapters), ol); var bx = el("div", "lib-audio"); bx.append(go, now, au, det); w.append(bx);
    }
    return s;
  };
  say(T.opening);
  open(m[1], m[2]).then(function (d) { JSON.parse(new TextDecoder().decode(d)).forEach(function (b) { root.append(book(b)); }); say(""); }, function (e) { say(e && e.name === "OperationError" ? T.nokey : T.failopen); });
  copy.addEventListener("click", function () {
    var b = this, t = b.textContent;
    navigator.clipboard.writeText(location.href).then(function () { b.textContent = T.copied; setTimeout(function () { b.textContent = t; }, 2000); }, function () { window.prompt("", location.href); });
  });
})();

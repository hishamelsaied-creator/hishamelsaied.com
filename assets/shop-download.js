// Opens the encrypted ebook in the buyer's browser with the key from the link (the part after #, which is never sent to a server).
(function () {
  var T = window.DL, key = location.hash.slice(1), msg = document.getElementById("dl-msg"), say = function (s) { msg.textContent = s; };
  var ok = /^[A-Za-z0-9_-]{43}$/.test(key), btns = document.querySelectorAll("[data-f]");
  addEventListener("hashchange", function () { location.reload(); });
  if (!ok) { say(T.nokey); btns.forEach(function (b) { b.disabled = true; }); document.getElementById("dl-copy").hidden = true; return; }
  document.querySelectorAll('a[href="/shop/download/"], a[href="/ar/shop/download/"]').forEach(function (a) { a.href += "#" + key; });
  var raw = Uint8Array.from(atob(key.replace(/-/g, "+").replace(/_/g, "/") + "="), function (c) { return c.charCodeAt(0); });
  btns.forEach(function (b) {
    b.addEventListener("click", async function () {
      var f = b.dataset.f, bad = false; btns.forEach(function (x) { x.disabled = true; }); say(T.busy);
      try {
        var r = await fetch("/shop/files/moving-line-" + f + ".bin"); if (!r.ok) throw 0;
        var d = new Uint8Array(await r.arrayBuffer());
        var k = await crypto.subtle.importKey("raw", raw, "AES-GCM", false, ["decrypt"]);
        var p; try { p = await crypto.subtle.decrypt({ name: "AES-GCM", iv: d.subarray(0, 12) }, k, d.subarray(12)); } catch (e) { bad = true; throw e; }
        var a = document.createElement("a"), u = URL.createObjectURL(new Blob([p], { type: f === "pdf" ? "application/pdf" : "application/epub+zip" }));
        a.href = u; a.download = "The Moving Line - Hisham Elsaied." + f; document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(u); }, 120000); say(T.done);
      } catch (e) { say(bad ? T.nokey : T.fail); }
      btns.forEach(function (x) { x.disabled = false; }); b.focus();
    });
  });
  document.getElementById("dl-copy").addEventListener("click", function () {
    var b = this, t = b.textContent;
    navigator.clipboard.writeText(location.href).then(function () { b.textContent = T.copied; setTimeout(function () { b.textContent = t; }, 2000); }, function () { window.prompt("", location.href); });
  });
})();

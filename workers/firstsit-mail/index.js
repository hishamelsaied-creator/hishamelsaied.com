// FirstSit mail: keeps the free-exam list and sends the five follow-ups.
// Bindings: DB (same D1 as payments). Secret: RESEND_KEY. Cron: every 15 minutes.
const OK = ["https://hishamelsaied.com", "https://www.hishamelsaied.com"];
const STEPS = [0, 1, 3, 5, 7], DAY = 86400;
const hex = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2, "0")).join("");
const now = () => Math.floor(Date.now() / 1000);
const q = (env, s, ...a) => env.DB.prepare(s).bind(...a);
const cors = r => { const o = r.headers.get("Origin") || ""; return { "Access-Control-Allow-Origin": OK.includes(o) ? o : OK[0], "Access-Control-Allow-Methods": "GET, POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", Vary: "Origin" }; };
const json = (r, d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors(r) } });
const page = (b, s = 200) => new Response(`<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><title>FirstSit</title><style>body{font:17px/1.6 system-ui,sans-serif;max-width:900px;margin:40px auto;padding:0 20px;color:#14181d}button{font:600 17px system-ui;padding:14px 24px;border:0;border-radius:12px;background:#1d2c6e;color:#fff}table{border-collapse:collapse;width:100%;font-size:15px}td,th{text-align:left;padding:8px 12px 8px 0;border-bottom:1px solid #ddd}</style></head><body>${b}</body></html>`, { status: s, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const ar = s => String(s).replace(/\d/g, d => "٠١٢٣٤٥٦٧٨٩"[d]);

const LAG = 5400;
async function book() { // the emails themselves live with the site, so wording changes don't touch this server
  const r = await fetch("https://hishamelsaied.com/exam-prep/assets/mail.json", { cf: { cacheTtl: 300 } }); if (!r.ok) throw 1;
  const j = await r.json(), m = {}; for (const k in j) m[k] = { s: j[k][0], h: j[k][1] }; return m;
}

// sends the next email for one person (late = result that came after the reminder); "stop" means the sender is unavailable or full
async function send(env, id, host, T, late) {
  if (!env.RESEND_KEY) return "stop";
  const l = await q(env, "SELECT l.*, (SELECT 1 FROM purchases p WHERE p.email = l.email AND p.lv = l.lv AND p.exp > ?2) own FROM leads l WHERE l.id = ?1", id, now()).first();
  if (!l || l.unsub || l.bought) return "skip";
  if (l.own) { await q(env, "UPDATE leads SET bought = ?2 WHERE id = ?1", id, now()).run(); return "skip"; }
  const n = late ? 1 : l.step + 1, lg = l.lang, hold = s => q(env, "UPDATE leads SET next = ?2, fails = fails + ?3 WHERE id = ?1", id, now() + s, s >= DAY ? 1 : 0).run();
  if (n > 5) return "skip";
  const t = T[`${l.lv}.${lg}.${n === 1 ? (l.pct === null ? "1n" : "1r") : n}`];
  if (!t) { await hold(3600); return "skip"; }
  let w = "";
  if (l.weak) {
    const m = JSON.parse(T[`areas.${l.lv}.${lg}`].h), s = l.weak.split(",").map(x => m[x]).filter(Boolean);
    if (s.length) w = T[`weak.${lg}`].h.replace("{{l}}", s.join(lg === "ar" ? "، " : ", "));
  }
  const p = lg === "ar" ? ar(l.pct) : String(l.pct), u = `${host}/u?i=${id}`, tom = late ? "" : T[`tom.${l.lv}.${lg}`].h;
  const fill = x => x.split("{{t}}").join(tom).split("{{p}}").join(p).split("{{w}}").join(w).split("{{i}}").join(id).split("{{a}}").join(T.address ? T.address.h : "Dubai, United Arab Emirates");
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.RESEND_KEY}`, "Content-Type": "application/json", "User-Agent": "firstsit-mail/1.0", "Idempotency-Key": `${id}-${late ? "r" : n}` },
    body: JSON.stringify({ from: "FirstSit <study@mail.hishamelsaied.com>", reply_to: "hisham@hishamelsaied.com", to: [l.email], subject: fill(t.s), html: fill(t.h), ...(n > 1 && { headers: { "List-Unsubscribe": `<${u}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" } }) }),
  });
  if (!r.ok) {
    const why = await r.text().catch(() => ""); console.log("resend", r.status, why.slice(0, 200));
    if (r.status === 409 && !why.includes("invalid_idempotent")) return "skip";
    if (r.status !== 409) { if ([401, 403, 429].includes(r.status) || r.status >= 500) return "stop"; if (!late) await hold(DAY); return "skip"; }
  }
  if (!late) await q(env, "UPDATE leads SET step = ?2, next = ?3, last = ?4 WHERE id = ?1 AND step = ?5", id, n, n < 5 ? Math.max(l.created + STEPS[n] * DAY, now() + 20 * 3600) : 0, now(), l.step).run();
  return "sent";
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), P = url.pathname, t = now();
    if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
    try {
      if (P === "/lead" && req.method === "POST") {
        const b = await req.json().catch(() => ({})), email = String(b.email || "").trim().toLowerCase();
        const lv = b.lv === "pcc" ? "pcc" : b.lv === "acc" ? "acc" : "", lang = b.lang === "ar" ? "ar" : "en";
        if (!lv || b.ok !== 1 || email.length > 120 || !/^[^@\s<>"',;:()]+@[^@\s<>"',;:()]+\.[a-z\u0080-\uffff]{2,}$/.test(email)) return json(req, { error: "bad_email" }, 400);
        const k = "lead:" + (req.headers.get("CF-Connecting-IP") || "x"), a = await q(env, "SELECT n, t FROM attempts WHERE k = ?1", k).first();
        if (a && t - a.t < 3600 && a.n >= 10) return json(req, { error: "too_many" }, 429);
        await (a && t - a.t < 3600 ? q(env, "UPDATE attempts SET n = n + 1 WHERE k = ?1", k) : q(env, "INSERT OR REPLACE INTO attempts (k, n, t) VALUES (?1, 1, ?2)", k, t)).run();
        const old = await q(env, "SELECT id FROM leads WHERE email = ?1 AND lv = ?2", email, lv).first();
        // someone who returns keeps their place in the sequence; a dummy id hides that they were known
        if (old) return json(req, { ok: true, id: hex(16) });
        const id = hex(16);
        await q(env, "INSERT INTO leads (id, email, lv, lang, src, created, step, next, unsub, fails, consent) VALUES (?1, ?2, ?3, ?4, ?5, ?6, 0, ?7, 0, 0, ?8)", id, email, lv, lang, b.src === "exam" ? "exam" : "free", t, t + LAG, "v2 " + lang).run();
        return json(req, { ok: true, id });
      }
      if (P === "/result" && req.method === "POST") {
        const b = await req.json().catch(() => ({})), p = Math.round(+b.p), w = (Array.isArray(b.w) ? b.w : []).filter(x => /^(c[0-8]|eth|def)$/.test(x)).slice(0, 3).join(",");
        if (!/^[0-9a-f]{32}$/.test(b.id || "") || !(p >= 0 && p <= 100)) return json(req, { error: "bad_request" }, 400);
        const l = await q(env, "SELECT step, pct FROM leads WHERE id = ?1", b.id).first();
        // only the first result is emailed; retakes stay in the app
        if (l && l.pct === null) {
          await q(env, "UPDATE leads SET pct = ?2, weak = ?3 WHERE id = ?1", b.id, p, w).run();
          await send(env, b.id, url.origin, await book(), l.step > 0);
        }
        return json(req, { ok: true });
      }
      if (P === "/bought" && req.method === "POST") {
        const b = await req.json().catch(() => ({}));
        if (/^[0-9a-f]{32}$/.test(b.id || "")) await q(env, "UPDATE leads SET bought = ?2 WHERE id = ?1 AND bought IS NULL", b.id, t).run();
        return json(req, { ok: true });
      }
      if (P === "/u") {
        const i = url.searchParams.get("i") || "";
        if (!/^[0-9a-f]{32}$/.test(i)) return page("<h1>Link not found</h1>", 404);
        // opening the link only shows a button, so mail scanners can't unsubscribe people by accident
        if (req.method !== "POST") return page(`<h1>Stop FirstSit emails?</h1><p dir="rtl">هل تريد إيقاف رسائل FirstSit؟</p><form method="post"><button>Unsubscribe · إلغاء الاشتراك</button></form>`);
        const l = await q(env, "SELECT email FROM leads WHERE id = ?1", i).first();
        if (l) await q(env, "UPDATE leads SET unsub = ?2 WHERE email = ?1 AND unsub = 0", l.email, t).run();
        return page(`<h1>Done. No more emails.</h1><p dir="rtl">تم. لن نرسل إليك المزيد من الرسائل.</p>`);
      }
      if (P === "/list") {
        const k = await q(env, "SELECT h FROM tpl WHERE k = 'admin'").first();
        if (!k || !k.h || k.h.length < 40 || url.searchParams.get("k") !== k.h) return page("<h1>Not found</h1>", 404);
        const r = (await q(env, "SELECT email, lv, lang, src, created, pct, weak, step, unsub, bought, fails FROM leads ORDER BY created DESC LIMIT 5000").all()).results || [];
        const d = x => x ? new Date(x * 1000).toISOString().slice(0, 10) : "", H = ["email", "exam", "language", "joined", "result", "emails sent", "unsubscribed", "bought"];
        const R = r.map(x => [x.email, x.lv.toUpperCase(), x.lang, d(x.created), x.pct === null ? "" : x.pct + "%", x.step, d(x.unsub), d(x.bought)]);
        if (url.searchParams.get("csv")) return new Response((url.searchParams.get("csv") === "sheet" ? "" : "\ufeff") + [H, ...R].map(a => a.map(c => `"${String(c).replace(/^([=+\-@])/, "'$1").replace(/"/g, '""')}"`).join(",")).join("\n"), { headers: { "Content-Type": "text/csv; charset=utf-8", "Content-Disposition": "attachment; filename=firstsit-list.csv", "Cache-Control": "no-store" } });
        const c = f => r.filter(f).length;
        return page(`<h1>FirstSit list</h1><p><b>${r.length}</b> people · <b>${c(x => x.pct !== null)}</b> finished the exam · <b>${c(x => x.bought)}</b> bought · <b>${c(x => x.unsub)}</b> unsubscribed · <a href="?k=${esc(k.h)}&csv=1">Download for Excel</a></p><table><tr>${H.map(x => `<th>${x}</th>`).join("")}</tr>${R.map(a => `<tr>${a.map(x => `<td>${esc(x)}</td>`).join("")}</tr>`).join("")}</table>`);
      }
      if (P === "/") return json(req, { ok: true, service: "firstsit-mail", sending: !!env.RESEND_KEY });
      return json(req, { error: "not_found" }, 404);
    } catch (e) { return json(req, { error: "server_error" }, 500); }
  },
  async scheduled(ev, env) {
    const host = "https://firstsit-mail.hisham-elsaied.workers.dev", t = now();
    await q(env, "DELETE FROM leads WHERE created < ?1", t - 365 * DAY).run();
    await q(env, "DELETE FROM attempts WHERE k LIKE 'lead:%' AND t < ?1", t - DAY).run();
    if (!env.RESEND_KEY) return;
    const l = (await q(env, "SELECT id FROM leads WHERE unsub = 0 AND bought IS NULL AND fails < 3 AND step < 5 AND next > 0 AND next <= ?1 ORDER BY step > 0, next LIMIT 10", t).all()).results || [];
    if (!l.length) return;
    const T = await book();
    for (const x of l) try { if (await send(env, x.id, host, T) === "stop") break; } catch (e) { await q(env, "UPDATE leads SET next = ?2 WHERE id = ?1", x.id, now() + 3600).run(); }
  },
};

// The VidCon Battle Sim.: static site + API on Cloudflare Workers with D1.
// GET  /api/entries   -> the shared library
// POST /api/research  -> research a battle or empire with Claude (needs the ANTHROPIC_API_KEY secret),
//                        save it to the library and return it. Without the key, the search is logged
//                        as a request for the admin board instead.
// /api/report          -> POST {entry, scene, text}: a viewer reports a mistake (shown on the admin board)
// /admin               -> admin board of requests (password set on first visit, or ADMIN_PASSWORD secret)

import PROMPT from "../public/prompt.txt";

const PER_HOUR = 6; // researches allowed per visitor IP per hour
const MODEL_DEFAULT = "claude-sonnet-5-5";

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });

const te = new TextEncoder();
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
const SESSION_MS = 12 * 60 * 60 * 1000;

const norm = (s) =>
  String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9 ]+/g, " ")
    .replace(/\b(the|battle|battles|of|at|siege|empire|empires|dynasty|kingdom|journey|history)\b/g, " ")
    .replace(/\s+/g, " ").trim();

async function setting(env, k) {
  const r = await env.DB.prepare("SELECT v FROM settings WHERE k = ?").bind(k).first();
  return r ? r.v : null;
}
async function signKey(env) {
  let k = await setting(env, "sign_key");
  if (!k) {
    k = hex(crypto.getRandomValues(new Uint8Array(32)));
    await env.DB.prepare("INSERT OR IGNORE INTO settings (k, v) VALUES ('sign_key', ?)").bind(k).run();
    k = await setting(env, "sign_key");
  }
  return k;
}
async function hmac(key, msg) {
  const k = await crypto.subtle.importKey("raw", te.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return hex(await crypto.subtle.sign("HMAC", k, te.encode(msg)));
}
async function pbkdf2(pw, saltHex) {
  const salt = Uint8Array.from(saltHex.match(/../g).map((x) => parseInt(x, 16)));
  const key = await crypto.subtle.importKey("raw", te.encode(pw), "PBKDF2", false, ["deriveBits"]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", salt, iterations: 100000, hash: "SHA-256" }, key, 256));
}
async function same(a, b) {
  const [x, y] = await Promise.all([crypto.subtle.digest("SHA-256", te.encode(a)), crypto.subtle.digest("SHA-256", te.encode(b))]);
  const ux = new Uint8Array(x), uy = new Uint8Array(y);
  let d = 0;
  for (let i = 0; i < ux.length; i++) d |= ux[i] ^ uy[i];
  return d === 0;
}
async function makeToken(env) {
  const exp = String(Date.now() + SESSION_MS);
  return exp + "." + (await hmac(await signKey(env), "admin." + exp));
}
async function isAdmin(request, env) {
  const t = (request.headers.get("authorization") || "").replace(/^Bearer /, "");
  const [exp, sig] = t.split(".");
  if (!exp || !sig || +exp < Date.now()) return false;
  return same(sig, await hmac(await signKey(env), "admin." + exp));
}

async function login(request, env) {
  let body = {};
  try { body = await request.json(); } catch {}
  const pw = String(body.pw || "");
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  if (!(await allowed(env, "login:" + ip, 10))) return json({ error: "Too many tries. Wait an hour." }, 429);
  if (env.ADMIN_PASSWORD) {
    if (await same(pw, env.ADMIN_PASSWORD)) return json({ token: await makeToken(env) });
    return json({ error: "Wrong password." }, 401);
  }
  const stored = await setting(env, "admin_pw");
  if (!stored) {
    if (!body.setup) return json({ setup: true });
    if (pw.length < 6) return json({ error: "Use at least 6 characters." }, 400);
    const salt = hex(crypto.getRandomValues(new Uint8Array(16)));
    const ok = await env.DB.prepare("INSERT OR IGNORE INTO settings (k, v) VALUES ('admin_pw', ?)").bind(salt + ":" + (await pbkdf2(pw, salt))).run();
    if (!ok.meta.changes) return json({ error: "A password was just set. Log in with it." }, 409);
    return json({ token: await makeToken(env) });
  }
  const [salt, h] = stored.split(":");
  if (await same(await pbkdf2(pw, salt), h)) return json({ token: await makeToken(env) });
  return json({ error: "Wrong password." }, 401);
}

async function logRequest(env, q) {
  const key = norm(q) || q.toLowerCase();
  const now = Date.now();
  await env.DB.prepare(
    "INSERT INTO requests (key, q, n, first, last, status) VALUES (?, ?, 1, ?, ?, 'open') ON CONFLICT(key) DO UPDATE SET n = n + 1, last = excluded.last, status = CASE WHEN status = 'done' THEN status ELSE 'open' END"
  ).bind(key.slice(0, 120), q, now, now).run();
}

// "Report a mistake" from the player: stored with the requests so it shows on the admin board
async function report(request, env) {
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  if (!(await allowed(env, "r:" + ip, 20))) return json({ error: "rate_limited" }, 429);
  let b = {};
  try { b = await request.json(); } catch {}
  const clip = (v, n) => String(v || "").replace(/\s+/g, " ").trim().slice(0, n);
  const entry = clip(b.entry, 120), text = clip(b.text, 800), scene = Math.max(0, Math.min(999, parseInt(b.scene) || 0));
  if (!entry || text.length < 4) return json({ error: "empty" }, 400);
  const now = Date.now();
  const q = "Mistake report: " + entry + ", slide " + scene + (b.clock ? " (" + clip(b.clock, 30) + ")" : "") + ": " + text;
  await env.DB.prepare("INSERT INTO requests (key, q, n, first, last, status) VALUES (?, ?, 1, ?, ?, 'open')")
    .bind("report:" + now.toString(36) + Math.random().toString(36).slice(2, 8), q, now, now).run();
  return json({ ok: true });
}

async function admin(request, env, url) {
  if (url.pathname === "/api/admin/login" && request.method === "POST") return login(request, env);
  if (!(await isAdmin(request, env))) return json({ error: "unauthorized" }, 401);
  if (url.pathname === "/api/admin/requests" && request.method === "GET") {
    const { results } = await env.DB.prepare("SELECT key, q, n, first, last, status FROM requests ORDER BY status = 'done', n DESC, last DESC LIMIT 500").all();
    return json(results);
  }
  if (url.pathname === "/api/admin/requests" && request.method === "POST") {
    let b = {};
    try { b = await request.json(); } catch {}
    const key = String(b.key || "");
    if (b.action === "delete") await env.DB.prepare("DELETE FROM requests WHERE key = ?").bind(key).run();
    else if (b.action === "done" || b.action === "open") await env.DB.prepare("UPDATE requests SET status = ? WHERE key = ?").bind(b.action, key).run();
    else return json({ error: "bad action" }, 400);
    return json({ ok: true });
  }
  if (url.pathname === "/api/admin/password" && request.method === "POST") {
    let b = {};
    try { b = await request.json(); } catch {}
    const pw = String(b.pw || "");
    if (env.ADMIN_PASSWORD) return json({ error: "The password is set as a Cloudflare secret; change it there." }, 400);
    if (pw.length < 6) return json({ error: "Use at least 6 characters." }, 400);
    const salt = hex(crypto.getRandomValues(new Uint8Array(16)));
    await env.DB.prepare("INSERT INTO settings (k, v) VALUES ('admin_pw', ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v").bind(salt + ":" + (await pbkdf2(pw, salt))).run();
    return json({ ok: true });
  }
  return json({ error: "not_found" }, 404);
}

const slug = (s) =>
  String(s || "")
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 80) || "entry";

function parseJSON(t) {
  t = String(t || "").replace(/```(json)?/g, "");
  const a = t.indexOf("{"), b = t.lastIndexOf("}");
  if (a < 0 || b <= a) throw new Error("nojson");
  return JSON.parse(t.slice(a, b + 1));
}

async function listEntries(env) {
  const { results } = await env.DB.prepare("SELECT id, name, kind, aliases, json FROM entries ORDER BY name").all();
  return results.map((r) => {
    let aliases = [];
    try { aliases = JSON.parse(r.aliases); } catch {}
    return { id: r.id, name: r.name, kind: r.kind, aliases, json: r.json };
  });
}

async function allowed(env, ip, limit = PER_HOUR) {
  const hour = Math.floor(Date.now() / 3600000);
  await env.DB.prepare("DELETE FROM hits WHERE hour < ?").bind(hour - 24).run();
  const row = await env.DB.prepare(
    "INSERT INTO hits (ip, hour, n) VALUES (?, ?, 1) ON CONFLICT(ip, hour) DO UPDATE SET n = n + 1 RETURNING n"
  ).bind(ip, hour).first();
  return (row?.n || 0) <= limit;
}

async function askClaude(env, q) {
  const prompt = PROMPT.replace("{{Q}}", q.replace(/"/g, "'"));
  const messages = [{ role: "user", content: prompt }];
  const sources = new Map();
  let last = null;
  for (let turn = 0; turn < 5; turn++) {
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: {
        "content-type": "application/json",
        "x-api-key": env.ANTHROPIC_API_KEY,
        "anthropic-version": "2023-06-01",
      },
      body: JSON.stringify({
        model: env.MODEL || MODEL_DEFAULT,
        max_tokens: 20000,
        tools: [{ type: "web_search_20250305", name: "web_search", max_uses: 10 }],
        messages,
      }),
    });
    if (!r.ok) throw new Error("anthropic " + r.status + " " + (await r.text()).slice(0, 300));
    last = await r.json();
    for (const b of last.content || []) {
      if (b.type === "web_search_tool_result" && Array.isArray(b.content))
        for (const s of b.content) if (s.url) sources.set(s.url, s.title || "");
      if (b.type === "text" && Array.isArray(b.citations))
        for (const c of b.citations) if (c.url) sources.set(c.url, c.title || "");
    }
    if (last.stop_reason !== "pause_turn") break;
    messages.push({ role: "assistant", content: last.content });
  }
  const text = (last?.content || []).filter((b) => b.type === "text").map((b) => b.text).join("");
  return { text, sources: [...sources].map(([url, title]) => ({ url, title })) };
}

async function research(request, env) {
  let body = {};
  try { body = await request.json(); } catch {}
  const q = String(body.q || "").replace(/\s+/g, " ").trim().slice(0, 120);
  if (!q) return json({ error: "empty" }, 400);
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  if (!env.ANTHROPIC_API_KEY) {
    if (!(await allowed(env, "req:" + ip, 20))) return json({ code: "rate_limited" }, 429);
    await logRequest(env, q);
    return json({ code: "requested" }, 503);
  }
  if (!(await allowed(env, ip))) return json({ code: "rate_limited" }, 429);

  // The answer takes minutes: stream spaces to keep the connection open, then the JSON.
  const { readable, writable } = new TransformStream();
  const w = writable.getWriter();
  const enc = new TextEncoder();
  const keep = setInterval(() => w.write(enc.encode(" ")).catch(() => {}), 15000);
  const work = (async () => {
    let out;
    try {
      const { text, sources } = await askClaude(env, q);
      let d;
      try { d = parseJSON(text); } catch { d = { found: false }; }
      if (!d || d.found !== true || !d.name || !Array.isArray(d.scenes) || d.scenes.length < 2) {
        out = { found: false };
      } else {
        d.sources = Array.isArray(d.sources) ? d.sources : [];
        for (const s of sources)
          if (/^https:\/\//.test(s.url) && !d.sources.some((o) => o.url === s.url) && d.sources.length < 10) d.sources.push(s);
        const id = slug(d.name);
        const ex = await env.DB.prepare("SELECT json FROM entries WHERE id = ?").bind(id).first();
        if (ex) {
          out = { found: true, existed: true, json: ex.json };
        } else {
          const str = JSON.stringify(d);
          const aliases = [...new Set([q, ...(Array.isArray(d.aliases) ? d.aliases : [])].map(String))].slice(0, 12);
          await env.DB.prepare("INSERT OR IGNORE INTO entries (id, name, kind, aliases, json, created) VALUES (?, ?, ?, ?, ?, ?)")
            .bind(id, String(d.name).slice(0, 90), d.kind === "empire" ? "empire" : "battle", JSON.stringify(aliases), str, Date.now())
            .run();
          out = { found: true, json: str };
        }
      }
    } catch (e) {
      console.log("research failed", String(e));
      out = { error: "failed" };
    }
    clearInterval(keep);
    await w.write(enc.encode(JSON.stringify(out)));
    await w.close();
  })();
  return { stream: readable, work };
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/entries" && request.method === "GET") {
      try { return json(await listEntries(env)); } catch (e) { return json({ error: "db" }, 500); }
    }
    if (url.pathname === "/api/research" && request.method === "POST") {
      const r = await research(request, env);
      if (r instanceof Response) return r;
      ctx.waitUntil(r.work);
      return new Response(r.stream, { headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
    }
    if (url.pathname === "/api/report" && request.method === "POST") {
      try { return await report(request, env); } catch (e) { return json({ error: "failed" }, 500); }
    }
    if (url.pathname.startsWith("/api/admin/")) {
      try { return await admin(request, env, url); } catch (e) { console.log(String(e)); return json({ error: "Something went wrong." }, 500); }
    }
    if (url.pathname.startsWith("/api/")) return json({ error: "not_found" }, 404);
    return env.ASSETS.fetch(request);
  },
};

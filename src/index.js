// Battles and Empires: static site + API on Cloudflare Workers with D1.
// GET  /api/entries   -> the shared library
// POST /api/research  -> research a battle or empire with Claude (needs the ANTHROPIC_API_KEY secret),
//                        save it to the library and return it.

import PROMPT from "../public/prompt.txt";

const PER_HOUR = 6; // researches allowed per visitor IP per hour
const MODEL_DEFAULT = "claude-sonnet-5-5";

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });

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

async function allowed(env, ip) {
  const hour = Math.floor(Date.now() / 3600000);
  await env.DB.prepare("DELETE FROM hits WHERE hour < ?").bind(hour - 24).run();
  const row = await env.DB.prepare(
    "INSERT INTO hits (ip, hour, n) VALUES (?, ?, 1) ON CONFLICT(ip, hour) DO UPDATE SET n = n + 1 RETURNING n"
  ).bind(ip, hour).first();
  return (row?.n || 0) <= PER_HOUR;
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
  if (!env.ANTHROPIC_API_KEY) return json({ code: "no_key" }, 503);
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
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
    if (url.pathname.startsWith("/api/")) return json({ error: "not_found" }, 404);
    return env.ASSETS.fetch(request);
  },
};

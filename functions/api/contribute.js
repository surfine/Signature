// 讀者投稿：存進 D1，編輯用 scripts/submissions.py 讀取與標記。不寄信、不公開。

const LIMITS = { body: [10, 4000], source: [0, 1000], question: [0, 400], how: [0, 60], name: [0, 80], contact: [0, 200] };
const PER_HOUR = 5;
const PER_DAY = 20;

const reply = (status, data) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });

async function visitorId(request, env, day) {
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  const salt = env.CONTRIB_SALT || "signature";
  const bytes = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(`${salt}|${day}|${ip}`));
  return [...new Uint8Array(bytes)].slice(0, 12).map((b) => b.toString(16).padStart(2, "0")).join("");
}

export function clean(input) {
  const out = {};
  for (const [key, [min, max]] of Object.entries(LIMITS)) {
    const v = typeof input?.[key] === "string" ? input[key].replace(/\r\n?/g, "\n").trim() : "";
    if (v.length < min || v.length > max) return { error: key };
    out[key] = v;
  }
  const entry = typeof input?.entry === "string" ? input.entry.trim() : "";
  if (entry && !/^\d{3}-[a-z0-9-]{1,60}$/.test(entry)) return { error: "entry" };
  out.entry = entry;
  return { value: out };
}

export async function onRequestPost({ request, env }) {
  const origin = request.headers.get("Origin");
  if (origin && origin !== new URL(request.url).origin) return reply(403, { error: "origin", message: "請從 Signature 的網頁送出。" });
  if (!(request.headers.get("Content-Type") || "").includes("application/json")) return reply(415, { error: "type", message: "格式不對，請重新整理頁面再送一次。" });
  const raw = await request.text();
  if (raw.length > 16000) return reply(413, { error: "size", message: "內容太長了，請分成幾則送出。" });
  let input;
  try { input = JSON.parse(raw); } catch { return reply(400, { error: "json", message: "格式不對，請重新整理頁面再送一次。" }); }

  // 機器人會填這個看不見的欄位；照樣回成功，但不存
  if (typeof input?.website === "string" && input.website.trim()) return reply(201, { ok: true });

  const { value, error } = clean(input);
  if (error === "body") return reply(400, { error, message: "「你知道什麼」請寫 10 到 4000 個字。" });
  if (error) return reply(400, { error, message: "有一欄太長了，請縮短一點。" });
  if (!env.DB) return reply(503, { error: "storage", message: "現在收不到投稿。請稍後再試。" });

  const now = new Date();
  const created = now.toISOString();
  const visitor = await visitorId(request, env, created.slice(0, 10));
  const hourAgo = new Date(now.getTime() - 3600e3).toISOString();
  const { hour, day } = await env.DB.prepare(
    "SELECT SUM(created > ?2) AS hour, COUNT(*) AS day FROM submissions WHERE visitor = ?1 AND created > ?3"
  ).bind(visitor, hourAgo, created.slice(0, 10)).first() || {};
  if ((hour || 0) >= PER_HOUR || (day || 0) >= PER_DAY) {
    return reply(429, { error: "rate", message: "這段時間送出的有點多了。請晚一點再寄下一則。" });
  }

  await env.DB.prepare(
    "INSERT INTO submissions (created, entry, question, body, how, source, name, contact, visitor) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)"
  ).bind(created, value.entry || null, value.question || null, value.body, value.how || null, value.source || null, value.name || null, value.contact || null, visitor).run();
  return reply(201, { ok: true });
}

export function onRequestGet() {
  return reply(405, { error: "method", message: "請從表單送出。" });
}

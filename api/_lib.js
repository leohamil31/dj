// Funções compartilhadas pelas rotas /api (arquivos com "_" não viram rota no Vercel).
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';

/* ---------------- armazenamento ----------------
   Produção: Vercel Blob (variável BLOB_READ_WRITE_TOKEN, criada ao ligar o Blob ao projeto).
   Teste local: pasta indicada em LOCAL_STORE. */
const LOCAL = process.env.LOCAL_STORE;
let blobMod = null;
async function blob() {
  if (!blobMod) blobMod = await import('@vercel/blob');
  return blobMod;
}
export function storageReady() {
  return !!(process.env.BLOB_READ_WRITE_TOKEN || LOCAL);
}
export async function putFile(pathname, body, contentType) {
  if (LOCAL) {
    const f = path.join(LOCAL, pathname);
    await fs.mkdir(path.dirname(f), { recursive: true });
    await fs.writeFile(f, body);
    return { url: '/local/' + pathname, pathname };
  }
  const { put } = await blob();
  const r = await put(pathname, body, { access: 'public', contentType, addRandomSuffix: false, allowOverwrite: true, cacheControlMaxAge: 31536000 });
  return { url: r.url, pathname: r.pathname };
}
export async function listFiles(prefix) {
  if (LOCAL) {
    const dir = path.join(LOCAL, prefix);
    let names = [];
    try { names = await fs.readdir(dir); } catch { return []; }
    const out = [];
    for (const n of names) {
      const st = await fs.stat(path.join(dir, n));
      out.push({ pathname: prefix + n, url: '/local/' + prefix + n, uploadedAt: st.mtime, size: st.size });
    }
    return out;
  }
  const { list } = await blob();
  let cursor, all = [];
  do {
    const r = await list({ prefix, cursor, limit: 1000 });
    all = all.concat(r.blobs);
    cursor = r.hasMore ? r.cursor : undefined;
  } while (cursor);
  return all;
}
export async function readText(file) {
  if (LOCAL) return fs.readFile(path.join(LOCAL, file.pathname), 'utf8');
  const r = await fetch(file.url, { cache: 'no-store' });
  if (!r.ok) throw new Error('leitura falhou ' + r.status);
  return r.text();
}
export async function delFiles(files) {
  if (!files.length) return;
  if (LOCAL) { for (const f of files) await fs.rm(path.join(LOCAL, f.pathname), { force: true }); return; }
  const { del } = await blob();
  await del(files.map(f => f.url));
}

/* ---------------- sessão do admin ----------------
   ADMIN_PASSWORD  (obrigatória)  senha do painel
   ADMIN_EMAILS    (opcional)     e-mails aceitos, separados por vírgula
   SESSION_SECRET  (opcional)     chave da sessão; sem ela, deriva da senha */
export const ADMIN_EMAILS = (process.env.ADMIN_EMAILS || 'contatonodexa@gmail.com')
  .split(',').map(s => s.trim().toLowerCase()).filter(Boolean);
const secret = () => crypto.createHash('sha256')
  .update('djm|' + (process.env.SESSION_SECRET || '') + '|' + (process.env.ADMIN_PASSWORD || '')).digest();
const b64 = b => Buffer.from(b).toString('base64url');
export function makeToken(email, days = 7) {
  const body = b64(JSON.stringify({ e: email, x: Date.now() + days * 864e5 }));
  const sig = b64(crypto.createHmac('sha256', secret()).update(body).digest());
  return body + '.' + sig;
}
export function readSession(req) {
  const m = /(?:^|;\s*)djm_adm=([^;]+)/.exec(req.headers.cookie || '');
  if (!m || !process.env.ADMIN_PASSWORD) return null;
  const [body, sig] = m[1].split('.');
  if (!body || !sig) return null;
  const good = b64(crypto.createHmac('sha256', secret()).update(body).digest());
  const a = Buffer.from(sig), b = Buffer.from(good);
  if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  try {
    const d = JSON.parse(Buffer.from(body, 'base64url').toString());
    if (d.x < Date.now() || !ADMIN_EMAILS.includes(d.e)) return null;
    return d.e;
  } catch { return null; }
}
export function sameText(a, b) {
  const x = crypto.createHash('sha256').update(String(a)).digest();
  const y = crypto.createHash('sha256').update(String(b)).digest();
  return crypto.timingSafeEqual(x, y);
}

/* ---------------- http ---------------- */
export async function readJson(req, max = 6e6) {
  if (req.body !== undefined && req.body !== null && typeof req.body === 'object' && !Buffer.isBuffer(req.body)) return req.body;
  if (typeof req.body === 'string') return JSON.parse(req.body || '{}');
  const chunks = []; let n = 0;
  for await (const c of req) { n += c.length; if (n > max) throw Object.assign(new Error('muito grande'), { code: 413 }); chunks.push(c); }
  const t = Buffer.concat(chunks).toString('utf8');
  return t ? JSON.parse(t) : {};
}
export function send(res, code, data, headers = {}) {
  res.statusCode = code;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  for (const [k, v] of Object.entries(headers)) res.setHeader(k, v);
  res.end(JSON.stringify(data));
}
export function sameOrigin(req) {
  // bloqueia gravações vindas de outros sites
  const o = req.headers.origin;
  if (!o) return true;
  try { return new URL(o).host === req.headers.host; } catch { return false; }
}

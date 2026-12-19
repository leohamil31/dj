// GET  /api/catalog            -> dados publicados (o site lê daqui)
// GET  /api/catalog?history=1  -> versões salvas (admin)
// PUT  /api/catalog            -> publica nova versão (admin)
// POST /api/catalog {restore}  -> volta para uma versão antiga (admin)
import { storageReady, putFile, listFiles, readText, delFiles, readSession, readJson, send, sameOrigin } from './_lib.js';

const KEEP = 40; // versões guardadas
const EMPTY = { v: 1, products: {}, added: [], promos: [], events: [], updatedAt: null };

async function versions() {
  const all = await listFiles('catalog/');
  return all.filter(f => f.pathname.endsWith('.json'))
    .sort((a, b) => new Date(b.uploadedAt) - new Date(a.uploadedAt) || (b.pathname > a.pathname ? 1 : -1));
}

const str = (v, n = 200) => (typeof v === 'string' ? v.slice(0, n) : undefined);
const num = v => (typeof v === 'number' && isFinite(v) && v >= 0 && v < 1e6 ? Math.round(v * 100) / 100 : undefined);
const bool = v => (typeof v === 'boolean' ? v : undefined);
const date = v => (typeof v === 'string' && /^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2})?$/.test(v) ? v : undefined);
const url = v => (typeof v === 'string' && /^(https:\/\/|\/)[^\s"'<>]{1,500}$/.test(v) ? v : undefined);
const id = v => (typeof v === 'string' && /^[a-z0-9_-]{1,80}$/i.test(v) ? v : undefined);
const clean = o => Object.fromEntries(Object.entries(o).filter(([, v]) => v !== undefined));

function sanitize(d) {
  const out = { v: 1, products: {}, added: [], promos: [], events: [] };
  for (const [k, p] of Object.entries(d.products || {}).slice(0, 2000)) {
    if (!id(k) || typeof p !== 'object' || !p) continue;
    const prices = {};
    for (const [z, v] of Object.entries(p.prices || {})) if (/^\d{1,4}$/.test(z) && num(v) !== undefined) prices[z] = num(v);
    out.products[k] = clean({
      name: str(p.name, 120), desc: str(p.desc, 1500), tag: str(p.tag, 40), img: url(p.img),
      price: num(p.price), prices: Object.keys(prices).length ? prices : undefined,
      off: bool(p.off), hidden: bool(p.hidden), stock: num(p.stock),
    });
  }
  for (const p of (d.added || []).slice(0, 1000)) {
    if (!id(p.id) || !str(p.name)) continue;
    out.added.push(clean({ id: p.id, name: str(p.name, 120), cat: id(p.cat), marca: id(p.marca), desc: str(p.desc, 1500), tag: str(p.tag, 40), img: url(p.img), price: num(p.price) }));
  }
  const grp = e => clean({
    id: id(e.id), name: str(e.name, 80), msg: str(e.msg, 160), emoji: str(e.emoji, 8), color: /^#[0-9a-f]{6}$/i.test(e.color || '') ? e.color : undefined,
    pct: num(e.pct) !== undefined ? Math.min(90, num(e.pct)) : undefined, start: date(e.start), end: date(e.end), on: bool(e.on),
    scope: ['all', 'cats', 'products'].includes(e.scope) ? e.scope : 'products',
    cats: Array.isArray(e.cats) ? e.cats.map(id).filter(Boolean).slice(0, 50) : undefined,
    ids: Array.isArray(e.ids) ? e.ids.map(id).filter(Boolean).slice(0, 2000) : undefined,
    banner: bool(e.banner),
  });
  out.promos = (d.promos || []).slice(0, 200).map(grp).filter(e => e.id);
  out.events = (d.events || []).slice(0, 100).map(grp).filter(e => e.id);
  return out;
}

export default async function handler(req, res) {
  try {
    if (req.method === 'GET') {
      const q = new URL(req.url, 'http://x').searchParams;
      if (q.get('history')) {
        if (!readSession(req)) return send(res, 401, { error: 'login' });
        const vs = await versions();
        return send(res, 200, vs.map(f => ({ name: f.pathname, at: f.uploadedAt, url: f.url })), { 'Cache-Control': 'no-store' });
      }
      if (!storageReady()) return send(res, 200, EMPTY, { 'Cache-Control': 'public, max-age=60' });
      const vs = await versions();
      const data = vs.length ? JSON.parse(await readText(vs[0])) : EMPTY;
      const admin = q.get('fresh') && readSession(req);
      return send(res, 200, data, { 'Cache-Control': admin ? 'no-store' : 'public, max-age=0, s-maxage=20, stale-while-revalidate=120' });
    }

    if (req.method === 'PUT' || req.method === 'POST') {
      const who = readSession(req);
      if (!who) return send(res, 401, { error: 'Faça login de novo.' });
      if (!sameOrigin(req)) return send(res, 403, { error: 'origem' });
      if (!storageReady()) return send(res, 503, { error: 'Armazenamento não ligado: crie um Blob no Vercel e ligue a este projeto.' });
      const body = await readJson(req, 3e6);
      let data;
      if (req.method === 'POST' && body.restore) {
        const vs = await versions();
        const f = vs.find(v => v.pathname === body.restore);
        if (!f) return send(res, 404, { error: 'versão não encontrada' });
        data = JSON.parse(await readText(f));
      } else data = sanitize(body);
      data.updatedAt = new Date().toISOString();
      data.by = who;
      const name = 'catalog/' + Date.now() + '.json';
      await putFile(name, JSON.stringify(data), 'application/json');
      const vs = await versions();
      if (vs.length > KEEP) await delFiles(vs.slice(KEEP));
      return send(res, 200, { ok: true, saved: name, data }, { 'Cache-Control': 'no-store' });
    }
    res.setHeader('Allow', 'GET, PUT, POST');
    return send(res, 405, { error: 'método' });
  } catch (e) {
    console.error(e);
    return send(res, e.code === 413 ? 413 : 500, { error: e.code === 413 ? 'Dados grandes demais.' : 'Erro no servidor: ' + e.message });
  }
}

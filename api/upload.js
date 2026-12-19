// POST /api/upload {name, data:"data:image/webp;base64,..."} -> {url}
// O painel já reduz a foto no navegador (máx. 1400px, webp) antes de enviar.
import { putFile, readSession, readJson, send, sameOrigin, storageReady } from './_lib.js';

const TYPES = { 'image/webp': 'webp', 'image/jpeg': 'jpg', 'image/png': 'png' };

export default async function handler(req, res) {
  if (req.method !== 'POST') return send(res, 405, { error: 'método' });
  if (!readSession(req)) return send(res, 401, { error: 'Faça login de novo.' });
  if (!sameOrigin(req)) return send(res, 403, { error: 'origem' });
  if (!storageReady()) return send(res, 503, { error: 'Armazenamento não ligado: crie um Blob no Vercel e ligue a este projeto.' });
  try {
    const body = await readJson(req, 4e6);
    const m = /^data:(image\/(?:webp|jpeg|png));base64,([A-Za-z0-9+/=]+)$/.exec(body.data || '');
    if (!m) return send(res, 400, { error: 'Imagem inválida (use JPG, PNG ou WEBP).' });
    const buf = Buffer.from(m[2], 'base64');
    if (buf.length > 2.8e6) return send(res, 413, { error: 'Imagem grande demais.' });
    const slug = String(body.name || 'foto').toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'foto';
    const r = await putFile(`img/${Date.now()}-${slug}.${TYPES[m[1]]}`, buf, m[1]);
    return send(res, 200, { url: r.url });
  } catch (e) {
    console.error(e);
    return send(res, e.code === 413 ? 413 : 500, { error: e.code === 413 ? 'Imagem grande demais.' : 'Erro ao enviar: ' + e.message });
  }
}

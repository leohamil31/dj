// POST   /api/login {email,password} -> abre sessão (cookie de 7 dias)
// GET    /api/login                  -> quem está logado
// DELETE /api/login                  -> sai
import { ADMIN_EMAILS, makeToken, readSession, sameText, readJson, send, sameOrigin, storageReady } from './_lib.js';

const fails = new Map(); // limite simples de tentativas por IP (por instância)

export default async function handler(req, res) {
  const cookie = (v, age) => `djm_adm=${v}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${age}`;
  if (req.method === 'GET') {
    const who = readSession(req);
    return send(res, who ? 200 : 401, { email: who, ready: !!process.env.ADMIN_PASSWORD, storage: storageReady() }, { 'Cache-Control': 'no-store' });
  }
  if (req.method === 'DELETE') return send(res, 200, { ok: true }, { 'Set-Cookie': cookie('', 0) });
  if (req.method !== 'POST') return send(res, 405, { error: 'método' });
  if (!sameOrigin(req)) return send(res, 403, { error: 'origem' });
  if (!process.env.ADMIN_PASSWORD) return send(res, 503, { error: 'Senha do painel ainda não configurada no Vercel (ADMIN_PASSWORD).' });

  const ip = String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim();
  const f = fails.get(ip) || { n: 0, t: 0 };
  if (f.n >= 8 && Date.now() - f.t < 15 * 60e3) return send(res, 429, { error: 'Muitas tentativas. Espere 15 minutos.' });

  let body = {};
  try { body = await readJson(req, 1e4); } catch { return send(res, 400, { error: 'dados' }); }
  const email = String(body.email || '').trim().toLowerCase();
  const ok = ADMIN_EMAILS.includes(email) && sameText(body.password || '', process.env.ADMIN_PASSWORD);
  if (!ok) {
    fails.set(ip, { n: f.n + 1, t: Date.now() });
    await new Promise(r => setTimeout(r, 700));
    return send(res, 401, { error: 'E-mail ou senha incorretos.' });
  }
  fails.delete(ip);
  return send(res, 200, { email }, { 'Set-Cookie': cookie(makeToken(email), 7 * 86400), 'Cache-Control': 'no-store' });
}

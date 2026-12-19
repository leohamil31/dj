// Servidor de teste local que imita o Vercel (arquivos estáticos + /api).
// Uso: LOCAL_STORE=/tmp/store ADMIN_PASSWORD=teste node tools/devserver.mjs 8787
import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORT = +(process.argv[2] || 8787);
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.css': 'text/css' };

http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x');
  try {
    if (u.pathname.startsWith('/api/')) {
      const name = u.pathname.slice(5).replace(/[^a-z]/g, '');
      const mod = await import(pathToFileURL(path.join(ROOT, 'api', name + '.js')).href);
      return await mod.default(req, res);
    }
    let f;
    if (u.pathname.startsWith('/local/')) f = path.join(process.env.LOCAL_STORE, decodeURIComponent(u.pathname.slice(7)));
    else {
      f = path.join(ROOT, decodeURIComponent(u.pathname));
      if (!f.startsWith(ROOT)) throw new Error('fora');
      const st = await fs.stat(f).catch(() => null);
      if (st && st.isDirectory()) f = path.join(f, 'index.html');
      else if (!st && !path.extname(f)) f += '.html';
    }
    const buf = await fs.readFile(f);
    res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' });
    res.end(buf);
  } catch (e) {
    res.writeHead(404); res.end('404');
  }
}).listen(PORT, () => console.log('dev em http://localhost:' + PORT));

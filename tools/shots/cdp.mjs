// tiny Chrome DevTools driver (node 22 has WebSocket built in)
import { spawn } from 'node:child_process';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
const CH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
export function serve(root, port = 0) {
  const T = { '.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.svg':'image/svg+xml','.json':'application/json','.woff2':'font/woff2','.pdf':'application/pdf','.txt':'text/plain','.xml':'text/xml','.ico':'image/x-icon','.webmanifest':'application/manifest+json','.mp4':'video/mp4' };
  return new Promise(r => { const s = http.createServer((q, a) => {
    let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
    let f = path.join(root, p); if (!f.startsWith(path.resolve(root))) { a.writeHead(403); return a.end(); }
    fs.readFile(f, (e, b) => { if (e) { a.writeHead(404); return a.end('nf'); } a.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); a.end(b); });
  }); s.listen(port, '127.0.0.1', () => r({ url: 'http://127.0.0.1:' + s.address().port, close: () => s.close() })); });
}
export async function launch() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cdp-'));
  const p = spawn(CH, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', '--remote-debugging-port=0', '--user-data-dir=' + dir, 'about:blank'], { stdio: 'ignore' });
  let port; for (let i = 0; i < 100 && !port; i++) { await new Promise(r => setTimeout(r, 100)); try { port = fs.readFileSync(path.join(dir, 'DevToolsActivePort'), 'utf8').split('\n')[0]; } catch {} }
  if (!port) throw new Error('chrome did not start');
  return { port, close: async () => { p.kill(); await new Promise(r => setTimeout(r, 400)); try { fs.rmSync(dir, { recursive: true, force: true, maxRetries: 5 }); } catch {} } };
}
export async function page(br, { width = 1440, height = 900, dpr = 1, mobile = false, scheme, reduced, blockExternal = false } = {}) {
  const t = await (await fetch(`http://127.0.0.1:${br.port}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const wait = new Map(), ev = []; const logs = [], net = [];
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const w = wait.get(d.id); wait.delete(d.id); d.error ? w[1](new Error(JSON.stringify(d.error))) : w[0](d.result); } else {
    if (d.method === 'Page.javascriptDialogOpening') { logs.push('DIALOG ' + d.params.type + ' ' + d.params.message); send('Page.handleJavaScriptDialog', { accept: true }).catch(() => {}); }
    if (d.method === 'Runtime.exceptionThrown') logs.push('EXC ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text));
    if (d.method === 'Runtime.consoleAPICalled' && ['error', 'warning'].includes(d.params.type)) logs.push(d.params.type + ' ' + d.params.args.map(a => a.value ?? a.description).join(' '));
    if (d.method === 'Log.entryAdded') logs.push('LOG ' + d.params.entry.level + ' ' + d.params.entry.text + ' ' + (d.params.entry.url || ''));
    if (d.method === 'Network.responseReceived') net.push([d.params.response.status, d.params.response.url, d.params.response.encodedDataLength]);
    for (const e of ev.splice(0)) e.m === d.method ? e.r(d.params) : ev.push(e); } };
  const send = (method, params = {}) => new Promise((a, b) => { const n = ++id; const to = setTimeout(() => { wait.delete(n); b(new Error('timeout ' + method)); }, 15000); wait.set(n, [x => { clearTimeout(to); a(x); }, x => { clearTimeout(to); b(x); }]); ws.send(JSON.stringify({ id: n, method, params })); });
  const once = m => new Promise(r => ev.push({ m, r }));
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable'); await send('Network.enable');
  if (blockExternal) await send('Network.setBlockedURLs', { urls: ['https://*', 'wss://*'] });
  const size = (w, h, d = dpr, mob = mobile) => send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: d, mobile: mob });
  await size(width, height);
  const feats = []; if (scheme) feats.push({ name: 'prefers-color-scheme', value: scheme }); if (reduced) feats.push({ name: 'prefers-reduced-motion', value: 'reduce' });
  if (feats.length) await send('Emulation.setEmulatedMedia', { features: feats });
  const js = async e => { const r = await send('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true, userGesture: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  return { send, js, sleep, size, logs, net,
    pre: s => send('Page.addScriptToEvaluateOnNewDocument', { source: s }),
    go: async u => { const l = once('Page.loadEventFired'); await send('Page.navigate', { url: u }); await Promise.race([l, sleep(20000)]); },
    shot: async (f, o = {}) => { const r = await send('Page.captureScreenshot', { format: 'png', ...(o.full ? { captureBeyondViewport: true, clip: { x: 0, y: 0, width: o.w || width, height: await js('document.documentElement.scrollHeight'), scale: 1 } } : {}), ...(o.clip ? { clip: { scale: 1, ...o.clip }, captureBeyondViewport: true } : {}) }); fs.writeFileSync(f, Buffer.from(r.data, 'base64')); },
    close: async () => { try { await send('Page.close'); } catch {} ws.close(); } };
}

// Checks every page at three widths and takes full-page pictures.
//   node tools/shots/qa.mjs <folder for the pictures> [1440|768|375]
// Run the three widths side by side to save time. Without a width it does all three.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { serve, launch, page } from './cdp.mjs';
const SITE = fileURLToPath(new URL('../../site', import.meta.url)), OUT = process.argv[2], ONLY = +process.argv[3] || 0;
const PAGES = ['index.html', 'resume.html', '404.html', ...fs.readdirSync(SITE + '/work').map(f => 'work/' + f)];
const s = await serve(SITE), b = await launch();
let bad = 0;
const CHECK = `(() => {
  const vis = e => { const r = e.getBoundingClientRect(); return r.width && r.height; };
  const lum = c => { const v = c.match(/[\\d.]+/g).slice(0, 3).map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
  const bg = e => { for (; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (!/, 0\\)$|transparent/.test(c)) return c; } return 'rgb(255,255,255)'; };
  const low = [];
  for (const e of document.querySelectorAll('h1,h2,h3,p,li,a,dt,dd,span,strong,figcaption,th,td')) {
    if (!vis(e) || ![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue;
    const a = lum(getComputedStyle(e).color), z = lum(bg(e)), r = (Math.max(a, z) + .05) / (Math.min(a, z) + .05);
    if (r < 4.5) low.push(r.toFixed(1) + ' ' + e.textContent.trim().slice(0, 30));
  }
  const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
  const hs = [...document.querySelectorAll('h1,h2,h3')].map(h => +h.tagName[1]);
  return {
    over: document.documentElement.scrollWidth - innerWidth,
    broken: [...document.images].filter(i => !i.naturalWidth).map(i => i.src),
    noAlt: [...document.images].filter(i => !i.alt).length,
    h1: document.querySelectorAll('h1').length,
    skips: hs.filter((h, i) => i && h - hs[i - 1] > 1).length,
    main: document.querySelectorAll('main').length,
    dupIds: ids.filter((x, i) => ids.indexOf(x) !== i),
    font: document.fonts.check('16px "Schibsted Grotesk"'),
    small: [...document.querySelectorAll('a')].filter(a => vis(a) && !a.closest('p') && !a.matches('.skip') && a.getBoundingClientRect().height < 24).map(a => a.textContent),
    squeezed: innerWidth < 700 ? [] : [...document.querySelectorAll('p,li,dd')].filter(e => vis(e) && e.textContent.trim().length > 70 && e.getBoundingClientRect().width < 200).map(e => e.textContent.trim().slice(0, 25)),
    cut: [...document.querySelectorAll('.panel .flow')].filter(e => { const a = e.getBoundingClientRect(), b = e.parentElement.getBoundingClientRect(); return a.top < b.top + 4 || a.bottom > b.bottom - 4; }).length,
    menuLines: new Set([...document.querySelectorAll('.top nav a')].map(a => Math.round(a.getBoundingClientRect().top))).size,
    low,
    links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
  };
})()`;
const exists = (from, href) => {
  if (/^(https?|mailto):/.test(href)) return true;
  const [file, hash] = href.split('#');
  const f = !file ? path.join(SITE, from) : file.startsWith('/') ? path.join(SITE, file) : path.join(SITE, path.dirname(from), file);
  return fs.existsSync(f) && (!hash || fs.readFileSync(f, 'utf8').includes(`id="${hash}"`));
};
for (const [w, h, d] of [[1440, 900, 1], [768, 1024, 1], [375, 812, 2]].filter(x => !ONLY || x[0] === ONLY)) await Promise.all(PAGES.map(async f => {
  const p = await page(b, { width: w, height: h, dpr: d, mobile: w < 500 });
  await p.go(`${s.url}/${f}`);
  await p.js(`document.querySelectorAll('img').forEach(i => i.loading = 'eager'); Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode().catch(() => 0))]).then(() => 1)`);
  const r = await p.js(CHECK), wrong = [];
  if (r.over > 0) wrong.push(`sideways scroll ${r.over}px`);
  if (r.broken.length) wrong.push('broken pictures ' + r.broken);
  if (r.noAlt) wrong.push(`${r.noAlt} pictures without alt text`);
  if (r.h1 !== 1 || r.main !== 1) wrong.push(`h1 ${r.h1}, main ${r.main}`);
  if (r.skips) wrong.push('heading level skipped');
  if (r.dupIds.length) wrong.push('duplicate ids ' + r.dupIds);
  if (!r.font) wrong.push('font missing');
  if (r.small.length) wrong.push('small links ' + r.small);
  if (r.low.length) wrong.push('low contrast ' + r.low.join(' | '));
  if (r.squeezed.length) wrong.push('text squeezed into a narrow column ' + r.squeezed);
  if (r.cut) wrong.push('diagram cut off by its panel');
  if (r.menuLines > 1) wrong.push('menu breaks into two lines');
  const dead = r.links.filter(l => !exists(f, l)); if (dead.length) wrong.push('dead links ' + dead);
  if (p.logs.length) wrong.push('console ' + p.logs);
  bad += wrong.length; console.log(w, f, wrong.length ? wrong.join('; ') : 'ok');
  if (OUT) await p.shot(`${OUT}/${w}-${f.replace(/\W+/g, '-')}.png`, { full: true, w });
  await p.close();
}));
await b.close(); s.close();
console.log(bad ? `${bad} problems` : `all ${PAGES.length} pages ok at ${ONLY || 'all three widths'}`);
process.exit(bad ? 1 : 0);

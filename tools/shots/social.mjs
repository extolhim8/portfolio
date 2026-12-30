// Makes site/social.png, the picture shown when the link is shared. Run: node tools/shots/social.mjs
import { fileURLToPath } from 'node:url';
import { serve, launch, page } from './cdp.mjs';
const SITE = fileURLToPath(new URL('../../site', import.meta.url));
const s = await serve(SITE), b = await launch();
try {
  const p = await page(b, { width: 1200, height: 630 });
  await p.go(s.url + '/404.html');
  await p.js(`document.body.innerHTML = '<div style="position:relative;width:1200px;height:630px;overflow:hidden;background:#ffbe3d"><div style="position:absolute;left:64px;top:150px;width:500px"><h1 style="font-size:76px;line-height:1.02">Ernesto Ilagan IV</h1><p style="font-size:31px;line-height:1.35;font-weight:500;margin-top:26px">Computer engineer: data conversion, automation and web development</p></div><img src="/img/glorycast-song-2000.webp" style="position:absolute;left:640px;top:96px;width:820px;max-width:none;border-radius:12px;box-shadow:0 28px 60px -18px rgb(74 44 0 / .6)"></div>'; Promise.all([document.fonts.ready, document.images[0].decode()]).then(() => 1)`);
  await p.shot(SITE + '/social.png');
  console.log('social.png');
} finally { await b.close(); s.close(); }
process.exit(0);

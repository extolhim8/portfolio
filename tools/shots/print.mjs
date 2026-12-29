// Prints site/resume.html to site/Ernesto-Ilagan-IV-Resume.pdf. Run by: python tools/build.py --pdf
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { serve, launch, page } from './cdp.mjs';
const SITE = fileURLToPath(new URL('../../site', import.meta.url));
const s = await serve(SITE), b = await launch();
try {
  const p = await page(b, { width: 900, height: 1200 });
  await p.go(s.url + '/resume.html');
  await p.js('document.fonts.ready.then(() => 1)');
  const r = await p.send('Page.printToPDF', { preferCSSPageSize: true, printBackground: true, generateTaggedPDF: true });
  fs.writeFileSync(SITE + '/Ernesto-Ilagan-IV-Resume.pdf', Buffer.from(r.data, 'base64'));
  console.log('Ernesto-Ilagan-IV-Resume.pdf');
} finally { await b.close(); s.close(); }
process.exit(0);

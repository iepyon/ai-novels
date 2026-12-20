// SVG か HTML から 1200×630 の og.png を作る。
//   node scripts/make_og.mjs <source.svg|source.html> <out.png>
//   例: node scripts/make_og.mjs akaten-no-koma/img/og-src.svg akaten-no-koma/og.png
// HTML を使う場合は、1200×630 の body に収まるように組んでおく（Google Fonts も使える）。
// アニメーションは --at=秒 の時点で止めて撮る（既定 0）。
import { createRequire } from 'node:module';
// playwright はグローバルに入っているものを使う（require でしか解決できない環境がある）
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
import { serve, ROOT } from './serve.mjs';

const [src, outPath] = process.argv.slice(2).filter(a => !a.startsWith('--'));
const at = Number((process.argv.find(a => a.startsWith('--at=')) || '--at=0').split('=')[1]);
if (!src || !outPath) { console.error('usage: node scripts/make_og.mjs <source.svg|source.html> <out.png> [--at=SECONDS]'); process.exit(2); }
const abs = path.resolve(src);
if (!abs.startsWith(ROOT)) { console.error('source must be inside the repository'); process.exit(2); }

const { server, base } = await serve();
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  const url = base + path.relative(ROOT, abs).split(path.sep).map(encodeURIComponent).join('/');
  if (abs.endsWith('.svg')) {
    await page.setContent(`<!DOCTYPE html><html><body style="margin:0;width:1200px;height:630px;overflow:hidden">
      <img src="${url}" style="display:block;width:1200px;height:630px;object-fit:cover"></body></html>`);
  } else {
    await page.goto(url);
  }
  await page.waitForLoadState('networkidle');
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(t => {
    for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
    document.querySelectorAll('svg').forEach(s => { try { s.pauseAnimations(); s.setCurrentTime(t); } catch {} });
  }, at);
  await page.screenshot({ path: outPath, clip: { x: 0, y: 0, width: 1200, height: 630 } });
  console.log(`wrote ${outPath} (${Math.round(fs.statSync(outPath).size / 1024)} KB)`);
} finally {
  await browser.close();
  server.close();
}

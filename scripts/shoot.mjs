// 作品ページを PC 幅とスマホ幅で撮って、目で確認するためのスクリプト。
//   node scripts/shoot.mjs <slug|path> [...]   例: node scripts/shoot.mjs akaten-no-koma /
// オプション:
//   --out=DIR     保存先（既定: .shots/）
//   --full        ページ全体を撮る（既定は先頭画面と、全体を縦に分割した数枚）
//   --dark        ダークモードで撮る
//   --reduced     prefers-reduced-motion: reduce で撮る
//   --scale=N     deviceScaleFactor（既定 1。人に見せる画像は 2）
// コンソールエラーと、読み込めなかったリソースも報告する。
import { createRequire } from 'node:module';
// playwright はグローバルに入っているものを使う（require でしか解決できない環境がある）
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
import { serve, ROOT } from './serve.mjs';

const args = process.argv.slice(2);
const opt = k => args.find(a => a.startsWith(`--${k}`));
const targets = args.filter(a => !a.startsWith('--'));
if (!targets.length) { console.error('usage: node scripts/shoot.mjs <slug|path> [...] [--full] [--dark] [--reduced] [--out=DIR] [--scale=N]'); process.exit(2); }
const out = path.resolve(ROOT, opt('out')?.split('=')[1] || '.shots');
const scale = Number(opt('scale')?.split('=')[1] || 1);
fs.mkdirSync(out, { recursive: true });

const VIEWPORTS = [
  { name: 'pc', width: 1280, height: 860 },
  { name: 'sp', width: 390, height: 844, isMobile: true, hasTouch: true },
];

const { server, base } = await serve();
const browser = await chromium.launch();
let problems = 0;
try {
  for (const t of targets) {
    const rel = t === '/' ? '' : t.replace(/^\/|\/?$/g, '') + (t.endsWith('.html') ? '' : '/');
    const tag = (rel.replace(/\/$/, '') || 'top').replace(/[\/]/g, '_');
    for (const vp of VIEWPORTS) {
      const ctx = await browser.newContext({
        viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: scale,
        isMobile: !!vp.isMobile, hasTouch: !!vp.hasTouch,
        colorScheme: opt('dark') ? 'dark' : 'light',
        reducedMotion: opt('reduced') ? 'reduce' : 'no-preference',
      });
      const page = await ctx.newPage();
      page.on('console', m => { if (m.type() === 'error') { problems++; console.log(`  [${tag}/${vp.name}] console error: ${m.text()}`); } });
      page.on('pageerror', e => { problems++; console.log(`  [${tag}/${vp.name}] page error: ${e.message}`); });
      page.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base)) { problems++; console.log(`  [${tag}/${vp.name}] ${r.status()} ${r.url().slice(base.length - 1)}`); } });
      await page.goto(base + rel, { waitUntil: 'networkidle' }).catch(e => console.log(`  goto: ${e.message}`));
      await page.evaluate(() => document.fonts.ready);
      // 横はみ出しの検出（スマホ幅で起きやすい）
      const overflow = await page.evaluate(() => {
        const w = document.documentElement.clientWidth, bad = [];
        for (const el of document.querySelectorAll('body *')) {
          const r = el.getBoundingClientRect();
          if (r.width && r.right > w + 1 && getComputedStyle(el).position !== 'fixed') {
            let p = el.parentElement, clipped = false;
            while (p) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll' || o === 'hidden') { clipped = true; break; } p = p.parentElement; }
            if (!clipped) bad.push(`${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : ''} (right=${Math.round(r.right)})`);
          }
        }
        return [...new Set(bad)].slice(0, 8);
      });
      if (overflow.length) { problems++; console.log(`  [${tag}/${vp.name}] 横にはみ出している要素: ${overflow.join(', ')}`); }

      const files = [];
      const f0 = path.join(out, `${tag}-${vp.name}-top.png`);
      await page.screenshot({ path: f0 }); files.push(f0);
      const h = await page.evaluate(() => document.documentElement.scrollHeight);
      if (opt('full')) {
        const f = path.join(out, `${tag}-${vp.name}-full.png`);
        await page.screenshot({ path: f, fullPage: true }); files.push(f);
      } else {
        // 長いページは数か所を抜き出す
        const n = Math.min(6, Math.max(0, Math.floor(h / vp.height) - 1));
        for (let i = 1; i <= n; i++) {
          const y = Math.round((h - vp.height) * i / n);
          await page.evaluate(y => window.scrollTo(0, y), y);
          await page.waitForTimeout(150);
          const f = path.join(out, `${tag}-${vp.name}-${String(i).padStart(2, '0')}.png`);
          await page.screenshot({ path: f }); files.push(f);
        }
      }
      console.log(`${tag} ${vp.name} ${vp.width}px  height=${h}px  → ${files.map(f => path.relative(ROOT, f)).join(' ')}`);
      await ctx.close();
    }
  }
} finally {
  await browser.close();
  server.close();
}
console.log(problems ? `\n${problems} problem(s) found` : '\nno console errors, missing files or horizontal overflow');
process.exit(problems ? 1 : 0);

// Capture a transition as timestamped frames.
// Usage: node frames.mjs URL OUT_DIR [--click SELECTOR] [--ms 4500] [--wait 3000] [--viewport 390x844] [--local KEY=VALUE]
// Env: PLAYWRIGHT_MODULE (path to @playwright/test/index.mjs or "playwright"), CHROME_PATH (default /usr/bin/google-chrome).
// Writes OUT_DIR/f_000_before.png, f_001.png ... and stamps.json ({stamps: [[index, ms_after_click]], errors}).
import { mkdirSync, writeFileSync } from 'node:fs';

const [url, out, ...rest] = process.argv.slice(2);
if (!url || !out) throw new Error('usage: node frames.mjs URL OUT_DIR [--click SELECTOR] [--ms 4500] [--wait 3000] [--viewport 390x844] [--local KEY=VALUE]');
const opt = (name, fallback) => { const i = rest.indexOf(name); return i >= 0 ? rest[i + 1] : fallback; };
const locals = rest.flatMap((v, i) => (v === '--local' ? [rest[i + 1]] : []));
const [width, height] = opt('--viewport', '390x844').split('x').map(Number);
const { chromium } = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');

mkdirSync(out, { recursive: true });
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome',
  headless: true,
  args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
});
const page = await browser.newPage({ viewport: { width, height } });
const errors = [];
page.on('pageerror', e => errors.push(e.message));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
if (locals.length) {
  await page.addInitScript(pairs => { for (const p of pairs) { const k = p.slice(0, p.indexOf('=')); try { localStorage.setItem(k, p.slice(k.length + 1)); } catch (e) {} } }, locals);
}
await page.goto(url, { waitUntil: 'networkidle' });
await page.waitForTimeout(Number(opt('--wait', '3000')));
await page.screenshot({ path: `${out}/f_000_before.png` });
const click = opt('--click', '');
const t0 = Date.now();
if (click) await page.click(click);
const stamps = [];
for (let i = 1; Date.now() - t0 <= Number(opt('--ms', '4500')); i++) {
  const t = Date.now() - t0;
  await page.screenshot({ path: `${out}/f_${String(i).padStart(3, '0')}.png` });
  stamps.push([i, t]);
}
writeFileSync(`${out}/stamps.json`, JSON.stringify({ stamps, errors }, null, 1));
console.log(JSON.stringify({ frames: stamps.length, errors }));
await browser.close();

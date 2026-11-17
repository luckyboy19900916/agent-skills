// Freeze a browser game's animations right after an input and step them to exact times, one screenshot per step.
// Use when the real-time capture is starved (software rendering) or an action is too short to film (a 260 ms flight).
// Usage: node step_animations.mjs URL OUT_DIR --click SELECTOR --watch SELECTOR [--to 260] [--step 20] [--wait 5000] [--viewport 1280x720]
// Env: PLAYWRIGHT_MODULE (path to playwright's index.mjs, default "playwright"), CHROME_PATH.
// Works for CSS animations and the Web Animations API (document.getAnimations); not for requestAnimationFrame loops.
// Prints, per step, the watched element's box and the opacity of its children with class "flap" (or any frame class you use).
import { mkdirSync } from 'node:fs';

const [url, out, ...rest] = process.argv.slice(2);
const opt = (name, fallback) => { const i = rest.indexOf(name); return i >= 0 ? rest[i + 1] : fallback; };
if (!url || !out || !opt('--click') || !opt('--watch')) throw new Error('usage: node step_animations.mjs URL OUT_DIR --click SELECTOR --watch SELECTOR [--to 260] [--step 20]');
const [width, height] = opt('--viewport', '1280x720').split('x').map(Number);
const { chromium } = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width, height } });
await page.goto(url, { waitUntil: 'load' });
await page.waitForTimeout(Number(opt('--wait', 5000)));
await page.click(opt('--click'));
await page.waitForSelector(opt('--watch'));
await page.evaluate(() => { window.__frozen = document.getAnimations().map(a => { a.pause(); return [a, a.currentTime]; }); });
const rows = [];
for (let t = 0; t <= Number(opt('--to', 260)); t += Number(opt('--step', 20))) {
  const info = await page.evaluate(([dt, sel]) => {
    for (const [a, c] of window.__frozen) a.currentTime = c + dt;
    const n = document.querySelector(sel); if (!n) return null;
    const r = n.getBoundingClientRect();
    return { box: [r.x, r.y, r.width, r.height].map(Math.round), frames: [...n.querySelectorAll('.flap')].map(e => +getComputedStyle(e).opacity) };
  }, [t, opt('--watch')]);
  rows.push({ t, ...info });
  await page.screenshot({ path: `${out}/t${String(t).padStart(4, '0')}.png` });
}
await browser.close();
console.log(JSON.stringify(rows));

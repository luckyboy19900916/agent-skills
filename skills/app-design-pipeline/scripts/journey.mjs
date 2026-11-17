// Capture an app journey as phone-size screenshots, one fresh browser context per state.
// Usage: node journey.mjs BASE_URL OUT_DIR PLAN.json
// PLAN.json: [{ "name": "02-home", "q": "hour=14", "wait": 6000,
//               "local": { "key": "value" },     // localStorage set before load (e.g. skip a first-run title)
//               "tap": [x, y], "after": 1500,      // optional tap at viewport coordinates, then wait
//               "strip": { "n": 6, "ms": 110 } }]  // optional: n screenshots after the tap instead of one
// Env: PLAYWRIGHT_MODULE (path to playwright's index.mjs, default "playwright"), CHROME_PATH, VIEWPORT (390x844), DPR (2).
// Taps must land inside the element's real box; React Native Web ignores hitSlop.
import { mkdirSync, readFileSync } from 'node:fs';

const [base, out, planPath] = process.argv.slice(2);
if (!base || !out || !planPath) throw new Error('usage: node journey.mjs BASE_URL OUT_DIR PLAN.json');
const [width, height] = (process.env.VIEWPORT || '390x844').split('x').map(Number);
const { chromium } = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
mkdirSync(out, { recursive: true });
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome',
  args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
});
const errors = [];
for (const st of JSON.parse(readFileSync(planPath, 'utf8'))) {
  const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: Number(process.env.DPR || 2), isMobile: true, hasTouch: true });
  if (st.local) await ctx.addInitScript(kv => { for (const [k, v] of Object.entries(kv)) { try { localStorage.setItem(k, v); } catch (e) {} } }, st.local);
  const page = await ctx.newPage();
  page.on('pageerror', e => errors.push(`${st.name}: ${e.message}`));
  await page.goto(`${base}/?${st.q ?? ''}&v=${Date.now()}`, { waitUntil: 'load' });
  await page.waitForTimeout(st.wait ?? 5000);
  if (st.tap) { await page.mouse.click(st.tap[0], st.tap[1]); await page.waitForTimeout(st.after ?? 1500); }
  if (st.strip) {
    for (let k = 0; k < st.strip.n; k++) { await page.screenshot({ path: `${out}/${st.name}-f${String(k).padStart(2, '0')}.png` }); await page.waitForTimeout(st.strip.ms); }
  } else await page.screenshot({ path: `${out}/${st.name}.png` });
  await ctx.close();
}
await browser.close();
console.log(JSON.stringify({ errors }, null, 1));

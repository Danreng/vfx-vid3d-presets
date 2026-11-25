/* Frame-by-frame 2D renderer: drives page.html's window.drawFrame(t) in headless
   Chromium (Playwright from the make-3d-video studio) and screenshots each frame.
   Usage: node render2d.js [durationSeconds] [outDir] */
const { chromium } = require('/home/hatch/workspace/skills/make-3d-video/studio/node_modules/playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const dur = parseFloat(process.argv[2] || '6.15');
  const outDir = process.argv[3] || path.join(__dirname, 'frames');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.join(__dirname, 'page.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const fps = 30, N = Math.round(dur * fps);
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => window.drawFrame(t), i / fps);
    await page.screenshot({ path: path.join(outDir, 'f' + String(i).padStart(4, '0') + '.png') });
    if (i % 60 === 0) console.log(`frame ${i}/${N}`);
  }
  await browser.close();
  console.log(`done: ${N} frames -> ${outDir}`);
})();

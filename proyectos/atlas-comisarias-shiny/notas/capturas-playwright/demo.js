const { chromium } = require('playwright');
const OUT = process.argv[2];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: OUT, size: { width: 1280, height: 720 } } });
  await ctx.addInitScript(() => {
    window.addEventListener('DOMContentLoaded', () => {
      const c = document.createElement('div');
      c.style.cssText = 'position:fixed;z-index:99999;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:rgba(255,255,255,.55);border:2px solid #111;pointer-events:none;left:-40px;top:-40px;transition:transform .12s';
      document.body.appendChild(c);
      document.addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
      document.addEventListener('mousedown', () => c.style.transform = 'scale(.6)', true);
      document.addEventListener('mouseup', () => c.style.transform = 'scale(1)', true);
    });
  });
  const p = await ctx.newPage(); const w = ms => p.waitForTimeout(ms);
  const ir = async (sel, i = 0) => { await p.locator(sel).nth(i).scrollIntoViewIfNeeded(); await w(400); const box = await p.locator(sel).nth(i).boundingBox(); await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2, { steps: 25 }); await w(250); await p.mouse.down(); await p.mouse.up(); };
  await p.goto('http://127.0.0.1:3838/'); await w(8000);
  await p.mouse.move(640, 360); await w(1500);
  await p.mouse.wheel(0, 560); await w(3000); await p.mouse.wheel(0, -560); await w(800);
  await ir('nav.menu a[href="#mapa"]'); await w(4500);
  await ir('#q'); await p.keyboard.type('Ilo', { delay: 220 }); await w(1800);
  await ir('.sugg button', 0); await w(5000);
  await ir('.eleccion a[href="#estadisticas"]'); await w(4000);
  await p.mouse.wheel(0, 420); await w(2500); await p.mouse.wheel(0, -420); await w(600);
  await ir('#limpiar'); await w(2500);
  await ir('.bar-row:has-text("Loreto")'); await w(3500);
  await ir('nav.menu a[href="#mapa"]'); await w(4500);
  await ir('#tipo span', 4); await w(3500);
  await ir('#limpiar'); await w(2500);
  await ir('nav.menu a[href="#directorio"]'); await w(3000);
  await ir('table.dir th', 7); await w(1800); await ir('table.dir th', 7); await w(2200);
  await ir('table.dir button.go', 0); await p.mouse.move(700, 700, { steps: 15 }); await w(8000);
  await ctx.close(); await b.close();
})();

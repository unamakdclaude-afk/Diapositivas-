const { chromium } = require('playwright');
const OUT = process.argv[2];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: OUT, size: { width: 1280, height: 720 } } });
  const p = await ctx.newPage(); const w = ms => p.waitForTimeout(ms);
  const ir = async (sel, i = 0) => { await p.locator(sel).nth(i).scrollIntoViewIfNeeded(); await w(300); const bb = await p.locator(sel).nth(i).boundingBox(); await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2, { steps: 20 }); await w(200); await p.mouse.down(); await p.mouse.up(); };
  await p.goto('http://127.0.0.1:3839/'); await w(11000);
  await p.mouse.wheel(0, 500); await w(3500); await p.mouse.wheel(0, -500); await w(800);
  await ir('#menu a[href="#mapa-seccion"]'); await w(6000);
  await ir('#modo label', 1); await w(4500);
  await ir('#modo label', 0); await w(3000);
  const pts = p.locator('.leaflet-filtro-pane path'); const n = await pts.count();
  for (let i = 0; i < n; i++) { const bb = await pts.nth(i).boundingBox(); if (bb && bb.x > 300 && bb.x < 1000 && bb.y > 330 && bb.y < 650 && bb.width > 14) { await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2, { steps: 20 }); await p.mouse.down(); await p.mouse.up(); break; } }
  await w(5000);
  await ir('#seleccion a[href="#estadisticas"]'); await w(8000);
  await p.mouse.wheel(0, 450); await w(3000); await p.mouse.wheel(0, -450); await w(800);
  await ir('#quitar'); await w(4000);
  await p.selectOption('#parametro', 'Arsénico'); await w(9000);
  await p.mouse.wheel(0, 450); await w(2000);
  await ir('#forma label', 1); await w(5000);
  await p.mouse.wheel(0, -450); await w(800);
  await ir('#limpiar'); await w(4000);
  await ir('#menu a[href="#directorio"]'); await w(4000);
  await ir('.controles-tabla button', 1); await w(3000);
  await ir('table button', 0); await w(8000);
  await ctx.close(); await b.close();
})();

const { chromium } = require('playwright');
const OUT = process.argv[2];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  const w = ms => p.waitForTimeout(ms);
  const shot = async (n, sel, i = 0) => { if (sel) await p.locator(sel).nth(i).screenshot({ path: `${OUT}/${n}.png` }); else await p.screenshot({ path: `${OUT}/${n}.png` }); console.log(n); };
  await p.goto('http://127.0.0.1:3839/'); await w(12000);
  await shot('a01_portada');
  await shot('a01b_resumen', '#inicio');
  await p.screenshot({ path: `${OUT}/a01c_pagina.png`, fullPage: true });
  await p.click('#menu a[href="#mapa-seccion"]'); await w(9000);
  await shot('a02_mapa_vista');
  await shot('a02b_filtros', 'section.filtros');
  await shot('a03_mapa', '#mapa');
  await p.locator('#modo input[value="mediana"]').check(); await w(6000);
  await shot('a04_mapa_mediana', '#mapa');
  await p.locator('#modo input[value="pct"]').check(); await w(5000);
  // clic en un punto real del mapa (el de más registros: se dibujan primero los grandes)
  const pts = p.locator('.leaflet-filtro-pane path');
  const n = await pts.count(); console.log('puntos', n);
  let ok = false;
  for (let i = 0; i < n && !ok; i++) {
    const bb = await pts.nth(i).boundingBox();
    if (bb && bb.x > 300 && bb.x < 1200 && bb.y > 300 && bb.y < 800 && bb.width > 14) { await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); ok = true; }
  }
  await w(5000);
  await shot('a05_popup_vista');
  await shot('a05b_mapa_popup', '#mapa');
  await shot('a05c_seleccion', '#seleccion');
  await p.click('#quitar'); await w(3000);
  await p.click('#menu a[href="#estadisticas"]'); await w(12000);
  await shot('a06_estadisticas');
  for (let i = 0; i < 5; i++) await shot(`a07_graf${i + 1}`, '.grafico', i);
  await p.selectOption('#parametro', 'Arsénico'); await w(12000);
  for (let i = 0; i < 5; i++) await shot(`a08_arsenico${i + 1}`, '.grafico', i);
  await p.locator('#forma input[value="Dispersión"]').check(); await w(7000);
  await shot('a08_arsenico4_disp', '.grafico', 3);
  await shot('a08b_meta', '#estadisticas .seccion-hdr');
  await p.click('#limpiar'); await w(6000);
  await p.click('#menu a[href="#directorio"]'); await w(6000);
  await shot('a09_directorio');
  await b.close();
})();

// Imagen para el celular con las 6 zonas de conteo: mapa numerado y una foto por zona.
// Uso: NODE_PATH=$(npm root -g) node mapa_puntos.js salida.jpg     (letra: plantillas/generador-pptx/fuentes)
// Mapa: material-de-apoyo/cine/mapa_desembocadura.jpg = 760 m de ancho; esquina superior izquierda aprox. 251 082 E, 8 050 316 N (UTM 19S, +-3 m)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const M = path.resolve(__dirname, '../material-de-apoyo'), F = path.resolve(__dirname, '../../../plantillas/generador-pptx/fuentes/CaveatBrush-Regular.ttf');
const b64 = (f, t) => `data:${t};base64,` + fs.readFileSync(f).toString('base64'), foto = n => b64(`${M}/fotos-informe/${n}.jpg`, 'image/jpeg');
const CX = 600, CY = 230, K = 1600 / 1180, px = x => (x - CX) * K, py = y => (y - CY) * K, utm = (e, n) => [px((e - 251082) / .3958), py((8050316 - n) / .3958)];
const sombra = (c, r) => 'text-shadow:' + [...Array(16)].map((_, i) => `${(r * Math.cos(i * Math.PI / 8)).toFixed(1)}px ${(r * Math.sin(i * Math.PI / 8)).toFixed(1)}px 0 ${c}`).join(',');
const RO = '#FF7AC0', zonas = [   // texto, x, y (px del lienzo), punta, salida, color. Rosa = ubicación deducida de la imagen satelital, SIN VERIFICAR
  ['1. Laguna', 90, 195, [px(1035), py(515)], [330, 240]], ['3. Cauce', 60, 435, [px(905), py(625)], [285, 475]],
  ['4. Playa', 90, 725, [px(945), py(790)], [310, 765]], ['2. Río arriba<br>del puente', 1150, 175, [px(1330), py(548)], [1135, 260]],
  ['6. Muro del malecón ¿aquí?', 60, 30, [px(1055), py(396)], [700, 85], RO], ['5. Barraje<br>¿aquí?', 1010, 700, [px(1198), py(540)], [990, 740], RO]];
const flecha = ([x2, y2], [x1, y1], c = '#FFE81A') => { const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - 38, a = Math.atan2(y2 - my, x2 - mx), p = d => `${x2 - 30 * Math.cos(a + d)},${y2 - 30 * Math.sin(a + d)}`;
  const t = `M${x1},${y1} Q${mx},${my} ${x2},${y2} M${p(.5)} L${x2},${y2} L${p(-.5)}`; return `<path d="${t}" stroke="#111" stroke-width="15"/><path d="${t}" stroke="${c}" stroke-width="8"/>`; };
const est = ([x, y], n, dx, dy) => `<path d="M${x},${y - 17} l17,30 h-34z" fill="#fff" stroke="#111" stroke-width="5"/><text x="${x + dx}" y="${y + dy}" class="e">${n}</text>`;
const fotos = [['osmore_desembocadura', '50% 92%', '1. Laguna', ''], ['am_cauce', '50% 30%', '2. Río arriba del puente', ''], ['garzas_cuadricula_oct', '50% 60%', '3. Cauce', 'la salida al mar'],
  ['am_llantas', '50% 0%', '4. Playa', ''], ['dic4_perros', '50% 20%', '5. Barraje', ''], ['dic4_franklin_vuelo', '50% 100%', '6. Muro del malecón', 'por confirmar']];
const html = `<style>@font-face{font-family:CB;src:url(${b64(F, 'font/ttf')})}*{margin:0;box-sizing:border-box}body{width:1600px;background:#0f1a20;font-family:CB;color:#fff}
h1{font-weight:400;font-size:84px;padding:26px 44px 18px;line-height:1}.m{position:relative;width:1600px;height:1025px;overflow:hidden}.m img{position:absolute;left:${-CX * K}px;top:${-CY * K}px;width:${1920 * K}px}
.m svg{position:absolute;inset:0;fill:none;stroke-linecap:round;stroke-linejoin:round}.z{position:absolute;font-size:66px;line-height:.95;color:#FFE81A;${sombra('#111', 5)}}.e{font:700 32px Arial;fill:#fff;stroke:#111;stroke-width:7px;paint-order:stroke}
.p{position:absolute;font-size:36px;line-height:1;${sombra('#111', 4)}}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 24px;padding:30px 36px 14px}.g div.f{height:330px;background-size:cover;border:9px solid #fff}
.g p{font-size:43px;line-height:1.05;padding:10px 4px 0}.g small{font-size:33px;color:#FFE81A}.n{font:24px Arial;color:#cfd8dc;padding:8px 40px 26px;line-height:1.35}</style>
<h1>Los 6 puntos donde contamos aves</h1><div class="m"><img src="${b64(`${M}/cine/mapa_desembocadura.jpg`, 'image/jpeg')}"><svg width="1600" height="1025">${zonas.map(z => flecha(z[3], z[4], z[5])).join('')}
${est(utm(251456, 8050085), 'E-1', -26, 46)}${est(utm(251536, 8050066), 'E-2', 20, 34)}<path d="M1320,977 h${50 / .3958 * K}" stroke="#111" stroke-width="13"/><path d="M1320,977 h${50 / .3958 * K}" stroke="#fff" stroke-width="7"/><path d="M1545,120 v-80 m-20,26 l20,-28 l20,28" stroke="#111" stroke-width="13"/><path d="M1545,120 v-80 m-20,26 l20,-28 l20,28" stroke="#fff" stroke-width="7"/></svg>
${zonas.map(z => `<div class="z" style="left:${z[1]}px;top:${z[2]}px;color:${z[5] || "#FFE81A"}">${z[0]}</div>`).join('')}<div class="p" style="left:1385px;top:927px">50 m</div><div class="p" style="left:1533px;top:128px">N</div>
<div class="p" style="left:60px;top:935px">mar</div></div>
<div class="g">${fotos.map(f => `<div><div class="f" style="background-image:url(${foto(f[0])});background-position:${f[1]}"></div><p>${f[2]}${f[3] ? ` <small>${f[3]}</small>` : ''}</p></div>`).join('')}</div>
<p class="n">E-1 y E-2: estaciones fijas del informe. En rosa, ubicación probable según la imagen satelital: el grupo no tomó GPS ahí y falta confirmarla. Fotos del grupo. Imagen satelital: Esri, Maxar, Earthstar Geographics, de otra fecha.</p>`;
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1.5 }); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: process.argv[2], fullPage: true, type: 'jpeg', quality: 88 }); await b.close(); })();

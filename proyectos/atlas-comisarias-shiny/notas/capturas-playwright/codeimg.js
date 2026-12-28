const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1180, height: 400 }, deviceScaleFactor: 2 });
 for (const [f, o] of [['csv.html', 'cap/c_csv.png'], ['gs.html', 'cap/c_gs.png']]) { await p.goto('file://' + process.argv[2] + '/' + f); await p.screenshot({ path: process.argv[2] + '/' + o, fullPage: true }); }
 await b.close(); })();

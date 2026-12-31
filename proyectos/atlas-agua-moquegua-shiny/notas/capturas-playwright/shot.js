const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 600 }, deviceScaleFactor: 2 });
 for (const k of process.argv.slice(3)) { await p.goto('file://' + process.argv[2] + '/' + k + '.html'); await p.locator('.box').screenshot({ path: process.argv[2] + '/' + k + '.png' }); }
 await b.close(); })();

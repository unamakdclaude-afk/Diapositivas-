const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1000, height: 1000 }, deviceScaleFactor: 2 });
 await p.goto('http://127.0.0.1:3838/'); await p.waitForTimeout(3000);
 await p.addStyleTag({ content: '.topbar,header.nav{display:none!important}.hero{height:1000px!important}.hero .wrap,.hero-badges{display:none!important}.hero::after{display:none!important}' });
 await p.evaluate(() => window.dispatchEvent(new Event('resize'))); await p.waitForTimeout(8000);
 await p.screenshot({ path: process.argv[2] }); await b.close(); })();

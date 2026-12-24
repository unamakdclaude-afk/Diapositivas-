const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
// uso: node render.js <salida> <fps> <parte> <partes> [t1,t2,...]
const [,,out,fps,parte,partes,lista]=process.argv,DUR=29.6;fs.mkdirSync(out,{recursive:true});
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(__dirname)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html'});r.end(fs.readFileSync(f))}).listen(0,'127.0.0.1');await new Promise(s=>srv.on('listening',s));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://127.0.0.1:${srv.address().port}/escena_plu.html`);await p.waitForFunction('window.listo',null,{timeout:60000});console.log(JSON.stringify(await p.evaluate('CONTEO')));
 const ts=lista?lista.split(',').map(Number):Array.from({length:Math.round(DUR*fps)},(_,i)=>i/fps);
 for(let i=+parte;i<ts.length;i+=+partes){const f=path.join(out,lista?`t${String(ts[i]).padStart(5,'0')}.jpg`:`f${String(i).padStart(4,'0')}.jpg`);if(fs.existsSync(f)&&!lista)continue;await p.evaluate(t=>cuadro(t),ts[i]);await p.screenshot({path:f,type:'jpeg',quality:94});}
 await b.close();srv.close();})();

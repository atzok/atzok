const {chromium}=require('playwright');const path=require('path');const url=require('url');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1200},deviceScaleFactor:1});
await p.goto(url.pathToFileURL(path.resolve(__dirname,'capa.html')).href);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,'capa-produto.png')});await b.close();console.log('ok')})();

// Dùng: node render.js <thư mục chứa slide_XX.html>  → xuất slide_XX.png 1080x1440
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const d=path.resolve(process.argv[2]||'.');const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1440}});
for(const f of fs.readdirSync(d).filter(f=>/^slide_\d+\.html$/.test(f)).sort()){
  await p.goto('file://'+path.join(d,f));await p.waitForTimeout(200);
  await p.screenshot({path:path.join(d,f.replace('.html','.png'))});}
await b.close();})();

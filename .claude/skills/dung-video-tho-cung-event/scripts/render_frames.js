// Dùng: node render_frames.js <thư_mục_làm_việc>   (cần thư mục có fr/*.svg, card.svg, fonts.css)
const {chromium}=require('playwright');const fs=require('fs');
const D=(process.argv[2]||'.')+'/';const CSS=fs.readFileSync(D+'fonts.css','utf8');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const wrap=s=>'<html><head><style>'+CSS+'</style></head><body style="margin:0">'+s+'</body></html>';
for(const f of fs.readdirSync(D+'fr').filter(f=>f.endsWith('.svg')).sort()){await p.setContent(wrap(fs.readFileSync(D+'fr/'+f,'utf8')));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'fr/'+f.replace('.svg','.png')});}
await p.setContent(wrap(fs.readFileSync(D+'card.svg','utf8')));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'card.png'});
await b.close();})();

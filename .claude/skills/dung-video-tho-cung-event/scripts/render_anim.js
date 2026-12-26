// Dùng: node render_anim.js <thư_mục_làm_việc> [số_luồng=4]
// Đọc fr/*.svg (khung 30 fps, có hiệu ứng CSS) -> fr/*.jpg, và card.svg -> card.png. Mở trang một lần, thay svg từng khung nên nhanh (~1700 khung chừng 45 giây).
const {chromium}=require('playwright');const fs=require('fs');
const D=(process.argv[2]||'.')+'/';const W=+(process.argv[3]||4);const CSS=fs.readFileSync(D+'fonts.css','utf8');
(async()=>{const b=await chromium.launch();
const files=fs.readdirSync(D+'fr').filter(f=>f.endsWith('.svg')).sort();
const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.setContent('<html><head><style>'+CSS+'body{margin:0}</style></head><body><div id="c"></div></body></html>');return p};
async function worker(id){const p=await open();
 for(let i=id;i<files.length;i+=W){const f=files[i];
  await p.evaluate(s=>{document.getElementById('c').innerHTML=s},fs.readFileSync(D+'fr/'+f,'utf8'));
  await p.evaluate(()=>document.fonts.ready);
  await p.screenshot({path:D+'fr/'+f.replace('.svg','.jpg'),type:'jpeg',quality:94});}}
await Promise.all([...Array(W).keys()].map(worker));
if(fs.existsSync(D+'card.svg')){const p=await open();
 await p.evaluate(s=>{document.getElementById('c').innerHTML=s},fs.readFileSync(D+'card.svg','utf8'));
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'card.png'});}
await b.close();})();

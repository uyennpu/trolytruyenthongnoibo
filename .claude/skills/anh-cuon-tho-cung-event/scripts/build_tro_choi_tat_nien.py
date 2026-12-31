# Dựng ảnh cuộn "5 trò chơi nên có trong tiệc tất niên" cùng kiểu bộ Từ điển thuật ngữ.
# Dùng: python3 build_tro_choi_tat_nien.py <thư_mục_ra>/ ; rồi node render.js <thư_mục_ra> (cần build_slides.py cùng thư mục)
import sys,os,html
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_slides.py')
src=open(BASE).read(); src=src[:src.index('slides=[]')]
exec(src)   # lấy mascot, head, BOOK, STAR, CSS, HILL, page, ICONS, màu; thư mục ra lấy từ argv[1]
SERIES='TẤT NIÊN NÊN CÓ GÌ'
FOOT=f'<div class="foot">{head(54)}<span>@thocungevent · {SERIES.capitalize()}</span></div>'
N=NAVY
def tag(text='TẤT NIÊN NÊN CÓ GÌ'):
    return f'<div style="position:absolute;left:44px;top:34px"><div class="tag" style="position:static;margin-left:14px;padding-left:54px">{text}</div><div class="book" style="position:absolute;left:-14px;top:-12px">{BOOK}</div></div>'
def cnt(n): return f'<div class="cnt">{n:02d}/05</div>'
E=html.escape
GI={
'pose':f"""<svg width="300" viewBox="0 0 200 200"><rect x="22" y="24" width="156" height="132" rx="14" fill="#e6f1fb" stroke="{N}" stroke-width="6"/><circle cx="100" cy="66" r="16" fill="#fff" stroke="{N}" stroke-width="5"/><path d="M100 82v34M100 92l-30-14M100 92l30-24M100 116l-22 30M100 116l24 30" fill="none" stroke="{N}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="154" cy="162" r="26" fill="{YEL}" stroke="{N}" stroke-width="6"/><path d="M142 162l9 9 16-18" fill="none" stroke="{N}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
'chain':f"""<svg width="300" viewBox="0 0 200 200"><path d="M14 22h86q10 0 10 10v40q0 10-10 10H48l-18 16v-16H14q-10 0-10-10V32q0-10 10-10z" fill="{YEL}" stroke="{N}" stroke-width="6" stroke-linejoin="round" transform="translate(6 0) scale(.92)"/><path d="M104 96h80q10 0 10 10v38q0 10-10 10h-18v16l-18-16h-44q-10 0-10-10v-38q0-10 10-10z" fill="#c8b8f2" stroke="{N}" stroke-width="6" stroke-linejoin="round" transform="translate(-4 4) scale(.92)"/><text x="132" y="140" font-family="Inter" font-weight="900" font-size="46" fill="{N}" text-anchor="middle">?</text><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round" fill="none"><path d="M64 96q14 22 30 24"/><path d="M84 120l12 2-8 10"/></g></svg>""",
'guess':f"""<svg width="300" viewBox="0 0 200 200"><path d="M100 14c-36 0-58 26-58 56 0 22 12 34 22 46 6 8 8 14 8 24h56c0-10 2-16 8-24 10-12 22-24 22-46 0-30-22-56-58-56z" fill="{YEL}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><rect x="72" y="142" width="56" height="16" rx="7" fill="#fff" stroke="{N}" stroke-width="6"/><rect x="82" y="162" width="36" height="14" rx="7" fill="#fff" stroke="{N}" stroke-width="6"/><text x="100" y="96" font-family="Inter" font-weight="900" font-size="68" fill="{N}" text-anchor="middle">?</text><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round"><path d="M22 46l14 8M178 46l-14 8M100 2v-0"/></g></svg>""",
'find':f"""<svg width="300" viewBox="0 0 200 200"><rect x="20" y="56" width="104" height="132" rx="12" fill="#fff" stroke="{N}" stroke-width="6"/><circle cx="72" cy="104" r="16" fill="{PINKD}" stroke="{N}" stroke-width="5"/><path d="M44 158q28-34 56 0" fill="#c8b8f2" stroke="{N}" stroke-width="5"/><rect x="58" y="36" width="28" height="30" rx="8" fill="{YEL}" stroke="{N}" stroke-width="6"/><circle cx="142" cy="92" r="34" fill="#e6f1fb" stroke="{N}" stroke-width="7"/><path d="M166 118l24 28" stroke="{N}" stroke-width="12" stroke-linecap="round"/><path d="M126 86q10-14 26-6" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>""",
'react':f"""<svg width="300" viewBox="0 0 200 200"><circle cx="100" cy="112" r="68" fill="#fff" stroke="{N}" stroke-width="7"/><rect x="82" y="16" width="36" height="20" rx="6" fill="{N}"/><path d="M100 36v14" stroke="{N}" stroke-width="7"/><path d="M110 70L84 118h22l-12 40 40-56h-24z" fill="{YEL}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M152 52l14-14" stroke="{N}" stroke-width="8" stroke-linecap="round"/><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round"><path d="M22 96h-14M26 140l-12 8"/></g></svg>""",
}
ACC=['#f29bb0','#fbb92d','#c8b8f2','#9ed0f0','#ffa987']
LIGHT=['#fde3ea','#fff0c9','#ece6fb','#dff0fb','#ffe4d9']
def conf(k):
    import random; r=random.Random(k*7+3); o=''
    cols=[PINKD,YEL,'#c8b8f2','#9ed0f0',NAVY]
    pos=[(70,640),(860,560),(880,1010),(50,1000),(470,150),(820,330),(560,1175)]
    for i,(x,y) in enumerate(pos):
        c=cols[(i+k)%5]; sh=(i+k)%3
        if sh==0: o+=f'<circle cx="{x}" cy="{y}" r="{r.choice([9,12,15])}" fill="{c}"/>'
        elif sh==1: o+=f'<rect x="{x}" y="{y}" width="26" height="10" rx="5" fill="{c}" transform="rotate({r.randint(-60,60)} {x} {y})"/>'
        else: o+=f'<path d="M{x} {y-14}l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="{c}"/>'
    return f'<svg style="position:absolute;left:0;top:0" width="960" height="1260" viewBox="0 0 960 1260">{o}</svg>'
def game(n,lines,chip,tagline,bullets,icon,ulw,fs=100):
    ac=ACC[n-1]; lt=LIGHT[n-1]
    t='<br>'.join(lines); lh=round(fs*1.02); top=190+len(lines)*lh
    y=top+40; chips=''
    if chip:
        chips=f'<div class="chips" style="top:{y}px"><span class="chip" style="font-size:28px;background:{lt}">{E(chip)}</span></div>'; y+=74
    tg=f'<div style="position:absolute;left:70px;top:{y}px;width:830px;min-height:100px;display:flex;align-items:center;font-size:35px;font-weight:800;line-height:1.25;background:{lt};border:4px solid {N};border-radius:26px;padding:12px 26px">{E(tagline)}</div>'
    y+=146
    cards=''; P=130 if chip else 144
    for i,bt in enumerate(bullets):
        rot=[-1.2,1,-0.8][i%3]
        cards+=f'<div style="position:absolute;left:70px;top:{y+i*P}px;width:830px;height:{P-20}px;background:#fff;border:5px solid {N};border-radius:30px;box-shadow:9px 9px 0 {ac};display:flex;align-items:center;gap:22px;padding:0 26px;transform:rotate({rot}deg)"><span style="flex:0 0 78px;height:78px;border-radius:50%;background:{ac};border:5px solid {N};font-weight:900;font-size:42px;display:flex;align-items:center;justify-content:center">{i+1}</span><span style="font-size:46px;font-weight:800;line-height:1.1">{E(bt)}</span></div>'
    blob=f'<div style="position:absolute;right:46px;top:130px;width:270px;height:270px;border-radius:50%;background:{lt};border:5px solid {N}"></div>'
    ic=f'<div style="position:absolute;right:60px;top:138px;transform:scale(.82);transform-origin:top right">{GI[icon]}</div>'
    mas=f'<div style="position:absolute;right:30px;bottom:62px">{mascot(200)}</div>'
    return page(conf(n)+blob+ic+tag()+cnt(n)+f'<div class="title" style="font-size:{fs}px;top:195px;width:560px">{t}</div><div class="ul" style="left:70px;top:{top+18}px;width:{ulw}px;background:{ac}"></div>'+chips+tg+cards+mas)
EXTRA='''.ex2{position:absolute;left:66px;width:850px;background:#fff;border:4px dashed #9aa3d6;border-radius:28px;padding:26px 30px;display:flex;flex-direction:column;gap:20px}
.bl{display:flex;gap:18px;align-items:flex-start;font-size:48px;line-height:1.25;font-weight:700}
.ex2 i{display:block;font-style:normal;font-size:24px;font-weight:800;color:#e0527a;letter-spacing:1px;margin-bottom:-6px}
.dot{flex:0 0 54px;height:54px;border-radius:50%;background:#f9cfd9;border:3px solid #1e2a5e;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center;margin-top:2px}'''
CSS+=EXTRA
slides=[]
# 1 cover
slides.append(page(conf(9)+tag('TẤT NIÊN NÊN CÓ GÌ').replace('left:44px;top:34px','left:50%;top:46px;transform:translateX(-50%)')+f"""
<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font-weight:900;font-style:italic;font-size:98px;line-height:1.05;letter-spacing:-2px">5 TRÒ CHƠI<br>NÊN CÓ TRONG<br>TIỆC TẤT NIÊN</div>
<div style="position:absolute;left:0;right:0;top:560px;text-align:center"><span style="display:inline-block;background:{YEL};border:5px solid {NAVY};border-radius:34px;padding:24px 40px;font-weight:800;font-size:44px;line-height:1.3;transform:rotate(-2deg);max-width:830px">Chỉ cần vài trò chơi đúng lúc là đủ khiến cả hội trường bùng nổ!</span></div>
<div style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center">{mascot(470)}</div>"""))
G=[(1,['Đồng đội','ăn ý'],'Tạo dáng theo hình ảnh','Nhìn hình thật nhanh – Tạo dáng thật chuẩn!',['Xem hình mẫu','Cả đội tạo dáng','Giống nhất thắng'],'pose',330),
(2,['Tam sao','thất bản'],None,'Thông điệp đi một đường – Đáp án về một nẻo!',['Xếp hàng, nhận tin từ MC','Truyền lại bằng hành động','Cuối hàng nói đáp án, đúng nhất thắng'],'chain',330),
(3,['Thử tài','đoán ý'],None,'Bạn có đủ tinh ý để tìm ra đáp án?',['MC đưa 4 gợi ý','Giơ tay trả lời nhanh','Đúng, nhanh nhất nhận thưởng'],'guess',300),
(4,['Truy tìm','đồ vật'],None,'MC gọi tên – Cả hội trường cùng tìm!',['MC gọi tên một đồ vật','Tìm, mang đến vị trí quy định','Đến đúng, nhanh nhất thắng'],'find',330),
(5,['Thử thách','phản xạ'],None,'Nghe hiệu lệnh – Phản ứng thật nhanh!',['MC ra lệnh bất ngờ','Làm thật nhanh theo lệnh','Đúng, nhanh nhất thắng'],'react',360)]
for n,lines,chip,tg,bul,ic,w in G:
    slides.append(game(n,lines,chip,tg,bul,ic,w))
slides.append(page(conf(4)+tag().replace('top:34px','top:34px')+f"""<div style="position:absolute;left:60px;right:60px;top:170px;text-align:center;font-weight:900;font-style:italic;font-size:84px;line-height:1.1;letter-spacing:-1px">TIỆC TẤT NIÊN<br>KHÔNG CHỈ LÀ<br>MỘT BỮA TIỆC!</div>
<div class="ul" style="left:300px;top:470px;width:480px"></div>
<div style="position:absolute;left:70px;right:70px;top:560px;text-align:center"><span style="display:inline-block;background:{YEL};border:5px solid {NAVY};border-radius:36px;padding:30px 40px;font-weight:800;font-size:54px;line-height:1.28;transform:rotate(-2deg)">Bạn chọn trò nào cho tiệc tất niên sắp tới?</span></div>
<div style="position:absolute;left:0;right:0;top:850px;display:flex;justify-content:center">{mascot(400)}</div>"""))
for i,h in enumerate(slides):
    open(out+f'slide_{i+1:02d}.html','w').write(h.replace('</style>',EXTRA+'</style>',1) if '.ex2{' not in h else h)
print(len(slides),'slides')

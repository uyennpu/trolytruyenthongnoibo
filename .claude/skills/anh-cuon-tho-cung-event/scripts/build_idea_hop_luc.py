# Ảnh cuộn "5 IDEA HỢP LỰC – nghi thức khai tiệc tất niên", cùng khung thẻ bộ Từ điển.
# Dùng: python3 build_idea_hop_luc.py <thư_mục_ra>/ ; rồi node render.js <thư_mục_ra>  (cần build_slides.py + build_tro_choi_tat_nien.py cùng thư mục)
import os,html
D=os.path.dirname(os.path.abspath(__file__))
_s=open(os.path.join(D,'build_tro_choi_tat_nien.py' if os.path.exists(os.path.join(D,'build_tro_choi_tat_nien.py')) else 'build_tro_choi.py')).read()
exec(_s[:_s.rindex('slides=[]')])   # mascot, page, tag, conf, ACC, LIGHT, E, EXTRA...
FOOT=f'<div class="foot">{head(54)}<span>@thocungevent · 5 Idea hợp lực</span></div>'
def tag(text='5 IDEA HỢP LỰC'):
    return f'<div style="position:absolute;left:44px;top:34px"><div class="tag" style="position:static;margin-left:14px;padding-left:54px">{text}</div><div class="book" style="position:absolute;left:-14px;top:-12px">{BOOK}</div></div>'
N=NAVY
IC={
'tree':f"""<svg width="300" viewBox="0 0 200 200"><path d="M100 150v-46" stroke="{N}" stroke-width="9" stroke-linecap="round"/><path d="M100 118c-34 0-44-30-30-48 20 4 30 16 30 48z" fill="#8fd6a8" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M100 100c30-4 46-26 36-48-24 0-38 18-36 48z" fill="#b6e6c4" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M66 158h68l-8 26H74z" fill="{YEL}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M20 40h42l-6 26H34z M62 46l22-8" fill="#fff" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><g stroke="#7cc4ee" stroke-width="6" stroke-linecap="round"><path d="M24 82v10M40 78v14M56 82v10"/></g></svg>""",
'wish':f"""<svg width="300" viewBox="0 0 200 200"><circle cx="100" cy="84" r="62" fill="#8fd6a8" stroke="{N}" stroke-width="6"/><path d="M100 146v34" stroke="{N}" stroke-width="10" stroke-linecap="round"/><g stroke="{N}" stroke-width="4"><path d="M62 70v18M100 52v22M138 70v18M80 100v18M120 100v18"/></g><g stroke="{N}" stroke-width="5" stroke-linejoin="round"><rect x="52" y="86" width="22" height="34" rx="4" fill="#fde3ea"/><rect x="90" y="72" width="22" height="34" rx="4" fill="{YEL}"/><rect x="128" y="86" width="22" height="34" rx="4" fill="#fde3ea"/></g></svg>""",
'puzzle':f"""<svg width="300" viewBox="0 0 200 200"><path d="M30 40h50a14 14 0 1 1 28 0h42v46a14 14 0 1 0 0 28v46h-46a14 14 0 1 1-28 0H30v-46a14 14 0 1 0 0-28z" fill="#c8b8f2" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M104 40h42v46a14 14 0 1 0 0 28v46h-46" fill="{YEL}" stroke="{N}" stroke-width="6" stroke-linejoin="round" opacity=".95"/><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round"><path d="M14 22l12 10M186 22l-12 10M100 6v14"/></g></svg>""",
'light':f"""<svg width="300" viewBox="0 0 200 200"><rect x="86" y="70" width="28" height="108" rx="12" fill="{YEL}" stroke="{N}" stroke-width="6"/><rect x="86" y="70" width="28" height="30" rx="12" fill="#fff" stroke="{N}" stroke-width="6"/><g stroke="{N}" stroke-width="7" stroke-linecap="round"><path d="M100 14v32M52 36l20 22M148 36l-20 22M24 82l30 8M176 82l-30 8"/></g><circle cx="100" cy="56" r="16" fill="#fff4c4" stroke="{N}" stroke-width="5"/></svg>""",
'hand':f"""<svg width="300" viewBox="0 0 200 200"><circle cx="100" cy="150" r="30" fill="#ffa987" stroke="{N}" stroke-width="6"/><path d="M68 112V60a12 12 0 0 1 24 0v36l4-8a12 12 0 0 1 22 8l6-4a12 12 0 0 1 18 10v30c0 22-18 40-40 40-22 0-34-14-34-32z" fill="#fff" stroke="{N}" stroke-width="6" stroke-linejoin="round" transform="translate(-4 -34)"/><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round"><path d="M42 32l10 12M158 32l-10 12M100 6v16"/></g></svg>""",
}
def idea(num,pill,lines,chip,tagline,steps,msg,mem,icon,k,fs=100):
    ac=ACC[k]; lt=LIGHT[k]
    t='<br>'.join(lines); lh=round(fs*1.02); top=190+len(lines)*lh
    y=top+40; chips=''
    if chip:
        chips=f'<div class="chips" style="top:{y}px"><span class="chip" style="font-size:28px;background:{lt}">{E(chip)}</span></div>'; y+=74
    tg=f'<div style="position:absolute;left:70px;top:{y}px;width:830px;min-height:100px;display:flex;align-items:center;font-size:35px;font-weight:800;line-height:1.25;background:{lt};border:4px solid {N};border-radius:26px;padding:12px 26px">{E(tagline)}</div>'
    y+=124; cards=''; P=146
    for i,bt in enumerate(steps):
        rot=[-1,0.9][i%2]
        cards+=f'<div style="position:absolute;left:70px;top:{y+i*P}px;width:830px;height:{P-18}px;background:#fff;border:5px solid {N};border-radius:30px;box-shadow:9px 9px 0 {ac};display:flex;align-items:center;gap:20px;padding:0 24px;transform:rotate({rot}deg)"><span style="flex:0 0 66px;height:66px;border-radius:50%;background:{ac};border:5px solid {N};font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center">{i+1}</span><span style="font-size:35px;font-weight:800;line-height:1.18">{E(bt)}</span></div>'
    y+=len(steps)*P+8
    ms=f'<div style="position:absolute;left:70px;top:{y}px;width:830px;background:{YEL};border:5px solid {N};border-radius:30px;padding:16px 26px;font-size:34px;font-weight:800;line-height:1.24;transform:rotate(-1deg)"><span style="font-size:23px;letter-spacing:1.5px;display:block;margin-bottom:2px">THÔNG ĐIỆP</span>{E(msg)}</div>'
    y+=170
    mm=f'<div style="position:absolute;left:70px;top:{y+12}px;font-size:26px;font-weight:800;color:#e0527a">{E(mem)}</div>' if mem else ''
    blob=f'<div style="position:absolute;right:46px;top:130px;width:270px;height:270px;border-radius:50%;background:{lt};border:5px solid {N}"></div>'
    ic=f'<div style="position:absolute;right:60px;top:138px;transform:scale(.82);transform-origin:top right">{IC[icon]}</div>'
    return page(conf(k+1)+blob+ic+tag()+f'<div class="cnt">{pill}</div>'+f'<div class="title" style="font-size:{fs}px;top:195px;width:640px">{t}</div><div class="ul" style="left:70px;top:{top+18}px;width:330px;background:{ac}"></div>'+chips+tg+cards+ms+mm)
slides=[]
slides.append(page(conf(9)+tag().replace('left:44px;top:34px','left:50%;top:46px;transform:translateX(-50%)')+f"""
<div style="position:absolute;left:0;right:0;top:165px;display:flex;justify-content:center;align-items:center;gap:26px"><span style="width:236px;height:236px;border-radius:50%;background:{YEL};border:7px solid {NAVY};box-shadow:12px 12px 0 {PINKD};display:flex;align-items:center;justify-content:center;font-weight:900;font-style:italic;font-size:190px;line-height:1;transform:rotate(-6deg)">5</span><span style="font-weight:900;font-style:italic;font-size:176px;line-height:1;letter-spacing:-3px;text-shadow:7px 7px 0 {PINK}">IDEA</span></div>
<div style="position:absolute;left:0;right:0;top:420px;text-align:center"><span style="display:inline-block;font-weight:900;font-style:italic;font-size:146px;line-height:1.05;letter-spacing:-2px;padding:0 26px;background:linear-gradient(transparent 58%,{PINKD} 58%,{PINKD} 92%,transparent 92%)">HỢP LỰC</span></div>
<div style="position:absolute;left:0;right:0;top:620px;text-align:center"><span style="display:inline-block;background:{YEL};border:5px solid {NAVY};border-radius:34px;padding:24px 40px;font-weight:800;font-size:44px;line-height:1.28;transform:rotate(-2deg);max-width:840px;box-shadow:9px 9px 0 {NAVY}">Biến khoảnh khắc khai tiệc thành dấu ấn!</span></div>
<div style="position:absolute;left:80px;right:80px;top:838px;text-align:center;font-weight:700;font-size:35px;line-height:1.3">Nghi thức kết nối BOD và các Trưởng phòng trong đêm tất niên</div>
<div style="position:absolute;left:0;right:0;top:935px;display:flex;justify-content:center">{mascot(290)}</div>"""))
D5=[
('IDEA 01',['Cùng tưới','mầm tương lai'],None,'Một hành động nhỏ – Cùng vun đắp hành trình lớn!',['BOD và Trưởng phòng lần lượt tưới nước cho cây xanh giữa sân khấu.','Cả nhóm xong: ánh sáng lan tỏa, cây xanh hiện trên màn LED.'],'Mỗi người góp một phần, cùng nuôi dưỡng sự phát triển của doanh nghiệp.','Gợi nhớ 2024 · Rise & Shine','tree'),
('IDEA 03',['Gắn kết','lời chúc'],'Lan tỏa giá trị xanh','Mỗi lời chúc – Một cam kết cho tương lai!',['Mỗi thành viên BOD, Trưởng phòng treo một tấm liễn thông điệp lên cây xanh.','Cây hoàn thiện: toàn bộ lời chúc hiện trên màn LED.'],'Cùng lan tỏa giá trị tốt đẹp, vun đắp văn hóa, hướng đến tương lai xanh.','Gợi nhớ 2025 · Phát triển lối sống xanh','wish'),
('IDEA 02',['Ghép thế','mạnh – dệt','thành công!'],None,'Mỗi người một mảnh ghép – Cùng tạo nên bức tranh lớn!',['Mỗi người mang mảnh ghép thế mạnh của đơn vị mình lên sân khấu.','Ghép biểu tượng IDEA HỢP LỰC: mảnh cuối xong, mô hình sáng, LED bừng lên.'],'Mỗi người một thế mạnh, cùng kết nối tạo nên sức mạnh tập thể.',None,'puzzle'),
('IDEA 04',['Kết nối','ánh sáng'],'Khai mở hành trình','Cùng thắp sáng – Cùng hướng về một mục tiêu!',['Mỗi người cầm thanh sáng, lần lượt kích hoạt các điểm kết nối.','Các luồng sáng hội tụ về trung tâm, LED hiện thông điệp IDEA HỢP LỰC.'],'Sự đồng lòng của người dẫn dắt tiếp thêm niềm tin cho cả tập thể.',None,'light'),
('IDEA 05',['Chung tay','mở lối'],'Kiến tạo tương lai','Cùng chạm một điểm – Cùng mở ra hành trình mới!',['Cùng đặt tay lên biểu tượng trung tâm, mỗi lần chạm mở một phần hình LED.','Tất cả đặt tay: hình ảnh hoàn chỉnh hiện cùng lời cam kết năm mới.'],'Cùng chung tầm nhìn, cùng hành động, cùng kiến tạo tương lai.',None,'hand')]
for k,(p,l,c,tg,st,ms,mem,ic) in enumerate(D5):
    slides.append(idea(k,p,l,c,tg,st,ms,mem,ic,k,fs={0:74,2:96}.get(k,100)))
slides.append(page(conf(4)+tag()+f"""<div style="position:absolute;left:60px;right:60px;top:170px;text-align:center;font-weight:900;font-style:italic;font-size:92px;line-height:1.08;letter-spacing:-1px">Chung một<br>điểm chạm –<br>mở ngàn bứt phá!</div>
<div class="ul" style="left:300px;top:490px;width:480px"></div>
<div style="position:absolute;left:70px;right:70px;top:610px;text-align:center"><span style="display:inline-block;background:{YEL};border:5px solid {NAVY};border-radius:36px;padding:28px 38px;font-weight:800;font-size:50px;line-height:1.28;transform:rotate(-2deg)">Nếu được chọn, bạn chọn IDEA số mấy?</span></div>
<div style="position:absolute;left:0;right:0;top:830px;text-align:center;font-weight:800;font-size:38px">Comment chia sẻ cùng Mây nhé!</div>
<div style="position:absolute;left:0;right:0;top:900px;display:flex;justify-content:center">{mascot(330)}</div>"""))
for i,h in enumerate(slides):
    open(out+f'slide_{i+1:02d}.html','w').write(h.replace('</style>',EXTRA+'</style>',1) if '.ex2{' not in h else h)
print(len(slides),'slides')

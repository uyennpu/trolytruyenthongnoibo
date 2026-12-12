import os
NAVY='#1e2a5e'; PINK='#f7c6d2'; PINKD='#f29bb0'; YEL='#fbb92d'; CREAM='#fdf9f3'; BLUE='#c1ddf3'; CUP='#bcd8f2'
import sys
out=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'
os.makedirs(out,exist_ok=True)

def mascot(w=260, magnifier=False):
    mag = f'''<g><line x1="150" y1="70" x2="200" y2="30" stroke="{PINK}" stroke-width="12" stroke-linecap="round"/>
    <line x1="150" y1="70" x2="200" y2="30" stroke="{NAVY}" stroke-width="3" stroke-linecap="round" opacity=".0"/>
    <circle cx="212" cy="18" r="20" fill="#e6f1fb" stroke="{YEL}" stroke-width="8"/></g>''' if magnifier else ''
    return f'''<svg width="{w}" viewBox="-10 -25 250 205" xmlns="http://www.w3.org/2000/svg">
<path d="M30 72 C26 22 150 22 142 72" fill="none" stroke="{NAVY}" stroke-width="8" stroke-linecap="round" transform="translate(0,-2)"/>
<path d="M40 122 C12 120 6 86 34 78 C28 50 62 34 86 48 C100 24 142 30 148 58 C176 54 192 90 166 108 C166 132 140 136 124 128 C104 142 70 142 60 126 C52 130 44 126 40 122 Z" fill="{PINK}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
<rect x="14" y="70" width="24" height="42" rx="11" fill="{CUP}" stroke="{NAVY}" stroke-width="5"/>
<rect x="142" y="70" width="24" height="42" rx="11" fill="{CUP}" stroke="{NAVY}" stroke-width="5"/>
<path d="M22 110 C20 135 40 142 62 140" fill="none" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><circle cx="64" cy="140" r="6" fill="{NAVY}"/>
<path d="M68 88 q7 -9 14 0 M104 88 q7 -9 14 0" fill="none" stroke="{NAVY}" stroke-width="4.5" stroke-linecap="round"/>
<ellipse cx="62" cy="104" rx="10" ry="6" fill="{PINKD}" opacity=".85"/><ellipse cx="128" cy="104" rx="10" ry="6" fill="{PINKD}" opacity=".85"/>
<path d="M82 103 Q96 124 110 103 Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/>
{mag}</svg>'''

def head(s=44):
    return f'''<svg width="{s}" height="{s}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#dcebf8"/><g transform="translate(6,12) scale(.45)"><path d="M40 122 C12 120 6 86 34 78 C28 50 62 34 86 48 C100 24 142 30 148 58 C176 54 192 90 166 108 C166 132 140 136 124 128 C104 142 70 142 60 126 C52 130 44 126 40 122 Z" fill="{PINK}" stroke="{NAVY}" stroke-width="6"/><path d="M68 88 q7 -9 14 0 M104 88 q7 -9 14 0" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><path d="M82 103 Q96 124 110 103 Z" fill="{NAVY}"/></g></svg>'''

BOOK=f'<svg width="62" height="62" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#fff" stroke="{NAVY}" stroke-width="3"/><path d="M14 22 h15 q3 0 3 3 v18 q0 -3 -3 -3 h-15z M50 22 h-15 q-3 0 -3 3 v18 q0 -3 3 -3 h15z" fill="#fff" stroke="{NAVY}" stroke-width="2.5" stroke-linejoin="round"/><path d="M18 28h9M18 33h9M37 28h9M37 33h9" stroke="{PINKD}" stroke-width="2.2"/></svg>'
STAR=f'<svg width="46" height="46" viewBox="0 0 24 24"><path d="M12 2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.2 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8z" fill="{YEL}" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/></svg>'

ICONS={
'agenda':f'''<svg width="300" viewBox="0 0 200 200"><rect x="38" y="30" width="124" height="150" rx="14" fill="#fff" stroke="{NAVY}" stroke-width="6"/><rect x="38" y="30" width="124" height="34" rx="14" fill="{YEL}" stroke="{NAVY}" stroke-width="6"/><rect x="70" y="14" width="10" height="28" rx="5" fill="{NAVY}"/><rect x="120" y="14" width="10" height="28" rx="5" fill="{NAVY}"/>
<g stroke="{NAVY}" stroke-width="5" stroke-linecap="round"><path d="M62 94h14M62 120h14M62 146h14" /></g><g stroke="#aab2e8" stroke-width="6" stroke-linecap="round"><path d="M88 94h50M88 120h40M88 146h46"/></g></svg>''',
'briefing':f'''<svg width="300" viewBox="0 0 200 200"><path d="M40 90 L120 50 v100 L40 110z" fill="{YEL}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><rect x="24" y="86" width="26" height="28" rx="6" fill="#fff" stroke="{NAVY}" stroke-width="6"/><path d="M52 114 l10 36 h20 l-10 -34" fill="#fff" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><g stroke="{PINKD}" stroke-width="7" stroke-linecap="round" fill="none"><path d="M140 80 q16 20 0 40"/><path d="M158 64 q30 36 0 72"/></g></svg>''',
'rehearsal':f'''<svg width="300" viewBox="0 0 200 200"><circle cx="100" cy="100" r="66" fill="#fff" stroke="{NAVY}" stroke-width="6"/><path d="M86 70 L136 100 L86 130z" fill="{YEL}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><path d="M40 60 A74 74 0 0 1 100 22" fill="none" stroke="{PINKD}" stroke-width="8" stroke-linecap="round"/><path d="M100 10 l4 12 -14 6z" fill="{PINKD}" stroke="{PINKD}" stroke-width="4" stroke-linejoin="round"/></svg>''',
'planb':f'''<svg width="300" viewBox="0 0 200 200"><path d="M100 22 L164 44 V100 C164 138 134 164 100 178 C66 164 36 138 36 100 V44z" fill="#fff" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><path d="M100 22 L164 44 V100 C164 138 134 164 100 178z" fill="#e6f1fb" opacity=".9"/><path d="M100 22 L164 44 V100 C164 138 134 164 100 178 C66 164 36 138 36 100 V44z" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><text x="100" y="122" font-family="Inter" font-weight="900" font-size="72" text-anchor="middle" fill="{NAVY}">B</text><circle cx="156" cy="40" r="16" fill="{YEL}" stroke="{NAVY}" stroke-width="5"/><path d="M149 40h14M156 33v14" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/></svg>''',
'site':f'''<svg width="300" viewBox="0 0 200 200"><rect x="20" y="70" width="120" height="100" rx="10" fill="#fff" stroke="{NAVY}" stroke-width="6"/><rect x="34" y="86" width="40" height="30" fill="#c8b8f2"/><rect x="82" y="86" width="44" height="30" fill="{YEL}"/><rect x="34" y="124" width="92" height="34" fill="#e6f1fb"/><path d="M150 18 c-22 0 -36 16 -36 34 c0 26 36 58 36 58 s36 -32 36 -58 c0 -18 -14 -34 -36 -34z" fill="{PINKD}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><circle cx="150" cy="52" r="12" fill="#fff" stroke="{NAVY}" stroke-width="5"/></svg>''',
}

CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1440px;background:{BLUE};font-family:Inter,"DejaVu Sans",sans-serif;color:{NAVY};position:relative;overflow:hidden}}
.card{{position:absolute;left:60px;top:90px;width:960px;height:1260px;background:{CREAM};border:7px solid {NAVY};border-radius:72px;overflow:hidden}}
.tag{{position:absolute;left:44px;top:34px;display:flex;align-items:center;background:{NAVY};color:#fff;border-radius:40px;padding:0 34px 0 74px;height:64px;font-weight:800;font-size:24px;letter-spacing:.3px}}
.tagwrap{{position:absolute;left:60px;top:68px}}
.book{{position:absolute;left:-14px;top:-12px}}
.cnt{{position:absolute;right:48px;top:34px;background:#f9cfd9;border:4px solid {NAVY};color:{NAVY};border-radius:30px;padding:8px 26px;font-weight:800;font-size:28px}}
.title{{position:absolute;left:70px;top:190px;font-weight:900;font-style:italic;font-size:118px;line-height:1.02;letter-spacing:-2px}}
.ul{{position:absolute;height:12px;border-radius:8px;background:{PINKD}}}
.icon{{position:absolute;right:50px;top:170px}}
.chips{{position:absolute;left:72px;top:520px;display:flex;gap:18px}}
.chip{{border:3px solid #9aa3d6;background:#f3f4fb;border-radius:36px;padding:8px 26px;font-weight:600;font-size:28px}}
.role{{position:absolute;left:62px;top:620px;display:flex;align-items:center;gap:6px}}
.role b{{background:#f9cfd9;border-radius:34px;padding:8px 30px;font-size:40px;font-weight:800}}
.desc{{position:absolute;left:76px;top:720px;width:830px;font-size:42px;line-height:1.38;font-weight:500}}
.ex{{position:absolute;left:66px;top:920px;width:830px;background:#fff;border:4px dashed #9aa3d6;border-radius:28px;padding:24px 32px;font-size:33px;line-height:1.35;font-weight:600}}
.ex i{{display:block;font-style:normal;font-size:24px;font-weight:800;color:#e0527a;letter-spacing:1px;margin-bottom:6px}}
.foot{{position:absolute;left:44px;bottom:36px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:26px}}
.hill{{position:absolute;right:-6px;bottom:-6px}}
'''
HILL=f'<svg class="hill" width="460" height="260" viewBox="0 0 460 260"><path d="M70 150 Q210 -20 460 40" fill="none" stroke="{PINKD}" stroke-width="10" stroke-linecap="round" opacity=".7"/><path d="M170 266 Q270 100 470 120 V266z" fill="{NAVY}"/></svg>'
FOOT=f'<div class="foot">{head(54)}<span>@thocungevent · Phần 2</span></div>'
def page(inner):
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body><div class="card">{HILL}{inner}{FOOT}</div></body>'
def top(n):
    return f'<div class="tagwrap"><div class="tag">TỪ ĐIỂN THUẬT NGỮ NGÀNH EVENT</div><div class="book">{BOOK}</div></div>'.replace('class="tagwrap"','class="tagwrap" style="left:44px;top:34px"').replace('class="tag"','class="tag" style="position:static;margin-left:14px;padding-left:54px"')+ (f'<div class="cnt">{n:02d}/06</div>' if n else '')

def term(n,title,lines,pos,vi,role,ex,icon,ulw,fs=118):
    t='<br>'.join(lines); lh=round(fs*1.02)
    return page(top(n)+f'<div class="title" style="font-size:{fs}px">{t}</div><div class="ul" style="left:70px;top:{190+len(lines)*lh+8}px;width:{ulw}px"></div><div class="icon" style="transform:scale(.82);transform-origin:top right">{ICONS[icon]}</div><div class="chips" style="top:{190+len(lines)*lh+60}px"><span class="chip">{pos}</span><span class="chip">{vi}</span></div><div class="role" style="top:{190+len(lines)*lh+160}px">{STAR}<b>Vai trò</b></div><div class="desc" style="top:{190+len(lines)*lh+250}px">{role}</div><div class="ex" style="top:{190+len(lines)*lh+440}px"><i>VÍ DỤ THỰC TẾ</i>{ex}</div>')


N=NAVY
ICONS.update({
'checkin':f"""<svg width="300" viewBox="0 0 200 200"><rect x="52" y="14" width="100" height="172" rx="18" fill="#e6f1fb" stroke="{N}" stroke-width="6"/><rect x="66" y="40" width="72" height="104" rx="6" fill="#fff"/><g fill="none" stroke="{N}" stroke-width="5"><rect x="78" y="52" width="20" height="20"/><rect x="108" y="52" width="20" height="20"/><rect x="78" y="82" width="20" height="20"/></g><g fill="{N}"><rect x="84" y="58" width="8" height="8"/><rect x="114" y="58" width="8" height="8"/><rect x="84" y="88" width="8" height="8"/><rect x="108" y="84" width="8" height="8"/><rect x="120" y="96" width="8" height="8"/><rect x="108" y="108" width="20" height="8"/></g><path d="M66 158h72" stroke="{N}" stroke-width="5" stroke-linecap="round"/><circle cx="152" cy="150" r="22" fill="{YEL}" stroke="{N}" stroke-width="5"/><path d="M142 150l8 8 14-16" fill="none" stroke="{N}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
'floor':f"""<svg width="300" viewBox="0 0 200 200"><rect x="18" y="50" width="164" height="124" rx="10" fill="#fff" stroke="{N}" stroke-width="6"/><rect x="32" y="64" width="52" height="30" fill="#c8b8f2"/><rect x="32" y="108" width="40" height="52" fill="{YEL}"/><g fill="{PINKD}" stroke="{N}" stroke-width="4"><circle cx="112" cy="104" r="12"/><circle cx="154" cy="104" r="12"/><circle cx="112" cy="146" r="12"/><circle cx="154" cy="146" r="12"/></g><path d="M150 6 c-18 0 -30 13 -30 28 c0 22 30 48 30 48 s30 -26 30 -48 c0 -15 -12 -28 -30 -28z" fill="{PINKD}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><circle cx="150" cy="34" r="10" fill="#fff" stroke="{N}" stroke-width="4"/></svg>""",
'rsvp':f"""<svg width="300" viewBox="0 0 200 200"><rect x="16" y="46" width="150" height="104" rx="10" fill="#fff4d6" stroke="{N}" stroke-width="6"/><path d="M16 56 L91 108 L166 56" fill="none" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><circle cx="160" cy="146" r="30" fill="{PINKD}" stroke="{N}" stroke-width="6"/><path d="M146 146l10 10 18-22" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
'ros':f"""<svg width="300" viewBox="0 0 200 200"><rect x="30" y="26" width="116" height="152" rx="14" fill="#e6f1fb" stroke="{N}" stroke-width="6"/><rect x="62" y="12" width="52" height="26" rx="8" fill="{YEL}" stroke="{N}" stroke-width="5"/><g stroke="{PINKD}" stroke-width="6" stroke-linecap="round" fill="none"><path d="M48 66l8 8 14-16M48 100l8 8 14-16"/></g><g stroke="#aab2e8" stroke-width="6" stroke-linecap="round"><path d="M82 66h46M82 100h40M82 134h30"/></g><circle cx="146" cy="146" r="34" fill="#fff" stroke="{N}" stroke-width="6"/><path d="M146 124v22l16 10" fill="none" stroke="{N}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
'cue':f"""<svg width="300" viewBox="0 0 200 200"><rect x="24" y="86" width="152" height="90" rx="8" fill="{N}"/><path d="M24 86 L176 60 L170 36 L20 62z" fill="#fff" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M52 82l-8-24M88 76l-8-24M124 70l-8-24M160 64l-8-24" stroke="{N}" stroke-width="10"/><path d="M88 108 L128 131 L88 154z" fill="{YEL}" stroke="{YEL}" stroke-width="6" stroke-linejoin="round"/><g stroke="{YEL}" stroke-width="6" stroke-linecap="round"><path d="M70 22l8 14M104 10v16M138 22l-8 14"/></g></svg>""",
'rider':f"""<svg width="300" viewBox="0 0 200 200"><rect x="22" y="22" width="92" height="156" rx="12" fill="#c8b8f2" stroke="{N}" stroke-width="6"/><circle cx="68" cy="64" r="20" fill="{YEL}" stroke="{N}" stroke-width="5"/><circle cx="68" cy="64" r="7" fill="{N}"/><circle cx="68" cy="124" r="26" fill="{YEL}" stroke="{N}" stroke-width="5"/><circle cx="68" cy="124" r="10" fill="{N}"/><rect x="138" y="16" width="34" height="56" rx="17" fill="#fff" stroke="{N}" stroke-width="6"/><path d="M130 52 q25 40 50 0" fill="none" stroke="{N}" stroke-width="6" stroke-linecap="round"/><path d="M155 90v36M138 126h34" stroke="{N}" stroke-width="7" stroke-linecap="round"/></svg>""",
})
slides=[]
slides.append(page(f"""<div style="position:absolute;left:0;right:0;top:46px;display:flex;justify-content:center"><div style="position:relative;display:inline-block"><div class="tag" style="position:static;padding-left:70px;margin-left:14px">TỪ ĐIỂN THUẬT NGỮ NGÀNH EVENT</div><div style="position:absolute;left:-14px;top:-12px">{BOOK}</div></div></div>
<div style="position:absolute;left:0;right:0;top:190px;text-align:center;font-weight:900;font-style:italic;font-size:108px;line-height:1.05;letter-spacing:-2px">6 THUẬT NGỮ<br>EVENT<br>PHẢI BIẾT</div>
<div style="position:absolute;left:0;right:0;top:590px;text-align:center"><span style="display:inline-block;background:{PINKD};color:#fff;border:5px solid {NAVY};border-radius:30px;padding:8px 40px;font-weight:900;font-size:46px;letter-spacing:2px;transform:rotate(-2deg)">PHẦN 2</span></div>
<div style="position:absolute;left:0;right:0;top:690px;text-align:center"><span style="display:inline-block;background:{YEL};border:5px solid {NAVY};border-radius:34px;padding:22px 42px;font-weight:800;font-size:40px;line-height:1.3;transform:rotate(-2deg)">Giúp bạn “bắt nhịp”<br>mọi sự kiện dễ dàng!</span></div>
<div style="position:absolute;left:0;right:0;top:810px;display:flex;justify-content:center">{mascot(460,True)}</div>"""))
T=[(1,'Check-in','Đón khách / Xác nhận tham dự','Là bước xác nhận khách đã đến sự kiện.','Trong sự kiện Year End Party, khách đến sảnh, quét mã QR (hoặc xuất trình thư mời) tại quầy để nhân viên xác nhận và phát thẻ tham dự.','checkin',400),
(2,'Floor Plan','Sơ đồ bố trí','Thể hiện vị trí các khu vực trong sự kiện như sân khấu, bàn tiệc, quầy check-in…','Trước ngày tổ chức hội nghị, ban tổ chức gửi sơ đồ để ekip bố trí 20 bàn tiệc, sân khấu, bàn VIP và khu vực check-in đúng vị trí.','floor',430),
(3,'RSVP','Xác nhận tham dự','Giúp ban tổ chức biết trước có bao nhiêu khách sẽ đến sự kiện.','Công ty gửi thư mời tham dự lễ khai trương và yêu cầu khách phản hồi trước ngày 20/12 để chuẩn bị chỗ ngồi, bàn tiệc và quà tặng.','rsvp',300),
(4,'Run of Show','Kịch bản chương trình','Liệt kê các hoạt động theo thứ tự và thời gian diễn ra trong sự kiện.','Trong buổi lễ khai trương, ekip thống nhất lịch trình: 08h00 đón khách, 08h30 khai mạc, 08h45 cắt băng, 09h00 tham quan doanh nghiệp.','ros',470),
(5,'Cue','Tín hiệu','Là tín hiệu được thống nhất trước để mọi người biết khi nào cần thực hiện một hành động.','Trong tiết mục khai mạc, khi MC nói câu “Xin mời quý vị cùng hướng mắt lên sân khấu”, đó là cue để kỹ thuật viên bật nhạc và ánh sáng.','cue',240),
(6,'Technical Rider','Yêu cầu kỹ thuật','Liệt kê những thiết bị và điều kiện kỹ thuật mà nghệ sĩ/khách mời cần cho phần trình diễn.','Trước đêm nhạc, ca sĩ gửi danh sách yêu cầu gồm 2 micro không dây, 1 loa monitor và hệ thống âm thanh phù hợp để ekip kỹ thuật chuẩn bị.','rider',440)]
for n,t,vi,role,ex,ic,w in T:
    lines=t.split(' ',1) if t in('Floor Plan','Technical Rider') else [t]
    if t=='Run of Show': lines=['Run of','Show']
    slides.append(term(n,t,lines,'(n.)',vi,role,ex,ic,w if len(lines)==1 else {'Floor Plan':260,'Technical Rider':330,'Run of Show':220}[t],100 if t=='Technical Rider' else (104 if len(lines)>1 else 118)))
slides.append(page(top(0)+f"""<div style="position:absolute;left:60px;right:60px;top:210px;text-align:center;font-weight:900;font-style:italic;font-size:84px;line-height:1.1;letter-spacing:-1px">Bạn đã “bỏ túi” đủ 6 thuật ngữ chưa?</div>
<div class="ul" style="left:300px;top:470px;width:480px"></div>
<div style="position:absolute;left:70px;right:70px;top:610px;border:5px solid {NAVY};border-radius:40px;background:#fff;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.3;text-align:center">Còn muốn tìm hiểu thêm thuật ngữ event nào khác?<br>Comment cho Mây nha!</div>
<div style="position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center">{mascot(470)}</div>"""))
for i,h in enumerate(slides):
    open(out+f'slide_{i+1:02d}.html','w').write(h)

import re, json, os, subprocess
# Dùng: WORK=<thư_mục_làm_việc> VOICE=<giong.wav> python3 build.py
# Mẫu tập "Vào nghề": hiệu ứng chuyển động (bật đoạn mới, Mây phập phồng, đạo cụ bật lần lượt) + canh giờ ghép tay
O=os.environ.get('WORK','.').rstrip('/')+'/'
VOICE=os.environ.get('VOICE',O+'giong.wav')
NAVY='#262A40'; RED='#DE5434'; YEL='#F2B33D'; PINK='#f7c9d4'; PINKD='#f29bb0'; CUP='#bcd8f2'; BG='#c5ddf2'; GREY='#8f9bbd'
FPS=30
# ---------------- mascot ----------------
def mascot(cx,cy,w,expr='happy',extra='',fill=None,cup=None):
    fill=fill or PINK; cup=cup or CUP
    # Vẽ theo khung Tập 0 của Uyên (hộp 745x600): vành tai nghe tách rời, mặt nhỏ ở thấp, nét đậm đều
    h=w*600/745
    eyes={'happy':f'<path d="M262 366 q28 -26 56 0 M427 366 q28 -26 56 0" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>',
     'worry':f'<circle cx="290" cy="362" r="24" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="290" cy="362" r="9" fill="{NAVY}"/><circle cx="455" cy="362" r="24" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="455" cy="362" r="9" fill="{NAVY}"/><path d="M252 318 l62 -16 M493 318 l-62 -16" stroke="{NAVY}" stroke-width="11" stroke-linecap="round"/>',
     'think':f'<circle cx="290" cy="362" r="22" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="300" cy="352" r="9" fill="{NAVY}"/><circle cx="455" cy="362" r="22" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="465" cy="352" r="9" fill="{NAVY}"/><path d="M258 322 l56 -4 M430 316 l56 8" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>',
     'wow':f'<circle cx="290" cy="360" r="27" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="290" cy="360" r="11" fill="{NAVY}"/><circle cx="455" cy="360" r="27" fill="#fff" stroke="{NAVY}" stroke-width="10"/><circle cx="455" cy="360" r="11" fill="{NAVY}"/>'}[expr]
    mouth={'happy':f'<path d="M327 425 H417 A45 45 0 0 1 327 425Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>',
     'worry':f'<ellipse cx="372" cy="450" rx="22" ry="28" fill="{NAVY}"/>',
     'think':f'<path d="M335 450 q18 -16 37 0 t37 0" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>',
     'wow':f'<ellipse cx="372" cy="448" rx="26" ry="32" fill="{NAVY}"/>'}[expr]
    drop=f'<path d="M560 205 q-28 46 0 62 q28 -16 0 -62z" fill="#9fd3f5" stroke="{NAVY}" stroke-width="8"/>' if expr=='worry' else ''
    body=f'''<path d="M52 215 C70 -45 675 -45 693 215" fill="none" stroke="{NAVY}" stroke-width="26" stroke-linecap="round"/>
<path d="M92 425 C18 330 88 222 160 212 C150 128 252 88 332 132 C362 62 505 72 532 152 C642 132 702 252 652 332 C702 402 672 502 602 532 C562 582 442 588 402 556 C332 592 202 582 160 536 C122 520 102 480 92 425Z" fill="{fill}" stroke="{NAVY}" stroke-width="16" stroke-linejoin="round"/>
<rect x="8" y="285" width="82" height="128" rx="36" fill="{cup}" stroke="{NAVY}" stroke-width="15"/><rect x="655" y="285" width="82" height="128" rx="36" fill="{cup}" stroke="{NAVY}" stroke-width="15"/>
<path d="M50 410 C52 488 110 532 200 532" fill="none" stroke="{NAVY}" stroke-width="13" stroke-linecap="round"/><circle cx="205" cy="534" r="27" fill="{NAVY}"/>
<ellipse cx="215" cy="428" rx="38" ry="17" fill="{PINKD}"/><ellipse cx="528" cy="428" rx="38" ry="17" fill="{PINKD}"/>{eyes}{mouth}{drop}{extra}'''
    return f'<g transform="translate({cx-w/2:.1f} {cy-h/2:.1f}) scale({w/745:.4f})">{body}</g>'
# ---------------- props ----------------
S=f'stroke="{NAVY}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"'
def T(x,y,t,sz,c=NAVY,w=900,a='middle',extra=''): return f'<text x="{x}" y="{y}" font-family="PhuDe" font-weight="{w}" font-size="{sz}" fill="{c}" text-anchor="{a}" {extra}>{t}</text>'
def q(x,y,s=1,rot=0): return f'<text x="{x}" y="{y}" font-family="TieuDe" font-weight="800" font-size="{120*s}" fill="{RED}" stroke="{NAVY}" stroke-width="{7*s}" paint-order="stroke" text-anchor="middle" transform="rotate({rot} {x} {y})">?</text>'
def heart(x,y,s=1,c='#ee5d7e'): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 30 C-70 -20 -30 -70 0 -30 C30 -70 70 -20 0 30Z" fill="{c}" {S}/></g>'
def star(x,y,r=34,c=YEL): return f'<path d="M{x} {y-r} l{r*.3:.1f} {r*.68:.1f} {r*.72:.1f} .08 -{r*.55:.1f} {r*.5:.1f} {r*.18:.1f} {r*.74:.1f} -{r*.65:.1f} -{r*.4:.1f} -{r*.65:.1f} {r*.4:.1f} {r*.18:.1f} -{r*.74:.1f} -{r*.55:.1f} -{r*.5:.1f} {r*.72:.1f} -.08z" fill="{c}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
def meg(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 30 L90 0 V100 L0 70z" fill="{YEL}" {S}/><rect x="-28" y="26" width="32" height="48" rx="9" fill="#fff" {S}/><path d="M108 22 q22 28 0 56 M128 6 q36 44 0 88" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/></g>'
def stage(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 q30 -36 62 0 v170 h-62z" fill="{RED}" {S}/><path d="M300 40 q-30 -36 -62 0 v170 h62z" fill="{RED}" {S}/><rect x="40" y="160" width="220" height="50" fill="#c8b8f2" {S}/><path d="M92 6 L68 160 H146z M208 6 L154 160 H232z" fill="{YEL}" opacity=".55"/></g>'
def cal(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><rect width="140" height="150" rx="16" fill="#fff" {S}/><rect width="140" height="38" rx="16" fill="{RED}" {S}/>'+''.join(f'<circle cx="{26+(k%4)*29}" cy="{70+(k//4)*30}" r="6" fill="{NAVY}"/>' for k in range(12))+'</g>'
def book(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 14 h70 q10 0 10 10 v90 q0 -10 -10 -10 h-70z M160 14 h-70 q-10 0 -10 10 v90 q0 -10 10 -10 h70z" fill="#fff" {S}/><path d="M16 40h44M16 62h44M100 40h44M100 62h44" stroke="{PINKD}" stroke-width="6" stroke-linecap="round"/></g>'
def folder(x,y,c,t,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 22 q0 -22 22 -22 h56 l20 24 h70 q22 0 22 22 v78 q0 22 -22 22 h-146 q-22 0 -22 -22z" fill="{c}" {S}/>'+T(94,100,t,34)+'</g>'
def building(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><rect width="170" height="260" rx="12" fill="#fff" {S}/>'+''.join(f'<rect x="{26+(k%3)*46}" y="{30+(k//3)*52}" width="30" height="34" rx="5" fill="{[YEL,"#c8b8f2",PINKD][k%3]}" {S} stroke-width="5"/>' for k in range(9))+f'<rect x="62" y="196" width="46" height="64" fill="{PINKD}" {S}/></g>'
def sign(x,y): return f'<g transform="translate({x} {y})"><rect x="-8" y="40" width="16" height="170" fill="#e8c9a0" {S}/><path d="M-110 0 h180 l30 26 l-30 26 h-180z" fill="{YEL}" {S}/><path d="M110 70 h-150 l-30 24 l30 24 h150z" fill="#c8b8f2" {S}/></g>'
def spark(x,y,s=1): return star(x,y,int(30*s),YEL)
def icon_ring(items):  # items: (x,y,svg)
    return ''.join(i[2] for i in items)

PDc=[0]
def W(x):
    d=PDc[0]*0.09; PDc[0]+=1
    return f'<g class="pp" style="animation-delay:calc({d:.2f}s - var(--age))">{x}</g>'
def WM(x):
    d=PDc[0]*0.09; PDc[0]+=1
    return f'<g class="pp" style="animation-delay:calc({d:.2f}s - var(--age))"><g class="bob" style="animation-delay:calc(0s - var(--t))">{x}</g></g>'
for _n in ('q','heart','cal','meg','stage','star'):
    globals()['_'+_n]=globals()[_n]
    globals()[_n]=(lambda f:(lambda *a,**k:W(f(*a,**k))))(globals()['_'+_n])
# ---------------- beats (khớp 14 đoạn của video Uyên gửi) ----------------
def ball(x,y,r=100): return W(f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#f4a261" stroke="{NAVY}" stroke-width="8"/><path d="M{x-r} {y}H{x+r}M{x} {y-r}V{y+r}" stroke="{NAVY}" stroke-width="6"/><path d="M{x-r*.7:.0f} {y-r*.7:.0f}Q{x-r*.2:.0f} {y} {x-r*.7:.0f} {y+r*.7:.0f}M{x+r*.7:.0f} {y-r*.7:.0f}Q{x+r*.2:.0f} {y} {x+r*.7:.0f} {y+r*.7:.0f}" fill="none" stroke="{NAVY}" stroke-width="6"/></g>')
def hrt(x,y,s=1): return heart(x,y,s,RED)
def pill(cx,cy,w,t,sz=36): return W(f'<rect x="{cx-w/2}" y="{cy-40}" width="{w}" height="80" rx="40" fill="{NAVY}"/>'+T(cx,cy+sz*0.36,t,sz,'#f9f3e6',800))
def card(x,y,w,h): return f'<rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" rx="18" fill="{NAVY}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fbf4e4" stroke="{NAVY}" stroke-width="6"/>'
def check(x,y): return f'<rect x="{x}" y="{y-20}" width="40" height="40" rx="6" fill="#fff" stroke="{NAVY}" stroke-width="5"/><path d="M{x+8} {y} l9 10 l16 -24" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def rows(x,y0,gap,items,w): return ''.join(check(x+24,y0+i*gap)+T(x+84,y0+i*gap+12,t,38,NAVY,800,'start')+(f'<path d="M{x+20} {y0+i*gap+gap/2}H{x+w-20}" stroke="#e4dccb" stroke-width="3"/>' if i<len(items)-1 else '') for i,t in enumerate(items))
def tag(x,y,w,h,fill,t1,t2=None):
    s=f'<rect x="{x+6}" y="{y+8}" width="{w}" height="{h}" rx="14" fill="{NAVY}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{NAVY}" stroke-width="5"/>'
    if t2: return s+T(x+w/2,y+h/2-6,t1,40,NAVY,800)+T(x+w/2,y+h/2+40,t2,40,NAVY,800)
    return s+T(x+w/2,y+h/2+14,t1,42,NAVY,800)
BLUE='#b9d0f0'; GREEN='#c3e6cf'
DROP=f'<path d="M560 205 q-28 46 0 62 q28 -16 0 -62z" fill="#9fd3f5" stroke="{NAVY}" stroke-width="8"/>'
def M(w=700,expr='happy',cy=1040,ex='',cx=540,fill=None,cup=None): return WM(mascot(cx,cy,w,expr,ex,fill,cup))
def trio(cy_c=1060,wc=520,cy_s=1140,ws=400): return M(ws,'happy',cy_s,cx=195,fill=BLUE,cup=PINK)+M(ws,'happy',cy_s,cx=885,fill=GREEN,cup=PINK)+M(wc,'happy',cy_c)
A1=lambda:M(710,'happy',1035)+q(925,820,1,10)
A2=lambda:M(580,'think',1095,DROP)+ball(905,1125)+q(900,820,1,10)
A3=lambda:M(705,'happy',1035)+hrt(150,820,.8)+cal(830,735,1.05)+hrt(965,1240,.55)
A4=lambda:M(690,'happy',1060)+q(135,850,1,-10)+q(940,850,1,10)
A5=lambda:M(790,'happy',1065)+hrt(930,790,1.2)+hrt(140,880,.6)
A6=lambda:W(tag(66,630,408,250,'#f7c9d4','TRUYỀN','THÔNG'))+W(tag(610,630,400,250,'#c3e6cf','SỰ','KIỆN'))+W(T(540,790,'+',130,RED,900,extra=f'stroke="{NAVY}" stroke-width="9" paint-order="stroke"'))+M(520,'happy',1120)
A7=lambda:M(655,'worry',1035)+q(945,820,1,10)
A8=lambda:pill(540,720,590,'NỘI BỘ  vs  AGENCY')+M(620,'worry',1055)+q(930,800,1,10)
A9=lambda:pill(540,693,300,'AGENCY')+W(card(135,770,800,400)+rows(135,860,111,['Khách hàng A','Khách hàng B','Khách hàng C'],800))+M(330,'think',1255,DROP)
A10=lambda:pill(540,690,670,'TRUYỀN THÔNG NỘI BỘ')+trio(1075,540,1150,420)
A11=lambda:W(card(135,680,810,520)+rows(135,756,113,['Tổ chức sự kiện','Làm nội dung','Xây dựng văn hóa','Kết nối nhân viên'],810))+M(400,'happy',1345)
ECG=f'<path d="M285 1390H430l28 -40 24 72 42 -150 36 140 24 -22H795" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
A12=lambda:M(680,'happy',1010)+hrt(930,770,1.2)+W(ECG)
A13=lambda:trio(1115,450,1180,370)+q(940,780,1,10)
A14=lambda:pill(540,720,600,'HẸN BẠN Ở TẬP SAU')+trio(1115,450,1180,370)+q(940,860,1,10)
SENT=[
"Không biết có bạn nào giống Mây không, học một ngành mình rất yêu thích nhưng đến khi ra trường lại loay hoay không biết nên bắt đầu từ đâu?",
"Mây học tổ chức sự kiện và rất thích cảm giác được tạo ra những chương trình, mang đến những trải nghiệm cho mọi người.",
"Mây biết mình thích Event, nhưng hành trình tìm hướng đi phù hợp lại đưa Mây đến với một lĩnh vực khá thú vị: Truyền thông nội bộ.",
"Và rồi Mây nhận ra, đây là công việc kết hợp được cả hai điều mình yêu thích: truyền thông và tổ chức sự kiện.",
"Thật ra, khi còn đi học, Mây cũng chưa từng nghe nhiều về ngành này. Vậy Truyền thông nội bộ là gì và khác gì với làm Event ở Agency?",
"Ở Agency, bạn thường chạy nhiều dự án cho nhiều khách hàng.",
"Còn với Truyền thông nội bộ, bạn đồng hành cùng một doanh nghiệp, vừa tổ chức sự kiện, vừa làm nội dung, xây dựng văn hóa và kết nối nhân viên.",
"Với Mây, Event vẫn luôn ở đó, chỉ là Mây đang trải nghiệm nó theo một cách khác.",
"Bạn có muốn biết thêm về Truyền thông nội bộ không? Mây sẽ kể tiếp trong những video sau nhé!",
"Mình là Mây, và mình thở cùng Event!"]
T1="CÓ AI GIỐNG|MÂY KHÔNG?"; T2="RA TRƯỜNG|LOAY HOAY"; T3="HỌC TỔ CHỨC|SỰ KIỆN"; T4="MÊ EVENT,|TÌM HƯỚNG ĐI"; T5="TRUYỀN THÔNG|NỘI BỘ"; T6="HAI TRONG MỘT"
T7="CHƯA TỪNG|NGHE NHIỀU"; T8="LÀ GÌ VẬY TA?"; T9="NHIỀU DỰ ÁN,|NHIỀU KHÁCH"; T10="ĐỒNG HÀNH|MỘT DOANH NGHIỆP"; T11="MỘT NGƯỜI,|NHIỀU VAI"; T12="EVENT|VẪN Ở ĐÓ"; T13="MUỐN BIẾT|THÊM KHÔNG?"
BEATS=[ # (câu, chữ phụ đề, tiêu đề, hình, từ khoá)
(0,"Không biết có bạn nào giống Mây không, học một ngành mình rất yêu thích",T1,A1,['giống','Mây','yêu','thích']),
(0,"nhưng đến khi ra trường lại loay hoay không biết nên bắt đầu từ đâu?",T2,A2,['loay','hoay','bắt','đầu','từ','đâu?']),
(1,"Mây học tổ chức sự kiện và rất thích cảm giác",T3,A3,['tổ','chức','sự','kiện']),
(1,"được tạo ra những chương trình, mang đến những trải nghiệm cho mọi người.",T3,A3,['mọi','người.']),
(2,"Mây biết mình thích Event, nhưng hành trình tìm hướng đi phù hợp",T4,A4,['thích','Event,','hướng','đi']),
(2,"lại đưa Mây đến với một lĩnh vực khá thú vị:",T4,A4,['thú','vị:']),
(2,"Truyền thông nội bộ.",T5,A5,['Truyền','thông','nội','bộ.']),
(3,"Và rồi Mây nhận ra, đây là công việc",T6,A6,[]),
(3,"kết hợp được cả hai điều mình yêu thích:",T6,A6,['cả','hai','điều']),
(3,"truyền thông và tổ chức sự kiện.",T6,A6,['truyền','thông','sự','kiện.']),
(4,"Thật ra, khi còn đi học, Mây cũng chưa từng nghe nhiều về ngành này.",T7,A7,['chưa','từng','nghe','nhiều','ngành','này.']),
(4,"Vậy Truyền thông nội bộ là gì và khác gì với làm Event ở Agency?",T8,A8,['Truyền','thông','nội','bộ','Agency?']),
(5,"Ở Agency, bạn thường chạy nhiều dự án cho nhiều khách hàng.",T9,A9,['nhiều','dự','án','khách','hàng.']),
(6,"Còn với Truyền thông nội bộ, bạn đồng hành cùng một doanh nghiệp,",T10,A10,['đồng','hành','một','doanh','nghiệp,']),
(6,"vừa tổ chức sự kiện, vừa làm nội dung, xây dựng văn hóa và kết nối nhân viên.",T11,A11,['sự','kiện,','nội','dung,','văn','hóa','kết','nối','nhân','viên.']),
(7,"Với Mây, Event vẫn luôn ở đó,",T12,A12,['Event','luôn']),
(7,"chỉ là Mây đang trải nghiệm nó theo một cách khác.",T12,A12,['cách','khác.']),
(8,"Bạn có muốn biết thêm về Truyền thông nội bộ không?",T13,A13,['biết','thêm']),
(8,"Mây sẽ kể tiếp trong những video sau nhé!",T13,A14,['kể','tiếp']),
(9,"Mình là Mây, và mình thở cùng Event!",T13,A14,['thở','cùng','Event!']),
]
# ---------------- timing ----------------
bs=[0.45,6.58,11.49,17.8,23.64,31.55,35.56,42.72,48.34,53.3,56.7]
P=[(3.53,3.99),(6.39,6.77),(11.31,11.67),(12.76,13.1),(15.88,16.13),(17.61,17.98),(18.03,18.26),(18.26,18.58),(19.54,19.79),(21.66,22.09),(23.43,23.86),(24.93,25.13),(26.88,27.29),(28.56,28.91),(31.17,31.93),(35.44,35.69),(38.38,38.56),(39.43,39.63),(42.51,42.92),(48.22,48.46),(53.12,53.55),(54.89,55.09)]
def active(a,b):
    cur=a; iv=[]
    for (s,e) in P:
        if e<=a or s>=b: continue
        s=max(s,a); e=min(e,b)
        if s>cur: iv.append((cur,s))
        cur=max(cur,e)
    if cur<b: iv.append((cur,b))
    return iv
def at(iv,u):  # u = active-time offset
    for (s,e) in iv:
        if u<=e-s+1e-9: return s+u
        u-=e-s
    return iv[-1][1]

allw=[(si,w) for si,s in enumerate(SENT) for w in s.split()]
N=len(allw); START=0.45; END=56.7
SEG=[ # (chữ, bắt đầu nói, hết nói) — ghép tay theo các khoảng ngắt đo được bằng silencedetect
("Không biết có bạn nào giống Mây không,",0.446,2.006),
("học một ngành mình rất yêu thích",2.512,3.526),
("nhưng đến khi ra trường lại loay hoay không biết nên bắt đầu từ đâu?",3.991,6.367),
("Mây học tổ chức sự kiện và rất thích cảm giác được tạo ra những chương trình,",6.772,9.344),
("mang đến những trải nghiệm cho mọi người.",9.675,11.308),
("Mây biết mình thích Event,",11.673,12.748),
("nhưng hành trình tìm hướng đi phù hợp lại đưa Mây đến với một lĩnh vực",13.117,15.877),
("khá thú vị: Truyền thông nội bộ.",16.292,17.589),
("Và rồi Mây nhận ra,",18.583,19.475),
("đây là công việc kết hợp được cả hai điều mình yêu thích:",19.789,21.653),
("truyền thông và tổ chức sự kiện.",22.087,23.416),
("Thật ra, khi còn đi học,",23.980,24.923),
("Mây cũng chưa từng nghe nhiều về ngành này.",25.137,26.869),
("Vậy Truyền thông nội bộ là gì",27.294,28.547),
("và khác gì với làm Event ở Agency?",28.917,31.157),
("Ở Agency, bạn thường chạy nhiều dự án cho nhiều khách hàng.",31.931,35.419),
("Còn với Truyền thông nội bộ,",35.827,36.773),
("bạn đồng hành cùng một doanh nghiệp,",37.055,38.187),
("vừa tổ chức sự kiện,",38.565,39.411),
("vừa làm nội dung,",39.629,40.218),
("xây dựng văn hóa và kết nối nhân viên.",40.573,42.506),
("Với Mây, Event vẫn luôn ở đó,",43.203,45.740),
("chỉ là Mây đang trải nghiệm nó theo một cách khác.",45.929,48.068),
("Bạn có muốn biết thêm về Truyền thông nội bộ không?",48.466,51.143),
("Mây sẽ kể tiếp trong những video sau nhé!",51.355,53.095),
("Mình là Mây,",53.549,54.875),
("và mình thở cùng Event!",55.087,56.352)]
assert ' '.join(s for s,_,_ in SEG)==' '.join(w for _,w in allw), 'SEG khong khop SENT'
tm=[0]*N; segs=[]; _i=0
for s,t0,t1 in SEG:
    n=len(s.split()); segs.append((_i,_i+n-1,t0,t1))
    for j in range(n): tm[_i+j]=t0+(t1-t0)*j/n
    _i+=n
anch=[]; Pz=[]
import numpy as np, wave
from scipy.signal import find_peaks, butter, sosfiltfilt
from scipy.ndimage import gaussian_filter1d
_w=wave.open(VOICE); _sr=_w.getframerate(); _x=np.frombuffer(_w.readframes(_w.getnframes()),dtype=np.int16).astype(float)/32768
_y=sosfiltfilt(butter(4,[250,3500],'band',fs=_sr,output='sos'),_x); _h=int(_sr*0.01)
_e=np.sqrt(np.convolve(_y**2,np.ones(_h*2)/(_h*2),'same'))[::_h]; _s=gaussian_filter1d(_e,2.5); _s/=_s.max()
_pk,_=find_peaks(_s,prominence=0.05,distance=8); ONS=_pk*0.01-0.07
def snap(seg):
    w0,w1,t0,t1=seg; n=w1-w0+1
    P=[p for p in ONS if t0-0.05<=p<=t1+0.05]; m=len(P)
    if m==0 or n==0: return
    est=[tm[w0+i] for i in range(n)]
    INF=1e9; dp=[[INF]*(m+1) for _ in range(n+1)]; bk=[[None]*(m+1) for _ in range(n+1)]; dp[0][0]=0
    for i in range(n+1):
        for j in range(m+1):
            if dp[i][j]>=INF: continue
            if i<n and j<m:
                c=dp[i][j]+abs(est[i]-P[j])
                if c<dp[i+1][j+1]: dp[i+1][j+1]=c; bk[i+1][j+1]=(i,j,'m')
            if i<n:
                c=dp[i][j]+0.35
                if c<dp[i+1][j]: dp[i+1][j]=c; bk[i+1][j]=(i,j,'sw')
            if j<m:
                c=dp[i][j]+0.10
                if c<dp[i][j+1]: dp[i][j+1]=c; bk[i][j+1]=(i,j,'sp')
    i,j=n,m; asg={}
    while (i,j)!=(0,0):
        pi,pj,k=bk[i][j]
        if k=='m': asg[pi]=P[pj]
        i,j=pi,pj
    known=sorted(asg.items())
    out=[None]*n
    for k,v in known: out[k]=v
    # nội suy chữ không khớp được
    idx=[k for k,_ in known]
    for k in range(n):
        if out[k] is None:
            lo=max([q for q in idx if q<k],default=None); hi=min([q for q in idx if q>k],default=None)
            a_=out[lo] if lo is not None else t0; b_=out[hi] if hi is not None else t1
            la=lo if lo is not None else -1; lb=hi if hi is not None else n
            out[k]=a_+(b_-a_)*(k-la)/(lb-la)
    for k in range(n): tm[w0+k]=out[k]
for sg in segs: snap(sg)
for i in range(1,N):
    if tm[i]<tm[i-1]+0.05: tm[i]=tm[i-1]+0.05
LEAD=0.25
tm=[max(0,x-LEAD) for x in tm]
_d=[min(abs(x-ONS)) for x in tm]
print('lech trung binh so voi nhip am tiet: %.3fs'%np.mean(_d))
words=[(allw[i][0],allw[i][1],tm[i]) for i in range(N)]
print('anchors',len(anch),'of',len(Pz),'pauses;',[ (allw[i][1],round(p[0],1)) for i,p in anch])
# map beats to word index ranges
wi=0; beat_w=[]
for (si,txt,*_) in BEATS:
    n=len(txt.split()); beat_w.append((wi,wi+n)); wi+=n
assert wi==len(words),(wi,len(words))
END_AUDIO=float(os.environ.get('END_AUDIO','56.7')); CARD=1.3; TOTAL=END_AUDIO+CARD
# frames: every word start + beat start
def wrap(ws,maxc=40):
    lines=[[]]; n=0
    for w in ws:
        if lines[-1] and n+len(w)+1>maxc: lines.append([]); n=0
        lines[-1].append(w); n+=len(w)+1
    return lines
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
CSSA=""".pp{transform-box:fill-box;transform-origin:center;animation:pop .45s cubic-bezier(.3,1.55,.5,1) both paused}
@keyframes pop{0%{transform:scale(.1);opacity:0}12%{opacity:1}100%{transform:scale(1);opacity:1}}
.tp{transform-box:fill-box;transform-origin:center;animation:tpop .34s cubic-bezier(.3,1.6,.5,1) both paused}
@keyframes tpop{0%{transform:scale(.55);opacity:0}15%{opacity:1}100%{transform:scale(1);opacity:1}}
.bob{transform-box:fill-box;transform-origin:50% 100%;animation:bob 1.9s ease-in-out infinite paused}
@keyframes bob{0%,100%{transform:scale(1,1)}50%{transform:scale(.985,1.04)}}"""
def frame_svg(t,bi,spoken,age):
    PDc[0]=0
    (si,txt,title,art,kw)=BEATS[bi]; a,b=beat_w[bi]
    ws=txt.split()
    # progress
    frac=min(1,t/TOTAL); x0,x1=140,940
    px=x0+(x1-x0)*frac
    grid=''.join(f'<path d="M{i} 0V1920" />' for i in range(0,1081,36))+''.join(f'<path d="M0 {j}H1080" />' for j in range(0,1921,36))
    g=f'<rect width="1080" height="1920" fill="{BG}"/><g stroke="#b6d1ea" stroke-width="1.5" opacity=".7">{grid}</g>'
    # top
    g+=f'<circle cx="540" cy="232" r="46" fill="#dcebf8" stroke="{NAVY}" stroke-width="8"/><g transform="translate(540 238) scale(.14) translate(-300 -260)">{mascot(300,260,560,"happy")[0:0]}</g>'
    g+=mascot(540,238,66,'happy')
    g+=f'<path d="M{x0} 318H{x1}" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><path d="M{x0} 318H{px:.1f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><circle cx="{px:.1f}" cy="318" r="12" fill="{YEL}" stroke="{NAVY}" stroke-width="5"/>'
    # title
    tl=title.split('|'); mx=max(len(l) for l in tl); fs=min(124,int(930/(mx*0.60)))
    ty=536 if len(tl)<2 else (466 if len(tl)<3 else 436)
    sw=int(fs*0.22); tt=''
    for i,l in enumerate(tl):
        y=ty+i*int(fs*1.12)
        tt+=f'<text x="{540+int(fs*.045)}" y="{y+int(fs*.06)}" font-family="TieuDe" font-size="{fs}" fill="{NAVY}" stroke="{NAVY}" stroke-width="{sw}" stroke-linejoin="round" letter-spacing="3" text-anchor="middle">{esc(l)}</text>'
        tt+=f'<text x="540" y="{y}" font-family="TieuDe" font-size="{fs}" fill="{RED}" stroke="{NAVY}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke" letter-spacing="3" text-anchor="middle">{esc(l)}</text>'
    g+=f'<g class="tp" style="animation-delay:calc(0s - var(--age))">{tt}</g>'+art()
    # subtitle karaoke
    lines=wrap(ws); idx=0; sub=''
    y0=1560
    for li,l in enumerate(lines):
        sp=''
        for w in l:
            bold=any(w.strip('.,?!:;').lower()==x.strip('.,?!:;').lower() for x in kw)
            col=GREY if idx>=spoken else (RED if (bold or idx>=spoken-2) else NAVY)
            sp+=f'<tspan fill="{col}">{esc(w)} </tspan>'; idx+=1
        sub+=f'<text x="540" y="{y0+li*56}" font-family="PhuDe" font-weight="800" font-size="46" stroke="#dcebf8" stroke-width="7" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" xml:space="preserve">{sp}</text>'
    g+=sub
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" style="--age:{age:.3f}s;--t:{t:.3f}s"><style>{CSSA}</style>{g}</svg>'
def card_svg():
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#f9f3e6"/><circle cx="540" cy="820" r="150" fill="#c5ddf2" stroke="{NAVY}" stroke-width="10"/>{mascot(540,830,230,"happy")}<text x="540" y="1100" font-family="TheCuoi" font-size="96" fill="{RED}" stroke="{NAVY}" stroke-width="3" text-anchor="middle">Thở Cùng Event</text><text x="540" y="1170" font-family="PhuDe" font-weight="800" font-size="46" fill="{NAVY}" text-anchor="middle">@thocungevent</text></svg>'
# khung 30 fps thật
tbs={}; _g0=0
for j in range(len(BEATS)):
    if j>0 and BEATS[j][2]!=BEATS[j-1][2]: _g0=j
    tbs[j]=max(0,words[beat_w[_g0][0]][2])
os.makedirs(O+'fr',exist_ok=True)
NF=int(END_AUDIO*FPS)
for f in range(NF):
    t=f/FPS
    bi=0
    for j,(a_,b_) in enumerate(beat_w):
        if words[a_][2]<=t: bi=j
    a_,b_=beat_w[bi]
    spoken=sum(1 for i in range(a_,b_) if words[i][2]<=t)
    open(O+f'fr/f{f:04d}.svg','w').write(frame_svg(t,bi,spoken,max(0,t-tbs[bi])))
open(O+'card.svg','w').write(card_svg())
json.dump([w[2] for w in words],open(O+'wt.json','w'))
print(NF,'frames')

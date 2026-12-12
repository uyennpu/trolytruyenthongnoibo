import re, json, os, subprocess
O='/tmp/claude-0/s/524371935751/scratchpad/v2/'
NAVY='#262A40'; RED='#DE5434'; YEL='#F2B33D'; PINK='#f7c9d4'; PINKD='#f29bb0'; CUP='#bcd8f2'; BG='#c5ddf2'; GREY='#8f9bbd'
FPS=30
# ---------------- mascot ----------------
def mascot(cx,cy,w,expr='happy',extra=''):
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
<path d="M92 425 C18 330 88 222 160 212 C150 128 252 88 332 132 C362 62 505 72 532 152 C642 132 702 252 652 332 C702 402 672 502 602 532 C562 582 442 588 402 556 C332 592 202 582 160 536 C122 520 102 480 92 425Z" fill="{PINK}" stroke="{NAVY}" stroke-width="16" stroke-linejoin="round"/>
<rect x="8" y="285" width="82" height="128" rx="36" fill="{CUP}" stroke="{NAVY}" stroke-width="15"/><rect x="655" y="285" width="82" height="128" rx="36" fill="{CUP}" stroke="{NAVY}" stroke-width="15"/>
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
# ---------------- beats ----------------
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
M=lambda w=640,expr='happy',cy=1040,ex='':mascot(540,cy,w,expr,ex)
BEATS=[ # (sentence idx, text, title, art, keywords)
(0,"Không biết có bạn nào giống Mây không,","HỌC EVENT,|NHƯNG LẠI ĐI LÀM|TRUYỀN THÔNG NỘI BỘ",lambda:M(780,'think')+q(860,820,1,10),['giống','Mây']),
(0,"học một ngành mình rất yêu thích","NGÀNH MÌNH|YÊU THÍCH",lambda:M(780,'happy')+heart(860,820,1.1)+heart(230,880,.8,'#f6a1b6'),['yêu','thích']),
(0,"nhưng đến khi ra trường lại loay hoay không biết nên bắt đầu từ đâu?","RA TRƯỜNG:|LOAY HOAY",lambda:M(780,'worry')+q(880,800,1,12)+q(190,840,.8,-10),['loay','hoay']),
(1,"Mây học tổ chức sự kiện","HỌC TỔ CHỨC|SỰ KIỆN",lambda:M(480,'happy',1110)+stage(300,640,.8),['tổ','chức','sự','kiện']),
(1,"và rất thích cảm giác được tạo ra những chương trình, mang đến những trải nghiệm cho mọi người.","TẠO TRẢI NGHIỆM|CHO MỌI NGƯỜI",lambda:M(780,'happy')+star(200,800,40)+star(880,780,34,'#f9a8bd')+star(900,1280,28)+star(170,1290,30,'#f9a8bd'),['trải','nghiệm']),
(2,"Mây biết mình thích Event,","MÊ EVENT",lambda:M(780,'happy')+heart(860,820,1.2)+star(210,820,34),['thích','Event,']),
(2,"nhưng hành trình tìm hướng đi phù hợp","ĐI TÌM|HƯỚNG ĐI",lambda:M(460,'think',1130)+sign(540,676).replace('translate(540 676)','translate(540 676) scale(.85)')+q(850,980,.9,10),['hướng','đi']),
(2,"lại đưa Mây đến với một lĩnh vực khá thú vị: Truyền thông nội bộ.","TRUYỀN THÔNG|NỘI BỘ",lambda:M(520,'happy',1120)+meg(150,700,1.3)+cal(780,690,1.1),['Truyền','thông','nội','bộ.']),
(3,"Và rồi Mây nhận ra, đây là công việc kết hợp được cả hai điều mình yêu thích:","KẾT HỢP|CẢ HAI ĐIỀU",lambda:M(520,'wow',1130)+meg(120,700,1.3)+stage(560,650,.85),['cả','hai']),
(3,"truyền thông và tổ chức sự kiện.","TRUYỀN THÔNG|+ SỰ KIỆN",lambda:M(420,'happy',1200)+meg(130,690,1.5)+T(540,800,'+',120,RED,extra=f'stroke="{NAVY}" stroke-width="8" paint-order="stroke"')+stage(590,650,.9)+heart(540,1000,.9),['truyền','thông','sự','kiện.']),
(4,"Thật ra, khi còn đi học, Mây cũng chưa từng nghe nhiều về ngành này.","ĐI HỌC: CHƯA|NGHE NHIỀU",lambda:M(500,'think',1130)+book(180,700,1.5)+q(840,820,1,10),['chưa','từng','nghe']),
(4,"Vậy Truyền thông nội bộ là gì","TRUYỀN THÔNG|NỘI BỘ LÀ GÌ?",lambda:M(580,'think')+q(860,820,1.3,10)+q(210,860,.9,-12),['Truyền','thông','nội','bộ']),
(4,"và khác gì với làm Event ở Agency?","KHÁC GÌ EVENT|Ở AGENCY?",lambda:M(440,'wow',1200)+f'<g transform="rotate(-5 300 800)"><rect x="110" y="670" width="360" height="220" rx="28" fill="{YEL}" {S}/>'+T(290,770,'TRUYỀN THÔNG',40)+T(290,820,'NỘI BỘ',44)+'</g>'+f'<g transform="rotate(5 780 800)"><rect x="600" y="670" width="360" height="220" rx="28" fill="#c8b8f2" {S}/>'+T(780,790,'EVENT',54)+T(780,840,'Ở AGENCY',38)+'</g>'+T(540,800,'VS',48,RED,extra=f'stroke="{NAVY}" stroke-width="6" paint-order="stroke"'),['Agency?']),
(5,"Ở Agency, bạn thường chạy nhiều dự án cho nhiều khách hàng.","AGENCY: NHIỀU|DỰ ÁN, NHIỀU KHÁCH",lambda:M(420,'wow',1130)+folder(70,690,YEL,'Khách A',.9)+folder(660,690,'#c8b8f2','Khách B',.9)+folder(70,1280,'#f9cfd9','Khách C',.9)+folder(660,1280,'#9fd3f5','Khách D',.9),['nhiều','dự','án','khách','hàng.']),
(6,"Còn với Truyền thông nội bộ, bạn đồng hành cùng một doanh nghiệp,","ĐỒNG HÀNH CÙNG|1 DOANH NGHIỆP",lambda:M(470,'happy',1150)+building(130,700,1.5)+heart(860,820,1.1),['đồng','hành','một','doanh','nghiệp,']),
(6,"vừa tổ chức sự kiện, vừa làm nội dung, xây dựng văn hóa và kết nối nhân viên.","SỰ KIỆN · NỘI DUNG|VĂN HÓA · KẾT NỐI",lambda:M(430,'happy',1230)+stage(70,640,.5)+f'<g>{meg(420,690,.85)}</g>'+heart(800,720,.9)+star(930,860,36)+T(180,930,'Sự kiện',34)+T(520,930,'Nội dung',34)+T(830,930,'Văn hóa · Kết nối',30),['sự','kiện,','nội','dung,','văn','hóa','kết','nối']),
(7,"Với Mây, Event vẫn luôn ở đó,","EVENT|VẪN Ở ĐÓ",lambda:M(780,'happy')+heart(870,820,1.2)+star(200,840,36),['Event','luôn']),
(7,"chỉ là Mây đang trải nghiệm nó theo một cách khác.","MỘT CÁCH KHÁC",lambda:M(780,'happy')+star(210,820,40)+star(880,800,34,'#f9a8bd')+star(840,1290,26)+star(220,1280,30,'#f9a8bd'),['cách','khác.']),
(8,"Bạn có muốn biết thêm về Truyền thông nội bộ không?","MUỐN BIẾT|THÊM KHÔNG?",lambda:M(780,'think')+q(860,820,1.2,10),['biết','thêm']),
(8,"Mây sẽ kể tiếp trong những video sau nhé!","MÂY KỂ TIẾP|NHÉ!",lambda:M(780,'happy')+heart(860,820,1.1)+star(210,830,34),['kể','tiếp']),
(9,"Mình là Mây, và mình thở cùng Event!","THỞ CÙNG|EVENT",lambda:M(780,'happy')+heart(880,800,1.4)+star(190,850,36),['thở','cùng','Event!']),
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
Pz=[(s,e) for s,e in P if e-s>=0.2 and s>START and e<END]
def act_before(x):  # active (non-pause) time before x
    a=x-START
    for s,e in Pz:
        if e<=x: a-=e-s
        elif s<x: a-=x-s
    return a
Atot=act_before(END)
punct=[i for i,(si,w) in enumerate(allw[:-1]) if re.search(r'[,.?!:;]$',w)]   # boundary after word i
anch=[]  # (word_index_boundary, pause)
last=-1
for (s,e) in Pz:
    pred=act_before(s)/Atot*N   # words spoken before pause
    cand=min(punct,key=lambda i:abs(i+1-pred))
    if abs(cand+1-pred)<=5 and cand>last: anch.append((cand,(s,e))); last=cand
# build segments of words between anchors
tm=[0]*N
bounds=[(-1,START,START)]+[(i,s,e) for i,(s,e) in anch]
segs=[]
for k in range(len(bounds)):
    wi0=bounds[k][0]+1; t0=bounds[k][2]
    if k+1<len(bounds): wi1=bounds[k+1][0]; t1=bounds[k+1][1]
    else: wi1=N-1; t1=END
    segs.append((wi0,wi1,t0,t1))
for (w0,w1,t0,t1) in segs:
    n=w1-w0+1
    for j in range(n): tm[w0+j]=t0+(t1-t0)*j/n

import numpy as np, wave
from scipy.signal import find_peaks, butter, sosfiltfilt
from scipy.ndimage import gaussian_filter1d
_w=wave.open(O+'../vid/giong.wav'); _sr=_w.getframerate(); _x=np.frombuffer(_w.readframes(_w.getnframes()),dtype=np.int16).astype(float)/32768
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
LEAD=0.06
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
END_AUDIO=56.7; CARD=1.3; TOTAL=END_AUDIO+CARD
# frames: every word start + beat start
def wrap(ws,maxc=40):
    lines=[[]]; n=0
    for w in ws:
        if lines[-1] and n+len(w)+1>maxc: lines.append([]); n=0
        lines[-1].append(w); n+=len(w)+1
    return lines
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def frame_svg(t,bi,k):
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
    ty=466 if len(tl)<3 else 436
    sw=int(fs*0.22); tt=''
    for i,l in enumerate(tl):
        y=ty+i*int(fs*1.12)
        tt+=f'<text x="{540+int(fs*.045)}" y="{y+int(fs*.06)}" font-family="TieuDe" font-size="{fs}" fill="{NAVY}" stroke="{NAVY}" stroke-width="{sw}" stroke-linejoin="round" letter-spacing="3" text-anchor="middle">{esc(l)}</text>'
        tt+=f'<text x="540" y="{y}" font-family="TieuDe" font-size="{fs}" fill="{RED}" stroke="{NAVY}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke" letter-spacing="3" text-anchor="middle">{esc(l)}</text>'
    g+=tt+art()
    # subtitle karaoke
    spoken=k-a+1 if k>=a else 0
    lines=wrap(ws); idx=0; sub=''
    y0=1560
    for li,l in enumerate(lines):
        sp=''
        for w in l:
            bold=any(w.strip('.,?!:;').lower()==x.strip('.,?!:;').lower() for x in kw)
            col=RED if bold else (NAVY if idx<spoken else GREY)
            sp+=f'<tspan fill="{col}">{esc(w)} </tspan>'; idx+=1
        sub+=f'<text x="540" y="{y0+li*56}" font-family="PhuDe" font-weight="800" font-size="46" stroke="#dcebf8" stroke-width="7" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" xml:space="preserve">{sp}</text>'
    g+=sub
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{g}</svg>'
def card_svg():
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#f9f3e6"/><circle cx="540" cy="820" r="150" fill="#c5ddf2" stroke="{NAVY}" stroke-width="10"/>{mascot(540,830,230,"happy")}<text x="540" y="1100" font-family="TheCuoi" font-size="96" fill="{RED}" stroke="{NAVY}" stroke-width="3" text-anchor="middle">Thở Cùng Event</text><text x="540" y="1170" font-family="PhuDe" font-weight="800" font-size="46" fill="{NAVY}" text-anchor="middle">@thocungevent</text></svg>'
# build frame list
fr=[]  # (t_start, svg)
for bi,(a,b) in enumerate(beat_w):
    for k in range(a,b):
        fr.append((words[k][2],bi,k))
# first frame at t=0 (before first word): show beat0 with 0 spoken
fr[0]=(0.0,0,0) if fr[0][2]>0 else fr[0]
out=[]
for i,(t,bi,k) in enumerate(fr):
    out.append((t,frame_svg(t,bi,k)))
os.makedirs(O+'fr',exist_ok=True)
lst=open(O+'list.txt','w')
for i,(t,svg) in enumerate(out):
    open(O+f'fr/f{i:03d}.svg','w').write(svg)
    nxt=out[i+1][0] if i+1<len(out) else END_AUDIO
    lst.write(f"file 'fr/f{i:03d}.png'\nduration {max(.04,nxt-t):.3f}\n")
open(O+'card.svg','w').write(card_svg())
lst.write(f"file 'card.png'\nduration {CARD}\nfile 'card.png'\n")
print(len(out),'frames')
json.dump([w[2] for w in words],open(O+'wt.json','w'))

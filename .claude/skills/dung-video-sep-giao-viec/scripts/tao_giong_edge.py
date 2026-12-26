#!/usr/bin/env python3
"""Tạo giọng Mây (Hoài My) và sếp bằng dịch vụ đọc giọng của Microsoft (edge-tts), từng câu một.
Dùng: python3 tao_giong_edge.py kich_ban.json <thư_mục_ra>
kich_ban.json: [{"who":"may"|"sep","text":"..."}, ...]  (chữ đúng như phụ đề, mình tự đổi YEP -> tất niên khi đọc)
Ra: 01_may.mp3, 02_sep.mp3, ... và gio.json (độ dài từng câu, giây) để canh phụ đề và cử động đúng 100%.
Cần: pip install edge-tts; mạng cho phép speech.platform.bing.com. Trong phiên cloud phải trỏ CA vào /root/.ccr/ca-bundle.crt (không tắt kiểm tra TLS).
Giọng sếp ở đây là Nam Minh (chỉ gần với giọng Long: cao độ trung bình 151 Hz so với ~144 Hz); giọng Long thật phải tạo trên speechgen.io.
"""
import asyncio, json, os, re, subprocess, sys
try:
    import certifi; certifi.where=lambda:'/root/.ccr/ca-bundle.crt' if os.path.exists('/root/.ccr/ca-bundle.crt') else __import__('certifi').where()
except Exception: pass
import edge_tts
VOICE={'may':'vi-VN-HoaiMyNeural','sep':'vi-VN-NamMinhNeural'}
RATE={'may':'+0%','sep':'-3%'}
def doc(t): return re.sub(r'\bYEP\b','tất niên',t)
async def main(src,out):
    os.makedirs(out,exist_ok=True); L=json.load(open(src)); gio=[]
    for i,c in enumerate(L,1):
        f=f"{out}/{i:02d}_{c['who']}.mp3"
        await edge_tts.Communicate(doc(c['text']),VOICE[c['who']],rate=RATE[c['who']],proxy=os.environ.get('HTTPS_PROXY')).save(f)
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',f]).decode())
        gio.append({'file':os.path.basename(f),'who':c['who'],'text':c['text'],'dur':round(d,3)})
    json.dump(gio,open(out+'/gio.json','w'),ensure_ascii=False,indent=1); print(len(gio),'câu, tổng',round(sum(g['dur'] for g in gio),1),'giây')
asyncio.run(main(sys.argv[1],sys.argv[2]))

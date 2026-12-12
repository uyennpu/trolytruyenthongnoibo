#!/usr/bin/env python3
"""Tạo fonts.css (nhúng base64) cho 3 phông của kênh. Dùng: python3 tao_font_css.py <thư_mục_ra>
Cần: npm i @fontsource/baloo-2 @fontsource/nunito @fontsource/itim  (chạy trong thư mục làm việc)"""
import os,sys,base64
F=os.path.join(os.getcwd(),'node_modules/@fontsource/')
R={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD',
'latin-ext':'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF',
'vietnamese':'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'}
css=''
for fam,name,w in (('baloo-2','TieuDe',800),('nunito','PhuDe',800),('itim','TheCuoi',400)):
    for sub,ur in R.items():
        f=f'{F}{fam}/files/{fam}-{sub}-{w}-normal.woff2'
        if os.path.exists(f):
            css+=f"@font-face{{font-family:'{name}';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f,'rb').read()).decode()}) format('woff2');unicode-range:{ur}}}\n"
out=sys.argv[1] if len(sys.argv)>1 else '.'
os.makedirs(out,exist_ok=True); open(os.path.join(out,'fonts.css'),'w').write(css); print('fonts.css',len(css)//1024,'KB')

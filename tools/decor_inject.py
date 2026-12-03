#!/usr/bin/env python3
"""Вставляет сеты из tools/decor_meta.json (после decor_img.py) в www/index.html:
 JS-данные (BGS/FRS/SKS/SKX/MSS/BFS/SETS) перед `const PCAT=` и CSS рамок описания в конце главного <style>.
Можно запускать повторно: старые блоки между маркерами заменяются.  Запуск из корня: python3 tools/decor_inject.py [id ...]
Без аргументов берутся ВСЕ сеты из decor_meta.json. Особые сеты (only=1, нельзя купить по частям): arg, por."""
import json,sys,os
import numpy as np
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta=json.load(open(R+'/tools/decor_meta.json'))
exec(open(R+'/tools/decor_img.py').read().split("def alpha_cut")[0].split("R=os.path")[0].replace('import sys,os,json',''),{}) if False else None
ORDER=[k for k in ['arg','por','graf','city','moon','toxic','astro','vamp','sweet','frost','lib','glitch','royal','deep','elf','arcade','mist'] if k in meta]
if len(sys.argv)>1: ORDER=[k for k in ORDER if k in sys.argv[1:]]
ONLY={'arg','por'}
PRICE={'bg':14,'frame':12,'skin':12,'msg':6,'bf':8}; SETP=40; SETP_ONLY=70
PRICE_ONLY={'bg':20,'frame':18,'skin':18,'msg':10,'bf':14}  # особые сеты: части скрыты, сумма должна быть больше цены сета
SKC={'arg':('#e8f3ff','#4aa3ff'),'por':('#ffd0d0','#d4202a')}
def lum(path,box=None):
    im=Image.open(path).convert('RGBA'); a=np.array(im).astype(float)
    if box: a=a[box[1]:box[3],box[0]:box[2]]
    w=a[:,:,3]>200
    if w.sum()==0: return .2
    rgb=a[:,:,:3][w]; return float((.299*rgb[:,0]+.587*rgb[:,1]+.114*rgb[:,2]).mean()/255)
def cen(path,fx0,fx1):
    im=Image.open(path).convert('RGBA'); a=np.array(im).astype(float); h,w=a.shape[:2]
    a=a[int(h*.3):int(h*.7),int(w*fx0):int(w*fx1)]; m=a[:,:,3]>200
    if m.sum()==0: return '#101018'
    c=a[:,:,:3][m].mean(axis=0)*.8; return '#%02x%02x%02x'%tuple(int(v) for v in c)
def js(sid):
    m=meta[sid]; h=1 if sid in ONLY else 0; n=m['name']; q=lambda s:s.replace("'","\\'")
    r=m['ring']; hx0,hy0,hx1,hy1=r['hole']; W,H=r['w'],r['h']
    D=max(hy1-hy0,.9*(hx1-hx0))*1.12; cx=(hx0+hx1)/2; cy=(hy0+hy1)/2
    ol=max(0,(cx-D/2)/D); ot=max(0,(cy-D/2)/D); orr=max(0,(W-cx-D/2)/D); ob=max(0,(H-cy-D/2)/D)
    ring="['decor/%s_ring.webp',%.3f,%.3f,%.3f,%.3f]"%(sid,ol,ot,orr,ob)
    b=m['bar']; bl=lum(f'{R}/www/decor/{sid}_bar.webp',(int(b['w']*.25),int(b['h']*.25),int(b['w']*.75),int(b['h']*.75)))
    tc='#ffffff' if bl<.55 else '#2b1030'
    bw,bh=b['w'],b['h']; sv=round(bh*.5); sh=round(min(bw*.2,60))
    ca=cen(f'{R}/www/decor/{sid}_bar.webp',.25,.5); cb2=cen(f'{R}/www/decor/{sid}_bar.webp',.5,.8)
    msg=(f"background:linear-gradient(90deg,{ca},{cb2});border:0 solid transparent;border-image:url(decor/{sid}_bar.webp) {sv} {sh}/16px {round(16*sh/sv*1.2)}px/0 stretch;"
         f"box-shadow:none;backdrop-filter:none;border-radius:12px;padding:9px 28px 9px 46px;color:{tc}")
    c1,c2=SKC.get(sid,('#ffd166','#ff5e00'))
    s=[f"BGS['s_{sid}']=['{q(n)}',{(PRICE_ONLY if h else PRICE)['bg']},'linear-gradient(rgba(6,6,14,.22),rgba(6,6,14,.58)),url(decor/{sid}_bg.webp) center/cover no-repeat',0,{h}]",
       f"FRS['s_{sid}']=['{q(n)}',{(PRICE_ONLY if h else PRICE)['frame']},0,0,{h},0,0,0,{ring}]",
       f"SKS['s_{sid}']=['{q(n)}',{(PRICE_ONLY if h else PRICE)['skin']},'{c1}','{c2}',{h}]",
       f"SKX['s_{sid}']={{sh:'img',img:'decor/{sid}_char.webp'}}",
       f"MSS['s_{sid}']=['{q(n)}',{(PRICE_ONLY if h else PRICE)['msg']},'{msg}',{h}]",
       f"BFS['s_{sid}']=['{q(n)}',{(PRICE_ONLY if h else PRICE)['bf']},{h}]",
       f"NEWS['{sid}']=['{q(n)}',{SETP_ONLY if h else SETP},'{q(m['desc'])}']"]
    return ';'.join(s)+';'
def css(sid):
    m=meta[sid]; f=m['bf']; w,h=f['w'],f['h']; l=lum(f'{R}/www/decor/{sid}_bf.webp',(int(w*.3),int(h*.3),int(w*.7),int(h*.7)))
    tb=round(h*.40); lr=round(h*.55); tbw=22; lrw=round(22*lr/tb)
    return (f".bf.bf-s_{sid}{{border:0 solid transparent;border-radius:0;background:none;box-shadow:none;"
            f"border-image:url(decor/{sid}_bf.webp) {tb} {lr} fill/{tbw}px {lrw}px/0 stretch;padding:{tbw+2}px {lrw+6}px;color:{'#fff' if l<.55 else '#2b1030'}}}")
p=R+'/www/index.html'; t=open(p,encoding='utf8').read()
A='/*IMGD-START*/';B='/*IMGD-END*/'
block=A+"\nconst NEWS={};"+''.join(js(k) for k in ORDER)+"{const o={...SETS};for(const k in o)delete SETS[k];for(const k in NEWS)SETS[k]=NEWS[k];for(const k in o)SETS[k]=o[k]}\n"+B+"\n"
if A in t:
    i=t.index(A);j=t.index(B)+len(B)+1; t=t[:i]+block+t[j:]
else:
    i=t.index('const PCAT='); t=t[:i]+block+t[i:]
CA='/*IMGD-CSS-START*/';CB='/*IMGD-CSS-END*/'
STATIC='.cre.cri.off image{filter:grayscale(1) brightness(.7)}\n.shv:has(.av){overflow:visible}\n'
cb=CA+'\n'+STATIC+'\n'.join(css(k) for k in ORDER)+'\n'+CB+'\n'
if CA in t:
    i=t.index(CA);j=t.index(CB)+len(CB)+1; t=t[:i]+cb+t[j:]
else:
    i=t.index('.bf.bf-s_cyber'); j=t.index('</style>',i); t=t[:j]+cb+t[j:]
open(p,'w',encoding='utf8').write(t)
print('ok',ORDER)

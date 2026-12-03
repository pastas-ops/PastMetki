#!/usr/bin/env python3
"""Вставляет векторные сеты (tools/decor_vec.json после decor_gen.py) в www/index.html: JS-данные между /*IMGD-START*/../*IMGD-END*/ (перед `const PCAT=`)
и CSS рамок описания между /*IMGD-CSS-START*/../*IMGD-CSS-END*/. Повторный запуск заменяет блоки. Из корня: python3 tools/decor_inject.py"""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta=json.load(open(R+'/tools/decor_vec.json'))
PRICE={'bg':8,'frame':7,'skin':7,'msg':4,'bf':5}; SETP=25   # умеренные цены (по просьбе пользователя), набор дешевле суммы частей
q=lambda s:s.replace("\\","\\\\").replace("'","\\'")
def js(sid,m):
    n=m['name'];h=1 if m['only'] else 0
    return ';'.join([
     f"BGS['s_{sid}']=['{q(n)}',{PRICE['bg']},'linear-gradient(rgba(0,0,0,.05),rgba(0,0,0,.4)),url(decor/{sid}_bg.svg) center/cover no-repeat',0,{h}]",
     f"FRS['s_{sid}']=['{q(n)}',{PRICE['frame']},0,0,{h},0,0,0,['decor/{sid}_ring.svg',.269,.269,.269,.269]]",
     f"SKS['s_{sid}']=['{q(n)}',{PRICE['skin']},'{m['c1']}','{m['c2']}',{h}]",
     f"SKX['s_{sid}']={{sh:'img',img:'decor/{sid}_char.svg'}}",
     f"MSS['s_{sid}']=['{q(n)}',{PRICE['msg']},'{q(m['msg'])}',{h}]",
     f"BFS['s_{sid}']=['{q(n)}',{PRICE['bf']},{h}]",
     f"NEWS['{sid}']=['{q(n)}',{SETP},'{q(m['desc'])}']"])+';'
p=R+'/www/index.html'; t=open(p,encoding='utf8').read()
A='/*IMGD-START*/';B='/*IMGD-END*/'
block=A+"\nconst NEWS={};"+''.join(js(k,v) for k,v in meta.items())+"{const o={...SETS};for(const k in o)delete SETS[k];for(const k in NEWS)SETS[k]=NEWS[k];for(const k in o)SETS[k]=o[k]}\n"+B+"\n"
i=t.index(A);j=t.index(B)+len(B)+1;t=t[:i]+block+t[j:]
CA='/*IMGD-CSS-START*/';CB='/*IMGD-CSS-END*/'
css='\n'.join(f".bf.bf-s_{k}{{{v['bf']}}}" for k,v in meta.items())
cb=CA+'\n.cre.cri.off image{filter:grayscale(1) brightness(.7)}\n.shv:has(.av){overflow:visible}\n'+css+'\n'+CB+'\n'
i=t.index(CA);j=t.index(CB)+len(CB)+1;t=t[:i]+cb+t[j:]
open(p,'w',encoding='utf8').write(t);print('ok',len(meta))

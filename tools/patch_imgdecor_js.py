#!/usr/bin/env python3
"""ОДНОРАЗОВЫЙ патч 1.1.4.1 (повторно НЕ запускать): код отрисовки для картиночных украшений (ring через border-image, скин-картинка 'img')."""
p='www/index.html'; t=open(p,encoding='utf8').read()
def rep(o,n,c=1):
    global t
    assert t.count(o)==c,(o[:60],t.count(o)); t=t.replace(o,n)
# 1) рамка-картинка
rep("const f=FRS[d&&d.frame];if(!f)return'';const w=Math.max(3",
    "const f=FRS[d&&d.frame];if(!f)return'';if(f[8]){const r=f[8],q=z||44,u=v=>(v*q).toFixed(1)+'px';return`border:0 solid transparent;box-sizing:border-box;border-image:url(${r[0]}) 50%/50%/${u(r[2])} ${u(r[3])} ${u(r[4])} ${u(r[1])} stretch;`}const w=Math.max(3")
# 2) skC отдаёт img
rep("sh:x.sh||'flame',lb:off?null:x.lb,o:off?null:x.o}}","sh:x.sh||'flame',lb:off?null:x.lb,o:off?null:x.o,img:x.img}}")
# 3) crSv: картинка-персонаж
rep("function crSv(h,skin,o){o=o||{};",
    "function crImg(h,c,o){const mode=o.mode||'idle',off=!!o.off,w=Math.round(h*48/56),n=String(o.n==null?0:o.n),pl=mode==='hold'?`<rect x=\"12\" y=\"34.5\" width=\"24\" height=\"13.5\" rx=\"3.6\" fill=\"${off?'#cfcfd6':'#fffbe8'}\" stroke=\"${c.c2}\" stroke-width=\"1.4\"/><text x=\"24\" y=\"${n.length>3?44.6:n.length>2?44.9:45.4}\" text-anchor=\"middle\" font-size=\"${n.length>3?6.4:n.length>2?8:10.5}\" font-weight=\"800\" font-family=\"system-ui,sans-serif\" fill=\"#2a1a10\">${n}</text>`:'';return`<svg class=\"cre cri m-${mode}${off?' off':''}\" width=\"${w}\" height=\"${h}\" viewBox=\"0 0 48 56\" aria-hidden=\"true\"><image class=\"cr-b\" href=\"${c.img}\" x=\"0\" y=\"0\" width=\"48\" height=\"56\" preserveAspectRatio=\"xMidYMid meet\"/>${pl}</svg>`}\nfunction crSv(h,skin,o){o=o||{};{const _c=skC(skin,!!o.off);if(_c.sh==='img')return crImg(h,_c,o)}")
# 4) значок огонька рядом с ником
rep("flSv=(z,skin,off)=>{const c=skC(skin,off),id='cg'+(skin||'d')+(off?'o':''),y=",
    "flSv=(z,skin,off)=>{const c=skC(skin,off);if(c.sh==='img')return`<svg width=\"${z}\" height=\"${z}\" viewBox=\"0 0 40 40\" aria-hidden=\"true\"><image href=\"${c.img}\" x=\"1\" y=\"1\" width=\"38\" height=\"38\" preserveAspectRatio=\"xMidYMid meet\"${off?' style=\"filter:grayscale(1) brightness(.7)\"':''}/></svg>`;const id='cg'+(skin||'d')+(off?'o':''),y=")
open(p,'w',encoding='utf8').write(t); print('patched')

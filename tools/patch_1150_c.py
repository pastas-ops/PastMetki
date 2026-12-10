# 1.1.5.0, часть C: анимации огонька (присед перед прыжком, вставание в 3 фазы, пыль, тень, моргание)
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:100]); s=s.replace(old,new)

# присед перед прыжком
rep("if(r<.38){S.vy=-560;S.vx=(Math.random()-.5)*140;S.w=0;S.bn=0;S.hop=3+Math.random()*4;plSet(S,'fly')}",
    "if(r<.38){S.jv=-560-Math.random()*120;S.jx=(Math.random()-.5)*160;S.hop=3+Math.random()*4;S.dur=.22;plSet(S,'crch')}")
rep("   else if(st==='land'){S.y=rest;S.a=0;S.x+=S.vx*dt;S.vx*=Math.exp(-6*dt);if(S.t>.32)plSet(S,'stand')}",
    "   else if(st==='land'){S.y=rest;S.a=0;S.x+=S.vx*dt;S.vx*=Math.exp(-6*dt);if(S.t>.32)plSet(S,'stand')}\n   else if(st==='crch'){S.y+=((rest+5)-S.y)*Math.min(1,dt*30);S.a=0;if(S.t>=S.dur){plDust(box,S.x,gy,3);S.vy=S.jv;S.vx=S.jx;S.w=0;S.bn=0;plSet(S,'fly')}}")
# вставание: толчок руками -> присел -> пружинит
old_up="else if(st==='up'){const p=Math.min(1,S.t/.95),e=1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2);S.a=S.a0*(1-e);S.y=gy-PLL+(rest-(gy-PLL))*Math.min(1,e);\n    if(p>=1){S.a=0;S.y=rest;plSet(S,'stand');S.hop=2+Math.random()*3}}"
new_up="else if(st==='up'){const t=S.t;/* 1) толчок руками, переворачивается; 2) присел; 3) пружинит вверх и встал */\n    if(t<.62){const p=t/.62,e=1+2.2*Math.pow(p-1,3)+1.2*Math.pow(p-1,2);S.a=S.a0*(1-e);S.y=gy-PLL+((rest+5)-(gy-PLL))*Math.min(1,e)}\n    else if(t<.86){S.a*=Math.pow(.02,dt);S.y+=((rest+7)-S.y)*Math.min(1,dt*18)}\n    else if(t<1.18){const p=(t-.86)/.32;S.a=0;S.y=rest+7*(1-p)-20*Math.sin(Math.PI*Math.min(1,p))}\n    else{S.a=0;S.y=rest;plDust(box,S.x,gy,4);plSet(S,'land');S.hop=2+Math.random()*3}}"
rep(old_up,new_up)
rep("S.st==='up'&&S.t<.5?'p-push':","S.st==='up'?(S.t<.6?'p-push':S.t<.86?'p-crch':'p-str'):S.st==='crch'?'p-crch':S.st==='fly'&&S.t<.28&&S.vy<-300?'p-fly p-str':")
# убрать дублирующий 'p-fly' ветку: pose строится цепочкой, p-fly стоит раньше. Поставим наш вариант перед ней
rep("const pose=S.st==='held'?'p-held':S.st==='fly'?'p-fly':","const pose=S.st==='held'?'p-held':S.st==='fly'?(S.t<.28&&S.vy<-300?'p-fly p-str':'p-fly'):")
rep("S.st==='crch'?'p-crch':S.st==='fly'&&S.t<.28&&S.vy<-300?'p-fly p-str':","S.st==='crch'?'p-crch':")

# пыль при приземлении
rep("if(Ld){const im=S.vy;S.y=Ld.y-PLF;S.sf=Ld.s.k;","if(Ld){const im=S.vy;S.y=Ld.y-PLF;S.sf=Ld.s.k;if(im>300)plDust(box,S.x,Ld.y,im>800?8:4);")

# тень + пыль: элементы и помощники
rep("box.innerHTML='<div class=\"plc\">'+plSv(box.dataset.sk,box.dataset.off==='1','')+'</div>';c=box._c=box.firstChild;box._sig=sig}",
    "box.innerHTML='<div class=\"plc\">'+plSv(box.dataset.sk,box.dataset.off==='1','')+'</div><div class=\"pls\"></div>';c=box._c=box.firstChild;box._sh=box.lastChild;box._sig=sig}")
rep("c.style.transform='translate('+(S.x-27.5).toFixed(1)+'px,'+(S.y-29).toFixed(1)+'px) rotate('+S.a.toFixed(3)+'rad)'}",
"c.style.transform='translate('+(S.x-27.5).toFixed(1)+'px,'+(S.y-29).toFixed(1)+'px) rotate('+S.a.toFixed(3)+'rad)';\n const sh=box._sh;if(sh){const onG=S.st==='stand'||S.st==='land'||S.st==='lie'||S.st==='up'||S.st==='crch'||S.st==='fly';if(!onG){if(sh._o!==0){sh.style.opacity=0;sh._o=0}}else{const feet=S.y+PLF,gr=S.st==='fly'?plGround(w,S.x,feet):(S.sf==='floor'?w.floor:(()=>{const g2=plSurf(w,S.sf,S.x);return g2?plGy(g2,S.x):w.floor})()),h=Math.max(0,gr-feet),sc=Math.max(.35,1-h/300),op=(.42*sc).toFixed(2);sh.style.transform='translate('+(S.x-20).toFixed(1)+'px,'+(gr-4).toFixed(1)+'px) scale('+sc.toFixed(2)+',1)';sh.style.opacity=op;sh._o=op}}}\nfunction plGround(w,x,feet){let b=w.floor;for(const q of w.pl){if(x<q.x1||x>q.x2)continue;const y=plGy(q,x);if(y>=feet-4&&y<b)b=y}return b}\nfunction plDust(box,x,y,n){try{const f=document.createDocumentFragment();for(let i=0;i<n;i++){const d=document.createElement('i');d.className='pld';const dir=i%2?1:-1,dx=dir*(6+Math.random()*16+i*3);d.style.cssText='left:'+(x+dir*4).toFixed(0)+'px;top:'+(y-5).toFixed(0)+'px;--dx:'+dx.toFixed(0)+'px;--sz:'+(4+Math.random()*4).toFixed(1)+'px';f.appendChild(d);setTimeout(()=>d.remove(),650)}box.appendChild(f)}catch(e){}}")
# CSS
rep("/*IMGD-CSS-END*/","""/* 1.1.5.0: анимации огонька */
.plc{z-index:1}
.pls{position:absolute;left:0;top:0;width:40px;height:7px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0));pointer-events:none;opacity:0;z-index:0}
.pld{position:absolute;width:var(--sz,6px);height:var(--sz,6px);margin:-3px 0 0 -3px;border-radius:50%;background:rgba(255,255,255,.5);pointer-events:none;z-index:0;animation:pld .6s cubic-bezier(.2,.7,.3,1) forwards}
@keyframes pld{0%{transform:translate(0,0) scale(.4);opacity:.75}100%{transform:translate(var(--dx,0),-9px) scale(1.6);opacity:0}}
svg.pl{transform-origin:50% 92%;transition:transform .14s cubic-bezier(.3,1.4,.5,1)}
.p-crch svg.pl{transform:scale(1.16,.76)}
.p-str svg.pl{transform:scale(.86,1.18)}
.p-push svg.pl{transform:scale(1.04,.96)}
@keyframes plbl{0%,90%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
.p-stand .pl-fn,.p-run .pl-fn,.p-land .pl-fn,.p-bal .pl-fn,.p-talk .pl-fn{transform-origin:24px 25px;animation:plbl 4.8s infinite}
.p-run .pl-fn{animation-delay:-1.7s}.p-talk .pl-fn{animation-delay:-3.1s}
.p-crch .pl-b{animation:none}
/*IMGD-CSS-END*/""")
open(P,'w',encoding='utf8').write(s)
print('ok C')

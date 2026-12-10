# 1.1.5.2: огонёк на одной вкладке и перебегает, максимум анимаций, костёр вместо общего пламени, тап по огоньку
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:110]); s=s.replace(old,new)

# ---------- 1. баг: огонёк висел на новой вкладке до прихода; теперь он только там, где PRS.loc, и перебегает со стороны старой вкладки
rep(" if(PRS.loc!==v){const now=performance.now();"," if(PRS.loc!==v){if(g&&v!==4){g.remove();g=null}const now=performance.now();")
rep("PRS.loc=v;PRS.due=0;const bx=v===4?","const fr=PRS.loc;PRS.loc=v;PRS.due=0;const bx=v===4?")
rep("if(v===4){if(!bx)return;plgSpawn(bx,'me',v)}else{if(!g)g=plgMk(v);plgSpawn(g,'g'+v,v)}return}","if(v===4){if(!bx)return;plgSpawn(bx,'me',v,fr)}else{if(!g)g=plgMk(v);plgSpawn(g,'g'+v,v,fr)}return}")
rep("function plgSpawn(g,key,v){","function plgSpawn(g,key,v,from){")
rep("w=plWorld(g),pc=DESK(),L=w.L,R=w.R,\n  mode=(()=>{const r=Math.random();if(key==='me')","w=plWorld(g),pc=DESK(),L=w.L,R=w.R,fromN=typeof from==='number'&&from!==v,\n  mode=(()=>{const r=Math.random();if(fromN&&r<.8)return'run';if(key==='me')")
rep("if(mode==='run'){const dir=Math.random()<.5?1:-1;","if(mode==='run'){const dir=fromN?(from<v?1:-1):(Math.random()<.5?1:-1);")
rep("else if(mode==='pop'){S.x=L+30+Math.random()*(R-L-60);","else if(mode==='pop'){plSpark(g,L+30+Math.random()*(R-L-60),w.floor-4,12,true);S.x=L+30+Math.random()*(R-L-60);")

# ---------- 2. рисунок: лицо в двух слоях (внешний двигается за курсором, внутренний моргает)
rep("+`<g class=\"pl-fn\">${crFace(c.sh,off)}</g>`","+`<g class=\"pl-fo\"><g class=\"pl-fn\">${crFace(c.sh,off)}</g></g>`")

# ---------- 3. плеер: живость
rep(" if(c.dataset.st!==S.st)c.dataset.st=S.st\n"," if(c.dataset.st!==S.st)c.dataset.st=S.st\n"+r"""/* 1.1.5.2: растяжение по скорости, взгляд за курсором и по сторонам, искры от пламени */
 {const sv=c.firstChild;if(sv&&sv.style){let tf='';if(S.st==='fly'){const q=1+Math.min(.24,Math.abs(S.vy)/2400);tf='scale('+(1/q).toFixed(3)+','+q.toFixed(3)+')'}if(sv._tf!==tf){sv.style.transform=tf;sv._tf=tf}}
  if(S.talkT>0)S.talkT-=dt;
  const fo=c.querySelector('.pl-fo');if(fo){S.fc=(S.fc||0)+1;if(!box._br||S.fc%25===0)box._br=box.getBoundingClientRect();let tx,ty;
   if(PLM.on&&box.dataset.mine==='1'&&performance.now()-PLM.t<4000){tx=Math.max(-2,Math.min(2,(PLM.x-box._br.left-S.x)/70));ty=Math.max(-1.2,Math.min(1.4,(PLM.y-box._br.top-S.y)/70))}
   else{S.lkT=(S.lkT||0)-dt;if(S.lkT<0){S.lkx=(Math.random()-.5)*3.4;S.lky=(Math.random()-.5)*1.6;S.lkT=1.2+Math.random()*3}tx=S.lkx||0;ty=S.lky||0}
   S.ex=(S.ex||0)+(tx-(S.ex||0))*Math.min(1,dt*9);S.ey=(S.ey||0)+(ty-(S.ey||0))*Math.min(1,dt*9);fo.style.transform='translate('+S.ex.toFixed(2)+'px,'+S.ey.toFixed(2)+'px)'}
  S.sp=(S.sp||0)-dt;if(S.sp<=0&&!off&&S.st!=='held'&&S.st!=='lie'){const mv=S.run>0||S.fl>0||S.st==='fly'||S.st==='dance';plSpark(box,S.x+(Math.random()-.5)*9,S.y-24,mv?2:1,false);S.sp=mv?.06:.5+Math.random()*.6}}
""")
# позы
rep("S.st==='fly'?(S.t<.28&&S.vy<-300?'p-fly p-str':'p-fly')","S.st==='fly'?(S.cheer?'p-fly p-cheer':S.t<.28&&S.vy<-300?'p-fly p-str':'p-fly')")
rep("S.st==='land'?'p-land':S.st==='stand'?(S.fl>0?'p-flee':S.run>0?'p-run':dm?'p-bal':'p-stand'):'p-stand'","S.st==='land'?'p-land':S.st==='dance'?'p-dance':S.st==='stand'?(S.fl>0?'p-flee':S.run>0?'p-run':dm?'p-bal':S.talkT>0?'p-talk':'p-stand'):'p-stand'")
# после приземления - танец; сам танец
rep("if(S.t>.32)plSet(S,'stand')}","if(S.t>.32){if(S.dn>0){S.dnT=S.dn;S.dn=0;plSet(S,'dance');plSpark(box,S.x,S.y-10,14,true)}else plSet(S,'stand')}}\n   else if(st==='dance'){const ph=S.t*13;S.a=Math.sin(ph)*.16;S.y=rest-Math.abs(Math.sin(ph))*7;S.x+=Math.sin(ph*.5)*20*dt;if(S.t>S.dnT){S.a=0;S.y=rest;plSet(S,'stand')}}")
# приземление: кольцо, снять ликование
rep("if(im>300)plDust(box,S.x,Ld.y,im>800?8:4);","if(im>300)plDust(box,S.x,Ld.y,im>800?8:4);S.cheer=0;if(im>600)plRing(box,S.x,Ld.y);")
# взрыв искр при взлёте в празднике
rep("plDust(box,S.x,gy,3);S.vy=S.jv;","plDust(box,S.x,gy,3);if(S.big){plSpark(box,S.x,S.y-10,18,true);S.big=0}S.vy=S.jv;")
# бездельные номера: помахать, потанцевать
rep("else S.hop=1.5+Math.random()*2.5}","else if(r<.84){S.talkT=1.7;S.hop=3+Math.random()*3}else if(r<.92){S.dnT=1.5;plSet(S,'dance');S.hop=5+Math.random()*4}else S.hop=1.5+Math.random()*2.5}")
# реакции: праздник
a=s.index("function plReact(S,k){");b=s.index("function plTip(")
s=s[:a]+"""function plReact(S,k){const pick=a=>a[Math.floor(Math.random()*a.length)];S.dir=Math.random()<.5?1:-1;S.dur=.22;S.jx=0;S.flip=0;
 if(k==='task'){S.say=pick(['Так держать!','Ещё один!','Ура!','+1 ✓','Класс!']);S.jv=-500}
 else if(k==='note'){S.say=pick(['Всё готово!','Сальто!','Красава!','Заметка закрыта!']);S.jv=-680;S.flip=1;S.cheer=1;S.dn=1.8;S.big=1}
 else{S.say='Серия растёт! 🔥';S.jv=-720;S.flip=1;S.cheer=1;S.dn=2.6;S.big=1;try{burst()}catch(e){}}
 S.sayT=2.6;plSet(S,'crch')}
function plTap(S){const u=me(),f=u?fireOf(u,true):{n:0};S.say=f.n?'Серия: '+f.n+' '+pl(f.n,'день','дня','дней')+' 🔥':'Серии пока нет';S.sayT=2.8;S.vy=-340;S.vx=0;S.w=(Math.random()-.5)*6}
function plSpark(box,x,y,n,big){if(!box||box.childElementCount>70)return;const f=document.createDocumentFragment(),cols=['#ffcf40','#ff9d2b','#ff6a1a','#fff3b0'];for(let i=0;i<n;i++){const d=document.createElement('i');d.className='plsp';const sz=big?3+Math.random()*3.5:2+Math.random()*2.2;d.style.cssText='left:'+x.toFixed(0)+'px;top:'+y.toFixed(0)+'px;--dx:'+((Math.random()-.5)*(big?110:28)).toFixed(0)+'px;--dy:'+(-(big?40+Math.random()*90:14+Math.random()*28)).toFixed(0)+'px;--sz:'+sz.toFixed(1)+'px;background:'+cols[i%4]+';animation-duration:'+((big?.8:.6)+Math.random()*.5).toFixed(2)+'s';f.appendChild(d);setTimeout(()=>d.remove(),1500)}box.appendChild(f)}
function plRing(box,x,y){if(!box)return;const d=document.createElement('i');d.className='plrg';d.style.cssText='left:'+x.toFixed(0)+'px;top:'+(y-2).toFixed(0)+'px';box.appendChild(d);setTimeout(()=>d.remove(),600)}
"""+s[b:]
# тап по огоньку на фоне: подпрыгивает и показывает серию
rep("pk:box.dataset.pk,S,id:e.pointerId,cx:e.clientX,cy:e.clientY,x0:S.x,y0:S.y,mv:0};","pk:box.dataset.pk,S,id:e.pointerId,cx:e.clientX,cy:e.clientY,x0:S.x,y0:S.y,mv:0,t0:performance.now()};")
rep("const S=cur.S,n=performance.now(),b=live();cur=null;","const S=cur.S,n=performance.now(),b=live(),tap=!cur.mv&&n-(cur.t0||n)<320&&cur.box.dataset.mine==='1';cur=null;")
rep("S.vx=vx;S.vy=vy;S.w=Math.max(-16,Math.min(16,vx/70));S.bn=0;S.hit=0;S.sf='floor';plSet(S,'fly')};","S.vx=vx;S.vy=vy;S.w=Math.max(-16,Math.min(16,vx/70));S.bn=0;S.hit=0;S.sf='floor';plSet(S,'fly');if(tap)plTap(S)};")

# ---------- 4. костёр (общая серия: каждый день от каждого по сообщению, как в TikTok)
rep("function chfHtml(F,ch){","""const bnfSv=(hot,n,h)=>{const logs='<path d="M7 35L33 30" stroke="#5a3318" stroke-width="5.2" stroke-linecap="round"/><path d="M7 30L33 35" stroke="#7a4a24" stroke-width="5.2" stroke-linecap="round"/><circle cx="33" cy="30" r="2.2" fill="#c98a52"/><circle cx="7" cy="30" r="2.2" fill="#d9a066"/>',
 fl=hot?'<g class="bf bf1"><path d="M20 2C26 11 32 16 30 25c-1 5-5 7-10 7s-9-2-10-7C8 16 14 11 20 2z" fill="#ff6a13"/></g><g class="bf bf2"><path d="M20 10c4 6 8 9 7 15-1 4-3 5-7 5s-6-1-7-5c-1-6 3-9 7-15z" fill="#ffb21f"/></g><g class="bf bf3"><path d="M20 18c2.5 3.5 4.5 5.5 4 9-.5 2.5-2 3.5-4 3.5s-3.5-1-4-3.5c-.5-3.5 1.5-5.5 4-9z" fill="#fff0a8"/></g>':n>0?'<g class="bf bf3"><path d="M20 21c2 3 4 5 3.4 8-.4 2-1.8 2.8-3.4 2.8s-3-.8-3.4-2.8c-.6-3 1.4-5 3.4-8z" fill="#ff7a2a" opacity=".9"/></g><path class="bfs" d="M21 16q-4-4 0-8t0-6" fill="none" stroke="#9aa" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>':'';
 return`<svg class="bnf" width="${Math.round(h*1.05)}" height="${h}" viewBox="0 0 40 40" aria-hidden="true">${fl}${logs}</svg>`};
const bfUpd=()=>{if(isG())return{};const c=CHS.find(c=>c.members.includes(ch));if(!c)return{};const t=today(),y=ADD(t,-1),b=c.bf||{},a=b.a||{},out={['bf.a.'+U.uid]:t};if(a[ch]===t&&b.d!==t){out['bf.n']=b.d===y?(b.n||0)+1:1;out['bf.d']=t}return out};
function chfHtml(F,ch){""")
rep("const sh=both?Math.min(fa.n,fb.n):0,mid=sh>0?`<span class=\"chm${talk?'':' off'}\" title=\"Общая серия: ${sh}\">${flSv(20,'',!talk)}<i>${sh}</i></span>`:'';",
    "const c0=CHS.find(c=>c.members&&c.members.includes(ch)),bf=(c0&&c0.bf)||{},t0=today(),bn=bf.d===t0||bf.d===ADD(t0,-1)?(bf.n||0):0,hot=bf.d===t0,\n  mid=both?`<span class=\"chm ${hot?'hot':bn?'warm':'cold'}\" data-a=\"bfs\" data-i=\"${bn}\" role=\"button\" title=\"Общий костёр\">${bnfSv(hot,bn,DESK()?40:34)}${bn?`<i>${bn}</i>`:''}</span>`:'';")
rep("one=(on,d,f,i)=>on?`<span class=\"chp\" data-i=\"${i}\">","one=(on,d,f,i)=>on?`<span class=\"chp\" data-ix=\"${i}\" data-a=\"fire\" data-i=\"${i===0?U.uid:ch}\" role=\"button\">")
rep("const i=+cp.dataset.i,st=S[i]","const i=+cp.dataset.ix,st=S[i]")
rep("b.update(CDOC(),{last:{x:t,ts,f:u.uid}});","b.update(CDOC(),{last:{x:t,ts,f:u.uid},...bfUpd()});")
rep("else if(a==='fire'){if(!i)return;","else if(a==='bfs'){const n=+i||0;toast(n?'Общий костёр горит '+n+' '+pl(n,'день','дня','дней')+' подряд. Каждый день нужно по сообщению от каждого':'Костёр не разожжён: напишите друг другу по сообщению сегодня');return}\n else if(a==='fire'){if(!i)return;")

# ---------- 5. CSS
a=s.index(".chm{display:flex;flex-direction:column");b=s.index("/*IMGD-CSS-END*/")
s=s[:a]+""".chp,.chm{pointer-events:auto;cursor:pointer}
.chm{position:relative;display:flex;align-items:flex-end;align-self:flex-end;line-height:0}
.chm i{position:absolute;left:0;right:0;bottom:3px;text-align:center;font-style:normal;font-size:11px;font-weight:800;line-height:1;color:#fff;text-shadow:0 1px 3px #000c,0 0 6px #000a}
.bnf{overflow:visible}.chm.cold .bnf{filter:grayscale(.85) brightness(.8)}
.bf{transform-box:fill-box;transform-origin:50% 100%;animation:bff .9s ease-in-out infinite alternate}.bf2{animation-duration:.7s;animation-delay:-.3s}.bf3{animation-duration:.55s;animation-delay:-.2s}
.chm.hot .bnf{filter:drop-shadow(0 0 7px rgba(255,150,30,.75))}
.bfs{animation:bfsm 2.4s ease-in-out infinite}
@keyframes bff{0%{transform:scale(1,1) skewX(0)}50%{transform:scale(.92,1.1) skewX(3deg)}100%{transform:scale(1.04,.94) skewX(-3deg)}}
@keyframes bfsm{0%,100%{opacity:.2;transform:translateY(0)}50%{opacity:.6;transform:translateY(-3px)}}
/* 1.1.5.2: искры, кольцо удара, танец, ликование */
.plsp{position:absolute;width:var(--sz,3px);height:var(--sz,3px);margin:-2px 0 0 -2px;border-radius:50%;pointer-events:none;z-index:2;opacity:0;animation:plsp .8s ease-out forwards;box-shadow:0 0 6px 1px rgba(255,160,40,.7)}
@keyframes plsp{0%{opacity:.95;transform:translate(0,0) scale(1)}100%{opacity:0;transform:translate(var(--dx,0),var(--dy,-30px)) scale(.2)}}
.plrg{position:absolute;width:30px;height:9px;margin:-4px 0 0 -15px;border-radius:50%;border:2px solid rgba(255,210,120,.8);pointer-events:none;z-index:0;animation:plrg .55s ease-out forwards}
@keyframes plrg{from{opacity:.9;transform:scale(.3,.3)}to{opacity:0;transform:scale(3.4,1.5)}}
.p-cheer .pl-a1,.p-cheer .pl-a2{display:none}.p-cheer .pl-hx{display:inline}
.p-dance .pl-a1{animation:plh1 .26s ease-in-out infinite alternate}.p-dance .pl-a2{animation:plh2 .29s ease-in-out infinite alternate}
.p-dance .pl-l1{animation:plk1 .26s ease-in-out infinite alternate}.p-dance .pl-l2{animation:plk2 .26s ease-in-out infinite alternate}
.p-dance .pl-b{animation:pltk .26s ease-in-out infinite alternate}
.plgl{animation:plgf 2.4s ease-in-out infinite alternate}
@keyframes plgf{0%{opacity:.75}30%{opacity:1}55%{opacity:.82}100%{opacity:.95}}
"""+s[b:]
open(P,'w',encoding='utf8').write(s);print('ok H')

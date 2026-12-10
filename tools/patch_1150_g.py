# 1.1.5.0, часть G: настроение огонька (события, время суток, дедлайн, подсказки), свечение, общее пламя в шапке чата, вечерний страж
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:100]); s=s.replace(old,new)

# элементы в боксе
rep("</div><div class=\"pls\"></div>';c=box._c=box.firstChild;box._sh=box.lastChild;box._sig=sig}",
    "</div><div class=\"pls\"></div><div class=\"plgl\"></div><div class=\"plsay\"></div>';c=box._c=box.firstChild;box._sh=box.children[1];box._gl=box.children[2];box._sy=box.children[3];box._sig=sig}")
# реакция запускается из присеста: переворот
rep("plDust(box,S.x,gy,3);S.vy=S.jv;S.vx=S.jx;S.w=0;S.bn=0;plSet(S,'fly')}}","plDust(box,S.x,gy,3);S.vy=S.jv;S.vx=S.jx;S.w=S.flip?(S.dir||1)*13.2:0;S.flip=0;S.bn=0;plSet(S,'fly')}}")
# события: разбор очереди в стоячем состоянии
rep(" if((st==='stand'||st==='land')&&!off&&fearOn&&S.sf!==''&&!S.enter){"," if(S.sleepy>0)S.sleepy-=dt;\n if((st==='stand'||st==='land')&&box.dataset.mine==='1'&&!off&&!S.enter&&PLE.length){plReact(S,PLE.shift().k);st=S.st}\n if((st==='stand'||st==='land')&&!off&&fearOn&&S.sf!==''&&!S.enter){")
rep("cls='plc '+pose;","cls='plc '+pose+(S.sleepy>0?' sleepy':'');")
# пузырь и свечение
rep("sh.style.opacity=op;sh._o=op}}}","sh.style.opacity=op;sh._o=op}}\n const sy=box._sy;if(sy){if(S.sayT>0){S.sayT-=dt;if(sy._t!==S.say){sy.textContent=S.say;sy._t=S.say}sy.style.transform='translate('+Math.max(48,Math.min(W-48,S.x)).toFixed(0)+'px,'+Math.max(30,S.y-30).toFixed(0)+'px) translate(-50%,-100%)';if(!sy._on){sy.classList.add('on');sy._on=1}}else if(sy._on){sy.classList.remove('on');sy._on=0}}\n const gl=box._gl;if(gl&&!off)gl.style.transform='translate('+S.x.toFixed(0)+'px,'+(S.y).toFixed(0)+'px)';}")
# глобальные функции
rep("function plGround(w,x,feet){","""/* ---- настроение: события (выполнил пункт/заметку/серия), время суток, горящий дедлайн, редкие подсказки ---- */
const PLE=[];let PLMT=0;
function plEvent(k){PLE.push({k});while(PLE.length>3)PLE.shift()}
function plReact(S,k){const pick=a=>a[Math.floor(Math.random()*a.length)];S.dir=Math.random()<.5?1:-1;S.dur=.2;S.jx=0;S.flip=0;
 if(k==='task'){S.say=pick(['Так держать!','Ещё один!','Ура!','+1 ✓','Класс!']);S.jv=-500}
 else if(k==='note'){S.say=pick(['Всё готово!','Сальто!','Красава!','Заметка закрыта!']);S.jv=-660;S.flip=1}
 else{S.say='Серия растёт! 🔥';S.jv=-700;S.flip=1}
 S.sayT=2.4;plSet(S,'crch')}
function plTip(u,t,h){const r=Math.random(),tm=u.notes.find(n=>!n.done&&n.due===ADD(t,1)),od=u.notes.filter(n=>!n.done&&n.due&&n.due<t).length,f=u.fire||{};
 if(tm&&r<.6)return'Завтра дедлайн: '+String(tm.title).slice(0,18);
 if(od&&r<.6)return'Просрочено заметок: '+od;
 if(f.n>=3&&r<.5)return'Серия: '+f.n+' дн. 🔥';
 return['Я тут, если что 🔥','Что-нибудь запишем?','Можно меня бросить!','Как дела?','Ты молодец!'][Math.floor(Math.random()*5)]}
function plMood(){try{const now=Date.now();if(now<PLMT||document.hidden)return;const bx=[...document.querySelectorAll('.plb[data-mine="1"]')].find(b=>b.firstChild&&PLS[b.dataset.pk]);if(!bx)return;const S=PLS[bx.dataset.pk],u=me();
 if(!S||!u||S.st==='held'||S.st==='fly'||S.sayT>0||S.enter)return;const h=new Date().getHours(),t=today(),hot=u.notes.find(n=>!n.done&&n.due===t),r=Math.random();let tx='',kd='';
 if(hot&&r<.5){tx='Дедлайн сегодня: '+String(hot.title).slice(0,16)+'!';kd='panic'}
 else if(h>=23||h<5){tx=r<.5?'Спать пора… 😴':'*зевает*';kd='sleepy'}
 else if(h>=6&&h<10&&r<.7)tx=r<.35?'Доброе утро ☀️':'Потягушки!';
 else if(h>=12&&h<14&&r<.6)tx='Обед! 🍕';
 else if(r<.5)tx=plTip(u,t,h);
 if(!tx){PLMT=now+45000;return}
 S.say=tx;S.sayT=3.4;PLMT=now+(kd==='panic'?80000:140000+Math.random()*140000);
 if(kd==='panic'){S.dir=Math.random()<.5?1:-1;S.spd=200;S.run=2.4}else if(kd==='sleepy')S.sleepy=4.5}catch(e){}}
setInterval(plMood,4000);
function plGround(w,x,feet){""")
# события из действий
rep("else if(a==='tk'){nt.tasks[j].done=!nt.tasks[j].done;done(nt);","else if(a==='tk'){nt.tasks[j].done=!nt.tasks[j].done;const dn0=nt.done;done(nt);if(nt.tasks[j].done)plEvent(nt.done&&!dn0?'note':'task');")
rep("else{nt.done=!nt.done;if(nt.done)nt.cdn=today();else delete nt.cdn;","else{nt.done=!nt.done;if(nt.done){nt.cdn=today();plEvent('note')}else delete nt.cdn;")
rep("if(r){ecoApply(r.ne);gainFx(r.c,","if(r){plEvent('streak');ecoApply(r.ne);gainFx(r.c,")
# общее пламя между огоньками в шапке чата
rep("return`<span class=\"chf\" data-ch=\"${E(ch)}\" data-talk=\"${talk?1:0}\">${one(ha,du,fa,0)}${one(hb,df,fb,1)}</span>`}",
    "const sh=both?Math.min(fa.n,fb.n):0,mid=sh>0?`<span class=\"chm${talk?'':' off'}\" title=\"Общая серия: ${sh}\">${flSv(20,'',!talk)}<i>${sh}</i></span>`:'';\n return`<span class=\"chf\" data-ch=\"${E(ch)}\" data-talk=\"${talk?1:0}\">${one(ha,du,fa,0)}${mid}${one(hb,df,fb,1)}</span>`}")
# вечерний страж
rep("if(out.length)await L.schedule({notifications:out})","{const f=U.fire||{},t0=new Date();t0.setHours(21,0,0,0);if(f.n>0&&f.last!==today()&&t0>new Date())out.push({id:n++,title:'Огонёк скоро погаснет 🔥',body:'Серия '+f.n+' дн. Сегодня ещё нет заметки.',extra:{k:'day',v:today()},schedule:{at:t0,allowWhileIdle:true}})}\n if(out.length)await L.schedule({notifications:out})")
rep("u.ecoOk=1;return true}","u.ecoOk=1;try{schedN()}catch(e){}return true}")
# CSS
rep("/*IMGD-CSS-END*/","""/* 1.1.5.0: настроение, свечение, общее пламя */
.plsay{position:absolute;left:0;top:0;max-width:170px;padding:4px 10px;border-radius:12px;background:#fff;color:#222;font-size:13px;font-weight:600;line-height:1.25;box-shadow:0 2px 10px #0006;opacity:0;pointer-events:none;z-index:3;transition:opacity .2s;white-space:normal;text-align:center;width:max-content}
.plsay.on{opacity:1}
.plsay::after{content:"";position:absolute;left:50%;bottom:-5px;margin-left:-5px;border:5px solid transparent;border-bottom:0;border-top-color:#fff}
.plgl{position:absolute;left:0;top:0;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;background:radial-gradient(circle,rgba(255,170,40,.22),rgba(255,140,0,.07) 45%,transparent 68%);pointer-events:none;z-index:0;mix-blend-mode:screen}
.plc.sleepy .pl-fn{transform:scaleY(.4);transform-origin:24px 25px;animation:none}
.plc.sleepy .pl-b{animation-duration:2.8s}
.chm{display:flex;flex-direction:column;align-items:center;align-self:center;gap:1px;font-size:11px;font-weight:800;line-height:1;color:#ffb300;min-width:20px}
.chm i{font-style:normal}.chm.off{color:var(--sub)}.chm.off svg{filter:grayscale(1);opacity:.75}
.chm:not(.off) svg{filter:drop-shadow(0 0 5px #ffb300);animation:chmp 1.6s ease-in-out infinite alternate}
@keyframes chmp{from{transform:scale(.92)}to{transform:scale(1.1)}}
/*IMGD-CSS-END*/""")
rep(".rpt2{width:76px;padding:0 4px}",".rpt2{width:88px;padding:0 4px}")
open(P,'w',encoding='utf8').write(s);print('ok G')

from p_lib116 import *
NL=chr(92)+'n'
# ---------- версия ----------
rep("VER='1.1.5.8'","VER='1.1.6'")
rep("CHG={'1.1.5.8':[","CHG={'1.1.6':[\"Итоги года: красивые карточки с вашей статистикой и картинка, которой можно поделиться (до 3 января)\",\"Шапка чата: имя крупно, под ним огоньки и серия; лупа и меню «Ещё» (очистить, удалить) справа\",\"Новые наборы: Клубничка, Розы, Лапки\",\"Новогодние наборы бесплатно до 15 января: Снеговики, Мишура и шарики, Пряничный домик (заберите в магазине)\"],'1.1.5.8':[")
# ---------- счётчики: год с учётом заморозки, новые счётчики часов/дней/месяцев ----------
rep("const yk=()=>String(new Date().getFullYear()),","const yk=()=>{const u=me(),z=(u&&u.st&&u.st.fz)||{};let y=new Date().getFullYear();while(z[y])y++;return String(y)},\nseasonStart=()=>{const u=me(),z=(u&&u.st&&u.st.fz)||{},y=+yk(),p=z[y-1];return p?p.t:new Date(y,0,1).getTime()},\nact=b=>{const n=new Date();(b.h=b.h||Array(24).fill(0))[n.getHours()]++;(b.w=b.w||Array(7).fill(0))[(n.getDay()+6)%7]++;(b.m=b.m||Array(12).fill(0))[n.getMonth()]++},")
rep("b.nd++;if(due)b.dd++;","b.nd++;act(b);if(due)b.dd++;")
rep("m[key]=yk();b.ti++;svS()","m[key]=yk();b.ti++;act(b);svS()")
rep("SY().nc++;dr={","{const b0=SY();b0.nc++;act(b0)}dr={")
rep("async function refreshMsgStats(){const u=me();if(!u||OFF)return;const st=u.st=u.st||{},t0=Date.now();if(t0-(st.mts||0)<216e5)return;const start=new Date(+yk(),0,1).getTime(),","async function refreshMsgStats(force){const u=me();if(!u||OFF)return;const st=u.st=u.st||{},t0=Date.now();if(!force&&t0-(st.mts||0)<216e5)return;const start=seasonStart(),")
rep("const ys=new Date(+yk(),0,1).getTime(),n=MS.filter","const ys=seasonStart(),n=MS.filter")
rep("function statSummary(y){const b=((me()||{}).st||{}).y;const r=(b&&b[y||yk()])||{},","function statSummary(y){const S=(me()||{}).st||{},b=S.y,K=y||yk();const r=(S.fz&&S.fz[K]&&S.fz[K].v)||(b&&b[K])||{},")
rep("if(!MSD){MSD=1;setTimeout(refreshMsgStats,6000)}","if(!MSD){MSD=1;setTimeout(async()=>{try{await refreshMsgStats();await rcFreeze()}catch(e){}},6000)}")
# ---------- модуль итогов ----------
JS=r'''
/* ===== 1.1.6: итоги года (формат записан в ИТОГИ_ГОДА.md) ===== */
const RCFZ=2026;
const rcYear=()=>{const n=new Date(),m=n.getMonth();return m===11?n.getFullYear():(m===0&&n.getDate()<=3?n.getFullYear()-1:0)},
rcOn=()=>!!me()&&!!rcYear(),
RCB=()=>rcOn()?`<button class="rcbn" data-a="rcs"><span class="rcbi">🎉</span><span class="rcbt2"><b>Твой ${rcYear()} готов</b><small>Смотреть итоги года</small></span>${IC('chev',18)}</button>`:'';
let RC=null,RCFB=0;
async function rcFreeze(){const u=me();if(!u||OFF||RCFB)return;const st=u.st=u.st||{};st.fz=st.fz||{};const cy=new Date().getFullYear();let Y=0,t=0;
 if(cy===RCFZ&&!st.fz[RCFZ]){Y=RCFZ;t=Date.now()}
 else{for(const k in(st.y||{})){if(+k<cy&&!st.fz[k]){Y=+k;t=new Date(Y+1,0,1).getTime();break}}}
 if(!Y)return;RCFB=1;
 try{if(Y===cy)await refreshMsgStats(true);
  const b=(st.y&&st.y[Y])||{},fo=fireOf(u,true);
  st.fz[Y]={t,v:JSON.parse(JSON.stringify(b)),e:{n:fo.n||0,c:u.coins||0,i:(u.pinv||[]).length}};
  svS()}catch(e){}finally{RCFB=0}}
function rcData(Y){const u=me(),st=u.st||{},z=(st.fz||{})[Y],b=z?z.v:((st.y||{})[Y]||{}),mt=b.mt||{};let tot=0,mx=0,ml='';for(const k in mt){tot+=mt[k].n;if(mt[k].n>mx){mx=mt[k].n;ml=mt[k].l}}
 const e=z?z.e:{n:fireOf(u,true).n||0,c:u.coins||0,i:(u.pinv||[]).length};
 return{Y,nc:b.nc||0,nd:b.nd||0,dd:b.dd||0,ld:b.ld||0,ti:b.ti||0,fr:b.fr||0,ms:b.ms||0,tot:Math.max(tot,b.ms||0),mx,ml,streak:e.n||0,coins:e.c||0,items:e.i||0,name:u.name||''}}
function rcTitle(d){const lr=d.dd?d.ld/d.dd:0,c=[[d.dd>=5&&lr<=.2,'Мастер дедлайнов','Почти всё сдаёшь вовремя'],[d.tot>=300&&d.tot>=d.nd*2,'Душа компании','Ты чаще всех на связи'],[d.ti>=50&&d.ti>=d.nd*2,'Планировщик','Любишь раскладывать всё по пунктам'],[d.streak>=14,'Хранитель огня','Твой огонёк не гаснет'],[d.dd>=5&&lr>.5,'Герой последней минуты','Лучше всего работаешь под давлением'],[d.nc>=100,'Коллекционер заметок','Ничего не забываешь записать'],[d.nd>=50,'Трудяга','Дел закрыто не сосчитать']],f=c.find(x=>x[0]);return f?{t:f[1],s:f[2]}:{t:'Начинающий покоритель дел',s:'Всё только начинается'}}
function rcSlides(d){const T=rcTitle(d),N=(n,c)=>`<div class="${c||'rcn'}" data-n="${n}">0</div>`,K=t=>`<div class="rck">${t}</div>`,L=t=>`<div class="rcl">${t}</div>`,ok=d.dd-d.ld,pc=d.dd?Math.round(100*ok/d.dd):0;
 return[
 {c:['#4b2fc0','#8a5cf0'],h:`<div class="rce">🎉</div>${K('PastMetki')}<div class="rcn">Твой ${d.Y}</div>${L('Листай, здесь всё про тебя')}`},
 {c:['#0f6e56','#22b58c'],h:`${K('Заметки')}${N(d.nc)}${L(pl(d.nc,'заметка создана','заметки создано','заметок создано'))}${N(d.nd,'rcn rcs2')}${L('выполнено')}`},
 {c:['#993c1d','#e0764a'],h:d.dd?`${K('Дедлайны')}${N(pc,'rcn rcp')}${L('успел вовремя')}<div class="rcbar"><i style="--w:${pc}%"></i></div>${L(d.ld?d.ld+' '+pl(d.ld,'раз с опозданием','раза с опозданием','раз с опозданием'):'Ни одного опоздания')}`:`${K('Дедлайны')}${L('В этом году дедлайнов не было')}`},
 {c:['#185fa5','#4aa3f0'],h:`${K('Пункты плана')}${N(d.ti)}${L('выполнено')}${d.fr?N(d.fr,'rcn rcs2')+L(pl(d.fr,'новый друг','новых друга','новых друзей')):''}`},
 {c:['#993556','#e5679a'],h:`${K('Друзья и чаты')}${N(d.tot)}${L('сообщений в чатах')}${d.mx?`<div class="rcl" style="margin-top:18px">Главный собеседник</div><div class="rcw2">${E(d.ml)}</div>`:''}`},
 {c:['#854f0b','#e69a1f'],h:`${K('Огонёк')}${N(d.streak)}${L(pl(d.streak,'день подряд','дня подряд','дней подряд'))}${N(d.coins,'rcn rcs2')}${L('монет сейчас, украшений: '+d.items)}`},
 {c:['#2a1f5e','#5b3fd1'],fin:1,h:`${K('Твой титул')}<div class="rce">🏆</div><div class="rct">${E(T.t)}</div>${L(E(T.s))}<div class="rcsum">Заметок: ${d.nc} / ${d.nd}<br>Вовремя: ${pc}%<br>План: ${d.ti} пунктов<br>Сообщений: ${d.tot}<br>Огонёк: ${d.streak} ${pl(d.streak,'день','дня','дней')}</div><button class="rcbt" data-rc="save">Сохранить картинку</button><button class="rcbt gh" data-rc="share">Поделиться</button>`}]}
function rcOpen(){if(!me())return;const Y=rcYear()||new Date().getFullYear(),d=rcData(Y);RC={d,S:rcSlides(d),i:0};let o=document.getElementById('rcp');if(o)o.remove();o=document.createElement('div');o.id='rcp';o.className='rcp';o.setAttribute('role','dialog');o.setAttribute('aria-label','Итоги года');document.body.appendChild(o);
 o.addEventListener('click',e=>{const b=e.target.closest('[data-rc]');if(b){const k=b.dataset.rc;if(k==='x')rcClose();else if(k==='save')rcSave(false);else if(k==='share')rcSave(true);else if(k==='p')rcGo(-1);else if(k==='n')rcGo(1);e.stopPropagation()}});
 let sx=0;o.addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});o.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)rcGo(dx<0?1:-1)},{passive:true});
 rcShow()}
function rcShow(){const o=document.getElementById('rcp');if(!o||!RC)return;const s=RC.S[RC.i],n=RC.S.length;
 o.innerHTML=`<div class="rcw" style="--c1:${s.c[0]};--c2:${s.c[1]}"><div class="rcg">${RC.S.map((_,k)=>`<i class="${k<=RC.i?'on':''}"></i>`).join('')}</div><button class="rcx" data-rc="x" aria-label="Закрыть">✕</button><div class="rcs" key="${RC.i}">${s.h}</div>${s.fin?'':'<div class="rcz"><b data-rc="p" aria-label="Назад"></b><b data-rc="n" aria-label="Дальше"></b></div>'}${RC.i>0&&s.fin?'<button class="rcpv" data-rc="p" aria-label="Назад">‹</button>':''}</div>`;
 o.querySelectorAll('[data-n]').forEach(el=>{const to=+el.dataset.n,t0=performance.now(),dur=Math.min(1100,350+to*3);const f=t=>{const k=Math.min(1,(t-t0)/dur),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=(el.classList.contains('rcp')?v+'%':String(v).replace(/\B(?=(\d{3})+(?!\d))/g,' '));if(k<1&&document.body.contains(el))requestAnimationFrame(f)};requestAnimationFrame(f)})}
function rcGo(k){if(!RC)return;const j=RC.i+k;if(j<0)return;if(j>=RC.S.length){rcClose();return}RC.i=j;rcShow()}
function rcClose(){const o=document.getElementById('rcp');if(o)o.remove();RC=null}
function rcCanvas(d){const T=rcTitle(d),c=document.createElement('canvas');c.width=1080;c.height=1920;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,1080,1920);g.addColorStop(0,'#2a1f5e');g.addColorStop(1,'#5b3fd1');x.fillStyle=g;x.fillRect(0,0,1080,1920);
 x.globalAlpha=.12;x.fillStyle='#ffcf4a';x.beginPath();x.arc(930,220,260,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(120,1700,320,0,7);x.fill();x.globalAlpha=1;
 const F='system-ui,-apple-system,Segoe UI,Roboto,sans-serif',tx=(t,px,y,w,col,al)=>{x.font=(w||500)+' '+px+'px '+F;x.fillStyle=col||'#fff';x.textAlign=al||'center';x.fillText(t,al==='left'?90:540,y)},ok=d.dd?Math.round(100*(d.dd-d.ld)/d.dd):0;
 tx('PastMetki · итоги '+d.Y,46,150,500,'#d7ccff');tx('🏆',200,500,500);
 let tt=T.t,px=92;x.font='700 '+px+'px '+F;while(x.measureText(tt).width>900&&px>48){px-=4;x.font='700 '+px+'px '+F}tx(tt,px,640,700);tx(T.s,42,710,400,'#d7ccff');
 const R=[['Заметки создано / выполнено',d.nc+' / '+d.nd],['Дедлайны вовремя',d.dd?ok+'%':'нет'],['Пунктов плана выполнено',String(d.ti)],['Сообщений в чатах',String(d.tot)],['Новых друзей',String(d.fr)],['Серия огонька, дней',String(d.streak)]];
 R.forEach((r,i)=>{const y=900+i*135;x.fillStyle='rgba(255,255,255,.10)';x.beginPath();x.roundRect?x.roundRect(80,y-70,920,110,28):x.rect(80,y-70,920,110);x.fill();x.font='500 40px '+F;x.fillStyle='#d7ccff';x.textAlign='left';x.fillText(r[0],120,y);x.font='700 54px '+F;x.fillStyle='#fff';x.textAlign='right';x.fillText(r[1],960,y+4)});
 tx(d.name,52,1830,600,'#fff');return c}
async function rcSave(share){if(!RC)return;const c=rcCanvas(RC.d),nm='pastmetki-itogi-'+RC.d.Y+'.png',blob=await new Promise(r=>c.toBlob(r,'image/png'));if(!blob){toast('Не удалось создать картинку');return}
 try{if(share&&navigator.canShare){const f=new File([blob],nm,{type:'image/png'});if(navigator.canShare({files:[f]})){await navigator.share({files:[f],title:'Мой '+RC.d.Y+' в PastMetki'});return}}}catch(e){if(e&&e.name==='AbortError')return}
 const W=WBp();try{if(W&&W.saveFile){const b64=await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(String(fr.result).split(',')[1]);fr.readAsDataURL(blob)});await W.saveFile({name:nm,mime:'image/png',data:b64,open:false});toast('Сохранено в «Загрузки/PastMetki»')}else{const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=nm;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000);toast('Картинка сохранена')}}catch(e){toast('Не удалось сохранить картинку')}}
'''
rep("window.pmStats=statSummary;","window.pmStats=statSummary;"+JS)
# ---------- вход: баннер, меню, ПК, назад, клавиши ----------
rep("""<p class="sm cap">${dl}</p></div>`;
 let A1='',A2='';""","""<p class="sm cap">${dl}</p></div>${RCB()}`;
 let A1='',A2='';""")
rep("""${[['set','settings','Настройки'],['shop','cart','Магазин'],['fr','users','Друзья'],['inv','mail','Приглашения'],['hist','clock','История заметок'],['sec','lock','Безопасность']].map(""","""${rcOn()?`<button data-a="rcs">${IC('heart',20)}<span>Итоги года</span></button>`:''}${[['set','settings','Настройки'],['shop','cart','Магазин'],['fr','users','Друзья'],['inv','mail','Приглашения'],['hist','clock','История заметок'],['sec','lock','Безопасность']].map(""")
rep("""<span class="tsp"></span><button class="tme""","""<span class="tsp"></span>${rcOn()?`<button class="rcbtn" data-a="rcs">Итоги ${rcYear()}</button>`:''}<button class="tme""")
rep("else if(a==='chm'){CHM=!CHM;R();return}","else if(a==='chm'){CHM=!CHM;R();return}\n else if(a==='rcs'){if(MNU){MNU=false;R()}rcOpen();return}")
rep("function backStep(){const d=$('#dlg');if(d&&d.open){d.close();return true}","function backStep(){if(RC){rcClose();return true}const d=$('#dlg');if(d&&d.open){d.close();return true}")
rep("d=$('#dlg');\n if(e.key==='Escape'){","d=$('#dlg');\n if(RC){if(e.key==='Escape'){rcClose();return true}if(e.key==='ArrowRight'||e.key===' '){e.preventDefault();rcGo(1);return true}if(e.key==='ArrowLeft'){e.preventDefault();rcGo(-1);return true}return false}\n if(e.key==='Escape'){")
# ---------- CSS ----------
CSS='''
/* ===== 1.1.6: итоги года ===== */
.rcbn{display:flex;align-items:center;gap:12px;width:100%;margin:12px 0 4px;padding:12px 14px;border-radius:18px;color:#fff;text-align:left;background:linear-gradient(135deg,#4b2fc0,#8a5cf0);box-shadow:0 8px 24px rgba(91,63,209,.4)}
.rcbi{font-size:28px;line-height:1}.rcbt2{flex:1;display:flex;flex-direction:column}.rcbt2 b{font-size:16px}.rcbt2 small{opacity:.85;font-size:12.5px}
.rcbtn{background:linear-gradient(135deg,#4b2fc0,#8a5cf0);color:#fff;border-radius:14px;padding:8px 14px;font-weight:700;margin-right:10px;white-space:nowrap}
.rcp{position:fixed;inset:0;z-index:99999;background:rgba(0,0,0,.72);display:flex;align-items:center;justify-content:center;animation:chIn .25s ease}
.rcw{position:relative;width:min(440px,100vw);height:min(100dvh,860px);border-radius:26px;background:linear-gradient(160deg,var(--c1),var(--c2));color:#fff;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 20px 70px rgba(0,0,0,.6);user-select:none;transition:background .4s}
@media(max-width:520px){.rcw{width:100vw;height:100dvh;border-radius:0}}
.rcg{display:flex;gap:4px;padding:calc(12px + env(safe-area-inset-top,0px)) 14px 0}.rcg i{flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.3)}.rcg i.on{background:#fff}
.rcx{position:absolute;top:calc(22px + env(safe-area-inset-top,0px));right:12px;color:#fff;font-size:20px;width:40px;height:40px;z-index:3}
.rcpv{position:absolute;left:8px;top:50%;font-size:34px;color:#fff;width:40px;height:60px;z-index:3;opacity:.8}
.rcs{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px 28px;gap:2px;animation:rcIn .5s cubic-bezier(.22,.9,.28,1)}
@keyframes rcIn{from{opacity:0;transform:translateY(24px) scale(.97)}to{opacity:1;transform:none}}
.rcz{position:absolute;inset:60px 0 0;display:flex;z-index:2}.rcz b{flex:1;cursor:pointer}.rcz b:first-child{flex:.4}.rcz b:last-child{flex:.6}
.rce{font-size:84px;line-height:1.1;margin-bottom:8px}.rck{font-size:15px;letter-spacing:.08em;text-transform:uppercase;opacity:.8;margin-bottom:8px}
.rcn{font-size:76px;font-weight:800;line-height:1.05;font-variant-numeric:tabular-nums}.rcs2{font-size:52px;margin-top:20px}
.rcl{font-size:18px;opacity:.88;margin-top:2px}.rcw2{font-size:30px;font-weight:800;margin-top:4px;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.rcbar{width:80%;height:12px;border-radius:6px;background:rgba(255,255,255,.3);margin:16px 0 10px;overflow:hidden}.rcbar i{display:block;height:100%;width:var(--w);background:#fff;border-radius:6px;animation:rcBar 1.1s cubic-bezier(.22,.9,.28,1)}
@keyframes rcBar{from{width:0}}
.rct{font-size:34px;font-weight:800;line-height:1.15;margin:4px 0}.rcsum{margin:18px 0 16px;font-size:16px;line-height:1.7;background:rgba(255,255,255,.12);padding:12px 20px;border-radius:16px;text-align:left}
.rcbt{width:100%;max-width:300px;padding:13px;border-radius:14px;background:#fff;color:#2a1f5e;font-weight:800;font-size:16px;margin-top:8px;position:relative;z-index:4}.rcbt.gh{background:rgba(255,255,255,.18);color:#fff}
@media(prefers-reduced-motion:reduce){.rcs,.rcbar i{animation:none}}
'''
rep("\n.chp,.chm{pointer-events:auto;cursor:pointer}","\n.chp,.chm{pointer-events:auto;cursor:pointer}"+CSS)
save();print('ok')

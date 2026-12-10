# 1.1.5.0, часть E: повторяющиеся заметки, автоочистка, окно настроек
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:100]); s=s.replace(old,new)

# иконка
rep("const IC=(n,z=22)=>","ICP.repeat='<path d=\"m17 2 4 4-4 4\"/><path d=\"M3 11v-1a4 4 0 0 1 4-4h14\"/><path d=\"m7 22-4-4 4-4\"/><path d=\"M21 13v1a4 4 0 0 1-4 4H3\"/>';\nconst IC=(n,z=22)=>")

# отметка времени выполнения (для автоочистки)
rep("function done(x){x.done=x.tasks.length>0&&x.tasks.every(t=>t.done)}","function done(x){const w=x.done;x.done=x.tasks.length>0&&x.tasks.every(t=>t.done);if(x.done&&!w)x.cdn=today();else if(!x.done)delete x.cdn}")
rep("else{nt.done=!nt.done;nt.tasks.forEach(t=>t.done=nt.done);","else{nt.done=!nt.done;if(nt.done)nt.cdn=today();else delete nt.cdn;nt.tasks.forEach(t=>t.done=nt.done);")

CODE=r'''/* ===== 1.1.5.0: повторяющиеся заметки и автоочистка =====
   x.rp = {u:'d|w|m|y', n, wd:[дни недели, 0=вс], ml:1 последний день месяца, ek:'c|d|n' (конец: никогда/до даты/N раз), ev, a:дата текущего вхождения, k:сколько уже было, s:id серии, w:0 не ждать закрытия, l:за сколько дней показать новую, dd:число месяца}
   Серия «едет» на самой свежей копии: когда прошлая закрыта (выполнена или просрочена), рядом появляется новая с чистыми галочками, а у старой rp снимается (её можно чистить). Id копии считается из даты и серии, поэтому два устройства не создадут дубль. */
let RPC=null,RPO=false,RPT='dr',EDR=null,ACU=null;
const RPU={d:['день','дня','дней'],w:['неделю','недели','недель'],m:['месяц','месяца','месяцев'],y:['год','года','лет']},
RPW=[[1,'пн'],[2,'вт'],[3,'ср'],[4,'чт'],[5,'пт'],[6,'сб'],[0,'вс']],
RPP=[['d1','Каждый день',{u:'d',n:1}],['d2','2 дня',{u:'d',n:2}],['d3','3 дня',{u:'d',n:3}],['d4','4 дня',{u:'d',n:4}],['d5','5 дней',{u:'d',n:5}],['d6','6 дней',{u:'d',n:6}],['d7','7 дней',{u:'d',n:7}],['w1','Неделя',{u:'w',n:1}],['w2','2 недели',{u:'w',n:2}],['m1','Месяц',{u:'m',n:1}],['m2','2 месяца',{u:'m',n:2}],['m3','3 месяца',{u:'m',n:3}],['m6','6 месяцев',{u:'m',n:6}],['y1','Год',{u:'y',n:1}]],
rpTxt=r=>{if(!r||!r.u)return'Не повторяется';const n=r.n||1,wl=RPW.filter(z=>(r.wd||[]).includes(z[0])).map(z=>z[1]).join(', ');let t=n===1?{d:'Каждый день',w:'Каждую неделю',m:'Каждый месяц',y:'Каждый год'}[r.u]:'Каждые '+n+' '+pl(n,...RPU[r.u]);
 if(r.u==='w'&&wl)t+=' ('+wl+')';if(r.u==='m'&&r.ml)t+=', в последний день';
 if(r.ek==='d'&&r.ev)t+=' · до '+fd(r.ev);else if(r.ek==='n'){const k=+r.ev||1;t+=' · '+k+' '+pl(k,'раз','раза','раз')}return t},
rpNext=(a,r)=>{const d=new Date(a+'T12:00'),n=Math.max(1,r.n||1);
 if(r.u==='d'){d.setDate(d.getDate()+n);return ym(d)}
 if(r.u==='w'){const ord=(r.wd&&r.wd.length?r.wd:[d.getDay()]).map(x=>(x+6)%7).sort((x,y)=>x-y),cur=(d.getDay()+6)%7,nx=ord.find(x=>x>cur);
  if(nx!=null){d.setDate(d.getDate()+nx-cur);return ym(d)}d.setDate(d.getDate()-cur+7*n+ord[0]);return ym(d)}
 const y=d.getFullYear()+(r.u==='y'?n:0),m=d.getMonth()+(r.u==='m'?n:0),t=new Date(y,m,1,12),dim=new Date(t.getFullYear(),t.getMonth()+1,0).getDate();t.setDate(r.u==='m'&&r.ml?dim:Math.min(r.dd||d.getDate(),dim));return ym(t)},
rpFin=(r,due,old)=>{const o={u:r.u,n:r.n||1,ek:r.ek||'c',w:r.w===0?0:1,l:r.l|0};if(r.wd&&r.wd.length)o.wd=r.wd.slice();if(r.ml)o.ml=1;if(o.ek==='n')o.ev=+r.ev||1;else if(o.ek==='d'&&r.ev)o.ev=r.ev;else o.ek='c';
 const a=due||(old&&old.a)||today();o.a=a;o.dd=+a.slice(8);o.k=old&&old.k?old.k:1;o.s=old&&old.s?old.s:Math.floor(Math.random()*1e9)+1;return o},
rpAnch=()=>{if(RPT==='dr')return dr.d||today();const d=document.querySelector('#dlg #ed');return(d&&d.value)||today()},
rpHint=()=>{const r=RPC;if(!r)return'';const f=rpFin(r,rpAnch()),nx=rpNext(f.a,f),ln=ADD(nx,-(f.l|0));if(f.ek==='d'&&f.ev&&nx>f.ev)return'По этому правилу следующих заметок не будет.';return'Следующая появится '+fd(ln<today()?today():ln)+(f.l?' (срок '+fd(nx)+')':'')+'.'},
rpPanel=()=>{const r=RPC,o=r||{},pre=r&&!(r.u==='w'&&r.wd&&r.wd.length)&&!r.ml?(RPP.find(z=>z[2].u===r.u&&z[2].n===r.n)||[])[0]:'',B=(k,i,t,on,c)=>`<button class="${c||'chip'}${on?' on':''}" data-a="rpx" data-k="${k}" data-i="${i}">${t}</button>`;
 return`<div class="rpb">${RPF?'':''}<div class="rpl">Как часто</div><div class="chips rpch">${RPP.map(z=>B('pre',z[0],z[1],pre===z[0])).join('')}</div><div class="rpl">Своё</div><div class="rpcu"><span>каждые</span><div class="rpst"><button data-a="rpx" data-k="n" data-i="-1" aria-label="Меньше">−</button><b>${o.n||1}</b><button data-a="rpx" data-k="n" data-i="1" aria-label="Больше">＋</button></div><div class="ts rpu">${[['d','дн.'],['w','нед.'],['m','мес.'],['y','г.']].map(z=>`<button class="${r&&o.u===z[0]?'on':''}" data-a="rpx" data-k="u" data-i="${z[0]}">${z[1]}</button>`).join('')}</div></div>
${r&&o.u==='w'?`<div class="rpl">В какие дни</div><div class="rpwd">${RPW.map(z=>B('wd',z[0],z[1],(o.wd||[]).includes(z[0]),'rpd')).join('')}</div>`:''}
${r&&o.u==='m'?`<div class="chips" style="margin-top:10px">${B('ml',0,'В то же число',!o.ml)}${B('ml',1,'В последний день месяца',!!o.ml)}</div>`:''}
${r?`<div class="rpl">Закончить</div><div class="chips">${[['c','Никогда'],['d','До даты'],['n','Через N раз']].map(z=>B('ek',z[0],z[1],(o.ek||'c')===z[0])).join('')}</div>${o.ek==='d'?`<label class="rped"><input type="date" data-m="rped" value="${E(o.ev||'')}" min="${today()}" aria-label="Закончить повторы"></label>`:''}${o.ek==='n'?`<div class="rpcu" style="margin-top:8px"><div class="rpst"><button data-a="rpx" data-k="en" data-i="-1" aria-label="Меньше">−</button><b>${+o.ev||1}</b><button data-a="rpx" data-k="en" data-i="1" aria-label="Больше">＋</button></div><span>раз всего</span></div>`:''}
<div class="rpl">Когда появляется новая</div><div class="chips">${[[0,'В день срока'],[1,'За день'],[3,'За 3 дня'],[7,'За неделю']].map(z=>B('l',z[0],z[1],(o.l|0)===z[0])).join('')}</div>
<div class="sw" data-a="rpx" data-k="w" style="margin-top:6px"><span>Ждать, пока прошлая закроется</span><b class="${o.w===0?'':'on'}"></b></div><p class="sm rpn">${E(rpHint())}</p><button class="btn ghost rpoff" data-a="rpx" data-k="off">Не повторять</button>`:'<p class="sm rpn">Выберите, как часто заметка должна появляться снова.</p>'}</div>`},
RPF=false,
rpRow=()=>`<div class="rpw${RPC?' on':''}${RPO?' open':''}" id="rpw"><button class="rph" data-a="rpx" data-k="tog" type="button"><span class="rpi">${IC('repeat',18)}</span><span class="rpt"><b>Повтор</b><small>${E(rpTxt(RPC))}</small></span><span class="rpc">${IC('chev',18)}</span></button>${RPO?rpPanel():''}</div>`;
function rpSync(ani){const w=document.getElementById('rpw');if(!w)return;w.outerHTML=rpRow();if(ani){const b=document.querySelector('#rpw .rpb');if(b){b.classList.add('ani');setTimeout(()=>b.classList.remove('ani'),400)}}}
function rpAct(k,i){
 if(k==='tog')RPO=!RPO;
 else if(k==='off'){RPC=null;RPO=false}
 else if(k==='pre'){const z=RPP.find(q=>q[0]===i);RPC={...(RPC||{}),u:z[2].u,n:z[2].n,wd:null,ml:0};if(!RPC.ek)RPC.ek='c'}
 else{if(!RPC)RPC={u:'d',n:1,ek:'c',w:1,l:0};
  if(k==='n')RPC.n=Math.max(1,Math.min(99,(RPC.n||1)+ +i));
  else if(k==='u'){RPC.u=i;if(i!=='w')RPC.wd=null;if(i!=='m')RPC.ml=0}
  else if(k==='wd'){const w=new Set(RPC.wd||[]),v=+i;w.has(v)?w.delete(v):w.add(v);RPC.wd=[...w]}
  else if(k==='ml')RPC.ml=+i;
  else if(k==='ek'){RPC.ek=i;RPC.ev=i==='n'?5:''}
  else if(k==='en')RPC.ev=Math.max(1,Math.min(999,(+RPC.ev||1)+ +i));
  else if(k==='l')RPC.l=+i;
  else if(k==='w')RPC.w=RPC.w===0?1:0}
 if(RPT==='dr')dr.rp=RPC;
 rpSync(k==='tog'&&RPO)}
function rpRun(){const u=me();if(!u||!u.notes||!u.s)return false;let ch=false;const t=today();
 for(const x of u.notes.slice()){const r=x.rp;if(!r||!r.u||!r.a)continue;
  const nx=rpNext(r.a,r),lead=r.l|0;
  if((r.ek==='d'&&r.ev&&nx>r.ev)||(r.ek==='n'&&(r.k||1)>=(+r.ev||1))){delete x.rp;ch=true;continue}/* серия закончилась: последнюю заметку можно чистить */
  if(t<ADD(nx,-lead))continue;
  if(r.w!==0&&!(x.done||(x.due&&x.due<t)))continue;
  let a2=nx,k2=(r.k||1)+1;for(let g=0;a2<t&&g<400;g++){a2=rpNext(a2,r);k2++}/* пропущенные периоды не создаются пачкой: берём первое вхождение не раньше сегодня */
  if((r.ek==='d'&&r.ev&&a2>r.ev)||(r.ek==='n'&&k2>(+r.ev||1))){delete x.rp;ch=true;continue}
  const id=Number(a2.replace(/-/g,''))*10000+((r.s||0)%10000);
  if(u.notes.some(n=>n.id===id)){delete x.rp;ch=true;continue}
  const sh=x.due?Math.round((new Date(a2+'T12:00')-new Date(x.due+'T12:00'))/864e5):0,c={...x,id,done:false,rp:{...r,a:a2,k:k2},tasks:x.tasks.map(z=>({...z,done:false,...(z.dd?{dd:ADD(z.dd,sh)}:{})})),due:x.due?a2:'',time:new Date().toTimeString().slice(0,5)};
  delete c.cdn;if(x.at){c.at=x.at;delete x.at}delete x.rp;u.notes.unshift(c);ch=true}
 return ch}
/* автоочистка: s.ac = {on, n, u:'d|w|m', m:'done|old', l: дата последней чистки} */
const acNextD=a=>{const l=a.l||today(),n=Math.max(1,a.n||3);if(a.u==='m'){const d=new Date(l+'T12:00'),dd=d.getDate();d.setDate(1);d.setMonth(d.getMonth()+n);d.setDate(Math.min(dd,new Date(d.getFullYear(),d.getMonth()+1,0).getDate()));return ym(d)}return ADD(l,a.u==='w'?7*n:n)},
acList=(m,t)=>{const u=me();return u?u.notes.filter(x=>!x.rp&&((x.done&&x.cdn!==t)||(m==='old'&&!x.done&&x.due&&x.due<t))):[]};
function acRun(force){const u=me();if(!u||!u.notes||!u.s)return false;const a=u.s.ac;if(!force&&(!a||!a.on))return false;const t=today(),A=a||(u.s.ac={on:0,n:3,u:'d',m:'done',l:''});
 if(!force){if(!A.l){A.l=t;return true}if(t<acNextD(A))return false}
 const L=acList(A.m||'done',t);A.l=t;if(!L.length){if(force)toast('Нечего убирать');return true}
 u.notes=u.notes.filter(x=>!L.includes(x));ACU={list:L};const me0=ACU;setTimeout(()=>{if(ACU===me0){try{L.forEach(x=>rmFiles(x.at))}catch(e){}ACU=null}},9000);
 toast('Убрано заметок: '+L.length,{ms:8000,k:'ok'});const tc=document.querySelector('#toasts .toast:last-child');if(tc){const bt=document.createElement('button');bt.className='tund';bt.dataset.a='acx';bt.dataset.k='undo';bt.textContent='Отменить';tc.insertBefore(bt,tc.querySelector('.tbar'))}
 return true}
function acAct(k,i){const u=me();if(!u)return;const a=u.s.ac||(u.s.ac={on:0,n:3,u:'d',m:'done',l:''});
 if(k==='on'){a.on=a.on?0:1;if(a.on)a.l=today()}
 else if(k==='n')a.n=Math.max(1,Math.min(99,(a.n||3)+ +i));
 else if(k==='u')a.u=i;
 else if(k==='pre'){a.n=parseInt(i);a.u=i.slice(-1)}
 else if(k==='m')a.m=i;
 else if(k==='now'){if(acRun(true))sv();R();return}
 else if(k==='undo'){if(ACU){u.notes=[...ACU.list,...u.notes];ACU=null;sv();R();toast('Заметки возвращены',{k:'ok'})}return}
 sv();R()}
function rpAuto(){try{const a=rpRun(),b=acRun();if(a||b){sv();RR()}}catch(e){}}
setInterval(()=>{if(U&&me())rpAuto()},60000);
const acBox=s=>{const a=s.ac||{},on=!!a.on,n=a.n||3,u=a.u||'d',m=a.m||'done',t=today(),cnt=acList(m,t).length,pr=[['1d','1 день'],['3d','3 дня'],['1w','Неделя'],['1m','Месяц']];
 return`<div class="acc${on?' on':''}"><div class="sw" data-a="acx" data-k="on"><span><strong>Автоочистка заметок</strong><small class="sm" style="display:block">Сама убирает выполненные заметки</small></span><b class="${on?'on':''}"></b></div>${on?`<div class="acb"><div class="rpl">Чистить каждые</div><div class="acr"><div class="rpst big"><button data-a="acx" data-k="n" data-i="-1" aria-label="Реже">−</button><b>${n}</b><button data-a="acx" data-k="n" data-i="1" aria-label="Чаще">＋</button></div><div class="ts acu">${[['d','дн.'],['w','нед.'],['m','мес.']].map(z=>`<button class="${u===z[0]?'on':''}" data-a="acx" data-k="u" data-i="${z[0]}">${z[1]}</button>`).join('')}</div></div><div class="chips" style="margin-top:10px">${pr.map(z=>`<button class="chip${n+u===z[0]?' on':''}" data-a="acx" data-k="pre" data-i="${z[0]}">${z[1]}</button>`).join('')}</div><div class="rpl">Что убирать</div><div class="chips">${[['done','Выполненные'],['old','Выполненные и просроченные']].map(z=>`<button class="chip${m===z[0]?' on':''}" data-a="acx" data-k="m" data-i="${z[0]}">${z[1]}</button>`).join('')}</div><p class="sm rpn">Следующая чистка: <b>${fd(acNextD(a))}</b>. Сейчас под очистку подходит: <b>${cnt}</b>. Заметки с повтором и выполненные сегодня не трогаем.</p><button class="btn ghost" data-a="acx" data-k="now">Очистить сейчас</button></div>`:''}</div>`};
'''
rep("function NEWF(){",CODE+"function NEWF(){")
rep("function NEWF(){if(DU.cur===null){DU.u=[];DU.r=[];DU.cur=dSnap()}return","function NEWF(){if(DU.cur===null){DU.u=[];DU.r=[];DU.cur=dSnap();RPO=false}RPT='dr';RPC=dr.rp||null;return")
# форма новой заметки: строка «Повтор» после категорий
rep("</button>`).join('')}</div><div class=\"sm\" style=\"margin:12px 0 0\">План</div>${dr.i.map(","</button>`).join('')}</div>${rpRow()}<div class=\"sm\" style=\"margin:12px 0 0\">План</div>${dr.i.map(")
rep("due:dr.d,dtm:dr.d&&TM()?(dr.dt||''):'',cat:cats()","...(dr.rp?{rp:rpFin(dr.rp,dr.d)}:{}),due:dr.d,dtm:dr.d&&TM()?(dr.dt||''):'',cat:cats()")
# окно редактирования
rep("${o.cat||''}<div class=\"sm\" style=\"margin:12px 0 0\">План</div>${planRows(o.tasks)}","${o.cat||''}${o.rpb?rpRow():''}<div class=\"sm\" style=\"margin:12px 0 0\">План</div>${planRows(o.tasks)}")
rep("EDA={id,list:(x.at||[]).map(a=>({...a})),rm:[],open:false};ATM=null;openD(edHTML({id,sv:'esv',del:1,","EDA={id,list:(x.at||[]).map(a=>({...a})),rm:[],open:false};ATM=null;RPT='ed';RPC=x.rp?JSON.parse(JSON.stringify(x.rp)):null;RPO=false;EDR={id};openD(edHTML({id,sv:'esv',del:1,rpb:1,")
rep("if(nt.tasks.length)done(nt);if(EDA&&!EDA.msg&&String(EDA.id)===String(nt.id)){","if(nt.tasks.length)done(nt);if(EDR&&String(EDR.id)===String(nt.id)){if(RPC&&RPT==='ed')nt.rp=rpFin(RPC,nt.due,nt.rp);else delete nt.rp;EDR=null}if(EDA&&!EDA.msg&&String(EDA.id)===String(nt.id)){")
# страница заметки
rep("${x.due||(x.at||[]).length?`<div class=\"ndm\">","${x.due||x.rp||(x.at||[]).length?`<div class=\"ndm\">${x.rp?`<span class=\"npill\"><span style=\"color:var(--acc);display:flex\">${IC('repeat',18)}</span>${E(rpTxt(x.rp))}</span>`:''}")
# обработчики
rep("else if(a==='tab'){RMC={};","else if(a==='rpx'){rpAct(b.dataset.k,b.dataset.i);return}\n else if(a==='acx'){acAct(b.dataset.k,b.dataset.i);return}\n else if(a==='tab'){RMC={};")
rep("if(m==='atl'){ATL[t.dataset.g]=t.value;return}if(m==='epn'","if(m==='rped'){if(RPC){RPC.ev=t.value;if(RPT==='dr')dr.rp=RPC;const n=document.querySelector('#rpw .rpn');if(n)n.textContent=rpHint()}return}if(m==='atl'){ATL[t.dataset.g]=t.value;return}if(m==='epn'")
# настройки
rep("${SW('ad','Автоудаление после выполнения',s.a==='d')}</div>","${SW('ad','Автоудаление после выполнения',s.a==='d')}${acBox(s)}</div>")
# автозапуск
rep("setTimeout(afterLogin,600)}schedN();applyPending();openPend();RR()},eToast));","setTimeout(afterLogin,600)}schedN();applyPending();openPend();rpAuto();RR()},eToast));")
# CSS
rep("/*IMGD-CSS-END*/","""/* 1.1.5.0: повторы и автоочистка */
.rpw{margin:12px 0 0;border:1px solid var(--bd);border-radius:18px;background:var(--en);overflow:hidden;transition:border-color .2s,box-shadow .2s}
.rpw.on{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc) inset}
.rph{display:flex;align-items:center;gap:12px;width:100%;padding:11px 14px;text-align:left;color:var(--fg);cursor:pointer}
.rpi{width:36px;height:36px;border-radius:12px;display:grid;place-items:center;background:var(--card);color:var(--sub);flex:none;transition:background .2s,color .2s}
.rpw.on .rpi{background:linear-gradient(135deg,#FFC400,#ff9d00);color:#1a1408}
.rpt{flex:1;display:flex;flex-direction:column;min-width:0}.rpt small{color:var(--sub);font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rpc{display:flex;color:var(--sub);transition:transform .25s}.rpw.open .rpc{transform:rotate(90deg)}
.rpb{padding:2px 14px 14px;border-top:1px solid var(--bd)}.rpb.ani{animation:rpin .28s ease}
@keyframes rpin{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
.rpl{font-size:12px;letter-spacing:.05em;text-transform:uppercase;color:var(--sub);margin:14px 0 6px;font-weight:700}
.rpch{flex-wrap:wrap}.rpcu{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.rpst{display:inline-flex;align-items:center;border-radius:14px;background:var(--card);border:1px solid var(--bd)}
.rpst button{width:40px;height:40px;font-size:20px;color:var(--acc);font-weight:700;cursor:pointer}
.rpst b{min-width:34px;text-align:center;font-size:18px}
.rpst.big button{width:50px;height:50px;font-size:24px}.rpst.big b{min-width:54px;font-size:28px}
.rpwd{display:grid;grid-template-columns:repeat(7,1fr);gap:5px}
.rpd{width:100%;max-width:46px;aspect-ratio:1;border-radius:50%;background:var(--card);border:1px solid var(--bd);font-weight:600;font-size:13px;color:var(--fg);cursor:pointer;transition:background .15s,transform .15s}
.rpd.on{background:var(--acc);color:#1a1408;border-color:transparent;transform:scale(1.06)}
.rped input{margin-top:8px;padding:10px 12px;border-radius:12px;border:1px solid var(--bd);background:var(--card);color:var(--fg)}
.rpn{margin:10px 0 0}.rpoff{margin-top:10px;color:var(--bad)}
.acc{border-radius:20px;margin:8px 0;transition:background .25s}
.acc.on{background:linear-gradient(135deg,rgba(255,196,0,.15),rgba(255,120,0,.05))}
.acc .chips,.rpb .chips{flex-wrap:wrap;overflow:visible}
.acc .sw strong{display:block}
.acb{padding:0 16px 16px;animation:rpin .3s ease}
.acr{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
#toasts .tund{pointer-events:auto;margin-left:10px;padding:4px 10px;border-radius:10px;background:rgba(255,255,255,.18);color:inherit;font-weight:700;cursor:pointer}
/*IMGD-CSS-END*/""")
open(P,'w',encoding='utf8').write(s);print('ok E')

# 1.1.5.0, часть F: новый интерфейс повтора и автоочистки (одна серая строка), русские падежи, значок 🔁
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:100]); s=s.replace(old,new)

# --- 1. блок логики повтора + интерфейс
a=s.index('let RPC=null'); b=s.index('function rpRun(){')
NEW=r'''let RPC=null,RPO=false,RPT='dr',EDR=null,ACU=null;
/* русские падежи: Каждый 1 день / Каждые 2 дня / Каждые 5 дней / Каждую 1 неделю / Каждые 4 месяца */
const RPN={d:['день','дня','дней','m'],w:['неделя','недели','недель','f'],m:['месяц','месяца','месяцев','m'],y:['год','года','лет','m'],c:['век','века','веков','m']},
rpK=n=>{const a=n%100,b=n%10;return a>=11&&a<=14?2:b===1?0:b>=2&&b<=4?1:2},
rpLab=(n,u)=>rpK(n)===0?(RPN[u][3]==='f'?'Каждую':'Каждый'):'Каждые',
rpUn=(n,u)=>{const k=rpK(n);return k===0&&RPN[u][3]==='f'?'неделю':RPN[u][k]},
rpTxt=r=>{if(!r||!r.u)return'Не повторяется';const n=r.n||1;return rpLab(n,r.u)+' '+n+' '+rpUn(n,r.u)+(r.tm?' в '+r.tm:'')},
rpNext=(a,r)=>{const d=new Date(a+'T12:00'),n=Math.max(1,r.n||1);
 if(r.u==='d'){d.setDate(d.getDate()+n);return ym(d)}
 if(r.u==='w'){d.setDate(d.getDate()+7*n);return ym(d)}
 const y=d.getFullYear()+(r.u==='y'?n:r.u==='c'?n*100:0),m=d.getMonth()+(r.u==='m'?n:0),t=new Date(y,m,1,12),dim=new Date(t.getFullYear(),t.getMonth()+1,0).getDate();t.setDate(Math.min(r.dd||d.getDate(),dim));return ym(t)},
rpFin=(r,due,old)=>{const o={u:r.u,n:r.n||1,ek:'c',w:1,l:0};if(r.tm)o.tm=r.tm;
 const a=due||(old&&old.a)||today();o.a=a;o.dd=+a.slice(8);o.k=old&&old.k?old.k:1;o.s=old&&old.s?old.s:Math.floor(Math.random()*1e9)+1;return o},
/* одна серая строка: слева значок повтора (нажали - включили), справа «Каждый [1] [день] [--:--]» */
rpRow=()=>{const r=RPC,on=!!r,n=on?r.n||1:1,u=on?r.u:'d';
 return`<div class="rpw${on?' on':''}" id="rpw"><div class="rpt1"><button class="rpi" data-a="rpx" data-k="tog" type="button" aria-label="Повтор" title="Повтор">${IC('repeat',20)}</button><div class="rpx"><div class="rpxi"><span class="rpa" id="rpa">${rpLab(n,u)}</span><input class="rpc1 rpn1" type="number" inputmode="numeric" min="1" max="99" value="${n}" data-m="rpn" aria-label="Сколько"><button class="rpc1 rpub" data-a="rpx" data-k="ud" type="button"><span id="rpun">${rpUn(n,u)}</span>${IC('chev',14)}</button><input class="rpc1 rpt2" type="time" data-m="rptm" value="${E(on&&r.tm||'')}" aria-label="Время"></div></div></div><div class="rpdw" id="rpdw"><div class="rpdl"><div class="rpdi">${Object.keys(RPN).map(k=>`<button data-a="rpx" data-k="u" data-i="${k}" class="${k===u?'on':''}" type="button">${rpUn(n,k)}</button>`).join('')}</div></div></div></div>`};
function rpPaint(){const w=document.getElementById('rpw');if(!w)return;const r=RPC,n=r?r.n||1:1,u=r?r.u:'d';w.classList.toggle('on',!!r);
 const a=w.querySelector('#rpa'),un=w.querySelector('#rpun'),ni=w.querySelector('input[data-m=rpn]');if(a)a.textContent=rpLab(n,u);if(un)un.textContent=rpUn(n,u);
 w.querySelectorAll('.rpdl button').forEach(b=>{b.textContent=rpUn(n,b.dataset.i);b.classList.toggle('on',b.dataset.i===u)});if(ni&&document.activeElement!==ni)ni.value=n;
 if(!r){const d=document.getElementById('rpdw');if(d)d.classList.remove('open')}}
function rpAct(k,i){
 if(k==='tog')RPC=RPC?null:{u:'d',n:1,tm:''};
 else{if(!RPC)return;const d=document.getElementById('rpdw');
  if(k==='ud'){if(d)d.classList.toggle('open');return}
  if(k==='u'){RPC.u=i;if(d)d.classList.remove('open')}}
 if(RPT==='dr')dr.rp=RPC;rpPaint()}
'''
s=s[:a]+NEW+s[b:]

# --- 2. движок: время и век
rep("c={...x,id,done:false,rp:{...r,a:a2,k:k2},","c={...x,id,done:false,rp:{...r,a:a2,k:k2},...(r.tm?{dtm:r.tm}:{}),")
rep("due:x.due?a2:'',time:new Date().toTimeString().slice(0,5)};","due:x.due||r.tm?a2:'',time:new Date().toTimeString().slice(0,5)};")

# --- 3. автоочистка: интерфейс и действия
a=s.index('const acBox='); b=s.index('function NEWF(){')
ACB=r'''const acInfo=s=>{const a=s.ac||{};return a.on?'Следующая чистка: <b>'+fd(acNextD(a))+'</b> · <button class="lnk" data-a="acx" data-k="now" type="button">Очистить сейчас</button>':''},
acBox=s=>{const a=s.ac||{},on=!!a.on,n=a.n||3,u=a.u||'d';
 return`<div class="acc${on?' on':''}" id="acw"><div class="sw acs" data-a="acx" data-k="on"><span>Автоочистка заметок</span><b class="${on?'on':''}"></b></div><div class="acx"><div class="acxi"><div class="rpt1"><span class="rpa" id="aca">${rpLab(n,u)}</span><input class="rpc1 rpn1" type="number" inputmode="numeric" min="1" max="99" value="${n}" data-m="acn" aria-label="Сколько"><button class="rpc1 rpub" data-a="acx" data-k="ud" type="button"><span id="acun">${rpUn(n,u)}</span>${IC('chev',14)}</button></div><div class="rpdw" id="acdw"><div class="rpdl"><div class="rpdi">${['d','w','m'].map(k=>`<button data-a="acx" data-k="u" data-i="${k}" class="${k===u?'on':''}" type="button">${rpUn(n,k)}</button>`).join('')}</div></div></div><p class="sm acn" id="acnx">${acInfo(s)}</p></div></div></div>`};
function acPaint(){const u=me(),el=document.getElementById('acw');if(!u||!el)return;const a=u.s.ac||{},on=!!a.on,n=a.n||3,w=a.u||'d';el.classList.toggle('on',on);const sw=el.querySelector('.acs b');if(sw)sw.classList.toggle('on',on);
 const t1=el.querySelector('#aca'),t2=el.querySelector('#acun'),ni=el.querySelector('input[data-m=acn]'),nx=el.querySelector('#acnx');if(t1)t1.textContent=rpLab(n,w);if(t2)t2.textContent=rpUn(n,w);if(ni&&document.activeElement!==ni)ni.value=n;if(nx)nx.innerHTML=acInfo(u.s);
 el.querySelectorAll('.rpdl button').forEach(b=>{b.textContent=rpUn(n,b.dataset.i);b.classList.toggle('on',b.dataset.i===w)});if(!on){const d=el.querySelector('#acdw');if(d)d.classList.remove('open')}}
'''
s=s[:a]+ACB+s[b:]
a=s.index('function acAct('); b=s.index('function rpAuto(')
ACT=r'''function acAct(k,i){const u=me();if(!u)return;const a=u.s.ac||(u.s.ac={on:0,n:3,u:'d',m:'done',l:''}),d=document.getElementById('acdw');
 if(k==='ud'){if(d)d.classList.toggle('open');return}
 if(k==='now'){if(acRun(true))sv();acPaint();return}
 if(k==='undo'){if(ACU){u.notes=[...ACU.list,...u.notes];ACU=null;sv();R();toast('Заметки возвращены',{k:'ok'})}return}
 if(k==='on'){a.on=a.on?0:1;if(a.on)a.l=today();if(d)d.classList.remove('open')}
 else if(k==='u'){a.u=i;if(d)d.classList.remove('open')}
 sv();acPaint()}
'''
s=s[:a]+ACT+s[b:]

# --- 4. поля ввода
rep("if(m==='rped'){if(RPC){RPC.ev=t.value;if(RPT==='dr')dr.rp=RPC;const n=document.querySelector('#rpw .rpn');if(n)n.textContent=rpHint()}return}",
"if(m==='rpn'){if(RPC){const v=parseInt(t.value);RPC.n=v>=1?Math.min(99,v):1;if(RPT==='dr')dr.rp=RPC;rpPaint()}return}if(m==='rptm'){if(RPC){RPC.tm=t.value||'';if(RPT==='dr')dr.rp=RPC}return}if(m==='acn'){const A=u.s.ac;if(A){const v=parseInt(t.value);A.n=v>=1?Math.min(99,v):1;sv();acPaint()}return}")

# --- 5. значок на карточках
rep("${x.due?`<span class=\"bd ${od?'od':''}\">📅 ${x.due.slice(8)}.${x.due.slice(5,7)}${x.dtm&&TM()?' '+x.dtm:''}</span>`:''}","${x.due?`<span class=\"bd ${od?'od':''}\">📅 ${x.due.slice(8)}.${x.due.slice(5,7)}${x.dtm&&TM()?' '+x.dtm:''}</span>`:''}${x.rp?'<span class=\"bd\" title=\"Повторяется\">🔁</span>':''}")
rep("${na?`<button class=\"bd ndb\" data-a=\"natt\" data-i=\"${x.id}\" aria-label=\"Файлы и ссылки\">📎${na}</button>`:''}${hp?`<button class=\"arrb\"","${x.rp?'<span class=\"bd ndb\" title=\"Повторяется\">🔁</span>':''}${na?`<button class=\"bd ndb\" data-a=\"natt\" data-i=\"${x.id}\" aria-label=\"Файлы и ссылки\">📎${na}</button>`:''}${hp?`<button class=\"arrb\"")

# --- 6. CSS
a=s.index('/* 1.1.5.0: повторы и автоочистка */'); b=s.index('#toasts .tund')
b=s.index('}',b)+1
CSS='''/* 1.1.5.0: повторы и автоочистка (одна серая строка) */
.rpw{margin:12px 0 0;border-radius:16px;background:var(--en);padding:6px}
.rpt1{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.rpi{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--card);color:var(--sub);flex:none;cursor:pointer;transition:background .25s,color .25s,transform .2s}
.rpi:active{transform:scale(.92)}.rpw.on .rpi{background:linear-gradient(135deg,#FFC400,#ff9d00);color:#1a1408}
.rpx{display:flex;min-width:0;max-width:0;opacity:0;overflow:hidden;transition:max-width .4s cubic-bezier(.2,.8,.2,1),opacity .25s}
.rpw.on .rpx{max-width:640px;opacity:1}
.rpxi{display:flex;align-items:center;gap:6px;padding-left:4px;white-space:nowrap}
.rpa{color:var(--sub);font-size:15px;padding:0 2px}
.rpc1{height:40px;padding:0 10px;border-radius:12px;background:var(--card);border:1px solid var(--bd);color:var(--fg);font:inherit;font-weight:600;text-align:center;min-width:44px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:4px}
.rpn1{width:54px;padding:0 4px;-moz-appearance:textfield;cursor:text}
.rpn1::-webkit-inner-spin-button,.rpn1::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}
.rpt2{width:94px;padding:0 6px;color-scheme:dark}
.rpub svg{transition:transform .25s}
.rpdw{display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .3s cubic-bezier(.2,.8,.2,1),opacity .22s}
.rpdw.open{grid-template-rows:1fr;opacity:1}
.rpdl{overflow:hidden;min-height:0}
.rpdi{display:flex;flex-wrap:wrap;gap:6px;padding:8px 2px 4px}
.rpdi button{padding:8px 14px;border-radius:12px;background:var(--card);border:1px solid var(--bd);color:var(--fg);font:inherit;font-size:14px;cursor:pointer;transition:background .15s}
.rpdi button.on{background:var(--acc);color:#1a1408;border-color:transparent;font-weight:700}
.rpw .rpt1{flex-wrap:nowrap}
.rpxi{gap:4px}.rpa{font-size:14px}
.rpc1{height:38px;padding:0 8px;font-size:14px;min-width:0}
.rpn1{width:44px}.rpt2{width:84px}
@media(max-width:430px){.rpub svg{display:none}.rpa{font-size:13px}.rpt2{width:76px;padding:0 4px}.rpn1{width:40px}.rpc1{padding:0 6px}}
.acc{border-radius:16px;margin:2px 0}
.acs{padding-bottom:0}
.acx{display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .35s cubic-bezier(.2,.8,.2,1),opacity .25s}
.acc.on .acx{grid-template-rows:1fr;opacity:1}
.acxi{overflow:hidden;min-height:0;padding:0 2px}
.acxi>.rpt1{padding-top:10px}
.acn{margin:8px 0 4px;min-height:18px}
.lnk{color:var(--acc);font:inherit;font-weight:700;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
#toasts .tund{pointer-events:auto;margin-left:10px;padding:4px 10px;border-radius:10px;background:rgba(255,255,255,.18);color:inherit;font-weight:700;cursor:pointer}'''
s=s[:a]+CSS+s[b:]
open(P,'w',encoding='utf8').write(s);print('ok F')

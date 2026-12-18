# 1.1.5.7 патч A (УЖЕ ПРИМЕНЁН, не запускать): безопасность, время, «назад», строка повтора
P='/home/claude/p/www/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,('count',n,cnt,old[:90]); s=s.replace(old,new)

# --- 1. БЕЗОПАСНОСТЬ ---
# аватарка: только data:image base64 (safeImg), иначе буква
rep('return u&&u.av?`<img class="av" data-u="${u.uid||\'\'}" style="width:${z}px;height:${z}px;${fs}" src="${u.av}">`',
    'return u&&safeImg(u.av)?`<img class="av" data-u="${E(u.uid||\'\')}" style="width:${z}px;height:${z}px;${fs}" src="${safeImg(u.av)}">`')
# просмотр файла-картинки: строго safeImg
rep('<img src="${f.d}" alt="">','<img src="${safeImg(f.d)}" alt="">')
# CSP: запрещает inline-обработчики (onerror=...), плагины и <base>
rep('<meta name="theme-color" content="#0b0b12">',
    '<meta name="theme-color" content="#0b0b12">\n<meta http-equiv="Content-Security-Policy" content="default-src \'self\' https: data: blob: ws: wss:; script-src \'self\' \'unsafe-inline\' https://www.gstatic.com https://apis.google.com; script-src-attr \'none\'; style-src \'self\' \'unsafe-inline\' https://fonts.googleapis.com; object-src \'none\'; base-uri \'none\'; form-action \'none\'">')
# окно диагностики: кнопки без inline onclick (иначе CSP их блокирует)
rep('<button onclick="location.reload()" style=','<button id="pmdr" style=')
rep('<button onclick="document.getElementById(\\\'pmdiag\\\').remove()" style=','<button id="pmdx" style=')
rep("try{if(!o.open)o.showModal()}catch(x){o.setAttribute('open','')}}",
    "try{if(!o.open)o.showModal()}catch(x){o.setAttribute('open','')}var b1=o.querySelector('#pmdr'),b2=o.querySelector('#pmdx');if(b1)b1.onclick=function(){location.reload()};if(b2)b2.onclick=function(){o.remove()}}")

# --- 2. ВРЕМЯ ---
# пояс по умолчанию: как на телефоне; ручной выбор помечается s.tzm
rep("tzv=()=>(me()&&me().s.tz)||'Europe/Moscow',",
    "tzv=()=>{const z=me()&&me().s;if(z&&z.tzm&&z.tz&&z.tz!=='auto')return z.tz;try{return Intl.DateTimeFormat().resolvedOptions().timeZone||'Europe/Moscow'}catch(e){return'Europe/Moscow'}},")
rep("const TZS=[['Europe/Kaliningrad'","const TZS=[['auto','Авто (как на телефоне)'],['Europe/Kaliningrad'")
rep("${(s.tz||'Europe/Moscow')===z[0]?'selected':''}","${(s.tzm&&s.tz?s.tz:'auto')===z[0]?'selected':''}")
rep("else if(m==='tz'){u.s.tz=t.value;sv();R()}","else if(m==='tz'){u.s.tz=t.value;u.s.tzm=t.value==='auto'?0:1;sv();R()}")
# серверное время сообщения: sts (клиентский ts остаётся для порядка запроса)
rep("{ty:'req',act,st:'p',f:u.uid,ts,k:[],x:''}","{ty:'req',act,st:'p',f:u.uid,ts,sts:serverTimestamp(),k:[],x:''}")
rep("dn:false,ts,due:'',...(at.length?{at}:{}),fw:","dn:false,ts,sts:serverTimestamp(),due:'',...(at.length?{at}:{}),fw:")
rep("b.set(r,{f:u.uid,x:t,k,dn:false,ts,due:cmp.d||'',dtm,","b.set(r,{f:u.uid,x:t,k,dn:false,ts,sts:serverTimestamp(),due:cmp.d||'',dtm,")
# чтение: время = серверное, если есть; сортировка по нему
rep("q=>{MS=q.docs.map(d=>({id:d.id,...d.data()}));",
    "q=>{MS=q.docs.map(d=>{const x=d.data({serverTimestamps:'estimate'});if(x.sts&&x.sts.toMillis)x.ts=x.sts.toMillis();delete x.sts;return{id:d.id,...x}}).sort((a,b)=>a.ts-b.ts);")
# сверка часов чаще: при возврате на вкладку и появлении сети
rep("function syncClk(force){","addEventListener('online',()=>{try{syncClk(true)}catch(e){}});document.addEventListener('visibilitychange',()=>{if(!document.hidden)try{syncClk()}catch(e){}});\nfunction syncClk(force){")
rep("if(!force&&Date.now()-LCK<3e5)return;","if(!force&&Date.now()-LCK<12e4)return;")

# --- 3. «НАЗАД»: стек мест ---
old=s[s.index('function backStep(){'):s.index('let BKT=0;')]
new='''let STK=[],NAVR=0;
const navSig=()=>[tab,ch||'',nid==null?'':nid,nnew?1:0,acs||'',ncat||''].join('|');
function navTrack(){try{if(!me())return;const sg=navSig(),top=STK[STK.length-1],st={sg,t:tab,ch,nid,nnew,acs,ncat,sd,cx,ca:+ca,cm:+cm};
 if(!top){STK=[st];return}
 if(NAVR){NAVR=0;STK[STK.length-1]=st;return}
 const cv=e=>{e.sd=sd;e.cx=cx;e.ca=+ca;e.cm=+cm};
 if(top.sg===sg){cv(top);return}
 if(STK.length>1&&STK[STK.length-2].sg===sg){STK.pop();cv(STK[STK.length-1]);return}
 STK.push(st);if(STK.length>40)STK.shift()}catch(e){}}
setInterval(navTrack,120);
function navApply(e){NAVR=1;tab=e.t;acs=e.acs;nid=e.nid;nnew=e.nnew;ncat=e.ncat;err='';sd=e.sd;cx=e.cx;ca=new Date(e.ca);cm=new Date(e.cm);
 if(e.t==='s'&&e.ch&&(!String(e.ch).startsWith('g_')||GR.some(g=>'g_'+g.id===e.ch)))openChat(e.ch);else openChat(null)}
/* «Назад»: окно -> меню -> предыдущее место (вкладка, чат, день календаря, заметка) -> подсказка «ещё раз» */
function backStep(){const d=$('#dlg');if(d&&d.open){d.close();return true}
 if(MNU){MNU=false;R();return true}
 if(!me())return false;
 navTrack();
 if(STK.length>1){if(BZ)return true;STK.pop();const e=STK[STK.length-1];go(()=>navApply(e),-1);return true}
 if(subOpen()){go(()=>subClose(),-1);return true}
 if(tab!=='m'){go(()=>{tab='m'},-1);return true}
 return false}
'''
s=s.replace(old,new)

# --- 4. СТРОКА ПОВТОРА: по правому краю, «Не повторять», значок времени ---
rep('</div></div></div><div class="rpdw" id="rpdw">','</div></div><span class="rpoff">Не повторять</span></div><div class="rpdw" id="rpdw">')
rep('.rpa,.rpn1,.rpub,.rpt2{flex:none}',
 '''.rpa,.rpn1,.rpub,.rpt2{flex:none}
.rpw .rpt1{gap:8px}
.rpw .rpx{flex:1 1 0;justify-content:flex-end}
.rpw.on .rpx{flex:1 1 auto}
.rpw .rpxi{margin-left:auto;justify-content:flex-end;padding:0}
.rpoff{margin-left:auto;padding:0 12px 0 4px;color:var(--sub);font-size:14px;white-space:nowrap;max-width:160px;overflow:hidden;transition:opacity .25s,max-width .3s,padding .3s}
.rpw.on .rpoff{opacity:0;max-width:0;padding:0}
.rpw .rpt2{width:auto;min-width:112px;padding:0 10px}
.rpw .rpt2::-webkit-calendar-picker-indicator{margin:0 0 0 4px;padding:0;opacity:.75;cursor:pointer}
@media(max-width:430px){.rpw .rpt2{min-width:94px;padding:0 6px;font-size:13px}}''')
open(P,'w',encoding='utf-8').write(s)
print('ok',len(s))

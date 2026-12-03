#!/usr/bin/env python3
"""ОДНОРАЗОВЫЙ патч 1.1.4.1 (повторно НЕ запускать, уже применён): сортировка пунктов плана по времени, плавное раскрытие плана,
календарь -> страница заметки, ссылки, дата на странице заметки кликабельна, убрана кнопка «Отметить выполненной», монеты за огонёк, версия."""
import re,json
p='www/index.html'; t=open(p,encoding='utf8').read()
def rep(o,n,c=1):
    global t
    assert t.count(o)==c,(o[:70],t.count(o)); t=t.replace(o,n)
# --- 1. сортировка пунктов по времени (только показ; индексы j остаются настоящими) ---
rep("const itm=t=>{if(!t)return'';",
 "let NFROM=null;const tsO=a=>(a||[]).map((t,j)=>[t,j]).sort((p,q)=>{const x=(p[0]&&p[0].tm)||'',y=(q[0]&&q[0].tm)||'';if(!x&&!y)return p[1]-q[1];if(!x)return 1;if(!y)return-1;return x<y?-1:x>y?1:p[1]-q[1]}),\n LK=s=>E(s).replace(/https?:\\/\\/[^\\s<]*[^\\s<.,;:!?)\\]]/g,u=>`<span class=\"al\" role=\"link\" data-a=\"atlk\" data-u=\"${u}\">${u}</span>`);\nconst itm=t=>{if(!t)return'';")
for old,new in [
 ("${x.tasks.map((t2,j)=>`<div class=\"tk","${tsO(x.tasks).map(([t2,j])=>`<div class=\"tk"),
 ("${x.tasks.map((t,j)=>`<div class=\"tk","${tsO(x.tasks).map(([t,j])=>`<div class=\"tk"),
 ("${tasks.map((t,j)=>`<div class=\"tk","${tsO(tasks).map(([t,j])=>`<div class=\"tk"),
 ("${x.k.map((t,j)=>`<div class=\"tk","${tsO(x.k).map(([t,j])=>`<div class=\"tk"),
 ("${(m.k||[]).map((t,j)=>`<div class=\"tk","${tsO(m.k).map(([t,j])=>`<div class=\"tk")]:
    assert old in t,old; t=t.replace(old,new)
# --- 2. плавное раскрытие/закрытие плана ---
A="${ex&&hp?`<div class=\"tplan\">"; END=".join('')}</div>`:''}"
n=0
while A in t:
    i=t.index(A); j=t.index(END,i)
    seg=t[i:j+len(END)]
    seg2=seg.replace(A,"${hp?`<div class=\"tpw${ex?' on':''}\"><div class=\"tpi\"><div class=\"tplan\">",1).replace(END,".join('')}</div></div></div>`:''}")
    t=t[:i]+seg2+t[j+len(END):]; n+=1
assert n==3,n
rep("else if(a==='hexp'){if(EXP.has(i)){const pl2=b.closest('.tw,.ccd')&&b.closest('.tw,.ccd').querySelector('.tplan'),ar=b.querySelector('.arr');if(ar)ar.classList.remove('on');if(pl2&&!pl2.classList.contains('out')){pl2.classList.add('out');setTimeout(()=>{EXP.delete(i);RR()},190);return}EXP.delete(i)}else EXP.add(i)}",
    "else if(a==='hexp'){if(EXP.has(i))EXP.delete(i);else EXP.add(i)}")
# --- 3. календарь -> страница заметки (и назад в календарь) ---
rep("a==='nopen'){saveQ();await go(()=>{nid=i},1);return}","a==='nopen'){saveQ();await go(()=>{NFROM=tab!=='n'?tab:null;if(tab!=='n'){tab='n';acs=null;nnew=false;ncat=null}nid=i},1);return}")
rep("else if(a==='nback'){await go(()=>{nid=null},-1);return}",
    "else if(a==='ndate'){const x=u.notes.find(y=>String(y.id)===i);if(!x||!x.due)return;await go(()=>{tab='c';acs=null;nid=null;nnew=false;NFROM=null;calSet(x.due)},1);return}\n else if(a==='nback'){await go(()=>{nid=null;if(NFROM){tab=NFROM;NFROM=null}},-1);return}")
rep("sv();await go(()=>{nid=null},-1)}return}","sv();await go(()=>{nid=null;if(NFROM){tab=NFROM;NFROM=null}},-1)}return}")
rep("await go(()=>{tab='n';acs=null;nnew=false;ncat=null;nid=x.id},1);return}","await go(()=>{NFROM='c';tab='n';acs=null;nnew=false;ncat=null;nid=x.id},1);return}")
# вся шапка карточки в календаре открывает заметку (чужая/общая - чат)
rep("data-key=\"${sh?'s':'c'}${x.id}\"><div class=\"hd\"><button class=\"circ ${x.done?'on':''}\" data-a=\"${sh?'sc':'circ'}\"",
    "data-key=\"${sh?'s':'c'}${x.id}\"><div class=\"hd\" ${sh?`data-a=\"ilink\" data-i=\"${x.id}\" data-s=\"1\"`:`data-a=\"nopen\" data-i=\"${x.id}\"`} style=\"cursor:pointer\"><button class=\"circ ${x.done?'on':''}\" data-a=\"${sh?'sc':'circ'}\"")
# --- 4. страница заметки ---
rep("<button class=\"btn ndb ${x.done?'ghost':''}\" data-a=\"circ\" data-i=\"${x.id}\">${x.done?'Вернуть в работу':'Отметить выполненной'}</button>","")
rep("<span class=\"npill${od?' od':''}\"><span style=\"color:var(--acc);display:flex\">${IC('cal',18)}</span>${fd(x.due)}",
    "<button class=\"npill${od?' od':''}\" data-a=\"ndate\" data-i=\"${x.id}\" aria-label=\"Показать в календаре\"><span style=\"color:var(--acc);display:flex\">${IC('cal',18)}</span>${fd(x.due)}")
rep("${cd(x)?`<b>${cd(x)}</b>`:''}</span>`:''}${(x.at||[]).length?`<span class=\"npill\">📎","${cd(x)?`<b>${cd(x)}</b>`:''}</button>`:''}${(x.at||[]).length?`<span class=\"npill\">📎")
rep("${x.body?`<p class=\"nbody\">${E(x.body)}</p>`:''}","${x.body?`<p class=\"nbody\">${LK(x.body)}</p>`:''}")
# текст пунктов на странице заметки (ndl) со ссылками
i=t.index("<div class=\"ndl\">"); j=t.index("<span>${E(t.text)}</span>",i); t=t[:j]+"<span>${LK(t.text)}</span>"+t[j+len("<span>${E(t.text)}</span>"):]
# --- 5. монеты ---
rep("let c=1;if(f.n%10===0)c+=2;if(f.n%100===0)c+=10;","let c=3;if(f.n%10===0)c=15;if(f.n%100===0)c=50;")
rep("Монеты: +1 за каждый день с заметкой, +2 за каждые 10 дней подряд, +10 за каждые 100, +1 за каждого нового друга.","Монеты: +3 за каждый день с заметкой (огонёк), +15 за каждый 10-й день подряд, +50 за каждый 100-й, +1 за каждого нового друга.")
# --- 6. CSS ---
CSS="""/*1.1.4.1-CSS*/
.tpw{display:grid;grid-template-rows:0fr;opacity:0;transition:grid-template-rows .34s cubic-bezier(.2,.8,.2,1),opacity .26s ease}
.tpw.on{grid-template-rows:1fr;opacity:1}
.tpi{overflow:hidden;min-height:0}
.tpw:not(.on) .tpi{visibility:hidden;transition:visibility 0s .34s}
.tpw .tplan{animation:none}
@media (prefers-reduced-motion:reduce){.tpw{transition:none}}
button.npill{border:0;font:inherit;font-size:14px;font-weight:600;color:inherit;cursor:pointer;transition:transform .15s,background .15s}
button.npill:active{transform:scale(.97)}button.npill:hover{background:rgba(127,127,127,.22)}
button.npill.od{color:#e5484d}
.al{color:var(--acc);text-decoration:underline;cursor:pointer;overflow-wrap:anywhere}
/*1.1.4.1-CSS-END*/
"""
i=t.index('/*IMGD-CSS-START*/'); t=t[:i]+CSS+t[i:]
# --- 7. версия ---
NEW=["Новые украшения в магазине: сеты с фоном, рамкой аватарки, персонажем-огоньком, стилем сообщений и рамкой описания","Два особых сета «Аргентина · 10» и «Португалия · 7»: только целиком","Пункты плана сами сортируются по времени, пункты без времени идут в конце","План раскрывается и закрывается плавно","Календарь: нажатие на заметку открывает её страницу, ссылки кликабельны","Дата на странице заметки ведёт в календарь; кнопка «Отметить выполненной» убрана","Монеты: +3 за каждый огонёк, +15 за каждый 10-й день, +50 за каждый 100-й"]
rep("const VER='1.1.3.10'","const VER='1.1.4.1'")
rep("CHG={'1.1.3.10':[","CHG={'1.1.4.1':"+json.dumps(NEW,ensure_ascii=False)+",'1.1.3.10':[")
open(p,'w',encoding='utf8').write(t)
v=json.load(open('www/version.json',encoding='utf8')); v['version']='1.1.4.1'; v['notes']=['1.1.4.1: '+NEW[0]+'; '+NEW[2].lower()+'; '+NEW[3].lower()+'; '+NEW[4].lower()+'; '+NEW[6].lower()]+v['notes']
json.dump(v,open('www/version.json','w',encoding='utf8'),ensure_ascii=False,indent=2)
s=open('package.json').read().replace('"version": "1.1.3.10"','"version": "1.1.4.1"'); open('package.json','w').write(s)
s=open('www/sw.js').read().replace("pm-11310","pm-1141"); open('www/sw.js','w').write(s)
s=open('tests/h111.js',encoding='utf8').read().replace("lv:'1.1.3.10'","lv:'1.1.4.1'"); open('tests/h111.js','w',encoding='utf8').write(s)
print('ok')

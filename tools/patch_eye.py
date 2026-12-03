#!/usr/bin/env python3
"""ОДНОРАЗОВЫЙ патч 1.1.4.1 (уже применён, повторно НЕ запускать): кнопка-глазик «посмотреть на себе» рядом с покупкой на всех предметах магазина и на сетах."""
p='www/index.html'; t=open(p,encoding='utf8').read()
def rep(o,n,c=1):
    global t
    assert t.count(o)==c,(o[:70],t.count(o)); t=t.replace(o,n)
EYE="<button class=\\\"eye\\\" data-a=\\\"prv\\\" data-i=\\\"${k}\\\" aria-label=\\\"Посмотреть на себе\\\"><svg width=\\\"18\\\" height=\\\"18\\\" viewBox=\\\"0 0 24 24\\\" fill=\\\"none\\\" stroke=\\\"currentColor\\\" stroke-width=\\\"2\\\" stroke-linecap=\\\"round\\\" stroke-linejoin=\\\"round\\\"><path d=\\\"M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z\\\"/><circle cx=\\\"12\\\" cy=\\\"12\\\" r=\\\"3\\\"/></svg></button>"
EYE=EYE.replace('\\"','"')
# плитка обычного предмета: ряд [кнопка | глазик]
old="""${lock?'<span class="sm">нужен «Живой огонёк»</span>':o?(t==='set'?'<span class="own">Куплено</span>':`<button class="own${on?' on':''}" data-a="eqi" data-i="${k}">${on?'Надето ✓':'Применить'}</button>`):`<button class="buy" data-a="buy" data-i="${k}">${COIN}${pPrice(k)}</button>`}</div>`}"""
new="""<div class="shr">${lock?'<span class="sm" style="flex:1">нужен «Живой огонёк»</span>':o?(t==='set'?'<span class="own">Куплено</span>':`<button class="own${on?' on':''}" data-a="eqi" data-i="${k}">${on?'Надето ✓':'Применить'}</button>`):`<button class="buy" data-a="buy" data-i="${k}">${COIN}${pPrice(k)}</button>`}"""+EYE+"""</div></div>`}"""
rep(old,new)
# сеты
old2="""<button class="${o?'own':'buy'}" style="margin-left:auto" data-a="${o?'eqi':'buy'}" data-i="${k}">${o?'Применить':'Купить набор'}</button></div></div>`}"""
new2="""<span style="margin-left:auto;display:flex;gap:8px"><button class="${o?'own':'buy'}" data-a="${o?'eqi':'buy'}" data-i="${k}">${o?'Применить':'Купить набор'}</button>"""+EYE+"""</span></div></div>`}"""
rep(old2,new2)
# просмотр: карточка профиля с моими данными + выбранная вещь (для сета - весь сет)
rep("let EP=null;\nconst eqApply=","""function prvItem(k){const u=me();if(!u||!k)return;const d={bg:'',frame:'',skin:'',msg:'',bf:'',run:false,cm:'',...(u.dec||{})},[ty,id]=k.split(':');
 if(ty==='set')eqApply(d,'eqi',k);else if(k==='run')d.run=true;else{d[ty]=id;if(ty==='skin')d.run=true}
 const F={...U,...u,uid:U.uid,dec:d},nm=pName(k),sm=d.msg&&MSS[d.msg]?`<div style="display:flex;justify-content:flex-end;margin:12px 0 2px"><span class="mbub" style="${MSS[d.msg][2]}">Так выглядят ваши сообщения</span></div>`:'';
 openD(`<div class="sm" style="text-align:center;margin-bottom:8px">Так будет выглядеть ${ty==='set'?'сет':'с'} «${E(nm)}»</div>${pCard(F,true,'fx')}${sm}<button class="btn ghost" data-a="fx">Закрыть</button>`,'prv')}
let EP=null;
const eqApply=""")
rep("else if(a==='fx'){EDA=null;$('#dlg').close();return}","else if(a==='prv'){prvItem(i);return}\n else if(a==='fx'){EDA=null;$('#dlg').close();return}")
CSS="""/*EYE-CSS*/
.shr{display:flex;align-items:center;gap:6px}
.shr .buy,.shr .own{align-self:auto}
.eye{width:34px;height:34px;flex:0 0 34px;border-radius:10px;background:rgba(127,127,127,.2);color:var(--fg);display:inline-grid;place-items:center;margin-left:auto;transition:transform .15s,background .15s}
.eye:hover{background:rgba(127,127,127,.34)}.eye:active{transform:scale(.93)}
.shs .eye{margin-left:0}
/*EYE-CSS-END*/
"""
i=t.index('/*1.1.4.1-CSS*/'); t=t[:i]+CSS+t[i:]
open(p,'w',encoding='utf8').write(t); print('ok')

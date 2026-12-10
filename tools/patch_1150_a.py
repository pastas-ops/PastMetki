# 1.1.5.0, часть A: огоньки (режимы для других, шапка чата, окно огонька, появление на вкладках, анимации)
import re,sys
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    assert n==cnt,(n,cnt,old[:90])
    s=s.replace(old,new)

# ---- 1. чужие карточки: «На фоне» не показываем никогда
rep("const crMode=(d,key,mine)=>{if(!d||!d.run)return'';const o=mine===false&&d.co,c=o?(d.co==='r'?'':d.co):d.cm;if(CRM.includes(c))return c;const kk=o&&d.co==='r'?key+'o':key;return RMC[kk]||(RMC[kk]=CRM[Math.floor(Math.random()*CRM.length)])},",
"const CRM2=['sit','lift','name','hold'],crMode=(d,key,mine)=>{if(!d||!d.run)return'';const oth=mine===false,o=oth&&d.co,c=o?(d.co==='r'?'':d.co):d.cm,pool=oth?CRM2:CRM;if(pool.includes(c))return c;const kk=o&&d.co==='r'?key+'o':key;return RMC[kk]||(RMC[kk]=pool[Math.floor(Math.random()*pool.length)])},")

# ---- 2. серый огонёк в карточке «на фоне» не рисуем (спит у числа серии)
rep("${cm==='play'?plBox(u,true,'me'):''}","${cm==='play'&&f.lit?plBox(u,true,'me'):''}")
rep("${cm==='play'?plBox(F,mine,'c'+(F.uid||'me')+(xa?'d':'')):''}","${cm==='play'&&fireOf(F,mine).lit?plBox(F,mine,'c'+(F.uid||'me')+(xa?'d':'')):''}")

# ---- 3. окно огонька
rep('<p class="sm" style="margin:4px 0 0">Огонька «на фоне» можно зажать пальцем (или мышью): откроется это окно.</p><div class="sm" style="margin-top:10px">Положение на карточке, которую видят другие</div><div class="chips" style="flex-wrap:wrap">${[[\'\',\'Как у меня\'],[\'r\',\'Случайно\'],[\'sit\',\'На аватарке\'],[\'lift\',\'Поднимает аву\'],[\'name\',\'У ника\'],[\'hold\',\'Держит число\'],[\'play\',\'На фоне\']].map(z=>`<button class="chip ${(d.co||\'\')===z[0]?\'on\':\'\'}" data-a="frq" data-k="eqco" data-i="${z[0]}">${z[1]}</button>`).join(\'\')}</div><div class="sw" style="margin-top:10px" data-a="frq" data-k="eqfp" data-i="fp"><span>Боится курсора на других вкладках</span><b class="${d.fp?\'on\':\'\'}"></b></div>',
 '<div class="sm" style="margin-top:12px">Положение на карточке, которую видят другие</div><div class="chips" style="flex-wrap:wrap">${[...(DESK()?[[\'\',\'Как у меня\']]:[]),[\'r\',\'Случайно\'],[\'sit\',\'На аватарке\'],[\'lift\',\'Поднимает аву\'],[\'name\',\'У ника\'],[\'hold\',\'Держит число\']].map(z=>`<button class="chip ${((!DESK()&&!d.co?\'r\':d.co)||\'\')===z[0]?\'on\':\'\'}" data-a="frq" data-k="eqco" data-i="${z[0]}">${z[1]}</button>`).join(\'\')}</div><div class="sw" style="margin-top:12px" data-a="frq" data-k="eqot" data-i="ot"><span>Показывать на других вкладках</span><b class="${plOt(d)?\'on\':\'\'}"></b></div>${DESK()&&plOt(d)?`<div class="sw" style="margin-top:10px" data-a="frq" data-k="eqfp" data-i="fp"><span>Боится курсора на других вкладках</span><b class="${d.fp?\'on\':\'\'}"></b></div>`:\'\'}')
rep("else if(a==='eqfp')d.fp=!d.fp;","else if(a==='eqfp')d.fp=!d.fp;else if(a==='eqot')d.ot=!plOt(d);")

# ---- 4. шапка чата: без одиночного огонька у ника, два говорящих огонька справа от ника (ПК и телефон)
rep('<div class="tt">${nmE(F)}</div>${chfHtml(F,ch)}<button class="x" data-a="clr"','<div class="tt chtt"><span class="chn">${E(F.name)}</span>${chfHtml(F,ch)}</div><button class="x" data-a="clr"')
rep('<div class="tt" style="padding-left:6px">${nmE(CF)}</div><button class="x" data-a="clr"','<div class="tt chtt" style="padding-left:6px"><span class="chn">${E(CF.name)}</span>${chfHtml(CF,ch)}</div><button class="x" data-a="clr"')
# новый chfHtml + тикер
a=s.index("const CHF={},CHT=")
b=s.index("window.__plDbg=")
new_chf='''const CHF={},CHT=['!','?','...','♪','♥','☆','@#%','~','zzz','ы','ыыы','абв','lol','xD','>_<','^_^','*_*','#$%&','Ы?','ага','ну','хм','😂','😮','🤔','😎','👀','🔥','✨','🙃','😅','🥲','🎵','☕','🍕','🌈','💬','👋','😴','🤪','кек','чё','бр-р','ого','э-э','мяу','ура','ой'],
chfNew=()=>[{tx:'',hide:0,next:Date.now()+500+Math.random()*1200},{tx:'',hide:0,next:Date.now()+1600+Math.random()*2200}];
function chfHtml(F,ch){const du=U&&U.dec||{},df=F.dec||{},ha=!!du.run,hb=!!df.run;if(!ha&&!hb)return'';
 const fa=fireOf(U,true),fb=fireOf(F,false),both=ha&&hb,talk=both&&fa.lit&&fb.lit,S=CHF[ch]||(CHF[ch]=chfNew()),h=DESK()?34:28,
  one=(on,d,f,i)=>on?`<span class="chp" data-i="${i}"><span class="chb${talk&&S[i].tx?' on':''}">${E(talk?S[i].tx:'')}</span>${plSv(d.skin||'',!f.lit,!both?'p-sad':'p-stand',h)}</span>`:'';
 return`<span class="chf" data-ch="${E(ch)}" data-talk="${talk?1:0}">${one(ha,du,fa,0)}${one(hb,df,fb,1)}</span>`}
/* каждый огонёк говорит своё и в своё время */
setInterval(()=>{try{document.querySelectorAll('.chf').forEach(el=>{const ch=el.dataset.ch,S=CHF[ch]||(CHF[ch]=chfNew()),now=Date.now(),talk=el.dataset.talk==='1';
 el.querySelectorAll('.chp').forEach(cp=>{const i=+cp.dataset.i,st=S[i],b=cp.querySelector('.chb'),sv=cp.querySelector('svg.pl');if(!st||!b)return;
  if(!talk){st.tx='';b.className='chb';return}
  if(st.tx&&now>st.hide){st.tx='';b.className='chb';if(sv)sv.setAttribute('class','pl p-stand')}
  if(now>=st.next){const n=1+Math.floor(Math.random()*3);let t=[];for(let k=0;k<n;k++)t.push(CHT[Math.floor(Math.random()*CHT.length)]);st.tx=t.join(Math.random()<.5?'':' ').slice(0,10);st.hide=now+1500+Math.random()*700;st.next=now+2600+Math.random()*4200;
   b.textContent=st.tx;b.className='chb on';if(sv)sv.setAttribute('class','pl p-talk')}})})}catch(x){}},300);
'''
s=s[:a]+new_chf+s[b:]
# CSS шапки
a=s.index(".chf{position:absolute;right:96px")
b=s.index("/*IMGD-CSS-END*/")
css_chf='''.chtt{display:flex!important;align-items:center;min-width:0;overflow:visible!important;white-space:nowrap}
.chn{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.chf{display:inline-flex;align-items:flex-end;gap:12px;margin-left:12px;flex:none;pointer-events:none;position:relative}
.chp{position:relative;line-height:0;display:flex;align-items:flex-end}
.chf svg.pl{width:auto;overflow:visible}
.chb{position:absolute;left:50%;bottom:100%;margin-bottom:1px;transform:translate(-50%,3px) scale(.5);transform-origin:50% 100%;opacity:0;transition:opacity .15s,transform .18s cubic-bezier(.3,1.5,.5,1);max-width:90px;padding:1px 7px;border-radius:10px;background:#fff;color:#222;font-size:12px;font-weight:600;line-height:1.25;white-space:nowrap;box-shadow:0 2px 8px #0005;z-index:3}
.chb.on{opacity:1;transform:translate(-50%,0) scale(1)}
.chb::after{content:"";position:absolute;bottom:-4px;left:50%;margin-left:-4px;border:4px solid transparent;border-bottom:0;border-top-color:#fff}
.pc3.m-play{padding-bottom:66px}
'''
s=s[:a]+css_chf+s[b:]
open(P,'w',encoding='utf8').write(s)
print('ok A1')

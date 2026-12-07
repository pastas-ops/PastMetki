# Патч 1.1.4.9: физика огонька (площадки, зацеп, купол аватарки, бег, страх), огонёк на вкладках, шапка чата, настройки, рамки
import re,sys
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,'нет: '+a[:70]
    if cnt==1: assert s.count(a)==1,'не один: '+a[:70]+' '+str(s.count(a))
    s=s.replace(a,b)
# 1. движок
i=s.index('const plBox=(F,mine,key)=>');j=s.index('const ECO0=()=>')
s=s[:i]+open('/home/claude/engine.js',encoding='utf8').read()+s[j:]
# 2. константы и рисунок
rep("const PLS={},PLG=2300,PLF=26,PLL=18,PLHW=22,PLP=6;","const PLS={},PLG=2300,PLF=26,PLL=18,PLHW=22,PLP=6,PLHG=24,PLCL=18;")

rep(' legs=`<g class="pl-l1">',' sad=`<g class="pl-sd"><ellipse cx="19" cy="25" rx="3.2" ry="3.8" fill="#fff" stroke="#222" stroke-width="1"/><ellipse cx="29" cy="25" rx="3.2" ry="3.8" fill="#fff" stroke="#222" stroke-width="1"/><circle cx="19" cy="26.4" r="1.6" fill="#222"/><circle cx="29" cy="26.4" r="1.6" fill="#222"/><path d="M14.5 20.5l7-2.6M33.5 20.5l-7-2.6" stroke="#222" stroke-width="1.6" stroke-linecap="round"/><path d="M20 35q4-4 8 0" fill="none" stroke="#222" stroke-width="1.7" stroke-linecap="round"/><path d="M16.4 30q-1.8 3 0 4.6t0-4.6z" fill="#7fd3ff"/></g>`,\n hx=`<g class="pl-hx"><path d="M12.5 31q-7-9-4-27" ${st(lc[0],3.2)}/><circle cx="8.5" cy="4" r="2.7" fill="${lc[0]}"/><path d="M35.5 31q7-9 4-27" ${st(lc[1],3.2)}/><circle cx="39.5" cy="4" r="2.7" fill="${lc[1]}"/></g>`,\n legs=`<g class="pl-l1">')
rep("${c.sh==='img'?'':scared+dizzy+strain}${stars}</g>${arms}</svg>`}","${c.sh==='img'?'':scared+dizzy+strain+sad}${stars}</g>${arms}${hx}</svg>`}")
# 3. CSS
css=r"""
/* 1.1.4.9: новые позы, огонёк на вкладках, шапка чата */
.plb.plg{position:fixed;inset:0;z-index:60;border-radius:0}
.pl .pl-sd,.pl .pl-hx{display:none}
.p-flee .pl-fn,.p-hang .pl-fn,.p-bal .pl-fn,.p-sad .pl-fn{display:none}
.p-flee .pl-fs{display:inline}.p-hang .pl-ft,.p-bal .pl-ft{display:inline}.p-sad .pl-sd{display:inline}
@keyframes plbob{from{transform:translateY(0)}to{transform:translateY(-2.2px)}}
@keyframes pltk{from{transform:translateY(0) scale(1,1)}to{transform:translateY(-1.6px) scale(1.03,.97)}}
.p-run .pl-b{animation:plbob .22s ease-in-out infinite alternate}.p-flee .pl-b{animation:plbob .14s ease-in-out infinite alternate}
.p-run .pl-l1,.p-flee .pl-l1{animation:plk1 .24s ease-in-out infinite alternate}.p-run .pl-l2,.p-flee .pl-l2{animation:plk2 .24s ease-in-out infinite alternate}
.p-flee .pl-l1,.p-flee .pl-l2{animation-duration:.15s}
.p-run .pl-a1{animation:plk2 .24s ease-in-out infinite alternate}.p-run .pl-a2{animation:plk1 .24s ease-in-out infinite alternate}
.p-flee .pl-a1{animation:plfl .2s ease-in-out infinite alternate}.p-flee .pl-a2{animation:plfr .22s ease-in-out infinite alternate}
.p-hang .pl-a1,.p-hang .pl-a2{display:none}.p-hang .pl-hx{display:inline}.p-hang .pl-b{animation:none}
.p-hang .pl-l1{animation:plk1 .9s ease-in-out infinite alternate}.p-hang .pl-l2{animation:plk2 1s ease-in-out infinite alternate}
.p-bal .pl-a1{animation:plh1 .28s ease-in-out infinite alternate}.p-bal .pl-a2{animation:plh2 .31s ease-in-out infinite alternate}
.p-bal .pl-b{animation:plsh .09s linear infinite alternate}.p-bal .pl-l1{animation:plk1 .25s ease-in-out infinite alternate}.p-bal .pl-l2{animation:plk2 .27s ease-in-out infinite alternate}
.p-talk .pl-b{animation:pltk .32s ease-in-out infinite alternate}.p-talk .pl-a2{animation:plw .3s ease-in-out infinite alternate}
.p-sad .pl-b{animation:none}
.ctop{position:relative}
.chf{position:absolute;right:96px;top:0;bottom:0;display:flex;align-items:center;gap:52px;pointer-events:none;z-index:2}
.chp{position:relative;line-height:0;display:flex;align-items:flex-end}
.chf svg.pl{width:auto;overflow:visible}
.chb{position:absolute;left:50%;top:3px;transform:translate(-50%,0) scale(.5);opacity:0;transition:opacity .15s,transform .15s;max-width:84px;padding:2px 8px;border-radius:11px;background:#fff;color:#222;font-size:14px;line-height:1.25;white-space:nowrap;overflow:visible;box-shadow:0 2px 8px #0005}
.chb.on{opacity:1;transform:translate(-50%,0) scale(1)}
.chb::after{content:"";position:absolute;bottom:-5px;border:5px solid transparent;border-bottom:0;border-top-color:#fff}
.chb.l::after{left:8px}.chb.r::after{right:8px}
@media(max-width:760px){.chf{right:84px;gap:40px}}
/*IMGD-CSS-END*/"""
rep("/*IMGD-CSS-END*/",css.lstrip('\n'))
# 4. рамки
rep("css+='.bf.bf-'+k+'{border:'+line+';background:linear-gradient(160deg,'+d.msgA+','+d.msgB+');box-shadow:'+sh+';min-height:58px;box-sizing:border-box;color:'+d.msgText+'}\\n';",
 "const bx=d.bfE||(BFX[d.id]||['16px','✨','✨']);\n  css+='.bf.bf-'+k+'{border:'+line+';border-radius:'+(d.bfR||bx[0])+';background:linear-gradient(160deg,'+d.msgA+','+d.msgB+');box-shadow:'+sh+';box-sizing:border-box;color:'+d.msgText+'}\\n.bf.bf-'+k+':not(.bdemo){min-height:58px}\\n.bf.bf-'+k+'::before,.bf.bf-'+k+'::after{position:absolute;font-size:19px;line-height:1}\\n.bf.bf-'+k+'::before{content:\"'+bx[1]+'\";left:-6px;top:-12px}\\n.bf.bf-'+k+'::after{content:\"'+bx[2]+'\";right:-6px;bottom:-12px}\\n';")
rep("const NEWS={};","const NEWS={},BFX={chai:['24px','🍵','🍃'],lava:['32px','🔮','✨'],boat:['6px 24px 6px 24px','⛵','🌊'],lamp:['18px','💡','✨'],tetrad:['8px','✏️','📓'],sticky:['3px 3px 22px 3px','📌','📝'],gear:['12px 4px 12px 4px','⚙️','🔩'],opart:['40px','🌀','⭕'],firefly:['22px 8px 22px 8px','✨','🌿'],kalei:['16px 32px','💠','🌸'],balloon:['30px','🎈','🎈'],bubble:['40px','💦','🔵'],rain:['20px 20px 4px 20px','☔','💧'],kite:['16px 4px 16px 4px','🪁','🎏'],mobile:['24px','🌙','⭐']};")
# 5. положение для других, страх
rep("const crMode=(d,key)=>{if(!d||!d.run)return'';if(CRM.includes(d.cm))return d.cm;return RMC[key]||(RMC[key]=CRM[Math.floor(Math.random()*CRM.length)])},",
 "const crMode=(d,key,mine)=>{if(!d||!d.run)return'';const o=mine===false&&d.co,c=o?(d.co==='r'?'':d.co):d.cm;if(CRM.includes(c))return c;const kk=o&&d.co==='r'?key+'o':key;return RMC[kk]||(RMC[kk]=CRM[Math.floor(Math.random()*CRM.length)])},")
rep("function pCard(F,mine,xa){const d=F.dec||{},cm=crMode(d,'c'+(F.uid||'me')),","function pCard(F,mine,xa,oth){const d=F.dec||{},cm=crMode(d,'c'+(F.uid||'me')+(oth?'o':''),oth?false:mine),")
rep("${pCard(F,mine,bk?'mail':'fx')}","${pCard(F,mine,bk?'mail':'fx',pv)}")
rep("else if(a==='eqcm')d.cm=i==='rand'?'':i;","else if(a==='eqcm')d.cm=i==='rand'?'':i;else if(a==='eqco')d.co=i;else if(a==='eqfp')d.fp=!d.fp;")
rep("</div>`:''}<div class=\"sm\" style=\"margin-top:12px;font-weight:700\">Скин огонька</div>",
 "</div><p class=\"sm\" style=\"margin:4px 0 0\">Огонька «на фоне» можно зажать пальцем (или мышью): откроется это окно.</p><div class=\"sm\" style=\"margin-top:10px\">Положение на карточке, которую видят другие</div><div class=\"chips\" style=\"flex-wrap:wrap\">${[['','Как у меня'],['r','Случайно'],['sit','На аватарке'],['lift','Поднимает аву'],['name','У ника'],['hold','Держит число'],['play','На фоне']].map(z=>`<button class=\"chip ${(d.co||'')===z[0]?'on':''}\" data-a=\"frq\" data-k=\"eqco\" data-i=\"${z[0]}\">${z[1]}</button>`).join('')}</div><div class=\"sw\" style=\"margin-top:10px\" data-a=\"frq\" data-k=\"eqfp\" data-i=\"fp\"><span>Боится курсора на других вкладках</span><b class=\"${d.fp?'on':''}\"></b></div>`:''}<div class=\"sm\" style=\"margin-top:12px;font-weight:700\">Скин огонька</div>")
# 6. шапка чата
rep("<div class=\"tt\">${nmE(F)}</div><button class=\"x\" data-a=\"clr\"","<div class=\"tt\">${nmE(F)}</div>${chfHtml(F,ch)}<button class=\"x\" data-a=\"clr\"")
# 7. версия
rep("const VER='1.1.4.5'","const VER='1.1.4.9'")
rep("CHG={'1.1.4.5':[","CHG={'1.1.4.9':[\"Огонёк «На фоне»: починили баг с углом, он ходит и бегает, боится курсора, встаёт на аватарку и описание, зацепляется за описание снизу\",\"Огонёк живёт на вкладках Главная, Заметки, Календарь; в шапке чата два огонька болтают\",\"Положение огонька для других и новые рамки описания в магазине\"],'1.1.4.5':[")
open(P,'w',encoding='utf8').write(s)
print('ok',len(s))

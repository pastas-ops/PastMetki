# 1.1.5.8 патч A (УЖЕ ПРИМЕНЁН, не запускать): горячие клавиши, «Вернуть» после удаления, меньше анимаций, поиск и закрепление в чате, защита профилей
P='/home/claude/p/www/index.html';s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o);assert k==c,(k,c,o[:80]);s=s.replace(o,n)

# --- «Вернуть» после удаления заметки: кнопка в toast ---
rep("d.querySelector('.ttx').textContent=s;c.appendChild(d);",
    "d.querySelector('.ttx').textContent=s;if(o.act){const bt=document.createElement('button');bt.type='button';bt.className='tact';bt.textContent=o.act.t;bt.onclick=()=>{try{o.act.f()}finally{d.remove()}};d.insertBefore(bt,d.querySelector('.tbar'))}c.appendChild(d);")
rep("function toast(t,o){","""function delNote(nt){const u=me();if(!u)return;const ix=u.notes.indexOf(nt);u.notes=u.notes.filter(x=>x!==nt);sv();let back=0;const tm=setTimeout(()=>{if(!back)rmFiles(nt.at)},7500);
 toast('Заметка удалена',{ms:6500,act:{t:'Вернуть',f:()=>{back=1;clearTimeout(tm);const w=me();if(w&&!w.notes.includes(nt)){w.notes.splice(Math.max(0,Math.min(ix,w.notes.length)),0,nt);sv();R()}}}})}
function toast(t,o){""")
rep("a==='del'){rmFiles(nt.at);u.notes=u.notes.filter(x=>x!==nt);sv()}","a==='del'){delNote(nt)}")
rep("if(confirm('Удалить заметку?')){rmFiles((u.notes.find(x=>String(x.id)===i)||{}).at);u.notes=u.notes.filter(x=>String(x.id)!==i);sv();",
    "{const n0=u.notes.find(x=>String(x.id)===i);if(n0)delNote(n0);")
rep(".toast .tic{",".toast:has(.tact){pointer-events:auto}.toast .tact{flex:none;margin-left:6px;background:transparent;border:0;color:#b07a00;font:inherit;font-weight:700;text-decoration:underline;cursor:pointer;padding:4px 2px}\n.toast .tic{")

# --- меньше анимаций ---
rep("const SW=(k,l,v)=>","const RMO=()=>{const z=me()&&me().s;return z&&z.ra!=null?!!z.ra:matchMedia('(prefers-reduced-motion: reduce)').matches};\nconst SW=(k,l,v)=>")
rep("document.documentElement.dataset.t=me()?me().s.th:'dark';","document.documentElement.dataset.t=me()?me().s.th:'dark';document.documentElement.dataset.rm=RMO()?'1':'0';")
rep("if(DESK()){fn();scrollTo(0,0);R();return}","if(DESK()||RMO()){fn();scrollTo(0,0);R();return}")
rep("else if(i==='au')z.au=z.au===0?1:0;","else if(i==='au')z.au=z.au===0?1:0;else if(i==='ra'){z.ra=RMO()?0:1;document.documentElement.dataset.rm=z.ra?'1':'0'}")
rep("<span>Уведомления</span><b class=\"${s.nf!==0?'on':''}\"></b></div></div>",
    "<span>Уведомления</span><b class=\"${s.nf!==0?'on':''}\"></b></div></div><div class=\"sr\"><span class=\"si\">${IC('clock',17)}</span><div class=\"sw\" data-a=\"tgl\" data-i=\"ra\" style=\"flex:1;padding:0\"><span>Меньше анимаций</span><b class=\"${RMO()?'on':''}\"></b></div></div>")
rep(".toast .tic{",'[data-rm="1"] *,[data-rm="1"] *::before,[data-rm="1"] *::after{animation-duration:.01ms!important;animation-delay:0s!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}\n.toast .tic{')

# --- горячие клавиши (ПК) ---
rep("const t=e.target;if(kbNew(e)||kbEd(e))return;","const t=e.target;if(kbNew(e)||kbEd(e))return;if(hotkeys(e))return;")
rep("function toast(t,o){","""function hotkeys(e){if(e.ctrlKey||e.metaKey||e.altKey||e.isComposing)return false;const t=e.target,tn=t&&t.tagName,ed=!!t&&(tn==='INPUT'||tn==='TEXTAREA'||tn==='SELECT'||t.isContentEditable),d=$('#dlg');
 if(e.key==='Escape'){if(d&&d.open)return false;if(MNU){MNU=false;R();return true}if(ed){t.blur();return true}if(me()&&subOpen()){go(()=>subClose(),-1);return true}return false}
 if(ed||!me()||(d&&d.open))return false;
 const fire=a=>{const b=document.createElement('button');b.dataset.a='qa';b.dataset.i=a;b.style.display='none';app.appendChild(b);b.click();b.remove()};
 if(e.code==='KeyN'&&!e.shiftKey){e.preventDefault();fire('note');return true}
 if(e.code==='Slash'&&!e.shiftKey){e.preventDefault();fire('search');setTimeout(()=>{const i=$('#qi');if(i)i.focus()},450);return true}
 if(e.key==='?'||(e.code==='Slash'&&e.shiftKey)){e.preventDefault();openD('<h3 style="margin:0 0 10px">Горячие клавиши</h3><div class="sm" style="line-height:2"><b>N</b> - новая заметка<br><b>/</b> - поиск по заметкам<br><b>Esc</b> - закрыть окно, меню или страницу<br><b>Ctrl+Enter</b> - отправить сообщение<br><b>?</b> - эта подсказка</div>'+AOK,'hk');return true}
 return false}
function toast(t,o){""")

# --- чат: закрепление и поиск ---
rep("let STK=[],NAVR=0;","let STK=[],NAVR=0;\nconst curPin=()=>{if(!ch||!U)return null;const p=isG()?(GRP()||{}).pin:(CHS.find(c=>c.members.includes(ch))||{}).pin;return p&&MS.some(m=>m.id===p.id&&!m.del)?p:null};\nconst csrRes=qs=>{const q2=String(qs||'').trim().toLowerCase();if(q2.length<2)return'<p class=\"sm\" style=\"text-align:center\">Введите хотя бы 2 буквы</p>';const u=me(),r=MS.filter(m=>m.ty!=='req'&&!m.del&&((m.x||'')+' '+(m.k||[]).map(t=>t.text).join(' ')).toLowerCase().includes(q2)).slice(-30).reverse();return r.length?r.map(m=>`<div class=\"card hd\" data-a=\"pgo\" data-i=\"${E(m.id)}\" style=\"cursor:pointer\"><div class=\"tt\"><b>${E((m.f===u.uid?u:P[m.f]||{name:'?'}).name)}</b> ${E((m.x||(m.k[0]||{}).text||'').slice(0,90))}<div class=\"sm\">${dlab(dk(m.ts))} · ${tf(m.ts)}</div></div></div>`).join(''):'<p class=\"sm\" style=\"text-align:center\">Ничего не найдено</p>'};")
rep('<button class="x" data-a="ginfo" data-i="${g.id}" aria-label="О группе">','<button class="x" data-a="csr" aria-label="Поиск в чате">${IC(\'search\',20)}</button><button class="x" data-a="ginfo" data-i="${g.id}" aria-label="О группе">',2)
rep('<button class="x" data-a="clr" aria-label="Очистить историю">','<button class="x" data-a="csr" aria-label="Поиск в чате">${IC(\'search\',20)}</button><button class="x" data-a="clr" aria-label="Очистить историю">',2)
rep('${cmp.rp?`<div class="rb">','${curPin()?`<div class="rb pinb"><div data-a="pgo" data-i="${E(curPin().id)}" style="cursor:pointer;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">📌 <b>${E(curPin().n||\'\')}</b> ${E(curPin().x||\'\')}</div><button class="x" data-a="punpin" aria-label="Открепить">✕</button></div>`:\'\'}${cmp.rp?`<div class="rb">')
# пункт меню сообщения
rep("(mine?B('mdl','🗑 Удалить','var(--bad)'):'')","B('mpin',(curPin()&&curPin().id===id)?'📌 Открепить':'📌 Закрепить')+(mine?B('mdl','🗑 Удалить','var(--bad)'):'')")
# обработчики
rep("else if(a==='mrp'){$('#dlg').close();replyTo(i)}",
 """else if(a==='mrp'){$('#dlg').close();replyTo(i)}
 else if(a==='csr'){openD('<h3 style="margin:0 0 8px">Поиск в чате</h3><input data-m="csq" placeholder="Что найти" autocomplete="off" style="width:100%;box-sizing:border-box"><div id="csres" style="margin-top:10px;max-height:50vh;overflow:auto">'+csrRes('')+'</div>'+AOK,'csr');setTimeout(()=>{const x=document.querySelector('[data-m="csq"]');if(x)x.focus()},120);return}
 else if(a==='pgo'){const dg=$('#dlg');if(dg&&dg.open)dg.close();const el=document.querySelector('[data-mid="'+String(i).replace(/[^\\w-]/g,'')+'"]');if(el){el.scrollIntoView({block:'center',behavior:RMO()?'auto':'smooth'});el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1600)}return}
 else if(a==='punpin'||a==='mpin'){const dg=$('#dlg');if(dg&&dg.open)dg.close();if(isG()&&(GRP()||{}).owner!==u.uid){toast('В группе закреплять может только создатель');return}const m0=a==='mpin'?MS.find(x=>x.id===i):null,pn=a==='mpin'&&!(curPin()&&curPin().id===i);updateDoc(CDOC(),{pin:pn&&m0?{id:m0.id,x:String(m0.x||(m0.k[0]||{}).text||'').slice(0,80),n:(m0.f===u.uid?u:P[m0.f]||{name:'?'}).name}:null}).catch(eToast);return}""")
rep("else if(m==='ct')cmp.t=t.value;","else if(m==='ct')cmp.t=t.value;else if(m==='csq'){const r=$('#csres');if(r)r.innerHTML=csrRes(t.value)}")
rep(".toast .tic{",".msg.flash .bb{outline:2px solid var(--acc);outline-offset:2px;transition:outline-color .4s}.rb.pinb{border-left:3px solid var(--acc)}\n.toast .tic{")
# --- профили: список только с limit(1) (поиск по коду), чтение по id как раньше ---
rep("import{getFirestore,doc,getDoc,getDocs,setDoc,updateDoc,collection,query,where,orderBy,onSnapshot,","import{getFirestore,doc,getDoc,getDocs,setDoc,updateDoc,collection,query,where,orderBy,limit,onSnapshot,")
rep("query(collection(db,'profiles'),where('inv','==',v.toUpperCase()))","query(collection(db,'profiles'),where('inv','==',v.toUpperCase()),limit(1))")
open(P,'w',encoding='utf-8').write(s);print('ok')

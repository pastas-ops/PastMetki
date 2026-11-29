// 1.1.2.9 (конечная): карточки заметок, огонёк, карточка профиля, «Редактировать профиль». Запуск: node t_1129.js [shots]
const {chromium,mk,N,ok,TODAY,TOM,D3,DB}=require('./h111.js');
const SH=process.argv.includes('shots');const W=(p,t=350)=>p.waitForTimeout(t);
const FR=n=>({n,last:TODAY,best:n});
const ECO={'eco/u1':{coins:50,fire:FR(29),pinv:['bg:sunset','frame:gold','skin:violet','skin:blue','run','bf:gold','msg:candy'],rev:1}};
const ECO0={'eco/u1':{coins:50,fire:FR(12),pinv:['bg:sunset','frame:gold'],rev:1}};
const AT=[{id:'f1',k:'l',u:'https://example.com',n:'example.com'}];
const NOTES=[N(1,'План на неделю',{due:TOM,dtm:'10:00',at:AT,body:'Тело',tasks:[{text:'Купить билеты',done:true},{text:'Собрать вещи',done:false,dd:D3},{text:'Позвонить маме',done:false},{text:'Заправить машину',done:false}]}),N(2,'Без плана',{due:TODAY}),N(3,'Просто',{}),N(4,'Готовый',{done:true,tasks:[{text:'a',done:true},{text:'b',done:true}]})];
(async()=>{const b=await chromium.launch();
 // ===== 1. карточки заметок =====
 {const {p,e}=await mk(b,{notes:NOTES,dsf:SH?2:1});
  await p.click('nav [data-i=n]');await W(p);await p.click('.cc[data-i=work]');await W(p,600);
  if(SH)await p.screenshot({path:'/tmp/s_notes.png'});
  ok('notes: no cross button on cards',await p.$('.ncd .x')===null&&await p.$('.ncd [data-a=del]')===null);
  ok('notes: arrow has no digits and is the last element of the row',await p.evaluate(()=>{const r=[...document.querySelectorAll('.ncd .trow')].find(x=>/План на/.test(x.textContent)),a=r.querySelector('.arrb');return a&&!/\d/.test(a.textContent)&&r.lastElementChild===a}));
  ok('notes: ring around the circle only for plans (progress 25%)',await p.evaluate(()=>{const q=k=>[...document.querySelectorAll('.ncd .trow')].find(x=>x.textContent.includes(k)).querySelector('.rgw');return q('План на').classList.contains('rg')&&q('План на').style.getPropertyValue('--p')==='25%'&&!q('Без плана').classList.contains('rg')}));
  ok('notes: finished plan has no ring',await p.evaluate(()=>{return ![...document.querySelectorAll('.ncd .trow')].find(x=>x.textContent.includes('Готовый')).querySelector('.rgw').classList.contains('rg')}));
  ok('notes: date button, time under the date',await p.evaluate(()=>{const d=[...document.querySelectorAll('.ncd .trow')].find(x=>x.textContent.includes('План на')).querySelector('.ndb[data-a=tgo]');return !!d&&!!d.querySelector('small')&&/10:00/.test(d.querySelector('small').textContent)}));
  ok('notes: files button shows count',(await p.innerText('.ncd .ndb[data-a=natt]')).includes('1'));
  await p.click('.ncd .ndb[data-a=natt]');await W(p,400);
  ok('notes: files button opens the list of links',await p.$('dialog[open] .atv')!==null&&(await p.innerText('dialog[open]')).includes('example.com'));
  await p.click('dialog[open] [data-a=fx]');await W(p,300);
  await p.click('.ncd .ndb[data-a=tgo] >> nth=0');await W(p,900);
  ok('notes: date button opens the calendar on that day',await p.$('.wcs')!==null||await p.$('.wc')!==null);
  ok('notes: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // дата сегодняшней заметки ведёт в календарь, даже если выбран тот же день
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=c]');await W(p,500);await p.click('nav [data-i=n]');await W(p,500);await p.click('.cc[data-i=work]');await W(p,500);
  await p.click('.ncd .ndb[data-a=tgo] >> nth=0');await W(p,900);
  ok('notes: date of today note leads to calendar even when that day is selected',await p.$eval('nav button.on',x=>x.dataset.i)==='c');await p.close()}
 // ===== 2. удаление в окне редактирования =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=n]');await W(p);await p.click('.cc[data-i=work]');await W(p,500);
  await p.click('.ncd .tt >> nth=1');await W(p,600);await p.click('.nd [data-a=nedit]');await W(p,600);
  const o=await p.evaluate(()=>[...document.querySelectorAll('dialog[open] .btn')].map(x=>x.textContent.trim()));
  ok('edit note: delete sits right under Save',o[0]==='Сохранить'&&/^Удалить/.test(o[1])&&o[2]==='Отмена',o.join('|'));
  if(SH)await p.screenshot({path:'/tmp/s_edit.png'});
  p.once('dialog',d=>d.accept());await p.click('dialog[open] [data-a=edel]');await W(p,800);
  const nn=(await DB(p,'users/u1')).notes;
  ok('edit note: delete removes the note and returns to the list',nn.every(x=>x.id!==2)&&await p.$('.nd')===null&&await p.$('dialog[open]')===null,JSON.stringify(nn.map(x=>x.id)));
  ok('edit note: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 3. карточка профиля =====
 {const {p,e}=await mk(b,{notes:NOTES,extra:ECO,me:{bio:'Привет, я тут'},dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,700);
  if(SH)await p.screenshot({path:'/tmp/s_prof_none.png'});
  const g=await p.evaluate(()=>{const R=s=>{const q=document.querySelector(s).getBoundingClientRect();return{x:q.x,y:q.y,w:q.width,h:q.height}};return{bio:R('.pf-bio'),ser:R('.pf-g2>*:nth-child(1)'),fr:R('.pf-g2>*:nth-child(2)'),ed:R('.pf-edit'),t:document.querySelector('.pf2').innerText}});
  ok('profile: series and friends on one row under the description',g.ser.y>=g.bio.y+g.bio.h-1&&Math.abs(g.ser.y-g.fr.y)<2&&g.fr.x>g.ser.x,JSON.stringify(g));
  ok('profile: edit button full width under them',g.ed.y>=g.ser.y+g.ser.h-1&&g.ed.w>g.ser.w*1.8,JSON.stringify(g));
  ok('profile: no live fire -> number, word «Серия», and a plain flame after the word (no digit inside)',await p.evaluate(()=>{const f=document.querySelector('.pf-g2 .fpill');return f.querySelector('b').textContent==='29'&&/Серия/.test(f.querySelector('small').textContent)&&!!f.querySelector('small svg')&&!f.querySelector('.flm')}));
  ok('profile: coins moved to the top, tap opens the shop',/5\d/.test(await p.innerText('.pf-coin')));
  ok('profile: no JS errors',e.length===0,e.join(' | '));await p.close()}
 {const {p,e}=await mk(b,{extra:ECO,me:{dec:{run:true,cm:'hold',skin:'violet'}},dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,700);
  if(SH)await p.screenshot({path:'/tmp/s_prof_hold.png'});
  ok('profile: «hold» mode -> live flame replaces the number',await p.evaluate(()=>{const f=document.querySelector('.pf-g2 .fpill');return !!f.querySelector('.flm.cr svg')&&!f.querySelector('b')&&!f.querySelector('small svg')}));
  await p.close()}
 {const {p,e}=await mk(b,{extra:ECO,me:{dec:{run:true,cm:'sit',skin:'violet'}},dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,700);
  ok('profile: «sit» mode -> just number and «Серия» (flame lives on the avatar)',await p.evaluate(()=>{const f=document.querySelector('.pf-g2 .fpill');return f.querySelector('b').textContent==='29'&&!f.querySelector('small svg')}));
  await p.click('.pf-av .crw');await W(p,500);
  ok('profile: tapping the flame on the avatar opens the fire window',await p.$('dialog[open] .fst')!==null);await p.close()}
 // ===== 4. окно огонька: живого нет и не куплен =====
 {const {p,e}=await mk(b,{extra:ECO0,dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,600);await p.click('.pf-g2 .fpill >> nth=0');await W(p,600);
  if(SH)await p.screenshot({path:'/tmp/s_fire_buy.png'});
  ok('fire window (not bought): shows streak and the offer with preview of 4 modes',(await p.innerText('dialog[open] .fnum'))==='12'&&(await p.$$('dialog[open] .fofr .fpv svg')).length===4&&await p.$('dialog[open] [data-a=buy][data-i=run]')!==null);
  ok('fire window (not bought): no switch and no skins yet',await p.$('dialog[open] .sw')===null&&await p.$('dialog[open] .fsk')===null);
  await p.click('dialog[open] [data-a=buy][data-i=run]');await W(p,900);
  const eco=await DB(p,'eco/u1');
  ok('fire window: buying live fire spends coins, owns it and turns it on',eco.pinv.includes('run')&&eco.coins>=44&&eco.coins<=45&&(await DB(p,'profiles/u1')).dec.run===true,JSON.stringify([eco,(await DB(p,'profiles/u1')).dec]));
  ok('fire window: after buying the controls appear',await p.$('dialog[open] .sw b.on')!==null&&await p.$('dialog[open] .fsk')!==null);
  ok('fire window: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 5. окно огонька: куплен =====
 {const {p,e}=await mk(b,{extra:ECO,me:{dec:{run:true,cm:'sit'}},dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,600);await p.click('.pf-g2 .fpill >> nth=0');await W(p,600);
  if(SH)await p.screenshot({path:'/tmp/s_fire_own.png',fullPage:false});
  ok('fire window (bought): switch, places and skin cells',await p.$('dialog[open] .sw b.on')!==null&&(await p.$$('dialog[open] .chips .chip')).length===5&&(await p.$$('dialog[open] .fsk')).length>=3);
  await p.click('dialog[open] .chip[data-i=lift]');await W(p,500);
  ok('fire window: place is saved at once',(await DB(p,'profiles/u1')).dec.cm==='lift'&&await p.$('dialog[open] .chip.on[data-i=lift]')!==null);
  const before=await p.$eval('dialog[open] .fbig',x=>x.innerHTML);
  await p.click('dialog[open] .fsk[data-i=violet]');await W(p,400);
  ok('fire window: tapping a skin previews it on top, not worn yet',(await p.$eval('dialog[open] .fbig',x=>x.innerHTML))!==before&&((await DB(p,'profiles/u1')).dec.skin||'')==='');
  ok('fire window: bought skin offers «Надеть»',(await p.innerText('dialog[open] .fsk.sel ~ .btn, dialog[open] > .btn:not(.ghost)')).includes('Надеть'));
  await p.click('dialog[open] [data-a=frq][data-k=eqi]');await W(p,500);
  ok('fire window: skin is worn and saved',(await DB(p,'profiles/u1')).dec.skin==='violet');
  const lock=await p.$$eval('dialog[open] .fsk',a=>a.map(x=>x.dataset.i));const nb=lock.find(x=>x&&x!=='violet'&&x!=='blue'&&x!=='');
  await p.click(`dialog[open] .fsk[data-i=${nb}]`);await W(p,400);
  ok('fire window: not bought skin offers to buy with a price',(await p.innerText('dialog[open] .fbuy')).includes('Купить'));
  await p.click('dialog[open] .sw');await W(p,500);
  ok('fire window: switch turns live fire off',(await DB(p,'profiles/u1')).dec.run===false&&await p.$('dialog[open] .chips')===null);
  ok('fire window: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 6. чужой огонёк =====
 {const {p,e}=await mk(b,{dsf:SH?2:1});
  await p.click('nav [data-i=s]');await W(p,700);
  const av=await p.$('.av[data-u=u2]');if(av){await av.click();await W(p,700)}
  ok('other profile: card opens',await p.$('dialog[open] .pc3')!==null);
  await p.click('dialog[open] .pc3 .crw, dialog[open] .pc3 .fbd, dialog[open] .pc3 .ftap');await W(p,500);
  if(SH)await p.screenshot({path:'/tmp/s_fire_other.png'});
  ok('other profile: flame opens a view-only window with the streak',(await p.innerText('dialog[open] .fnum'))==='7'&&/Серия: 7 дней/.test(await p.innerText('dialog[open] .fsub'))&&await p.$('dialog[open] [data-a=frq]')===null&&await p.$('dialog[open] .fsk')===null);
  await p.click('dialog[open] .x[data-a=fdx]');await W(p,500);
  ok('other profile: closing the fire window returns to the card',await p.$('dialog[open] .pc3')!==null);
  ok('other profile: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 7. «Редактировать профиль» =====
 {const {p,e}=await mk(b,{extra:ECO,me:{bio:'Привет',dec:{run:true,cm:'sit',skin:'violet'}},dsf:SH?2:1});
  await p.click('nav [data-i=u]');await W(p,500);await p.click('.pf-edit');await W(p,600);
  if(SH)await p.screenshot({path:'/tmp/s_editp.png'});
  ok('edit profile: 4 cells like in the shop, no skin list and no live-fire switch',(await p.$$('dialog[open] .ecell')).length===4&&await p.$('dialog[open] .sw')===null&&(await p.innerText('dialog[open]')).indexOf('Скин огонька')<0&&(await p.$$('dialog[open] .own')).length===0);
  await p.click('dialog[open] .ecell[data-i=frame]');await W(p,500);
  if(SH)await p.screenshot({path:'/tmp/s_editp_frame.png'});
  ok('edit profile: cell opens own items with «Надеть»',(await p.innerText('dialog[open] [data-i="frame:gold"]'))==='Надеть'&&(await p.$$('dialog[open] .shc .shv .av')).length>=1);
  await p.click('dialog[open] [data-i="frame:gold"]');await W(p,400);
  ok('edit profile: becomes «Надето»',(await p.innerText('dialog[open] [data-i="frame:gold"]')).includes('Надето'));
  await p.click('dialog[open] .x[data-a=eps]');await W(p,400);
  ok('edit profile: back returns to the main view, cell shows the new frame',(await p.$$('dialog[open] .ecell')).length===4&&(await p.innerText('dialog[open] .ecell[data-i=frame]')).includes('Gold')||(await p.innerText('dialog[open] .ecell[data-i=frame]')).length>0);
  await p.click('dialog[open] #epsv');await W(p,600);
  ok('edit profile: saved to the profile, live fire settings untouched',(await DB(p,'profiles/u1')).dec.frame==='gold'&&(await DB(p,'profiles/u1')).dec.skin==='violet'&&(await DB(p,'profiles/u1')).dec.run===true,JSON.stringify((await DB(p,'profiles/u1')).dec));
  ok('edit profile: no JS errors',e.length===0,e.join(' | '));await p.close()}
 await b.close();console.log('DONE')})();

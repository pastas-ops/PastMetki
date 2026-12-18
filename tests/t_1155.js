// 1.1.5.5: повторы, автоочистка, окно редактирования
const {chromium,mk,N,ok,TODAY,YEST,msk}=require('./h111.js');
(async()=>{const b=await chromium.launch();
 const ago=n=>msk(new Date(Date.now()-n*864e5));
 // повтор: просроченная заметка с повтором раз в неделю -> копия на дедлайн +7
 {const due=ago(1);const nn=N(1,'рутина',{due,tasks:[{text:'a',done:false}],rp:{u:'w',n:1,ek:'c',w:1,l:0,a:due,dd:+due.slice(8),k:1,s:5}});
  const {p,e}=await mk(b,{wait:1500,notes:[nn]});await p.waitForTimeout(500);
  const ns=await p.evaluate(()=>window.__FB.db['users/u1'].notes);
  ok('повтор: копия появилась после дедлайна',ns.length===2,JSON.stringify(ns.map(x=>[x.title,x.due])));
  const c=ns.find(x=>x.id!==1);const exp=msk(new Date(new Date(due+'T12:00').getTime()+7*864e5));
  ok('повтор: дедлайн копии = дедлайн + 7 дней',c&&c.due===exp,c&&c.due+' vs '+exp);
  ok('повтор: старая заметка осталась',ns.some(x=>x.id===1));
  ok('нет ошибок',e.length===0,e.join('|'));await p.close()}
 // повтор: дедлайн сегодня - копия появляется в день дедлайна на +7, старая остаётся
 {const nn=N(1,'рутина',{due:TODAY,tasks:[{text:'a',done:false}],rp:{u:'w',n:1,ek:'c',w:1,l:0,a:TODAY,dd:+TODAY.slice(8),k:1,s:5}});
  const {p}=await mk(b,{wait:1500,notes:[nn]});
  const ns=await p.evaluate(()=>window.__FB.db['users/u1'].notes);
  const exp=msk(new Date(new Date(TODAY+'T12:00').getTime()+7*864e5));
  ok('повтор: в день дедлайна копия на +7 дней',ns.length===2&&ns.some(x=>x.due===exp),JSON.stringify(ns.map(x=>x.due)));await p.close()}
 // повтор: дедлайн завтра - копии ещё нет
 {const d=msk(new Date(Date.now()+864e5));const nn=N(1,'рутина',{due:d,tasks:[{text:'a',done:false}],rp:{u:'w',n:1,ek:'c',w:1,l:0,a:d,dd:+d.slice(8),k:1,s:5}});
  const {p}=await mk(b,{wait:1500,notes:[nn]});
  const ns=await p.evaluate(()=>window.__FB.db['users/u1'].notes);
  ok('повтор: до дня дедлайна копии нет',ns.length===1);await p.close()}
 // автоочистка: удаляются только выполненные и только через срок после выполнения
 {const old=Date.now()-4*864e5,fresh=Date.now()-3600e3;
  const ns=[N(1,'старая готовая',{done:true,cdn:ago(4),cdt:old,tasks:[{text:'a',done:true}]}),N(2,'свежая готовая',{done:true,cdn:TODAY,cdt:fresh,tasks:[{text:'a',done:true}]}),N(3,'не готова',{done:false,due:ago(30),tasks:[{text:'a',done:false}]})];
  const {p}=await mk(b,{wait:1500,user:{s:{a:'g',tm:1,th:'dark',nf:1,tz:'Europe/Moscow',lv:'1.1.5.2',au:0,tgp:1,ac:{on:1,n:3,u:'d',m:'done',l:TODAY}}},notes:ns});
  await p.waitForTimeout(1500);
  const r=await p.evaluate(()=>window.__FB.db['users/u1'].notes.map(x=>x.id));
  ok('автоочистка: старая готовая удалена',!r.includes(1),JSON.stringify(r));
  ok('автоочистка: свежая готовая осталась',r.includes(2));
  ok('автоочистка: невыполненная осталась',r.includes(3));await p.close()}
 // окно редактирования: нет «Отмена», есть крестик, повтор в одну строку
 {const {p}=await mk(b,{wait:1500,notes:[N(1,'план',{due:TODAY,tasks:[{text:'x',done:false}]})]});
  await p.locator('nav button').nth(1).click();await p.waitForTimeout(500);await p.getByText('1 заметка').first().click();await p.waitForTimeout(400);
  await p.locator('[data-a=nopen]').first().click();await p.waitForTimeout(400);await p.locator('[data-a=nedit]').first().click();await p.waitForTimeout(600);
  const t=await p.evaluate(()=>document.querySelector('dialog[open]').innerText);
  ok('окно: нет кнопки «Отмена»',!t.includes('Отмена'));
  ok('окно: крестик сверху',await p.locator('dialog[open] .hd [data-a=fx]').count()===1);
  const h0=await p.evaluate(()=>document.querySelector('#rpw').getBoundingClientRect().height);
  ok('повтор свёрнут: одна строка (<60px)',h0<60,h0);
  await p.locator('#rpw .rpi').click();await p.waitForTimeout(700);
  const h1=await p.evaluate(()=>{const w=document.querySelector('#rpw');return[w.getBoundingClientRect().height,w.querySelector('.rpxi').scrollWidth,w.querySelector('.rpx').clientWidth]});
  ok('повтор раскрыт: тоже одна строка (<60px)',h1[0]<60,JSON.stringify(h1));
  await p.screenshot({path:'/tmp/t55_edit_open.png'});await p.close()}
 await b.close()})();

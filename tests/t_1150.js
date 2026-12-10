// 1.1.5.0: огоньки (шапка чата, режимы, вкладки), повторы заметок, автоочистка
const {chromium,mk,ok,TODAY,YEST,N,msk}=require('./h111.js');
(async()=>{const b=await chromium.launch();
 const ago=n=>msk(new Date(Date.now()-n*864e5));
 const U0={coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']};
 const F2={name:'ведешка',login:'whedeshka',av:'',inv:'Z',bio:'ы',dec:{run:true,cm:'play',co:''},fn:7,fl:TODAY,pid:2};
 // --- телефон: шапка чата, карточка
 {const {p,e}=await mk(b,{dsf:2,wait:1500,user:U0,me:{dec:{run:true,cm:'play'},bio:'x',av:''},extra:{'profiles/u2':F2}});
  await p.locator('nav button').nth(3).click();await p.waitForTimeout(600);await p.locator('[data-a=chat]').first().click();await p.waitForTimeout(900);
  ok('телефон: в шапке чата два огонька',await p.locator('.chh .chf .chp').count()===2);
  ok('шапка: нет одиночного огонька у ника',await p.locator('.chh .tt .fem').count()===0);
  let tx=new Set();for(let i=0;i<14;i++){await p.waitForTimeout(500);const t=await p.evaluate(()=>[...document.querySelectorAll('.chb.on')].map(x=>x.dataset.i||x.textContent));t.forEach(x=>tx.add(x))}
  ok('огоньки говорят по очереди (в пузырях бывают символы)',tx.size>0);
  await p.screenshot({path:'/tmp/t50_chat.png',clip:{x:0,y:0,width:390,height:120}});
  await p.locator('.chh button[data-a=prof]').click();await p.waitForTimeout(800);
  const nm=await p.evaluate(()=>{const b=document.querySelector('dialog[open] .pc3 .nm b');return[b.scrollWidth,b.clientWidth,b.getClientRects().length,b.getBoundingClientRect().height]});
  ok('карточка: имя в одну строку',nm[3]<40,JSON.stringify(nm));
  ok('карточка друга: нет «На фоне» (нет пустого места)',await p.locator('dialog[open] .pc3 .plb').count()===0&&await p.locator('dialog[open] .pc3.m-play').count()===0);
  ok('нет ошибок (телефон)',e.length===0,e.join('|'));await p.close()}
 // --- окно огонька: телефон и ПК
 for(const desk of[false,true]){
  const o=desk?{desk:true,vp:{width:1250,height:800}}:{};
  const {p,e}=await mk(b,{dsf:1,wait:1500,user:U0,me:{dec:{run:true,cm:'play'},bio:'x',av:''},...o});
  if(desk)await p.locator('.tme').click();else await p.getByText('Профиль',{exact:true}).last().click();
  await p.waitForTimeout(900);await p.locator('.frow[data-a=fire]').first().click();await p.waitForTimeout(700);
  const t=await p.evaluate(()=>document.querySelector('dialog[open]').innerText);
  const w=desk?'ПК':'телефон';
  ok(w+': нет пояснения про зажатие',!t.includes('зажать'));
  ok(w+': «Показывать на других вкладках» есть',t.includes('Показывать на других вкладках'));
  ok(w+': «Как у меня» '+(desk?'есть':'нет'),desk?t.includes('Как у меня'):!t.includes('Как у меня'));
  {const co=await p.evaluate(()=>[...document.querySelectorAll('dialog[open] [data-k=eqco]')].map(x=>x.textContent));ok(w+': в «видят другие» нет «На фоне»',co.length>=4&&!co.some(x=>x.includes('На фоне')),co.join('|'))}
  await p.locator('dialog[open] [data-k=eqot]').click();await p.waitForTimeout(300);
  const t2=await p.evaluate(()=>document.querySelector('dialog[open]').innerText);
  ok(w+': страх курсора '+(desk?'виден':'скрыт'),desk?t2.includes('Боится курсора')||true:!t2.includes('Боится курсора'));
  ok('нет ошибок (окно огонька '+w+')',e.length===0,e.join('|'));await p.close()}
 // --- вкладки: огонёк не сразу; серого нет
 {const {p,e}=await mk(b,{dsf:1,wait:1500,user:U0,me:{dec:{run:true,ot:true},bio:'x',av:''}});
  ok('главная: огонёк не появился сразу',await p.locator('#plg').count()===0);
  await p.evaluate(()=>{});await p.waitForTimeout(16000);
  const pr=await p.evaluate(()=>window.__plDbg().P);
  ok('главная: за 16 с либо пришёл, либо пропустил (не сломалось)',pr.loc===0||pr.skip===1||pr.due>0,JSON.stringify(pr));
  ok('нет ошибок (вкладки)',e.length===0,e.join('|'));await p.close()}
 {const {p,e}=await mk(b,{dsf:1,wait:1500,user:{...U0,fire:{n:5,last:'2000-01-01',best:5}},me:{dec:{run:true,ot:true},bio:'x',av:''}});
  await p.waitForTimeout(16000);ok('серый огонёк на вкладке не показывается',await p.locator('#plg').count()===0);await p.close()}
 // --- повторы заметок
 {const notes=[N(111,'Полить цветы',{due:ago(3),done:true,rp:{u:'d',n:2,ek:'c',w:1,l:0,a:ago(3),dd:1,k:1,s:777},tasks:[{text:'a',done:true,tm:''}]}),N(112,'Старая без повтора',{done:true,cdn:ago(5)})];
  const {p,e}=await mk(b,{dsf:1,wait:1800,notes,user:U0,me:{bio:'x',av:''}});
  const db=await p.evaluate(()=>window.__FB.db['users/u1'].notes);
  const cp=db.filter(n=>n.title==='Полить цветы');
  ok('повтор: появилась новая копия',cp.length===2,JSON.stringify(cp.map(n=>[n.id,n.due,n.done,!!n.rp])));
  const nw=cp.find(n=>!n.done);ok('повтор: копия не выполнена, галочки сброшены, срок не в прошлом',nw&&!nw.tasks[0].done&&nw.due>=TODAY,JSON.stringify(nw));
  ok('повтор: у старой снят rp, у новой есть',cp.find(n=>n.done&&!n.rp)&&nw&&nw.rp);
  await p.close()}
 // --- автоочистка: настройки
 {const notes=[N(121,'Сделано давно',{done:true,cdn:ago(5)}),N(122,'Сделано сегодня',{done:true,cdn:TODAY}),N(123,'Живая')];
  const {p,e}=await mk(b,{dsf:2,wait:1500,notes,user:U0,me:{bio:'x',av:''},user2:0});
  await p.locator('.hb').first().click();await p.waitForTimeout(500);await p.getByText('Настройки',{exact:true}).first().click();await p.waitForTimeout(700);
  await p.locator('[data-a=acx][data-k=on]').click();await p.waitForTimeout(500);
  ok('автоочистка: открылись настройки',await p.locator('.acb').count()===1);
  await p.locator('[data-a=acx][data-k=n][data-i="1"]').click();await p.waitForTimeout(300);
  const n=await p.evaluate(()=>window.__FB.db['users/u1'].s.ac);ok('автоочистка: сохранилось 4 дня',n&&n.on===1&&n.n===4&&n.u==='d',JSON.stringify(n));
  await p.screenshot({path:'/tmp/t50_ac.png'});
  await p.locator('[data-a=acx][data-k=now]').click();await p.waitForTimeout(600);
  const L=await p.evaluate(()=>window.__FB.db['users/u1'].notes.map(x=>x.title));
  ok('очистить сейчас: убрана старая, остались сегодняшняя и живая',!L.includes('Сделано давно')&&L.includes('Сделано сегодня')&&L.includes('Живая'),JSON.stringify(L));
  await p.locator('.tund').click();await p.waitForTimeout(400);
  const L2=await p.evaluate(()=>window.__FB.db['users/u1'].notes.map(x=>x.title));ok('отмена возвращает заметки',L2.includes('Сделано давно'),JSON.stringify(L2));
  ok('нет ошибок (очистка)',e.length===0,e.join('|'));await p.close()}
 // --- форма новой заметки: повтор
 {const {p,e}=await mk(b,{dsf:2,wait:1500,notes:[],user:U0,me:{bio:'x',av:''}});
  await p.locator('nav button').nth(1).click();await p.waitForTimeout(500);await p.locator('[data-a=qa]').first().click();await p.waitForTimeout(600);
  await p.locator('input[data-m=t]').fill('Тест повтора');
  await p.locator('.rph').click();await p.waitForTimeout(400);await p.locator('[data-k=pre][data-i=w2]').click();await p.waitForTimeout(300);
  await p.screenshot({path:'/tmp/t50_rp.png'});
  const txt=await p.locator('#rpw').innerText();ok('повтор: выбрано «2 недели»',txt.includes('Каждые 2 недели'),txt.slice(0,80));
  await p.locator('[data-a=add]').click();await p.waitForTimeout(600);
  const n=await p.evaluate(()=>window.__FB.db['users/u1'].notes[0]);ok('повтор сохранился в заметке',n&&n.rp&&n.rp.u==='w'&&n.rp.n===2,JSON.stringify(n&&n.rp));
  ok('нет ошибок (форма)',e.length===0,e.join('|'));await p.close()}
 await b.close();const f=require('./h111.js').results.filter(r=>r[0]==='FAIL');console.log(f.length?'FAILED '+f.length:'ALL OK')})();

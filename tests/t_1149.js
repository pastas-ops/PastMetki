// 1.1.4.9: угол при перерисовке, площадки, зацеп, огонёк на вкладках, шапка чата, настройки, рамки
const {chromium,mk,ok,TODAY,N}=require('./h111.js');
(async()=>{const b=await chromium.launch();
 const notes=[N('n1','план',{due:TODAY,tasks:[{text:'a',done:true,tm:''}]}),N('n2','Заметка 2',{due:'',cat:'work'})];
 const U0={coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run','skin:s_kite']};
 // --- карточка: перерисовка во время удержания, площадки
 {const {p,e}=await mk(b,{dsf:1,wait:1500,notes,user:U0,me:{dec:{run:true,cm:'play',skin:'s_kite',bg:'s_chai'},bio:'Привет всем',av:''}});
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(900);
  await p.locator('[data-a=pprev]:visible').first().click();await p.waitForTimeout(1000);
  const cen=()=>p.evaluate(()=>{const c=document.querySelector('dialog[open] .plc').getBoundingClientRect();return[c.x+c.width/2,c.y+c.height/2]});
  let r=await cen();await p.mouse.move(r[0],r[1]);await p.mouse.down();await p.waitForTimeout(150);
  await p.evaluate(()=>{const pc=document.querySelector('dialog[open] .pc3');pc.parentNode.innerHTML=pc.parentNode.innerHTML});
  await p.mouse.move(r[0]+20,r[1]-60,{steps:5});await p.waitForTimeout(250);
  const q=await p.evaluate(()=>{const c=document.querySelector('dialog[open] .plc'),a=c.getBoundingClientRect(),bx=c.parentNode.getBoundingClientRect();return[a.x+a.width/2-bx.x,a.y+a.height/2-bx.y,c.dataset.st]});
  ok('перерисовка карточки при удержании: огонёк идёт за пальцем, не в углу',q[0]>=38&&q[1]>40&&q[2]==='held',JSON.stringify(q));
  await p.mouse.up();await p.waitForTimeout(1500);
  // над аватаркой: встаёт на купол
  const info=()=>p.evaluate(()=>{const d=document.querySelector('dialog[open] .plb'),S=window.__plDbg().S[d.dataset.pk],c=d.firstChild;return{st:S.st,sf:S.sf,x:S.x,y:S.y,cls:c.className}});
  const geo=await p.evaluate(()=>{const a=document.querySelector('dialog[open] .pa>button').getBoundingClientRect(),bx=document.querySelector('dialog[open] .plb').getBoundingClientRect();return{cx:a.x+a.width/2,top:a.y,bx:bx.x,by:bx.y}});
  const pos2=await p.evaluate(()=>{const S=window.__plDbg().S;return Object.keys(S)});
  r=await cen();await p.mouse.move(r[0],r[1]);await p.mouse.down();await p.mouse.move(geo.cx,geo.top-40,{steps:8});await p.waitForTimeout(150);await p.mouse.up();
  let seen=[];for(let i=0;i<14;i++){await p.waitForTimeout(100);const f=await info();seen.push(f.sf+':'+f.st)}
  ok('отпустили над аватаркой: встал на аватарку',seen.some(x=>x.startsWith('av:')),seen.join(' '));
  await p.waitForTimeout(3500);const f2=await info();ok('потом скатился с аватарки',f2.sf!=='av'||f2.st==='fly',JSON.stringify(f2));
  // зацеп снизу описания
  const g2=await p.evaluate(()=>{const a=document.querySelector('dialog[open] .bi').getBoundingClientRect();return{x:a.x+a.width/2,y:a.bottom}});
  r=await cen();await p.mouse.move(r[0],r[1]);await p.mouse.down();await p.mouse.move(g2.x+80,g2.y+90,{steps:6});await p.mouse.move(g2.x,g2.y+32,{steps:6});await p.waitForTimeout(100);await p.mouse.up();
  seen=[];for(let i=0;i<10;i++){await p.waitForTimeout(100);seen.push((await info()).st)}
  ok('отпустили под описанием: повис',seen.includes('hang'),seen.join(' '));
  await p.screenshot({path:'/tmp/t49_hang.png'});
  await p.waitForTimeout(5000);ok('повисел и упал',(await info()).st!=='hang');
  // сильный бросок в стенку не цепляет
  const S0=await p.evaluate(()=>{const d=document.querySelector('dialog[open] .plb');return[d.getBoundingClientRect().x,d.getBoundingClientRect().y]});
  ok('нет ошибок (карточка)',e.length===0,e.join('|'));await p.close()}
 // --- вкладки ПК
 {const {p,e}=await mk(b,{dsf:1,desk:true,vp:{width:1250,height:700},wait:1500,notes,user:U0,me:{dec:{run:true,cm:'play',skin:'s_kite'},bio:'x',av:''}});
  const tabs=p.locator('.tbar .tabs button');
  ok('на главной есть огонёк поверх страницы',await p.locator('#plg .plc svg.pl').count()===1);
  await tabs.nth(1).click();await p.waitForTimeout(500);
  const st1=await p.evaluate(()=>window.__plDbg().S.g.st);ok('сменили вкладку: огонёк вылетел и падает/приземляется',['fly','land','stand'].includes(st1),st1);
  await p.waitForTimeout(2500);
  const w=await p.evaluate(()=>{const g=document.getElementById('plg');return {n:g._w.pl.length,h:g._w.hg.length}});
  ok('на заметках есть площадки и места для виса',w.n>=3&&w.h>=1,JSON.stringify(w));
  await p.screenshot({path:'/tmp/t49_notes.png'});
  await tabs.nth(2).click();await p.waitForTimeout(2500);await p.screenshot({path:'/tmp/t49_cal.png'});
  await tabs.nth(0).click();await p.waitForTimeout(2500);
  const w0=await p.evaluate(()=>{const g=document.getElementById('plg');return {n:g._w.pl.length,h:g._w.hg.length}});ok('на главной есть площадки',w0.n>=3&&w0.h>=2,JSON.stringify(w0));
  await p.screenshot({path:'/tmp/t49_home.png'});
  await tabs.nth(3).click();await p.waitForTimeout(700);ok('во вкладке чатов общего огонька нет',await p.locator('#plg').count()===0);
  ok('нет ошибок (ПК)',e.length===0,e.join('|'));await p.close()}
 // --- вкладки телефон
 {const {p,e}=await mk(b,{dsf:1,wait:1500,notes,user:U0,me:{dec:{run:true,cm:'play',skin:'s_kite'},bio:'x',av:''}});
  const nav=p.locator('nav button');
  await nav.nth(1).click();await p.waitForTimeout(450);
  const S=await p.evaluate(()=>{const s=window.__plDbg().S.g;return[s.x,s.enter,s.st,s.dir]});
  ok('телефон: пошли вправо - выбегает слева',S[3]===1&&S[2]==='stand'&&S[0]<195,JSON.stringify(S));
  await p.waitForTimeout(2500);
  const fy=await p.evaluate(()=>{const c=document.querySelector('#plg .plc').getBoundingClientRect(),n=document.querySelector('nav').getBoundingClientRect();return[c.bottom,n.top]});
  ok('телефон: огонёк стоит на нижней панели',Math.abs(fy[0]-9-(fy[1]+6))<10,JSON.stringify(fy));
  await nav.nth(4).click();await p.waitForTimeout(500);await nav.nth(0).click();await p.waitForTimeout(450);
  const S2=await p.evaluate(()=>{const s=window.__plDbg().S.g;return[s.x,s.dir]});
  ok('телефон: из профиля влево - выбегает справа',S2[1]===-1,JSON.stringify(S2));
  await p.screenshot({path:'/tmp/t49_phone.png'});ok('нет ошибок (телефон)',e.length===0,e.join('|'));await p.close()}
 // --- шапка чата
 {const mkc=async(meDec,fDec,fn,fl)=>{const r=await mk(b,{dsf:1,desk:true,vp:{width:1250,height:700},wait:1500,notes,user:{...U0,pinv:['run']},me:{dec:meDec,bio:'x',av:''},extra:{'profiles/u2':{name:'Аня',login:'anya',av:'',inv:'Z',bio:'',dec:fDec,fn,fl,pid:5}}});
   await r.p.locator('.tbar .tabs button').nth(3).click();await r.p.waitForTimeout(600);await r.p.locator('[data-a=chat]').first().click();await r.p.waitForTimeout(900);return r};
  let {p,e}=await mkc({run:true},{run:true,skin:'s_kite'},7,TODAY);
  ok('чат: у обоих огоньки - два огонька',await p.locator('.ctop .chf .chp').count()===2);
  await p.waitForTimeout(2600);const bt=await p.evaluate(()=>document.querySelector('.chb').textContent);ok('чат: огоньки общаются (в пузыре есть символы)',bt.length>0,bt);
  await p.screenshot({path:'/tmp/t49_chat.png'});await p.close();
  ({p,e}=await mkc({run:false},{run:true},7,TODAY));
  ok('чат: огонёк только у друга - один грустный',await p.locator('.chf .chp').count()===1&&await p.locator('.chf .p-sad').count()===1);await p.close();
  ({p,e}=await mkc({run:false},{run:false},0,''));ok('чат: ни у кого нет - ничего не показываем',await p.locator('.chf').count()===0);await p.close();
  ({p,e}=await mkc({run:true},{run:true},7,'2000-01-01'));ok('чат: у друга серый - оба молчат',await p.locator('.chf[data-talk="0"] .chp').count()===2);
  await p.waitForTimeout(1500);ok('чат: серый - пузыря нет',!(await p.evaluate(()=>document.querySelector('.chb').classList.contains('on'))));ok('нет ошибок (чат)',e.length===0,e.join('|'));await p.close()}
 // --- настройки огонька и рамки
 {const {p,e}=await mk(b,{dsf:2,wait:1500,notes,user:U0,me:{dec:{run:true,cm:'play',skin:'s_kite'},bio:'x',av:''}});
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(900);
  await p.locator('.frow[data-a=fire]').first().click();await p.waitForTimeout(700);
  const t=await p.evaluate(()=>document.querySelector('dialog[open]').innerText);
  ok('окно огонька: положение для других и страх курсора',t.includes('видят другие')&&t.includes('Боится курсора'));
  await p.locator('dialog[open] [data-k=eqfp]').click();await p.waitForTimeout(300);
  await p.locator('dialog[open] [data-k=eqco][data-i=sit]').click();await p.waitForTimeout(300);
  const dec=await p.evaluate(()=>window.__FB.db['users/u1']&&0);
  ok('нет ошибок (окно огонька)',e.length===0,e.join('|'));await p.close()}
 {const {p,e}=await mk(b,{dsf:2,wait:1500,notes,user:{coins:50,pinv:['run']},me:{bio:'x',dec:{}}});
  await p.locator('.hb').first().click();await p.waitForTimeout(500);await p.getByText('Магазин',{exact:true}).first().click();await p.waitForTimeout(800);
  await p.getByText('Описание',{exact:true}).first().click();await p.waitForTimeout(500);
  const h=await p.evaluate(()=>[...document.querySelectorAll('.bdemo')].map(x=>[x.className.split(' ').find(c=>c.startsWith('bf-s_')),Math.round(x.getBoundingClientRect().height),getComputedStyle(x,'::after').content]));
  console.log(JSON.stringify(h.slice(0,20)));
  ok('рамки в магазине низкие (не квадраты)',h.length>0&&h.every(x=>x[1]<70),JSON.stringify(h.map(x=>x[1])));
  await p.screenshot({path:'/tmp/t49_shop.png'});await p.close()}
 await b.close()})();

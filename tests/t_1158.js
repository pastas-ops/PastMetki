// 1.1.5.8: «Вернуть» после удаления, горячие клавиши, меньше анимаций, закрепление и поиск в чате
const {chromium,mk,N,TODAY,ok}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
(async()=>{
 const b=await chromium.launch();
 // 1. удаление с возвратом
 {const {p,e}=await mk(b,{notes:[N('n1','Купить молоко',{due:TODAY}),N('n2','Вторая',{due:TODAY})],wait:1500});
  const cnt=()=>p.evaluate(()=>(window.__FB.db['users/u1'].notes||[]).length);
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="n"]').click());await p.waitForTimeout(600);
  await p.evaluate(()=>[...document.querySelectorAll('[data-a="qch"]')].find(x=>x.dataset.i==='work').click());await p.waitForTimeout(600);
  await p.evaluate(()=>document.querySelector('[data-a="nopen"]').click());await p.waitForTimeout(800);
  const n0=await cnt();
  await fire(p,'ndel',await p.evaluate(()=>String(window.__FB.db['users/u1'].notes[0].id)));await p.waitForTimeout(900);
  ok('удаление: заметка удалена',(await cnt())===n0-1,String(await cnt()));
  ok('удаление: есть кнопка «Вернуть»',await p.evaluate(()=>!!document.querySelector('.toast .tact')));
  await p.evaluate(()=>document.querySelector('.toast .tact').click());await p.waitForTimeout(900);
  ok('удаление: «Вернуть» возвращает заметку',(await cnt())===n0,String(await cnt()));
  ok('удаление: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 2. горячие клавиши и «меньше анимаций» (ПК)
 {const {p,e}=await mk(b,{notes:[N('n1','a')],desk:1,vp:{width:1366,height:800},wait:1500});
  await p.keyboard.press('n');await p.waitForTimeout(900);
  ok('клавиша N открывает новую заметку',await p.evaluate(()=>!!document.querySelector('#rpw')));
  await p.keyboard.press('Escape');await p.waitForTimeout(700);
  ok('Esc закрывает страницу заметки',await p.evaluate(()=>!document.querySelector('#rpw')));
  await p.keyboard.press('Shift+Slash');await p.waitForTimeout(500);
  ok('? показывает подсказку',await p.evaluate(()=>document.querySelector('dialog[open]')?.innerText.includes('Горячие клавиши')));
  await p.keyboard.press('Escape');await p.waitForTimeout(400);
  ok('Esc закрывает подсказку',await p.evaluate(()=>!document.querySelector('dialog[open]')));
  await p.keyboard.press('Slash');await p.waitForTimeout(1100);
  ok('/ ставит курсор в поиск',await p.evaluate(()=>document.activeElement&&document.activeElement.id==='qi'));
  const rm0=await p.evaluate(()=>document.documentElement.dataset.rm);
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="u"]')?.click());await p.waitForTimeout(500);
  await fire(p,'tgl','ra');await p.waitForTimeout(500);
  ok('меньше анимаций: включается и сохраняется',rm0==='0'&&await p.evaluate(()=>document.documentElement.dataset.rm==='1'&&window.__FB.db['users/u1'].s.ra===1),rm0);
  ok('горячие клавиши: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 3. закрепление и поиск в чате
 {const extra={'chats/u1|u2/msgs/m1':{f:'u2',x:'Купить молоко завтра',k:[],dn:false,ts:Date.now()-5000,due:''},'chats/u1|u2/msgs/m2':{f:'u1',x:'Привет',k:[],dn:false,ts:Date.now()-3000,due:''}};
  const {p,e}=await mk(b,{notes:[N('n1','a')],extra,wait:1500});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(700);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]').click());await p.waitForTimeout(1100);
  await fire(p,'mpin','m1');await p.waitForTimeout(900);
  ok('закрепление: записано в чат',await p.evaluate(()=>{const c=window.__FB.db['chats/u1|u2'];return !!c.pin&&c.pin.id==='m1'}));
  ok('закрепление: плашка видна',await p.evaluate(()=>!!document.querySelector('.pinb')&&document.querySelector('.pinb').innerText.includes('молоко')));
  await fire(p,'csr');await p.waitForTimeout(500);
  await p.evaluate(()=>{const i=document.querySelector('[data-m="csq"]');i.value='мол';i.dispatchEvent(new Event('input',{bubbles:true}))});await p.waitForTimeout(300);
  ok('поиск: найдено сообщение',await p.evaluate(()=>document.querySelector('#csres').innerText.includes('Купить молоко')));
  await p.evaluate(()=>{const i=document.querySelector('[data-m="csq"]');i.value='zzzz';i.dispatchEvent(new Event('input',{bubbles:true}))});await p.waitForTimeout(300);
  ok('поиск: пусто для чужого слова',await p.evaluate(()=>document.querySelector('#csres').innerText.includes('Ничего не найдено')));
  await p.keyboard.press('Escape');await p.waitForTimeout(300);
  await fire(p,'punpin');await p.waitForTimeout(800);
  ok('открепление работает',await p.evaluate(()=>!window.__FB.db['chats/u1|u2'].pin&&!document.querySelector('.pinb')));
  ok('чат: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 4. подписи у кружков и запоминание категории
 {const {p,e}=await mk(b,{notes:[N('n1','a')],wait:1500});
  await fire(p,'qa','note');await p.waitForTimeout(800);
  const lbs=await p.evaluate(()=>[...document.querySelectorAll('.nft.lb .nfl')].map(x=>x.textContent).join(','));
  ok('подписи: Пункт,Дата,Время,Файл',lbs==='Пункт,Дата,Время,Файл',lbs);
  await fire(p,'dcat','study');await p.waitForTimeout(300);
  await p.evaluate(()=>{const i=document.querySelector('[data-m="t"]');i.value='Тест категории';i.dispatchEvent(new Event('input',{bubbles:true}))});
  await fire(p,'add');await p.waitForTimeout(900);
  await fire(p,'tab','m');await p.waitForTimeout(500);
  await fire(p,'qa','note');await p.waitForTimeout(800);
  const on=await p.evaluate(()=>document.querySelector('.chips .chip.on')?.dataset.i);
  ok('категория запоминается (study)',on==='study',String(on));
  ok('подписи: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 await b.close();
})();

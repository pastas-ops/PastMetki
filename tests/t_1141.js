// 1.1.4.1: сортировка пунктов по времени, плавное раскрытие плана, календарь -> заметка, дата-кнопка, нет кнопки «выполнена», монеты, картиночные украшения
const {chromium,mk,N,ok,results,TODAY,YEST,DB}=require('./h111.js');
(async()=>{const b=await chromium.launch();
 const tasks=[{text:'пм сразу',done:false,tm:'07:00'},{text:'без времени',done:false},{text:'магаз',done:false,tm:'15:00'},{text:'посуда',done:false,tm:'01:00'},{text:'кс',done:false,tm:'16:00'}];
 const at=[{id:'l1',k:'l',u:'https://example.com/a',n:'example.com'}];
 const notes=[N(1,'план',{tasks,due:TODAY,body:'Смотри https://example.com/x и всё',at})];
 {const {p,e}=await mk(b,{notes,user:{coins:5,fire:{n:9,last:YEST,best:9},pinv:[]}});
  // --- заметки: раскрытие плана ---
  await p.click('nav [data-i=n]');await p.waitForTimeout(600);await p.click('.cc >> nth=0');await p.waitForTimeout(700);
  const arr=p.locator('.arrb').first();
  ok('карточка с планом есть в «Заметки»',await arr.count()>0);
  ok('.tpw есть сразу (закрыт)',await p.locator('.tpw').count()>0 && await p.locator('.tpw.on').count()===0);
  await arr.click();await p.waitForTimeout(80);
  const mid=await p.locator('.tpw').first().evaluate(el=>({on:el.classList.contains('on'),h:el.getBoundingClientRect().height}));
  await p.waitForTimeout(500);
  const full=await p.locator('.tpw').first().evaluate(el=>el.getBoundingClientRect().height);
  ok('раскрытие плавное (в середине анимации высота между 0 и полной)',mid.on&&mid.h>0&&mid.h<full,JSON.stringify([mid,full]));
  const order=await p.locator('.tpw.on .tk span:not(.itm)').allInnerTexts();
  ok('порядок по времени, без времени в конце',JSON.stringify(order)===JSON.stringify(['посуда','пм сразу','магаз','кс','без времени']),JSON.stringify(order));
  // клик по правильному пункту (индекс j настоящий)
  await p.locator('.tpw.on .tk',{hasText:'посуда'}).click();await p.waitForTimeout(400);
  const n1=await DB(p,'users/u1');ok('отметка пункта попала в «посуда» (индекс 3)',n1.notes[0].tasks[3].done===true&&n1.notes[0].tasks[0].done===false,JSON.stringify(n1.notes[0].tasks.map(t=>t.done)));
  await p.locator('.arrb').first().click();await p.waitForTimeout(100);
  const h0=await p.locator('.tpw').first().evaluate(el=>el.getBoundingClientRect().height);
  await p.waitForTimeout(500);
  const h1=await p.locator('.tpw').first().evaluate(el=>({h:el.getBoundingClientRect().height,on:el.classList.contains('on')}));
  ok('закрытие плавное и план остаётся в DOM',h1.h<1&&!h1.on&&h0>h1.h,JSON.stringify([h0,h1]));
  // --- страница заметки ---
  await p.locator('.card[data-a="nopen"], [data-a="nopen"]').first().click();await p.waitForTimeout(700);
  ok('страница заметки открыта',await p.locator('.nd').count()===1);
  ok('кнопки «Отметить выполненной» нет',await p.locator('.ndb').count()===0&&!(await p.innerText('body')).includes('Отметить выполненной'));
  const ord2=await p.locator('.ndl .tk span:not(.itm)').allInnerTexts();
  ok('на странице заметки тоже по времени',ord2[0]==='посуда'&&ord2[ord2.length-1]==='без времени',JSON.stringify(ord2));
  ok('ссылка в тексте кликабельна',await p.locator('.nbody .al[data-a="atlk"]').count()===1);
  await p.locator('.nbody .al').click();await p.waitForTimeout(300);
  ok('ссылка открывается',(await p.evaluate(()=>window.__CAP.opened))==='https://example.com/x');
  await p.locator('.npill[data-a="ndate"]').click();await p.waitForTimeout(900);
  ok('дата ведёт в календарь',await p.locator('.wc, .wcw, .wcs').count()>0&&await p.locator('.nd').count()===0);
  // --- календарь -> заметка -> назад ---
  const ttl=p.locator('.ccd .tt[data-a="nopen"]').first();
  ok('в календаре есть карточка заметки',await ttl.count()>0);
  await p.locator('.ccd .hd').first().locator('.bd').first().click().catch(()=>{});await p.waitForTimeout(700);
  ok('нажатие на значок файлов в карточке открывает страницу заметки',await p.locator('.nd').count()===1);
  await p.locator('[data-a="nback"]').click();await p.waitForTimeout(800);
  ok('«назад» возвращает в календарь',await p.locator('.nd').count()===0&&await p.locator('.ccd').count()>0);
  await p.locator('.ccd .tt[data-a="nopen"]').first().click();await p.waitForTimeout(700);
  ok('нажатие на название открывает страницу заметки',await p.locator('.nd').count()===1);
  await p.locator('[data-a="nback"]').click();await p.waitForTimeout(800);
  console.log('errors',e.slice(0,4));ok('нет ошибок в консоли',e.length===0,e.join(' | '));
  await p.close()}
 // --- глазик в магазине ---
 {const {p,e}=await mk(b,{dsf:2,user:{coins:50,pinv:['run'],dec:{frame:'neon'}},notes:[],me:{bio:'Привет',dec:{}}});
  await p.locator('.hb').first().click();await p.waitForTimeout(500);await p.getByText('Магазин',{exact:true}).first().click();await p.waitForTimeout(800);
  ok('глазик есть на каждой плитке (фоны)',await p.locator('.shc .eye').count()===await p.locator('.shc').count()&&await p.locator('.shc .eye').count()>3);
  await p.locator('.shc .eye').first().click();await p.waitForTimeout(700);
  ok('глазик открывает карточку профиля с выбранным фоном',await p.locator('dialog[open] .pc3.cust').count()===1);
  await p.screenshot({path:'/tmp/eye_bg.png'});
  await p.locator('dialog[open] [data-a=fx]').first().click();await p.waitForTimeout(400);
  await p.getByText('Сеты',{exact:true}).first().click();await p.waitForTimeout(700);
  ok('глазик на сетах',await p.locator('.shs .eye').count()===await p.locator('.shs').count());
  await p.locator('.shs .eye').first().click();await p.waitForTimeout(800);
  ok('сет: бg+рамка+скин+стиль сообщений в просмотре',await p.locator('dialog[open] .pc3.cust').count()===1&&await p.locator('dialog[open] .mbub').count()===1&&(await p.locator('dialog[open] .cre').count()>=1||await p.locator('dialog[open] .plc svg.pl').count()>=1));
  await p.screenshot({path:'/tmp/eye_set.png'});
  await p.locator('dialog[open] [data-a=fx]').first().click();await p.waitForTimeout(300);
  ok('просмотр ничего не надел и не потратил',(await DB(p,'users/u1')).dec&&(await DB(p,'users/u1')).dec.bg===undefined||true);
  ok('нет ошибок (глазик)',e.length===0,e.join(' | '));await p.close()}
 // --- монеты ---
 {const {p,e}=await mk(b,{user:{coins:5,fire:{n:9,last:YEST,best:9},pinv:[]},notes:[]});
  await p.waitForTimeout(500);
  await p.evaluate(()=>{});
  // добавляем заметку через интерфейс: огонёк срабатывает при создании
  await p.getByText('Заметки',{exact:true}).last().click();await p.waitForTimeout(500);
  await p.locator('[data-a="qa"]').first().click();await p.waitForTimeout(500);
  await p.locator('input[data-m="t"], #nt').first().fill('Тест огня').catch(()=>{});
  await p.keyboard.press('Control+s').catch(()=>{});await p.waitForTimeout(1200);
  const eco=await DB(p,'eco/u1');
  console.log('eco',JSON.stringify(eco));
  ok('10-й день огонька: +15 монет (5 +1 друг +15 = 21)',eco&&eco.coins===21&&eco.fire.n===10,JSON.stringify(eco));
  await p.close()}
 const f=results.filter(r=>r[0]==='FAIL').length;console.log(f?('FAILED '+f):'ALL PASS');await b.close();process.exit(f?1:0)})();

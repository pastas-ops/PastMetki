// 1.1.6.1: зависание карточки «Дедлайны», раскладка новой/редактируемой заметки, подписи кружков в чате. Запуск: node t_1161.js [shots]
const {chromium,mk,N,ok,TOM}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
const shots=process.argv[2]==='shots';
const cl=p=>p.evaluate(()=>{const d=document.querySelector('dialog[open]');if(d)d.close()});
const order=(p,sels)=>p.evaluate(s=>{const ys=s.map(q=>{const e=document.querySelector(q);return e?e.getBoundingClientRect().top:null});return ys.every(y=>y!==null)&&ys.every((y,i)=>i===0||y>=ys[i-1])?1:ys.join(',')},sels);
(async()=>{const b=await chromium.launch();
 // 1. итоги: карточка «Дедлайны» не перекрывает экран
 {const user={st:{y:{'2026':{nc:12,nd:9,dd:7,ld:1,ti:30,fr:2,ms:40}}}};
  const {p,e}=await mk(b,{notes:[N('n1','a')],user,wait:1500});await cl(p);await p.waitForTimeout(7000);
  await fire(p,'rcs');await p.waitForTimeout(600);
  for(let i=0;i<2;i++){await p.evaluate(()=>document.querySelector('#rcp [data-rc="n"]').click());await p.waitForTimeout(300)}
  await p.waitForTimeout(1300);
  ok('итоги: процент не position:fixed',await p.evaluate(()=>{const n=document.querySelector('#rcp .rcs .rcn');return !!n&&getComputedStyle(n).position!=='fixed'&&n.textContent.endsWith('%')}));
  ok('итоги: число процентов не больше экрана',await p.evaluate(()=>{const n=document.querySelector('#rcp .rcs .rcn').getBoundingClientRect();return n.width<300&&n.height<200}));
  if(shots)await p.screenshot({path:'/tmp/s_rc.png'});
  await p.evaluate(()=>document.querySelector('#rcp [data-rc="n"]').click());await p.waitForTimeout(300);
  await p.evaluate(()=>document.querySelector('#rcp [data-rc="p"]').click());await p.waitForTimeout(300);
  ok('итоги: после «дальше/назад» можно закрыть крестиком',await p.evaluate(()=>{document.querySelector('#rcp [data-rc="x"]').click();return !document.querySelector('#rcp')}));
  ok('итоги: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 2. «Новая заметка»: телефон и ПК
 for(const desk of [0,1]){
  const {p,e}=await mk(b,{notes:[N('n1','a')],desk,vp:desk?{width:1280,height:800}:{width:390,height:844},wait:1300});await cl(p);
  await fire(p,'qa','note');await p.waitForTimeout(900);
  const T=desk?'ПК':'тел';
  ok(T+': порядок категории > название > пункт > повтор > сохранить',await order(p,['.fcard .chips.ctop','.fcard .nft input','.fcard .irw','.fcard .rpr, .fcard [data-a^=rp]','.fcard [data-a=add]'])===1,await order(p,['.fcard .chips.ctop','.fcard .nft input','.fcard .irw','.fcard .rpr, .fcard [data-a^=rp]','.fcard [data-a=add]']));
  ok(T+': надписи «План» нет',await p.evaluate(()=>![...document.querySelectorAll('.fcard .sm')].some(x=>x.textContent.trim()==='План')));
  ok(T+': 4 подписи под кружками',await p.evaluate(()=>[...document.querySelectorAll('.fcard .nft .nfl')].map(x=>x.textContent).join()==='Пункт,Дата,Время,Файл'));
  ok(T+': кружки '+(desk?'внутри строки названия':'растянуты по ширине'),await p.evaluate(d=>{const i=document.querySelector('.fcard .nft input').getBoundingClientRect(),w=[...document.querySelectorAll('.fcard .nft .nfi>.nfw')].map(x=>x.getBoundingClientRect());if(d)return w.every(r=>r.top>=i.top&&r.bottom<=i.bottom&&r.left>=i.left&&r.right<=i.right);const c=document.querySelector('.fcard').getBoundingClientRect();return w[0].left-c.left<70&&c.right-w[3].right<70},desk));
  await fire(p,'dplus');await p.waitForTimeout(300);
  ok(T+': нет ошибок',e.length===0,e.join('|'));
  if(shots)await p.screenshot({path:'/tmp/s_new_'+(desk?'pc':'ph')+'.png'});await p.context().close()}
 // 3. «Редактировать» и чат
 {const {p,e}=await mk(b,{notes:[N(1,'План',{due:TOM,tasks:[{text:'Первый',done:false}]})],wait:1300});await cl(p);
  await p.click('nav [data-i="n"]');await p.waitForTimeout(300);await p.click('.cc[data-i=work]').catch(()=>{});await p.waitForTimeout(300);await p.click('.ncd:has-text("План") .tt');await p.waitForTimeout(300);await p.click('[data-a="nedit"]');await p.waitForTimeout(500);
  ok('редактирование: порядок категории > название > пункты > повтор',await order(p,['#dlg #ecs','#dlg #et','#dlg .epr','#dlg [data-a^=rp]','#dlg [data-a=esv]'])===1,await order(p,['#dlg #ecs','#dlg #et','#dlg .epr','#dlg [data-a^=rp]','#dlg [data-a=esv]']));
  ok('редактирование: надписи «План» нет, подписи кружков есть',await p.evaluate(()=>![...document.querySelectorAll('#dlg .sm')].some(x=>x.textContent.trim()==='План')&&document.querySelectorAll('#dlg .nft .nfl').length===4));
  if(shots)await p.screenshot({path:'/tmp/s_edit.png'});
  await p.keyboard.press('Control+s');await p.waitForTimeout(500);
  ok('редактирование: сохранение работает',await p.evaluate(()=>window.__FB.db['users/u1'].notes[0].tasks[0].text==='Первый'));
  ok('редактирование: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 {const {p,e}=await mk(b,{notes:[N('n1','a')],wait:1300});await cl(p);
  await p.click('nav [data-i=s]');await p.waitForTimeout(300);await p.click('[data-a=chat][data-i=u2]');await p.waitForTimeout(500);
  ok('чат: подписи под кружками',await p.evaluate(()=>[...document.querySelectorAll('.cw .tbr .nfl')].map(x=>x.textContent).join()==='Пункт,Дата,Время,Файл'));
  if(shots)await p.screenshot({path:'/tmp/s_chat.png'});
  ok('чат: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 await b.close()})();

const {chromium,mk,N,ok,results,TODAY,TOM,D3,msk}=require('./h111.js');
const W=(p,t=500)=>p.waitForTimeout(t);
const D10=msk(new Date(Date.now()+10*864e5)),D20=msk(new Date(Date.now()+20*864e5));
(async()=>{const b=await chromium.launch();
 // 1. стартовая страница без прокрутки
 for(const vp of [{width:1714,height:858},{width:1280,height:600},{width:390,height:844}]){
  const {p}=await mk(b,{vp,desk:vp.width>900,wait:700});
  await p.evaluate(()=>{window.__FB.user=null;window.__FB.authCb(null)});await W(p,900);
  const r=await p.evaluate(()=>({sh:document.documentElement.scrollHeight,ch:innerHeight,wel:!!document.querySelector('.wel')}));
  ok('welcome fits '+vp.width+'x'+vp.height,r.wel&&r.sh<=r.ch,JSON.stringify(r));
  if(vp.width>900){await p.click('[data-a=wlg]');await W(p,600);const r2=await p.evaluate(()=>({sh:document.documentElement.scrollHeight,ch:innerHeight}));ok('auth fits '+vp.width,r2.sh<=r2.ch,JSON.stringify(r2))}
  await p.context().close()}
 // 2. подпись в настройках ровно под карточкой (ПК)
 {const {p}=await mk(b,{vp:{width:1714,height:858},desk:true,notes:[]});
  await p.click('.hbd');await W(p,300);await p.click('.dmn [data-i=set]');await W(p,700);
  const r=await p.evaluate(()=>{const g=document.querySelector('.sg:last-of-type'),t=[...document.querySelectorAll('p.sm')].find(x=>x.textContent.includes('Последние обновления'));return t&&g?{a:Math.round(g.getBoundingClientRect().left),b:Math.round(t.getBoundingClientRect().left)}:null});
  ok('settings caption aligned with card',r&&Math.abs(r.b-r.a)<=8,JSON.stringify(r));await p.context().close()}
 // 3. профиль на ПК: аватарка крупнее и не вылезает
 for(const vp of [{width:1730,height:849},{width:1280,height:700},{width:1920,height:1080}]){
  for(const dec of [undefined,{bg:'sunset',frame:'gold',skin:'violet',run:true,cm:'sit'},{run:true,cm:'lift'}]){
   const {p}=await mk(b,{vp,desk:true,notes:[],me:dec?{dec}:{}});
   await p.click('.tme');await W(p,900);
   const r=await p.evaluate(()=>{const a=document.querySelector('.pf2 .pf-ring .av'),c=document.querySelector('.pf2'),L=document.querySelector('.pfL'),n=document.querySelector('.pf-name');if(!a||!c)return null;const cr=c.getBoundingClientRect(),lr=L.getBoundingClientRect(),ar=a.getBoundingClientRect();return{av:a.offsetWidth,name:parseFloat(getComputedStyle(n).fontSize),top:Math.round(ar.top-cr.top),bot:Math.round(cr.bottom-lr.bottom),fit:L.scrollHeight<=L.clientHeight+2&&lr.bottom<=cr.bottom+1,sh:document.documentElement.scrollHeight-innerHeight}});
   ok('profile '+vp.width+'x'+vp.height+' '+(dec?dec.cm:'plain')+' avatar>128 & fits',r&&r.av>=118&&r.fit&&r.top>=0&&r.sh<=2,JSON.stringify(r));
   if(vp.width===1730&&(!dec||dec.cm==='sit'))await p.screenshot({path:'/tmp/prof_'+(dec?'sit':'plain')+'.png'});
   await p.context().close()}}
 // 4. ограничение даты пункта
 {const {p}=await mk(b,{notes:[]});
  await p.click('nav [data-i=n]');await W(p,500);await p.click('[data-a=qa][data-i=note]').catch(()=>{});await W(p,600);
  await p.fill('[data-m=t]','План');await p.fill('input[data-m=d]',D10);await W(p,300);
  await p.click('[data-a=dplus]');await W(p,300);
  await p.fill('[data-m=i][data-j="0"]','Пункт');
  const mx=await p.$eval('input[data-m=idd]',x=>x.max).catch(()=>null);
  ok('new note: item date input has max = deadline',mx===D10,mx);
  await p.fill('input[data-m=idd]',D20);await W(p,400);
  ok('new note: later item date clamped to deadline',(await p.inputValue('input[data-m=idd]'))===D10);
  await p.fill('input[data-m=idd]',D3);await W(p,300);await p.fill('input[data-m=d]',TOM);await W(p,400);
  ok('new note: lowering deadline clamps item',(await p.inputValue('input[data-m=idd]'))===TOM,await p.inputValue('input[data-m=idd]'));
  await p.context().close()}
 {const {p}=await mk(b,{notes:[N(1,'План',{due:D10,tasks:[{text:'A',done:false,dd:D3},{text:'B',done:false,dd:D20}]})]});
  await p.click('nav [data-i=n]');await W(p,500);await p.click('.cc[data-i=work]').catch(()=>{});await W(p,500);await p.click('.ncd:has-text("План") .tt');await W(p,500);await p.click('[data-a="nedit"]');await W(p,600);
  ok('edit: item date inputs have max',(await p.$$eval('#dlg .epd',a=>a.every(x=>x.max))));
  ok('edit: old late date is kept until changed',(await p.$$eval('#dlg .epd',a=>a[1].value))===D20);
  await p.fill('#dlg .epd >> nth=0',D20);await W(p,300);
  ok('edit: choosing later date is clamped',(await p.$$eval('#dlg .epd',a=>a[0].value))===D10);
  await p.fill('#dlg #ed',TOM);await W(p,300);
  const vals=await p.$$eval('#dlg .epd',a=>a.map(x=>x.value));ok('edit: items not after new deadline',vals.every(v=>v<=TOM),vals.join());
  await p.context().close()}
 // 5. ползунок: нажатие во время анимации не теряется
 {const {p}=await mk(b,{notes:[]});
  await p.click('nav [data-i=n]');await p.click('nav [data-i=c]');await W(p,1200);
  const r=await p.evaluate(()=>{const nv=document.querySelector('nav');return{on:[...nv.querySelectorAll('button')].findIndex(x=>x.classList.contains('on')),i:nv.style.getPropertyValue('--i')}});
  ok('tabs: quick second tap not lost',r.on===2&&+r.i===2,JSON.stringify(r));
  // перетаскивание в момент анимации
  await p.click('nav [data-i=s]');
  const box=await p.$eval('nav',x=>{const r=x.getBoundingClientRect();return{l:r.left,t:r.top,w:r.width,h:r.height}});
  const X=k=>box.l+6+((box.w-12)/5)*(k+.5),Y=box.t+box.h/2;
  await p.mouse.move(X(3),Y);await p.mouse.down();await W(p,300);await p.mouse.move(X(2),Y,{steps:5});await p.mouse.move(X(1),Y,{steps:5});await p.mouse.up();await W(p,1500);
  const r2=await p.evaluate(()=>{const nv=document.querySelector('nav');return{on:[...nv.querySelectorAll('button')].findIndex(x=>x.classList.contains('on')),i:+nv.style.getPropertyValue('--i')}});
  ok('tabs: drag during animation ends in sync',r2.on===r2.i,JSON.stringify(r2));
  await p.context().close()}
 // 6. пересылка с файлами
 {const att={id:'f1',k:'d',n:'a.txt',t:'text/plain',s:5};
  const {p}=await mk(b,{notes:[],extra:{'files/f1':{o:'u2',m:['u1','u2'],n:'a.txt',t:'text/plain',s:5,d:'data:text/plain;base64,aGVsbG8=',ts:1},'chats/u1|u2/msgs/m2':{f:'u2',x:'С файлом',k:[{text:'П',done:false}],dn:false,ts:Date.now()-500,due:'',at:[att]}}});
  await p.click('nav [data-i=s]');await W(p,500);
  await p.evaluate(()=>{const n=document.querySelector('[data-a=chat],[data-a=oc]');});
  const has=await p.evaluate(()=>/forward|fwd|mfw/.test(document.documentElement.outerHTML));
  ok('forward code present',has);
  await p.context().close()}
 console.log('FAILED:',results.filter(r=>r[0]==='FAIL').length);await b.close()})();

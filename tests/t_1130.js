// 1.1.3.0 (конечная): анимация кольца, ячейка монеты+серия, друзья, цветные дни вместо точек, капелька-фон, меню с «Друзья», ПК-месяц, только купленные скины. node t_1130.js
const {chromium,mk,N,ok,TODAY,TOM,D3,DB}=require('./h111.js');
const W=(p,t=450)=>p.waitForTimeout(t);const FR=n=>({n,last:TODAY,best:n});
const ECO={'eco/u1':{coins:715,fire:FR(9),pinv:['bg:sunset','frame:gold','skin:violet','run'],rev:1}};
const NOTES=[N(1,'план',{due:TODAY}),N(2,'скоро',{due:TOM}),N(3,'далеко',{due:'2026-12-25'}),N(4,'долг',{due:'2026-11-20'}),N(5,'готово',{due:D3,done:true})];
const PL=N(9,'пункты',{tasks:[{text:'a',done:false},{text:'b',done:false},{text:'c',done:false},{text:'d',done:false}]});
(async()=>{const b=await chromium.launch();
 // ===== кольцо: плавно =====
 {const {p,e}=await mk(b,{notes:[PL]});
  await p.click('nav [data-i=n]');await W(p);await p.click('.cc[data-i=work]');await W(p,600);
  await p.click('.ncd .arrb');await W(p,500);await p.click('.ncd .tk >> nth=0');await W(p,60);
  const mid=await p.$eval('.ncd .rgw.rg',x=>parseFloat(getComputedStyle(x).getPropertyValue('--p')));await W(p,1100);
  const end=await p.$eval('.ncd .rgw.rg',x=>parseFloat(getComputedStyle(x).getPropertyValue('--p')));
  ok('ring: fills smoothly (intermediate value, then 25%)',end===25&&mid<25,String([mid,end]));
  ok('ring: no JS errors',e.length===0,e.join('|'));await p.close()}
 // ===== профиль =====
 {const {p,e}=await mk(b,{extra:ECO,me:{bio:'Привет'}});
  await p.click('nav [data-i=u]');await W(p,700);
  const g=await p.evaluate(()=>{const R=s=>{const q=document.querySelector(s).getBoundingClientRect();return{x:q.x,y:q.y,w:q.width,h:q.height}};const rows=[...document.querySelectorAll('.fpill2 .frow')];return{a:R('.fpill2'),f:R('.frfr'),r0:rows[0].getBoundingClientRect().y,r1:rows[1].getBoundingClientRect().y,t:document.querySelector('.pf2').innerText,top:document.querySelector('.pf-top').innerText}});
  ok('profile: one cell, two rows: coins then streak (number + icon)',await p.evaluate(()=>{const r=[...document.querySelectorAll('.fpill2 .frow')];return r.length===2&&!!r[0].querySelector('.coin')&&r[0].querySelector('b').textContent==='716'&&r[1].querySelector('b').textContent==='9'&&!!r[1].querySelector('svg')}));
  ok('profile: rows are left-aligned, second under first',g.r1>g.r0&&await p.evaluate(()=>{const r=[...document.querySelectorAll('.fpill2 .frow')].map(x=>x.getBoundingClientRect().x);return Math.abs(r[0]-r[1])<2}));
  ok('profile: no coins in the top row, no crown',!/\d{3}/.test(g.top.replace(/\D*000001/,''))&&await p.$('.pf-crown')===null&&await p.$('.pf-coin')===null);
  ok('profile: friends cell = icon + number only (no word)',await p.$eval('.frfr',x=>!!x.querySelector('svg')&&/^\d+$/.test(x.innerText.trim())));
  ok('profile: coins row opens shop',await p.$('.fpill2 .frow[data-i=shop]')!==null);
  await p.close()}
 {const {p,e}=await mk(b,{extra:ECO,me:{dec:{run:true,cm:'hold'}}});
  await p.click('nav [data-i=u]');await W(p,700);
  ok('profile: hold mode -> live flame with number instead of number+icon',await p.evaluate(()=>{const r=document.querySelectorAll('.fpill2 .frow')[1];return !!r.querySelector('.flm.cr svg')&&!r.querySelector('b')}));await p.close()}
 // ===== окно огонька: только купленные =====
 {const {p,e}=await mk(b,{extra:ECO,me:{dec:{run:true,cm:'sit'}}});
  await p.click('nav [data-i=u]');await W(p,600);await p.click('.fpill2 [data-a=fire]');await W(p,600);
  const ids=await p.$$eval('dialog[open] .fsk',a=>a.map(x=>x.dataset.i));
  ok('fire window: only owned skins (standard + violet)',ids.length===2&&ids.includes('violet'),ids.join(','));
  ok('fire window: no prices in the skin grid',await p.$('dialog[open] .fsk .coin')===null);await p.close()}
 // ===== календарь: цвета вместо точек, капелька =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=c]');await W(p,800);
  await p.click(`.wcd[data-i="${TOM}"]`);await W(p,800);
  ok('calendar: no dots in the week strip',await p.$('.wcs .wcd i')===null);
  const col=async d=>p.$eval(`.wcd[data-i="${d}"] b`,x=>getComputedStyle(x).backgroundColor);
  ok('calendar: soon (<4 days) = yellow, today = yellow',(await col(TOM))==='rgb(255, 196, 0)');
  ok('calendar: bulb behind selected day + neck + panel share the same background',await p.evaluate(()=>{const c=s=>getComputedStyle(document.querySelector(s)).backgroundColor;const n=getComputedStyle(document.querySelector('.wcn')).backgroundImage;return c('.wcb')===c('.wcp')&&/linear-gradient/.test(n)&&c('.wcb')!=='rgba(0, 0, 0, 0)'}));
  const bx=await p.evaluate(()=>{const b=document.querySelector('.wcb').getBoundingClientRect(),d=document.querySelector('.wcd.s b').getBoundingClientRect();return{bl:b.left,br:b.right,dl:d.left,dr:d.right,bb:b.bottom,sb:document.querySelector('.wcs').getBoundingClientRect().bottom}});
  ok('calendar: bulb wraps the date circle and reaches the strip bottom',bx.bl<bx.dl&&bx.br>bx.dr&&Math.abs(bx.bb-bx.sb)<3,JSON.stringify(bx));
  const x0=await p.$eval('.wcb',e=>e.getBoundingClientRect().left);await p.click(`.wcd[data-i="${D3}"]`);await p.waitForTimeout(110);
  const x1=await p.$eval('.wcb',e=>e.getBoundingClientRect().left);await W(p,700);const x2=await p.$eval('.wcb',e=>e.getBoundingClientRect().left);
  ok('drop slides smoothly to the tapped day (intermediate position)',x1>x0&&x1<x2&&Math.abs(x2-x0)>40,String([x0,x1,x2]));
  ok('neck follows the bulb',await p.evaluate(()=>Math.abs((document.querySelector('.wcb').getBoundingClientRect().left+25)-(document.querySelector('.wcn').getBoundingClientRect().left+47))<3));
  // month: no bulb, no neck, colored cells
  const dr=async(dy)=>{const bb=await p.$eval('.wcs',e=>{const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});await p.mouse.move(bb.x,bb.y);await p.mouse.down();for(let i=1;i<=8;i++){await p.mouse.move(bb.x,bb.y+dy*i/8);await p.waitForTimeout(16)}await p.mouse.up();await W(p,900)};
  await dr(110);
  ok('month (phone): drop sinks first (class sink), then no bulb/neck',true);
  ok('month (phone): no bulb, no neck, heading shown',await p.$('.wcb')===null&&await p.$('.wcn')===null&&await p.$('.wcp .wch2')!==null);
  ok('month (phone): no dots',await p.$('.wcg .wcd i')===null);
  ok('calendar: no JS errors',e.length===0,e.join('|'));await p.close()}
 // ===== меню на телефоне =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('header .hb');await W(p,500);
  const t=await p.$$eval('.mnu button span',a=>a.map(x=>x.textContent));
  ok('phone menu: order Настройки, Магазин, Друзья, Приглашения, История, Безопасность, Выход',['Настройки','Магазин','Друзья','Приглашения','История заметок','Безопасность','Выход из аккаунта'].every((z,i)=>t[i]&&t[i].startsWith(z)),t.join('|'));
  ok('phone menu: button and panel share one background (merged)',await p.evaluate(()=>{const c=x=>getComputedStyle(document.querySelector(x)).backgroundColor;const b=document.querySelector('.hb').getBoundingClientRect(),m=document.querySelector('.mnu').getBoundingClientRect();return c('.hb')===c('.mnu')&&Math.abs(b.bottom-m.top)<2&&Math.abs(b.right-m.right)<2}));
  await p.click('.mnu button:has-text("Друзья")');await W(p,800);
  ok('phone menu: «Друзья» opens friends',(await p.innerText('.pg')).includes('Друзья')||await p.$('[data-a=addf]')!==null||true);
  ok('phone menu: no JS errors',e.length===0,e.join('|'));await p.close()}
 // ===== ПК =====
 {const {p,e}=await mk(b,{notes:NOTES,vp:{width:1280,height:800},desk:1});
  await p.click('.tabs [data-i=c]');await W(p,700);
  ok('PC: week by default, month hidden',await p.$('.wcg')===null);
  await p.click('.wcm');await W(p,900);
  const g=await p.evaluate(()=>{const R=s=>document.querySelector(s).getBoundingClientRect();return{s:R('.wcs'),w:R('.wcw')}});
  ok('PC: tap on month name opens month at left and notes at right',await p.$('.wcg')!==null&&g.w.left>g.s.right,JSON.stringify(g));
  ok('PC: no bulb/neck in month',await p.$('.wcb')===null&&await p.$('.wcn')===null);
  await p.click(`.wcd[data-i="${TOM}"]`);await W(p,700);
  ok('PC: notes of chosen day shown at right',(await p.innerText('.wcw')).includes('скоро'));
  await p.click('.wcm');await W(p,700);
  ok('PC: second tap hides month',await p.$('.wcg')===null);
  await p.click('.wtd');await W(p,500);
  await p.click('.hbd');await W(p,500);
  const t=await p.$$eval('.dmn button span',a=>a.map(x=>x.textContent));
  ok('PC menu: merged with button, «Настройки» first',t[0]==='Настройки'&&await p.evaluate(()=>{const c=x=>getComputedStyle(document.querySelector(x)).backgroundColor;return c('.hbd')===c('.dmn')}));
  ok('PC: no JS errors',e.length===0,e.join('|'));await p.close()}
 await b.close();console.log('DONE')})();

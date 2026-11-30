// 1.1.2.9: капельки, компактные карточки календаря, пункты плана с кнопкой даты, месяц цветными ячейками, приглашения, ползунок. Запуск как t_116.
const {chromium,mk,N,ok,TODAY,TOM,YEST}=require('./h111.js');
const W=(p,t=500)=>p.waitForTimeout(t);
(async()=>{const b=await chromium.launch();
 const notes=[N(1,'план',{due:TODAY,tasks:[{text:'один',done:true},{text:'два',done:false,tm:'12:30',dd:TOM},{text:'три',done:false,tm:'09:00'}]}),N(2,'лаба',{due:YEST})];
 const {p,e}=await mk(b,{notes});
 await p.click('nav [data-i=c]');await W(p,900);
 ok('calendar: drop neck present, no old triangle clip',await p.$('.wc.nk .wcn')!==null);
 const t0=await p.innerText('.wcp');
 ok('card: no date chip, no "сегодня", no X',!/29\.11|\d\d\.\d\d/.test(t0)&&!t0.includes('сегодня')&&await p.$('.wcp [data-a=del]')===null,t0);
 ok('card: plan collapsed, chevron without numbers',await p.$('.wcp .tk')===null&&(await p.innerText('.wcp .arrb')).trim()==='');
 const h1=await p.$eval('.wcp',x=>x.getBoundingClientRect().height);
 ok('panel is compact (no big empty space)',h1<150,String(h1));
 await p.click('.wcp [data-a=hexp]');await W(p,700);
 ok('chevron expands the plan',(await p.$$('.wcp .tk')).length===3);
 ok('item with date: button with date+time and chevron',await p.$eval('.wcp .itl',(x,t)=>x.innerText.includes(t.slice(8)+'.'+t.slice(5,7))&&x.innerText.includes('12:30')&&!!x.querySelector('svg'),TOM));
 ok('item with only time: plain label, no button',(await p.$$('.wcp .itl')).length===1&&(await p.innerText('.wcp')).includes('09:00'));
 await p.click('.wcp .itl');await W(p,800);
 ok('date button jumps to that day in the calendar',await p.$(`.wcd.s[data-i="${TOM}"]`)!==null||(await p.innerText('.wcp')).includes(TOM.slice(8)));
 // month: colored cells, no dots, only today's week highlighted
 const drag=async(sel,dx,dy)=>{const bb=await p.$eval(sel,e=>{const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});await p.mouse.move(bb.x,bb.y);await p.mouse.down();for(let i=1;i<=8;i++){await p.mouse.move(bb.x+dx*i/8,bb.y+dy*i/8);await p.waitForTimeout(15)}await p.mouse.up();await p.waitForTimeout(600)};
 await drag('.wcs',0,110);
 ok('month: no dots under numbers',await p.$('.wcg .wcd i')===null);
 ok('month: cells with notes are colored',await p.$eval(`.wcg .wcd[data-i="${TODAY}"] b`,x=>getComputedStyle(x).backgroundColor!=='rgba(0, 0, 0, 0)'));
 ok('month: exactly one highlighted week (today)',(await p.$$('.wcr.cur')).length===1);
 await p.click('.wct [data-a=mo][data-i="1"]');await W(p,700);
 ok('next month: no highlighted week',(await p.$$('.wcr.cur')).length===0);
 // invites
 await p.click('header .hb');await W(p);await p.click('.mnu button:has-text("Приглашения")');await W(p,800);
 await p.click('.seg [data-i=out]');await W(p,800);
 ok('invites: empty-state title is plain text (no toggle look)',await p.$eval('.iem b',x=>getComputedStyle(x).position==='static'&&parseInt(getComputedStyle(x).width)>150));
 // nav slider must not move the page
 await p.click('[data-a=acb]').catch(()=>{});await W(p,700);await p.click('nav [data-i=m]');await W(p,700);
 const cd=await p.evaluate(()=>{const n=document.querySelector('nav').getBoundingClientRect();return{x:n.x+40,y:n.y+n.height/2,w:n.width}});
 const sw=await p.evaluate(()=>{let moved=false;const pg=document.querySelector('.pg');new MutationObserver(()=>{if(pg.style.transform&&pg.style.transform!=='translate3d(0px, 0px, 0px)'&&pg.style.transform!=='')moved=true}).observe(pg,{attributes:true,attributeFilter:['style']});window.__mv=()=>moved;return 1});
 const cdp=await p.context().newCDPSession(p);
 const tp=(x,y)=>[{x,y,id:1}];
 await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:tp(cd.x,cd.y)});await W(p,400);
 for(let i=1;i<=10;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:tp(cd.x+i*25,cd.y)});await p.waitForTimeout(20)}
 const mv=await p.evaluate(()=>window.__mv());
 await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await W(p,600);
 ok('nav slider drag: page content does not move',!mv);
 ok('no JS errors',e.length===0,e.join(' | '));
 await b.close()})();

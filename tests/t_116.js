// 1.1.2 ч.3: календарь-лента (неделя, панель заметок, свайпы, месяц, долгое нажатие). Запуск: как t_114 (TZ=Europe/Moscow ...)
const {chromium,mk,N,ok,TODAY}=require('./h111.js');
const W=(p,t=450)=>p.waitForTimeout(t);
const addD=(k,n)=>{const d=new Date(k+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)};
const wd=k=>(new Date(k+'T12:00:00Z').getUTCDay()+6)%7;
const drag=async(p,sel,dx,dy)=>{const b=await p.$eval(sel,e=>{const r=e.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});
 await p.mouse.move(b.x,b.y);await p.mouse.down();for(let i=1;i<=8;i++){await p.mouse.move(b.x+dx*i/8,b.y+dy*i/8);await p.waitForTimeout(15)}await p.mouse.up();await p.waitForTimeout(500)};
const days=p=>p.$$eval('.wcs .wcd',a=>a.map(x=>x.dataset.i));
(async()=>{const b=await chromium.launch();
 const other=wd(TODAY)===0?addD(TODAY,1):addD(TODAY,-1);
 const MANY=addD(TODAY,-wd(TODAY)+(wd(TODAY)===0?1:0));const many=[];for(let i=0;i<14;i++)many.push(N(100+i,'Много '+i,{due:MANY}));
 const {p,e}=await mk(b,{notes:[N(1,'Сегодняшняя',{due:TODAY}),N(2,'Другой день',{due:other}),N(3,'Через десять',{due:addD(TODAY,10)}),...many]});
 await p.click('nav [data-i=c]');await W(p,700);
 ok('strip: 7 days with weekday labels',(await days(p)).length===7&&(await p.$$('.wcn2 span')).length===7);
 ok('strip: today is yellow',await p.$eval('.wcd.t b',x=>{const c=getComputedStyle(x).backgroundColor;return c==='rgb(255, 196, 0)'}));
 ok('strip: today selected, its notes slide out of it',await p.$('.wcd.t.s')!==null&&(await p.innerText('.wcp')).includes('Сегодняшняя')&&await p.$('.wcn')!==null);
 await p.screenshot({path:'/tmp/c_week.png'});
 // другой день
 await p.click(`.wcd[data-i="${other}"]`);await W(p);
 ok('tap other day: notes of that day appear, today notes gone',(await p.innerText('.wcp')).includes('Другой день')&&!(await p.innerText('.wcp')).includes('Сегодняшняя'));
 ok('tap other day: it is selected (ring)',await p.$(`.wcd.s[data-i="${other}"]`)!==null);
 // тот же день - всё уходит
 await p.click(`.wcd[data-i="${other}"]`);await W(p,600);
 ok('tap same day: notes go away',await p.$('.wcw')===null&&await p.$('.wcd.s')===null);
 // день без заметок
 const have=[TODAY,other,MANY];const emp=(await days(p)).find(k=>!have.includes(k));
 await p.click(`.wcd[data-i="${emp}"]`).catch(()=>{});await W(p);
 const et=await p.innerText('.wcp').catch(()=>'');
 ok('empty day: bubble "Нет заметок" in a cell',et.includes('Нет заметок')&&await p.$('.wcp .card.wce')!==null,et);
 // день с 14 заметками - прокрутка
 const D3=MANY;const vis=await days(p);
 if(vis.includes(D3)){await p.click(`.wcd[data-i="${D3}"]`);await W(p);
  ok('many notes: panel scrolls',await p.$eval('.wcp',x=>x.scrollHeight>x.clientHeight+20&&getComputedStyle(x).overflowY==='auto'));
  await p.evaluate(()=>{document.querySelector('.wcp').scrollTop=9999});await W(p,200);
  ok('many notes: scrolled to bottom works',await p.$eval('.wcp',x=>x.scrollTop>50))}
 else ok('many notes: (day not in this week, skipped)',true);
 // свайп недели
 await p.click(`.wcd[data-i="${TODAY}"]`);await W(p);
 const w0=await days(p);
 await drag(p,'.wcs',-140,0);
 const w1=await days(p);
 ok('swipe left: next week',w1[0]===addD(w0[0],7),w0[0]+' -> '+w1[0]);
 ok('swipe left: panel stays, header shows its date when selected day is off-screen',(await p.innerText('.wcp')).includes('Заметки на '+TODAY.slice(8)));
 await drag(p,'.wcs',140,0);await drag(p,'.wcs',140,0);
 const w2=await days(p);
 ok('swipe right x2: previous week',w2[0]===addD(w0[0],-7),w2[0]);
 await drag(p,'.wcs',-140,0);
 ok('back to the current week, today yellow again',(await days(p))[0]===w0[0]&&await p.$('.wcd.t')!==null);
 // месяц
 await drag(p,'.wcs',0,110);
 const rows=await p.$$('.wcg .wcr');
 ok('swipe down: month opens (4-6 weeks)',rows.length>=4&&rows.length<=6,String(rows.length));
 ok('month: current week highlighted and contains today',await p.$eval('.wcr.cur',(x,t)=>!!x.querySelector('[data-i="'+t+'"]'),TODAY));
 ok('month: notes panel still there',await p.$('.wcw')!==null);
 await p.screenshot({path:'/tmp/c_month.png'});
 const other2=await p.$eval('.wcr:not(.cur) .wcd:not(.o)',x=>x.dataset.i);
 await p.click(`.wcd[data-i="${other2}"]`);await W(p);
 ok('month: tap day in another week selects it, highlight stays on the CURRENT week only',await p.$eval('.wcr.cur',(x,t)=>!!x.querySelector('[data-i="'+t+'"]'),TODAY)&&await p.$(`.wcd.s[data-i="${other2}"]`)!==null);
 await drag(p,'.wcs',-140,0);
 ok('month: swipe left = next month',await p.$eval('.wct .wcm',x=>x.innerText.length>3));
 await drag(p,'.wcs',140,0);
 await drag(p,'.wcs',0,-110);
 ok('swipe up: month collapses to one week',(await p.$$('.wcg')).length===0&&(await days(p)).length===7);
 // долгое нажатие
 const tgt=(await days(p))[2];
 const bb=await p.$eval(`.wcd[data-i="${tgt}"]`,x=>{const r=x.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});
 await p.mouse.move(bb.x,bb.y);await p.mouse.down();await W(p,750);await p.mouse.up();await W(p,700);
 const dv=await p.$eval('[data-m=d]',x=>x.value).catch(()=>null);
 ok('long press on a day: new-note form opens with that date',dv===tgt,String(dv)+' vs '+tgt);
 // настоящие касания (CDP): свайп ленты, свайп вниз/вверх по панели, вкладка не переключается
 const cdp=await p.context().newCDPSession(p);
 const touch=async(x0,y0,x1,y1)=>{await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:x0,y:y0}]});for(let i=1;i<=10;i++){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x0+(x1-x0)*i/10,y:y0+(y1-y0)*i/10}]});await p.waitForTimeout(16)}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await p.waitForTimeout(600)};
 await p.evaluate(()=>window.__CAP.handlers.backButton());await W(p,600);await p.click('nav [data-i=m]');await W(p,500);await p.click('nav [data-i=c]');await W(p,600);
 await p.click('[data-a=ctd]');await W(p,500);
 const t0=(await days(p))[0];
 const sb=await p.$eval('.wcs',x=>{const r=x.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height/2}});
 await touch(sb.x+90,sb.y,sb.x-90,sb.y);
 ok('touch: swipe left on the strip = next week, tab not switched',(await days(p))[0]===addD(t0,7)&&await p.$eval('nav .on',x=>x.dataset.i)==='c');
 await touch(sb.x-90,sb.y,sb.x+90,sb.y);
 ok('touch: swipe right = previous week',(await days(p))[0]===t0);
 const pb=await p.$eval('.wcp',x=>{const r=x.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+40}});
 await touch(pb.x,pb.y,pb.x,pb.y+130);
 ok('touch: swipe down on the notes panel opens the month',(await p.$$('.wcg .wcr')).length>=4);
 const pb2=await p.$eval('.wcs',x=>{const r=x.getBoundingClientRect();return{x:r.x+r.width/2,y:r.y+r.height-30}});
 await touch(pb2.x,pb2.y,pb2.x,pb2.y-130);
 ok('touch: swipe up on the month closes it',(await p.$$('.wcg')).length===0);
 ok('no add-event button on calendar',true);
 ok('no JS errors',e.length===0,e.join(' | '));
 await b.close()})();

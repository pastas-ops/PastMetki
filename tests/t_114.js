// 1.1.2: ползунок меню, свёрнутые планы в заметках, профиль, страница заметки, приглашения, предпросмотр украшений. Запуск: node t_114.js
const {chromium,mk,N,ok,TODAY,TOM,D3,DB}=require('./h111.js');
const W=(p,t=350)=>p.waitForTimeout(t);
const ECO={'eco/u1':{coins:50,pinv:['bg:sunset','frame:gold','skin:violet','run','bf:gold','msg:candy'],rev:1}};
const NOTES=[N(1,'План на неделю',{due:TOM,dtm:'10:00',body:'Тело',tasks:[{text:'Купить билеты',done:true},{text:'Собрать вещи',done:false,dd:D3},{text:'Позвонить маме',done:false},{text:'Заправить машину',done:false}]}),N(2,'Идеи',{tasks:[]})];
(async()=>{const b=await chromium.launch();
 // ===== 1. заметки: планы свёрнуты =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=n]');await W(p);await p.click('.cc[data-i=work]');await W(p,500);
  ok('notes: cards are collapsed rows like on home',(await p.$$('.ncd')).length===2&&(await p.$$('.ncd .tplan')).length===0&&(await p.$$('.ncd .arrb')).length===1);
  ok('notes: arrow shows progress 1/4',(await p.innerText('.ncd .arrb')).includes('1/4'));
  await p.click('.ncd .arrb');await W(p,450);
  ok('notes: arrow expands the plan',(await p.$$('.ncd .tplan .tk')).length===4);
  await p.click('.ncd .tplan .tk >> nth=1');await W(p);
  const n1=(await DB(p,'users/u1')).notes.find(n=>n.id===1);
  ok('notes: plan item can be ticked from the list',n1.tasks[1].done===true);
  await p.click('.ncd .arrb');await W(p,500);
  ok('notes: arrow collapses again',(await p.$$('.ncd .tplan')).length===0);
  ok('notes: item date chip is not stretched',await (async()=>{await p.click('.ncd .arrb');await W(p,450);return p.evaluate(()=>{const c=document.querySelector('.ncd .tplan .itm');return !c||c.getBoundingClientRect().width<130})})());
  ok('notes: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 2. ползунок нижнего меню =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=c]');await W(p,500);
  ok('nav: tap still switches tab',await p.$eval('nav button.on',x=>x.dataset.i)==='c');
  const r=await p.$eval('nav',n=>{const q=n.getBoundingClientRect();return{x:q.x,y:q.y+q.height/2,w:q.width}});
  await p.mouse.move(r.x+r.w*0.5,r.y);await p.mouse.down();await p.waitForTimeout(320);
  ok('nav: hold starts drag mode',await p.$eval('nav',n=>n.classList.contains('drag')));
  for(let k=0;k<=9;k++){await p.mouse.move(r.x+r.w*(0.5+k*0.05),r.y);await p.waitForTimeout(25)}
  ok('nav: highlight follows the finger',await p.$eval('nav',n=>+n.style.getPropertyValue('--i')>3));
  await p.mouse.up();await W(p,700);
  ok('nav: release opens the tab under the pill (Профиль)',await p.$eval('nav button.on',x=>x.dataset.i)==='u'&&await p.$('.pf2')!==null);
  ok('nav: drag mode is off after release',await p.$eval('nav',n=>!n.classList.contains('drag')));
  await p.mouse.move(r.x+r.w*0.9,r.y);await p.mouse.down();
  for(let k=0;k<=12;k++){await p.mouse.move(r.x+r.w*(0.9-k*0.07),r.y);await p.waitForTimeout(20)}
  await p.mouse.up();await W(p,700);
  ok('nav: quick swipe to the left works too',await p.$eval('nav button.on',x=>x.dataset.i)==='m'||await p.$eval('nav button.on',x=>x.dataset.i)==='n');
  ok('nav: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 3. профиль =====
 {const {p,e}=await mk(b,{notes:NOTES,extra:ECO,me:{bio:'Привет, я тут'}});
  await p.click('nav [data-i=u]');await W(p,600);
  ok('profile: no three bars above the card',await p.$('.pfbar')===null&&await p.$('.pfw .hb')===null);
  const g=await p.evaluate(()=>{const R=s=>{const q=document.querySelector(s).getBoundingClientRect();return{x:q.x,y:q.y,w:q.width,h:q.height}};const cs=[...document.querySelectorAll('.pf-g>*')].map(x=>{const q=x.getBoundingClientRect();return{t:x.textContent.trim().slice(0,14),x:q.x,y:q.y,w:q.width,h:q.height}});return{bio:R('.pf-bio'),cs}});
  const [ed,coin,ser,fr]=g.cs;
  ok('profile: description above the cells',g.bio.y+g.bio.h<=ed.y+1);
  ok('profile: edit button and coins on one row, coins on the right',Math.abs(ed.y-coin.y)<2&&coin.x>ed.x&&/Монеты/.test(coin.t));
  ok('profile: series and friends below, friends on the right',ser.y>coin.y+coin.h-2&&Math.abs(ser.y-fr.y)<2&&fr.x>ser.x&&/Серия/.test(ser.t)&&/Друзья/.test(fr.t));
  ok('profile: coins cell same size as series cell',Math.abs(coin.w-ser.w)<2&&Math.abs(coin.h-ser.h)<2,JSON.stringify([coin,ser]));
  ok('profile: footer shows version 1.1.2',(await p.innerText('.pf-ver')).includes('1.1.2'));
  ok('profile: no JS errors',e.length===0,e.join(' | '));await p.close()}
 {const {p,e}=await mk(b,{notes:NOTES,desk:true,vp:{width:1280,height:640},extra:ECO,me:{bio:'Привет'}});
  await p.click('.tbar [data-i=u]');await W(p,800);
  ok('profile PC: card scales to fit a short window',await p.evaluate(()=>{const c=document.querySelector('.pf2').getBoundingClientRect();return c.bottom<=innerHeight-60}));
  await p.setViewportSize({width:1280,height:1000});await W(p,500);
  ok('profile PC: card grows back in a tall window',await p.$eval('.pf2',x=>!x.style.zoom||+x.style.zoom>.97));
  ok('profile PC: no hamburger in header on profile',await p.evaluate(()=>![...document.querySelectorAll('.hb')].some(h=>h.getBoundingClientRect().width>0)));
  ok('profile PC: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 4. спящий огонёк не двигается =====
 {const {p,e}=await mk(b,{user:{coins:5,fire:{n:5,last:'2020-01-01',best:5},pinv:['run','skin:violet']},me:{dec:{run:true,cm:'lift',skin:'violet'}}});
  await p.click('nav [data-i=u]');await W(p,600);
  const r=await p.evaluate(()=>{const a=document.querySelector('.pf-av'),ring=document.querySelector('.pf-av .pf-ring'),cre=document.querySelector('.pf-av svg.cre');return{slp:a.classList.contains('slp'),ring:getComputedStyle(ring).animationName,off:cre&&cre.classList.contains('off'),body:cre?getComputedStyle(cre.querySelector('.cr-b')).animationName:'none'}});
  ok('sleeping fire: avatar does not lift',r.slp&&r.ring==='none',JSON.stringify(r));
  ok('sleeping fire: creature has no animation',r.off&&r.body==='none',JSON.stringify(r));
  ok('sleeping fire: no JS errors',e.length===0,e.join(' | '));await p.close()}
 {const {p,e}=await mk(b,{user:{coins:5,fire:{n:5,last:TODAY,best:5},pinv:['run','skin:violet']},me:{dec:{run:true,cm:'sit',skin:'violet'}}});
  await p.click('nav [data-i=u]');await W(p,600);
  const nm=await p.$eval('.pf-av svg.cre .cr-b',x=>getComputedStyle(x).animationName);
  ok('lit fire: body animates with two independent motions (natural)',/crb2/.test(nm)&&/crsw/.test(nm),nm);
  ok('lit fire: arms use different periods',await p.evaluate(()=>{const a=getComputedStyle(document.querySelector('.pf-av .cr-l1')).animationDuration,b=getComputedStyle(document.querySelector('.pf-av .cr-l2')).animationDuration;return a!==b}));
  await p.close()}
 // ===== 5. страница заметки =====
 {const {p,e}=await mk(b,{notes:NOTES});
  await p.click('nav [data-i=n]');await W(p);await p.click('.cc[data-i=work]');await W(p,500);await p.click('.ncd .tt >> nth=1');await W(p,600);
  ok('note page: card, progress bar and rows',await p.$('.nd .ndc .ndpb i')!==null&&(await p.$$('.ndl .tk')).length===4);
  ok('note page: progress 25% (1 of 4)',await p.$eval('.ndpb i',x=>x.style.width)==='25%'&&(await p.innerText('.ndp')).includes('1 из 4'));
  ok('note page: deadline pill',(await p.innerText('.npill')).includes('10:00'));
  ok('note page: date chips are not stretched',await p.evaluate(()=>{const c=document.querySelector('.ndl .itm');return !c||c.getBoundingClientRect().width<130}));
  await p.click('.ndl .tk >> nth=2');await W(p);
  ok('note page: tapping an item ticks it and updates progress',await p.$eval('.ndpb i',x=>x.style.width)==='50%');
  ok('note page: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 6. приглашения =====
 {const extra={'profiles/u3':{name:'Игорь',login:'igor',av:'',inv:'QQ'},'profiles/u4':{name:'Мария',login:'masha',av:'',inv:'MM'},'requests/u4_u1':{from:'u4',to:'u1',ts:1},'requests/u1_u3':{from:'u1',to:'u3',ts:2},'ginv/g1_u1':{gid:'g1',gn:'Поход',ga:'',from:'u4',to:'u1',ts:3}};
  const {p,e}=await mk(b,{extra});
  await p.click('header .hb');await W(p);await p.click('.mnu [data-i=inv]');await W(p,800);
  ok('invites: opens as a page, not a dialog',await p.$('.seg')!==null&&await p.$('dialog[open]')===null);
  ok('invites: left tab "Мне" shows received (2), right tab shows sent (1)',(await p.$$eval('.seg button',a=>a.map(x=>x.textContent.trim()))).join('|')==='Мне2|Отправленные1'&&(await p.$$('.invc')).length===2);
  ok('invites: slider sits under the left tab',await p.$eval('.seg',x=>x.style.getPropertyValue('--s'))==='0');
  await p.click('.seg [data-i=out]');await W(p,600);
  ok('invites: right tab lists sent invitation with wait label',(await p.$$('.invc')).length===1&&(await p.innerText('.invc')).includes('Ожидает')&&(await p.innerText('.invc')).includes('Игорь'));
  ok('invites: slider moves to the right tab',await p.$eval('.seg',x=>x.style.getPropertyValue('--s'))==='1');
  await p.click('[data-a=rqc]');await W(p,600);
  ok('invites: sent invitation can be cancelled (removed from db)',await p.evaluate(()=>!window.__FB.db['requests/u1_u3'])&&(await p.$$('.invc')).length===0&&(await p.innerText('.iem')).length>0);
  await p.click('.seg [data-i=in]');await W(p,600);await p.click('.invc [data-a=acc] >> nth=0');await W(p,800);
  ok('invites: accept creates the chat and removes the card',await p.evaluate(()=>!!window.__FB.db['chats/u1|u4'])&&(await p.$$('.invc')).length===1);
  await p.click('[data-a=acb]');await W(p,600);
  ok('invites: back returns to the profile',await p.$('.pf2')!==null);
  ok('invites: no JS errors',e.length===0,e.join(' | '));await p.close()}
 {const {p,e}=await mk(b,{desk:true,vp:{width:1280,height:800}});
  await p.click('.tbar [data-a=dmn]');await W(p,300);await p.click('.dmn [data-a=mail]');await W(p,700);
  ok('invites PC: sidebar button opens the page; empty state shown',await p.$('.seg')!==null&&await p.$('.iem')!==null);
  await p.click('.seg [data-i=out]');await W(p,500);
  ok('invites PC: empty sent tab offers to invite a friend',(await p.innerText('.iem')).includes('Пригласить'));
  ok('invites PC: no JS errors',e.length===0,e.join(' | '));await p.close()}
 // ===== 7. «Редактировать профиль»: предпросмотр и Надеть/Надето =====
 {const {p,e}=await mk(b,{extra:ECO,me:{bio:'Привет'}});
  await p.click('nav [data-i=u]');await W(p,500);await p.click('.pf-g [data-a=editp]');await W(p,600);
  ok('edit profile: previews like in the shop',(await p.$$('#dlg .shc .shv')).length>=10&&(await p.$$('#dlg .shc .own')).length>=10);
  ok('edit profile: not only names (frame preview has an avatar)',await p.$('#dlg .shc .shv .av')!==null);
  ok('edit profile: "Надеть" before equipping',(await p.innerText('#dlg [data-i="frame:gold"]'))==='Надеть');
  await p.click('#dlg [data-i="frame:gold"]');await W(p,400);
  ok('edit profile: becomes "Надето"',(await p.innerText('#dlg [data-i="frame:gold"]')).includes('Надето'));
  await p.click('#dlg #epsv');await W(p,600);
  const pr=await DB(p,'profiles/u1');
  ok('edit profile: saved to the profile',pr.dec&&pr.dec.frame==='gold',JSON.stringify(pr.dec));
  ok('edit profile: no JS errors',e.length===0,e.join(' | '));await p.close()}
 await b.close();console.log('DONE')})();

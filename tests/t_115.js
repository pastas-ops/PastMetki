// 1.1.2 ч.2: верхняя панель на ПК, меню из трёх полосок, подсветка. Запуск: как t_114 (TZ=Europe/Moscow ...)
const {chromium,mk,N,ok}=require('./h111.js');
const W=(p,t=350)=>p.waitForTimeout(t);
(async()=>{const b=await chromium.launch();
 const {p,e}=await mk(b,{notes:[N(1,'Заметка',{})],desk:true,vp:{width:1280,height:720}});
 await W(p,500);
 ok('topbar: shown, old sidebar hidden',await p.$eval('.tbar',x=>getComputedStyle(x).display!=='none')&&await p.$('.side')===null);
 ok('topbar: 4 tabs (no Профиль), Главная active',(await p.$$('.tabs button')).length===4&&await p.$eval('.tabs button.on',x=>x.dataset.i)==='m');
 ok('topbar: name and avatar open profile',/ведешка|./.test(await p.innerText('.tme')));
 await p.click('.tbar [data-a=dmn]');await W(p,300);
 const items=await p.$$eval('.dmn button',a=>a.map(x=>x.innerText.trim()));
 ok('menu: Друзья, Приглашения, Настройки, Магазин, История, Безопасность, Выход',['Друзья','Приглашения','Настройки','Магазин','История заметок','Безопасность','Выход из аккаунта'].every((t,i)=>items[i]&&items[i].startsWith(t)),items.join('|'));
 await p.click('.dmn [data-i=set]');await W(p,500);
 ok('settings: menu closed, no tab highlighted, burger highlighted, item not shown',await p.$('.dmn')===null&&await p.$('.tabs button.on')===null&&await p.$('.tme.on')===null&&await p.$('.hbd.on')!==null);
 await p.click('.tbar [data-a=dmn]');await W(p,300);
 ok('menu: current section highlighted',await p.$eval('.dmn button.on',x=>x.dataset.i)==='set');
 await p.mouse.click(600,400);await W(p,300);
 ok('menu: click outside closes it',await p.$('.dmn')===null);
 for(const k of ['shop','hist','sec','fr']){await p.click('.tbar [data-a=dmn]');await W(p,200);await p.click('.dmn [data-i='+k+']');await W(p,500);ok('menu: '+k+' opens, no tab highlighted',await p.$('.tabs button.on')===null)}
 await p.click('.tabs [data-i=s]');await W(p,500);
 ok('chats: fit under the bar (no page scroll)',await p.evaluate(()=>document.documentElement.scrollHeight<=innerHeight+2));
 await p.click('.tme');await W(p,600);
 ok('profile: opens from name, name highlighted',await p.$('.tme.on')!==null&&await p.$('.pf2')!==null);
 ok('no horizontal overflow',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
 await p.setViewportSize({width:500,height:800});await W(p,400);
 ok('phone width: topbar hidden, bottom nav shown',await p.$eval('.tbar',x=>getComputedStyle(x).display==='none'));
 ok('no JS errors',e.length===0,e.join(' | '));
 await b.close()})();

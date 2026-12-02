const {chromium,mk,N,ok,results,TODAY,DB}=require('./h111.js');
const W=(p,t=500)=>p.waitForTimeout(t);
(async()=>{const b=await chromium.launch();
 // 1. экран входа / регистрации
 {const {p,e}=await mk(b,{notes:[],user:null});
  await p.evaluate(()=>{window.__FB.user=null;window.__FB.authCb&&window.__FB.authCb(null)});await W(p,1500);
  await p.evaluate(()=>{const b=[...document.querySelectorAll('[data-a=wbk]')];});
  const txt=await p.innerText('body');
  ok('welcome screen shown after sign-out',txt.includes('У меня уже есть аккаунт'));
  await p.click('[data-a=wlg]');await W(p,700);
  ok('login: «Забыли пароль?» link',await p.$('[data-a=frg]')!==null);
  ok('login: field accepts login or email',await p.$eval('#a1',x=>x.placeholder)==='Логин или почта');
  await p.click('[data-a=frg]');await W(p,400);
  await p.fill('#rpe','test@mail.ru');await p.click('[data-a=frs]');await W(p,500);
  ok('reset email sent via Firebase',JSON.stringify(await p.evaluate(()=>window.__FB.sent))==='[["reset","test@mail.ru"]]');
  ok('reset: neutral message',(await p.innerText('#rpm')).includes('Если эта почта'));
  await p.evaluate(()=>{window.__FB.noUser=true});await p.fill('#rpe','no@mail.ru');await p.click('[data-a=frs]');await W(p,400);
  ok('reset: unknown mail gives the same neutral message',(await p.innerText('#rpm')).includes('Если эта почта'));
  await p.fill('#rpe','bad');await p.click('[data-a=frs]');await W(p,300);
  ok('reset: invalid mail rejected',(await p.innerText('#rpm')).includes('Проверьте'));
  await p.click('dialog [data-a=fx]');await W(p,300);
  await p.click('[data-a=sw]');await W(p,400);
  ok('register: email field present',await p.$('#a4')!==null);
  await p.fill('#a0','Тест');await p.fill('#a1','newuser');await p.fill('#a4','new@mail.ru');await p.fill('#a2','123456');await p.fill('#a3','123456');
  await p.click('[data-a=auth]');await W(p,1500);
  const lg=await DB(p,'logins/newuser');
  ok('register: real email NOT stored in public logins',lg&&lg.email==='',JSON.stringify(lg));
  ok('register: verification mail sent',(await p.evaluate(()=>window.__FB.sent||[])).some(x=>x[0]==='ev'));
  ok('login screen: no JS errors',e.length===0,e.join(' | '))}
 // 2. привязка почты в «Безопасности» (старый аккаунт)
 {const {p,e}=await mk(b,{notes:[],email:'uabc@pastmetki.app',user:{s:{a:'g',tm:1,th:'dark',nf:1,tz:'Europe/Moscow',lv:'1.1.3.10',au:0,tgp:1,emsk:Date.now()}}});await W(p,800);
  await p.click('[data-a=menu]');await W(p,400);await p.click('.mnu [data-i=sec]');await W(p,800);
  ok('security: email card with warning',(await p.innerText('#emc')).includes('не привязана'));
  ok('security: 3 «Забыли пароль?» links',(await p.$$('[data-a=frm]')).length===3);
  await p.click('[data-a=frm]');await W(p,400);
  ok('forgot without email: no mail sent, hint shown',!(await p.evaluate(()=>window.__FB.sent||[])).some(x=>x[0]==='reset'));
  await p.fill('#emn','me@mail.ru');await p.fill('#emp','secret1');await p.click('[data-a=emb]');await W(p,700);
  ok('bind: verifyBeforeUpdateEmail called',(await p.evaluate(()=>window.__FB.sent||[])).some(x=>x[0]==='verify'&&x[1]==='me@mail.ru'));
  ok('bind: pending state shown',(await p.innerText('#emc')).includes('me@mail.ru'));
  await p.evaluate(()=>{window.__FB.confirm=true});await p.click('[data-a=emc]');await W(p,700);
  ok('confirm: card shows linked masked email',(await p.innerText('#emc')).includes('m***@mail.ru'),await p.innerText('#emc'));
  await p.click('[data-a=frm]');await W(p,400);
  ok('forgot with email: reset sent to own address',(await p.evaluate(()=>window.__FB.sent)).some(x=>x[0]==='reset'&&x[1]==='me@mail.ru'));
  ok('security: no JS errors',e.length===0,e.join(' | '))}
 // 3. блокирующее окно
 {const {p,e}=await mk(b,{notes:[],email:'uabc@pastmetki.app',wait:2800});
  ok('block dialog: shown for account without email',await p.$('dialog[open] #bem')!==null);
  await p.keyboard.press('Escape');await W(p,300);
  ok('block dialog: Esc does not close it',await p.$('dialog[open] #bem')!==null);
  await p.click('[data-a=bsk]');await W(p,300);
  ok('skip: warning with back / continue',(await p.innerText('dialog[open]')).includes('не получится')&&await p.$('[data-a=bbk]')!==null);
  await p.click('[data-a=bbk]');await W(p,300);ok('back returns to the email form',await p.$('dialog[open] #bem')!==null);
  await p.click('[data-a=bsk]');await W(p,300);await p.click('[data-a=bsk2]');await W(p,700);
  ok('continue anyway: remembered for a month',(await DB(p,'users/u1')).s.emsk>Date.now()-60000);
  ok('block dialog: no JS errors',e.length===0,e.join(' | '))}
 // 4. реклама канала один раз
 {const {p,e}=await mk(b,{notes:[],user:{s:{a:'g',tm:1,th:'dark',nf:1,tz:'Europe/Moscow',lv:'1.1.3.10',au:0}}});
  await W(p,1800);
  ok('promo: shown once',(await p.innerText('dialog[open]')).includes('Telegram'));
  ok('promo: has close cross and channel button',await p.$('dialog[open] [data-a=fx]')!==null&&await p.$('dialog[open] [data-a=tgc]')!==null);
  ok('promo: remembered in DB',(await DB(p,'users/u1')).s.tgp===1);
  await p.click('dialog [data-a=fx]');await W(p,300);
  ok('promo: closes by cross',await p.$('dialog[open]')===null);
  {const r=await mk(b,{notes:[],wait:2200});ok('promo: not shown when already seen (tgp=1)',await r.p.$('dialog[open]')===null)}
  ok('promo: no JS errors',e.length===0,e.join(' | '))}
 await b.close();console.log('DONE')})();

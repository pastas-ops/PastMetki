const {chromium,mk,ok,results,DB}=require('./h111.js');
(async()=>{const b=await chromium.launch();
 const {p}=await mk(b,{notes:[]});
 await p.click('.hb').catch(()=>{});await p.waitForTimeout(300);
 await p.click('.mnu [data-i=set]').catch(()=>{});await p.waitForTimeout(600);
 const sel=await p.$('select[data-m=bgm]');
 ok('settings: «Проверка сообщений» present on Android, default 5',!!sel&&(await sel.inputValue())==='5');
 if(sel){await sel.selectOption('2');await p.waitForTimeout(500);
  const u=await DB(p,'users/u1');ok('settings: choice saved (2 min)',u.s.bgm===2,JSON.stringify(u.s));
  ok('settings: choice stays selected',(await p.inputValue('select[data-m=bgm]'))==='2')}
 console.log('FAILED:',results.filter(r=>r[0]==='FAIL').length);await b.close()})();

const {chromium,mk,N,TODAY}=require('./h111.js');
(async()=>{
 const b=await chromium.launch();
 // 1) DOM после «назад» на телефоне
 let {p,e}=await mk(b,{notes:[N('n1','a')],wait:1500});
 const click=async t=>{await p.evaluate(t=>document.querySelector(`[data-a="tab"][data-i="${t}"]`)?.click(),t);await p.waitForTimeout(700)};
 await click('c');await click('s');await click('u');
 await p.evaluate(()=>history.back());await p.waitForTimeout(900);
 console.log('after back: highlighted tab =',await p.evaluate(()=>document.querySelector('nav .on')?.dataset.i), ' header:',await p.evaluate(()=>(document.querySelector('.pg h1,.pg h2,h1')||{}).textContent));
 await click('m');
 await p.evaluate(()=>document.querySelector('[data-a="qa"][data-i="note"]')?.click());await p.waitForTimeout(900);
 const row=await p.$('#rpw');
 await row.screenshot({path:'/tmp/rp_off_m.png'});
 await p.evaluate(()=>document.querySelector('[data-a="rpx"][data-k="tog"]').click());await p.waitForTimeout(700);
 await row.screenshot({path:'/tmp/rp_on_m.png'});
 console.log('errors',e);
 // 3) то же на ПК
 const d=await mk(b,{notes:[N('n1','a')],desk:1,vp:{width:1366,height:800},wait:1500});
 await d.p.evaluate(()=>document.querySelector('[data-a="qa"][data-i="note"]')?.click());await d.p.waitForTimeout(900);
 const r2=await d.p.$('#rpw');await r2.screenshot({path:'/tmp/rp_off_d.png'});
 await d.p.evaluate(()=>document.querySelector('[data-a="rpx"][data-k="tog"]').click());await d.p.waitForTimeout(700);
 await r2.screenshot({path:'/tmp/rp_on_d.png'});
 console.log('errors d',d.e);
 await b.close();
})();

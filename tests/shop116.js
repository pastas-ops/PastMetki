const {chromium,mk,N}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
(async()=>{const b=await chromium.launch();
 const {p,e}=await mk(b,{notes:[N('n1','a')],user:{coins:500},wait:1500});
 await p.evaluate(()=>{const d=document.querySelector('dialog[open]');if(d)d.close()});
 await fire(p,'acs','shop');await p.waitForTimeout(900);
 console.log(await p.evaluate(()=>[...document.querySelectorAll('[data-a="stab"]')].map(x=>x.dataset.i).join(',')));
 await fire(p,'stab','set');await p.waitForTimeout(900);
 await p.screenshot({path:'/home/claude/s_shop.png',fullPage:false});
 console.log(await p.evaluate(()=>document.body.innerText.match(/Бесплатно до [0-9.]+/g)));
 // claim ginger
 await fire(p,'buy','set:ginger');await p.waitForTimeout(1200);
 console.log('pinv',await p.evaluate(()=>JSON.stringify((window.__FB.db['eco/u1']||window.__FB.db['users/u1']||{}).pinv)),await p.evaluate(()=>Object.keys(window.__FB.db).filter(k=>/eco|pur|inv/.test(k)).join(',')));
 console.log(e.join('|'));
 await b.close()})();

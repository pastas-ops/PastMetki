const {chromium,mk,N}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
(async()=>{const b=await chromium.launch();
 {const {p}=await mk(b,{notes:[N('n1','a')],user:{fire:{n:7,last:'x'}},wait:1500});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(600);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]').click());await p.waitForTimeout(1200);
  await p.screenshot({path:'/home/claude/s_head.png',clip:{x:0,y:0,width:390,height:260}});
  console.log(await p.evaluate(()=>{const n=document.querySelector('header.chh2 .chn');const r=n.getBoundingClientRect();return JSON.stringify([r.width,r.height,n.textContent,getComputedStyle(n).display])}));
  await p.close()}
 {const user={st:{y:{'2026':{nc:12,nd:9,dd:4,ld:1,ti:30,fr:2,ms:40,mt:{'u2':{n:80,l:'Аня'}}}}},coins:55,pinv:['run']};
  const {p}=await mk(b,{notes:[N('n1','a')],user,wait:1500});
  await p.screenshot({path:'/home/claude/s_home.png'});
  await p.evaluate(()=>{const d=document.querySelector('dialog[open]');if(d)d.close()});await p.waitForTimeout(300);await fire(p,'rcs');await p.waitForTimeout(600);
  for(let i=0;i<7;i++){await p.waitForTimeout(1300);await p.screenshot({path:`/home/claude/s_rc${i}.png`});await p.evaluate(()=>{const n=document.querySelector('#rcp [data-rc="n"]');if(n)n.click()})}
 }
 await b.close()})();

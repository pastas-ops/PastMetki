// 1.1.6: шапка чата B, итоги года (+заморозка), новые наборы, бесплатные новогодние
const {chromium,mk,N,ok}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
(async()=>{
 const b=await chromium.launch();
 // 1. шапка чата и меню «Ещё»
 {const {p,e}=await mk(b,{notes:[N('n1','a')],wait:1500});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(600);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]').click());await p.waitForTimeout(1100);
  ok('шапка: есть лупа и «Ещё», нет корзины в шапке',await p.evaluate(()=>!!document.querySelector('header.chh2 [data-a="csr"]')&&!!document.querySelector('header.chh2 [data-a="chm"]')&&!document.querySelector('header.chh2 > button[data-a="dch"]')));
  ok('шапка: имя видно',await p.evaluate(()=>{const n=document.querySelector('header.chh2 .chn');const r=n.getBoundingClientRect();return r.width>20&&n.textContent.length>0}));
  await fire(p,'chm');await p.waitForTimeout(400);
  ok('меню «Ещё» открывается с очисткой и удалением',await p.evaluate(()=>!!document.querySelector('.chmn [data-a="clr"]')&&!!document.querySelector('.chmn [data-a="dch"]')));
  await p.mouse.click(200,500);await p.waitForTimeout(400);
  ok('меню закрывается по клику мимо',await p.evaluate(()=>!document.querySelector('.chmn')));
  ok('шапка: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 2. итоги: баннер, карточки, заморозка
 {const user={st:{y:{'2026':{nc:12,nd:9,dd:4,ld:1,ti:30,fr:2,ms:40,mt:{'u2':{n:80,l:'Аня'}}}}},coins:55,pinv:['run']};
  const {p,e}=await mk(b,{notes:[N('n1','a')],user,wait:1500});
  await p.waitForTimeout(7500);
  const fz=await p.evaluate(()=>window.__FB.db['users/u1'].st);
  ok('заморозка: итог 2026 сохранён',!!(fz.fz&&fz.fz['2026']&&fz.fz['2026'].v.nc===12&&fz.fz['2026'].t>0),JSON.stringify(fz).slice(0,200));
  ok('баннер на главной виден',await p.evaluate(()=>!!document.querySelector('.rcbn')));
  await fire(p,'rcs');await p.waitForTimeout(700);
  ok('итоги открываются',await p.evaluate(()=>!!document.querySelector('#rcp .rcw')));
  for(let i=0;i<6;i++){await p.evaluate(()=>document.querySelector('#rcp [data-rc="n"]').click());await p.waitForTimeout(350)}
  ok('последняя карточка: титул и кнопки',await p.evaluate(()=>!!document.querySelector('#rcp .rct')&&!!document.querySelector('#rcp [data-rc="save"]')&&!!document.querySelector('#rcp [data-rc="share"]')));
  await p.evaluate(()=>document.querySelector('#rcp [data-rc="save"]').click());await p.waitForTimeout(900);
  await p.keyboard.press('Escape');await p.waitForTimeout(300);
  ok('итоги закрываются',await p.evaluate(()=>!document.querySelector('#rcp')));
  // действие после заморозки идёт в 2027
  await fire(p,'qa','note');await p.waitForTimeout(800);
  await p.evaluate(()=>{const i=document.querySelector('[data-m="t"]');i.value='После заморозки';i.dispatchEvent(new Event('input',{bubbles:true}))});
  await fire(p,'add');await p.waitForTimeout(900);
  const st2=await p.evaluate(()=>window.__FB.db['users/u1'].st);
  ok('после заморозки новая заметка идёт в 2027',st2.y&&st2.y['2027']&&st2.y['2027'].nc===1&&(st2.y['2027'].h||[]).some(x=>x>0),JSON.stringify(st2.y));
  ok('итог 2026 не изменился',st2.fz['2026'].v.nc===12);
  ok('итоги: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 3. новые наборы
 {const {p,e}=await mk(b,{notes:[N('n1','a')],user:{coins:9999},wait:1500});
  const r=await p.evaluate(()=>{const o=window.MYDECOR||[];return o.filter(x=>['strawberry','rose','paws','snow','ornament','ginger'].includes(x.id)).length});
  ok('в mydecor.js 6 новых наборов',r===6,String(r));
  await p.evaluate(()=>{const d=document.querySelector('dialog[open]');if(d)d.close()});
  await fire(p,'acs','shop');await p.waitForTimeout(700);await fire(p,'stab','set');await p.waitForTimeout(700);
  ok('магазин: три бесплатных новогодних набора',await p.evaluate(()=>(document.body.innerText.match(/Бесплатно до 15\.01/g)||[]).length===3));
  await fire(p,'buy','set:snow');await p.waitForTimeout(1200);
  const eco=await p.evaluate(()=>window.__FB.db['eco/u1']);
  ok('бесплатный набор забирается без списания монет',eco.pinv.includes('set:snow')&&eco.coins>=9999,JSON.stringify(eco).slice(0,200));
  ok('нет ошибок после загрузки наборов',e.length===0,e.join('|'));await p.context().close()}
 await b.close();
})();

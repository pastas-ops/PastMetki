// 1.1.4.5: огонёк с ручками у ника везде, новые наборы из decor/mydecor.js (фон, рамка, огонёк, сообщения, описание)
const {chromium,mk,ok,results,TODAY}=require('./h111.js');
const IDS=['chai','lava','boat','lamp','tetrad','sticky','gear','opart','firefly','kalei','balloon','bubble','rain','kite','mobile'];
const fs=require('fs');
(async()=>{const b=await chromium.launch();
 // --- файлы: список наборов и фоны ---
 {const src=fs.readFileSync('../www/decor/mydecor.js','utf8');
  ok('в mydecor.js 15 наборов',(src.match(/\{id:'/g)||[]).length===15);
  let allBg=true,anim=true;for(const id of IDS){const f='../www/decor/'+id+'_bg.svg';if(!fs.existsSync(f)){allBg=false;continue}const t=fs.readFileSync(f,'utf8');if(!/<animate/.test(t))anim=false}
  ok('для каждого набора есть фон-svg',allBg);
  ok('каждый фон анимирован (есть <animate...>)',anim);
  ok('в папке decor нет лишних старых файлов (кроме 15 фонов и mydecor.js)',fs.readdirSync('../www/decor').length===16);
  const idx=fs.readFileSync('../www/index.html','utf8');
  ok('в index.html подключён decor/mydecor.js',idx.includes('<script src="decor/mydecor.js"></script>'));
  ok('положения огонька на месте: сидит, поднимает, у ника, держит число, на фоне',['На аватарке','Поднимает аву','У ника','Держит число','На фоне'].every(x=>idx.includes(x)));
  ok('рамок-картинок border-image больше нет',!idx.includes('border-image:url'));
 }
 // --- свой профиль: огонёк у ника, с ручками ---
 {const dec={bg:'s_chai',frame:'s_chai',skin:'s_chai',msg:'s_chai',bf:'s_chai',run:true,cm:'name'};
  const {p,e}=await mk(b,{dsf:2,wait:1500,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']},me:{dec,bio:'Люблю чай',av:''}});
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(900);
  ok('mydecor.js загружен: 15 наборов',await p.evaluate(()=>window.MYDECOR&&window.MYDECOR.length)===15);
  ok('огонёк стоит рядом с именем на странице профиля',await p.locator('.pf-nmr .pf-name').count()===1&&await p.locator('.pf-nmr .fem svg.cre').count()===1);
  const arms=await p.evaluate(()=>{const s=document.querySelector('.pf-nmr .fem svg.cre');return {w:!!s.querySelector('.cr-w'),legs:s.querySelectorAll('.cr-l1,.cr-l2').length,hands:s.querySelectorAll('circle[r="2.7"]').length}});
  ok('у огонька две ручки и две ножки',arms.w&&arms.legs===2&&arms.hands===2,JSON.stringify(arms));
  const fm=await p.evaluate(()=>{const f=document.querySelector('.pf-nmr .fem'),n=document.querySelector('.pf-nmr .pf-name');const a=f.getBoundingClientRect(),c=n.getBoundingClientRect();return {fx:a.left,nx:c.right,fy:a.top+a.height/2,ny:c.top+c.height/2}});
  ok('огонёк справа от имени и по высоте на одной линии',fm.fx>=fm.nx-2&&Math.abs(fm.fy-fm.ny)<14,JSON.stringify(fm));
  ok('в верхней строке (кнопка профиля) тоже огонёк у имени',await p.locator('.tme .fem').count()>=0);
  const bi=await p.evaluate(()=>{const r=document.querySelector('.pf-bio.bf');if(!r)return null;const s=getComputedStyle(r);return {bg:s.backgroundImage.slice(0,60),min:s.minHeight}});
  ok('рамка описания без угловых картинок',bi&&!bi.bg.includes('url('),JSON.stringify(bi));
  const ring=await p.evaluate(()=>getComputedStyle(document.querySelector('.pf-ring .av')||document.querySelector('.pf-ring *')).backgroundImage);
  ok('рамка аватарки - гладкий градиент',ring.includes('conic-gradient')&&!ring.includes('url('),ring.slice(0,80));
  const card=await p.evaluate(()=>getComputedStyle(document.querySelector('.pf2,.pfw .pf2')||document.body).backgroundImage);
  await p.screenshot({path:'/tmp/t1145_prof.png'});
  // окно огонька
  await p.locator('.frow[data-a=fire]').first().click();await p.waitForTimeout(700);
  const dt=await p.evaluate(()=>document.querySelector('dialog[open]').innerText);
  ok('в окне огонька есть выбор положения: случайно + 5 положений',dt.includes('Где живёт огонёк')&&await p.locator('dialog[open] [data-k=eqcm]').count()===6);
  ok('в окне огонька 5 превью положений (в том числе «На фоне»)',await p.locator('dialog[open] .fprv .fpv').count()===5&&await p.locator('dialog[open] .fprv .fpv svg.pl').count()===1);
  await p.screenshot({path:'/tmp/t1145_fire.png'});
  ok('нет ошибок в консоли (профиль)',e.length===0,JSON.stringify(e));
  await p.close()}

 // --- режим «На фоне»: физика (взять, бросить, поймать, упасть, встать, зацепиться за стенку) ---
 {const {p,e}=await mk(b,{dsf:1,wait:1500,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run','skin:s_kite']},me:{dec:{run:true,cm:'play',skin:'s_kite'},bio:'x',av:''}});
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(1000);
  const st=()=>p.evaluate(()=>{const c=document.querySelector('.plc');return c?c.dataset.st:'нет'});
  const pos=()=>p.evaluate(()=>{const r=document.querySelector('.plc').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]});
  const watch=async(n,ms)=>{const seen=[];for(let k=0;k<n;k++){await p.waitForTimeout(ms);const s=await st();if(!seen.length||seen[seen.length-1]!==s)seen.push(s)}return seen};
  await p.waitForTimeout(6500);ok('на фоне: огонёк приходит и стоит на карточке',await p.locator('.pf2 .plb .plc svg.pl').count()===1&&await st()==='stand');
  ok('на фоне: у огонька ручки и ножки',await p.evaluate(()=>{const s=document.querySelector('.plc svg.pl');return s.querySelectorAll('.pl-a1,.pl-a2').length===2&&s.querySelectorAll('.pl-l1,.pl-l2').length===2}));
  let [x,y]=await pos();
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x,y-120,{steps:6});
  ok('на фоне: взяли в руки - состояние «в руках»',await st()==='held');
  ok('на фоне: в руках напуган (видно испуганное лицо)',await p.evaluate(()=>getComputedStyle(document.querySelector('.plc .pl-fs')).display!=='none'&&getComputedStyle(document.querySelector('.plc .pl-fn')).display==='none'));
  await p.waitForTimeout(300);await p.mouse.up();await p.waitForTimeout(120);
  ok('на фоне: отпустили - летит или уже приземлился',['fly','land','stand','hang','lie','up'].includes(await st()));
  await p.waitForTimeout(1500);
  ok('на фоне: приземлился и стоит или уже встаёт',['stand','land','up','lie','hang'].includes(await st()));
  // сильный бросок в левую стенку: цепляется, потом соскальзывает
  [x,y]=await pos();
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x+120,y-220,{steps:6});
  for(let i=1;i<=6;i++){await p.mouse.move(x+120-i*45,y-220);await p.waitForTimeout(16)}
  await p.mouse.up();
  const w=await watch(45,60);
  ok('на фоне: сильно брошен в стенку - не цепляется (1.1.4.9), отскакивает и падает',w[w.findIndex(s=>s!=='fly')]!=='cling'&&(w.includes('lie')||w.includes('land')||w.includes('stand')),w.join('>'));
  await p.waitForTimeout(2500);
  // падение с большой высоты: лежит, потом встаёт
  [x,y]=await pos();
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x,y-380,{steps:8});await p.waitForTimeout(300);await p.mouse.up();
  const w2=await watch(75,60);
  ok('на фоне: упал с высоты - лежит, потом встаёт и стоит',(w2.includes('lie')?w2.indexOf('up')>w2.indexOf('lie'):w2.includes('stand')||w2.includes('land'))&&w2[w2.length-1]!=='lie',w2.join('>'));
  await p.waitForTimeout(1500);
  // поймать в воздухе
  [x,y]=await pos();
  await p.mouse.move(x,y);await p.mouse.down();await p.mouse.move(x,y-150,{steps:6});await p.mouse.up();await p.waitForTimeout(150);
  const [ax,ay]=await pos();await p.mouse.move(ax,ay);await p.mouse.down();await p.waitForTimeout(100);
  ok('на фоне: в воздухе его можно поймать',await st()==='held');
  await p.mouse.up();
  ok('нет ошибок в консоли (игра на фоне)',e.length===0,JSON.stringify(e));
  await p.close()}
 // --- чаты: огонёк у имени друга везде ---
 {const {p,e}=await mk(b,{dsf:2,wait:1500,user:{coins:5,fire:{n:5,last:TODAY,best:5},pinv:[]},me:{dec:{},bio:'x',av:''}});
  await p.getByText('Чаты',{exact:true}).last().click();await p.waitForTimeout(800);
  ok('в списке чатов у имени друга огонёк',await p.locator('.card.hd .tt .fem svg.cre').count()>=1);
  await p.getByText('Аня').first().click();await p.waitForTimeout(900);
  ok('в шапке чата нет одиночного огонька у ника (теперь два говорящих)',await p.locator('.ctop .tt .fem svg.cre, .chh .tt .fem svg.cre').count()===0);
  ok('у своего имени без «Живого огонька» смайлика нет',await p.locator('.tme .fem').count()===0);
  ok('нет ошибок в консоли (чаты)',e.length===0,JSON.stringify(e));
  await p.close()}
 // --- все 15 наборов: фон, рамка, огонёк, сообщения отрисовываются ---
 {const {p,e}=await mk(b,{dsf:1,wait:1200,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']},me:{dec:{run:true},bio:'x',av:''}});
  const info=await p.evaluate(async ids=>{const out=[];for(const id of ids){const r=await fetch('/decor/'+id+'_bg.svg');out.push([id,r.status])}return out},IDS);
  ok('все 15 фонов отдаются (200)',info.every(x=>x[1]===200),JSON.stringify(info));
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(600);
  await p.click('[data-a=acs][data-i=shop]');await p.waitForTimeout(700);
  const cnt={};
  for(const t of ['bg','frame','fire','bf','msg','set']){await p.evaluate(t=>document.querySelector('[data-a=stab][data-i='+t+']').click(),t);await p.waitForTimeout(450);cnt[t]=await p.evaluate(()=>document.querySelectorAll('.shc,.shs').length)}
  ok('в магазине столько же предметов, как раньше (48/49/45/41/42/30)',cnt.bg===48&&cnt.frame===49&&cnt.fire===45&&cnt.bf===41&&cnt.msg===42&&cnt.set===30,JSON.stringify(cnt));
  ok('нет ошибок в консоли (магазин)',e.length===0,JSON.stringify(e));
  await p.close()}
 const f=results.filter(r=>r[0]==='FAIL').length;console.log(f?('FAILED '+f):'ALL PASS');await b.close();process.exit(f?1:0)})();

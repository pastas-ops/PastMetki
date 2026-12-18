const {chromium,mk,N,TODAY,TOM,D3,ok}=require('./h111.js');
(async()=>{
 const b=await chromium.launch();
 const notes=[N('n1','Купить молоко',{due:TODAY}),N('n2','Сдать отчёт',{due:TOM})];
 for(const [nm,o] of [['phone',{}],['desk',{desk:1,vp:{width:1366,height:800}}]]){
  const {p,e}=await mk(b,{notes,...o});
  const tabv=()=>p.evaluate(()=>(window.pmNav().slice(-1)[0]||'?').charAt(0));
  const click=async t=>{await p.evaluate(t=>document.querySelector(`[data-a="tab"][data-i="${t}"]`)?.click(),t);await p.waitForTimeout(700)};
  const back=async()=>{await p.evaluate(()=>history.back());await p.waitForTimeout(700)};
  const seq=[];for(const t of ['n','c','s','u']){await click(t)}
  // выбрать день в календаре не нужно; проверяем порядок вкладок
  for(let i=0;i<4;i++){await back();seq.push(await tabv())}
  ok(nm+': назад по порядку u->s->c->n->m',seq.join('')==='scnm',seq.join(','));
  // чат: календарь -> чаты -> открыть чат -> назад (список) -> назад (календарь)
  await click('c');await click('s');
  await p.evaluate(()=>document.querySelector('[data-a="chat"]')?.click());await p.waitForTimeout(900);
  await back();const t1=await tabv();const inChat=await p.evaluate(()=>!!document.querySelector('.cw,.ctop'));
  await back();const t2=await tabv();
  ok(nm+': из чата назад = список чатов, затем календарь',t1==='s'&&!inChat&&t2==='c',[t1,inChat,t2].join(','));
  ok(nm+': нет ошибок',e.length===0,e.join(' | '));
  await p.close();
 }
 await b.close();
})();

// 1.1.5.7: безопасность (аватар, CSP), пояс «как на телефоне», серверное время сообщений
const {chromium,mk,N,TODAY,ok,DB}=require('./h111.js');
(async()=>{
 const b=await chromium.launch();
 // 1. аватарка с вредным кодом не создаёт атрибутов onerror и не выполняется
 {const extra={'profiles/u2':{name:'Аня',login:'anya',av:'x" onerror="window.__XSS=1',inv:'ZZZ',bio:'',dec:{},fn:0,fl:TODAY,pid:5}};
  const {p,e}=await mk(b,{notes:[N('n1','a')],extra,wait:1500});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(800);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]')?.click());await p.waitForTimeout(1000);
  ok('аватар: нет onerror в странице',await p.evaluate(()=>document.querySelectorAll('[onerror]').length)===0);
  ok('аватар: код не выполнился',await p.evaluate(()=>window.__XSS)===undefined);
  ok('аватар: вместо картинки буква',await p.evaluate(()=>!!document.querySelector('div.av[data-u="u2"]')));
  ok('CSP на месте',await p.evaluate(()=>!!document.querySelector('meta[http-equiv="Content-Security-Policy"]')));
  ok('безопасность: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 // 2. пояс: по умолчанию как на телефоне (Токио), ручной выбор Москвы работает
 const T0=Date.UTC(2026,11,18,12,0,0);
 const fmt=z=>new Intl.DateTimeFormat('ru',{timeZone:z,hour:'2-digit',minute:'2-digit'}).format(T0);
 for(const [nm,user,exp] of [['авто',{s:{a:'g',tm:1,th:'dark',nf:1,tz:'Europe/Moscow',dtm:1}},fmt('Asia/Tokyo')],['вручную Москва',{s:{a:'g',tm:1,th:'dark',nf:1,tz:'Europe/Moscow',tzm:1,dtm:1}},fmt('Europe/Moscow')]]){
  const extra={'chats/u1|u2/msgs/m9':{f:'u2',x:'Время',k:[],dn:false,ts:T0,due:''}};
  const {p,e}=await mk(b,{notes:[N('n1','a')],extra,user,tzid:'Asia/Tokyo',wait:1500});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(700);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]')?.click());await p.waitForTimeout(1000);
  const txt=await p.evaluate(()=>document.body.innerText);
  ok('пояс '+nm+': время '+exp,txt.includes(exp),txt.slice(0,200));await p.context().close()}
 // 3. серверное время важнее клиентского; отправка пишет sts
 {const T1=Date.now()-3600e3;
  const {p,e}=await mk(b,{notes:[N('n1','a')],extra:{'chats/u1|u2/msgs/m9':{f:'u2',x:'Старое',k:[],dn:false,ts:Date.now()-12*3600e3,due:''}},wait:1500});
  await p.evaluate(t=>{window.__FB.db['chats/u1|u2/msgs/m9'].sts={toMillis:()=>t};window.__FB.ls.forEach(l=>l())},T1);
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(700);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]')?.click());await p.waitForTimeout(1000);
  const exp=new Intl.DateTimeFormat('ru',{timeZone:'Europe/Moscow',hour:'2-digit',minute:'2-digit'}).format(T1);
  ok('sts: показывается серверное время '+exp,(await p.evaluate(()=>document.body.innerText)).includes(exp));
  await p.evaluate(()=>{const i=document.querySelector('[data-m="ct"]');i.value='Привет, проверка';i.dispatchEvent(new Event('input',{bubbles:true}))});
  await p.evaluate(()=>document.querySelector('[data-a="send"]').click());await p.waitForTimeout(900);
  const sent=await p.evaluate(()=>Object.entries(window.__FB.db).filter(([k,v])=>k.startsWith('chats/u1|u2/msgs/')&&v.x==='Привет, проверка').map(([k,v])=>!!v.sts&&v.f));
  ok('отправка: у сообщения есть sts и f=u1',sent.length===1&&sent[0]==='u1',JSON.stringify(sent));
  ok('время: нет ошибок',e.length===0,e.join('|'));await p.context().close()}
 await b.close();
})();

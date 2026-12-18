const {chromium,mk,N,TODAY,TOM}=require('./h111.js');
(async()=>{
 const b=await chromium.launch();
 const cats=['work','study','personal','shop','other'];
 const mkNotes=n=>Array.from({length:n},(_,i)=>N('n'+i,'Заметка номер '+i+' с длинным названием чтобы проверить перенос строк',{cat:cats[i%5],due:i%3?'2026-12-'+String(10+i%20).padStart(2,'0'):'',dtm:i%4?'':'12:30',done:i%7===0,tasks:Array.from({length:3},(_,j)=>({text:'пункт '+j,done:j===0}))}));
 for(const n of [50,500,2000]){
  const msgs={};for(let i=0;i<(n>=500?1500:50);i++)msgs['chats/u1|u2/msgs/mm'+i]={f:i%2?'u1':'u2',x:'Сообщение '+i+' привет как дела',k:[],dn:false,ts:Date.now()-(2000-i)*60000,due:''};
  const t0=Date.now();
  const {p,e}=await mk(b,{notes:mkNotes(n),extra:msgs,wait:1500});
  const m=await p.evaluate(async()=>{
    const tm=async t=>{const t0=performance.now();document.querySelector(`[data-a="tab"][data-i="${t}"]`)?.click();await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return Math.round(performance.now()-t0)};
    const r={};for(const t of ['n','c','s','u','m','n','m'])r[t+(r[t]!==undefined?'2':'')]=await tm(t);
    r.dom=document.querySelectorAll('*').length;r.heapMB=performance.memory?Math.round(performance.memory.usedJSHeapSize/1e6):0;return r});
  // idle load: long tasks over 3s on home
  const lt=await p.evaluate(()=>new Promise(res=>{let tot=0,c=0;const o=new PerformanceObserver(l=>{for(const x of l.getEntries()){tot+=x.duration;c++}});try{o.observe({entryTypes:['longtask']})}catch(e){}setTimeout(()=>res({longTasks:c,ms:Math.round(tot)}),3000)}));
  console.log('notes',n,JSON.stringify(m),JSON.stringify(lt),'errs',e.length);
  await p.close();
 }
 await b.close();
})();

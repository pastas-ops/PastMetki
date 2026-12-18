const {chromium,mk,N}=require('./h111.js');
const fire=(p,a,i)=>p.evaluate(([a,i])=>{const b=document.createElement('button');b.dataset.a=a;if(i!=null)b.dataset.i=i;b.style.display='none';(document.getElementById('app')||document.body).appendChild(b);b.click();b.remove()},[a,i]);
const ids=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
 for(const id of ids){
  const k='s_'+id;
  const extra={'profiles/u2':{name:'Аня',login:'anya',av:'',inv:'ZZZ',bio:'Люблю чай и новые идеи',dec:{bg:k,frame:k,skin:k,run:true,msg:k,bf:k},fn:7,fl:'x',pid:5},
   'chats/u1|u2/msgs/m2':{f:'u2',x:'Привет! Как дела? Смотри какое оформление',k:[],dn:false,ts:Date.now()-500,due:''}};
  const {p,e}=await mk(b,{notes:[N('n1','a')],extra,wait:1500});
  await p.evaluate(()=>{const d=document.querySelector('dialog[open]');if(d)d.close()});
  await p.evaluate(()=>document.querySelector('[data-a="tab"][data-i="s"]').click());await p.waitForTimeout(600);
  await p.evaluate(()=>document.querySelector('[data-a="chat"]').click());await p.waitForTimeout(1300);
  await p.screenshot({path:`/home/claude/l_${id}_chat.png`});
  await fire(p,'prof','u2');await p.waitForTimeout(1300);
  await p.screenshot({path:`/home/claude/l_${id}_prof.png`});
  console.log(id,e.join('|'));await p.context().close()}
 await b.close()})();

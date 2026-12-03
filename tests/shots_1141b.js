const {chromium,mk,TODAY}=require('./h111.js');
const id=process.argv[2]||'graf';
(async()=>{const b=await chromium.launch();
 const dec={bg:'s_'+id,frame:'s_'+id,skin:'s_'+id,msg:'s_'+id,bf:'s_'+id,run:true,cm:'sit'};
 const now=Date.now();
 const {p,e}=await mk(b,{dsf:2,wait:1800,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']},me:{dec,bio:'Люблю чай',av:''},
   extra:{'chats/u1|u2/msgs/m2':{f:'u1',x:'Привет! Как дела? Посмотри мой новый стиль сообщений',ts:now-500,due:''},'chats/u1|u2/msgs/m3':{f:'u1',x:'Ок',ts:now-400,due:''}}});
 await p.getByText('Чаты',{exact:true}).last().click();await p.waitForTimeout(800);
 await p.getByText('Аня').first().click();await p.waitForTimeout(1200);
 await p.screenshot({path:'/tmp/s_'+id+'_chat.png'});
 await p.goBack().catch(()=>{});
 console.log('errors',e.slice(0,5));
 await b.close()})();

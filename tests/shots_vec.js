// Скриншоты векторных сетов в приложении. node shots_vec.js id1 id2 ...
const {chromium,mk,TODAY}=require('./h111.js');
const ids=process.argv.slice(2);
(async()=>{const b=await chromium.launch();
 for(const id of ids){
  const dec={bg:'s_'+id,frame:'s_'+id,skin:'s_'+id,msg:'s_'+id,bf:'s_'+id,run:true,cm:'sit'};
  const now=Date.now();
  const {p,e}=await mk(b,{dsf:2,wait:1600,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']},me:{dec,bio:'Люблю чай и порядок в планах',av:''},
   extra:{'chats/u1|u2/msgs/m2':{f:'u1',x:'Привет! Как дела?',ts:now-500,due:''}}});
  await p.click('nav [data-i=s]').catch(()=>{});
  await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(1200);
  await p.screenshot({path:`/tmp/v_${id}_prof.png`});
  await p.getByText('Чаты',{exact:true}).last().click();await p.waitForTimeout(600);
  await p.getByText('Аня').first().click();await p.waitForTimeout(1000);
  await p.screenshot({path:`/tmp/v_${id}_chat.png`});
  console.log(id,e.slice(0,3));await p.close()}
 await b.close()})();

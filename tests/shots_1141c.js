const {chromium,mk,TODAY}=require('./h111.js');
const id=process.argv[2]||'graf';
(async()=>{const b=await chromium.launch();
 const {p,e}=await mk(b,{dsf:2,wait:1800,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:['run']},me:{dec:{},av:''}});
 await p.locator('.hb').first().click().catch(()=>{});await p.waitForTimeout(600);
 await p.getByText('Магазин',{exact:true}).first().click();await p.waitForTimeout(900);
 await p.getByText('Сеты',{exact:true}).first().click();await p.waitForTimeout(900);
 await p.screenshot({path:'/tmp/s_shop_sets.png'});
 for(const [n,f] of [['Рамки','frame'],['Огонёк','fire'],['Описание','bf'],['Сообщения','msg']]){await p.getByText(n,{exact:true}).first().click();await p.waitForTimeout(700);await p.screenshot({path:'/tmp/s_shop_'+f+'.png'})}
 console.log('errors',e.slice(0,5));await b.close()})();

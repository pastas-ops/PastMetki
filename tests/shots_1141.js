// Скриншоты новых картиночных украшений (1.1.4.1). Запуск: TZ=Europe/Moscow NODE_PATH=/opt/npm-tools/node_modules PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers node shots_1141.js [id]
const {chromium,mk,TODAY}=require('./h111.js');
const id=process.argv[2]||'graf';
(async()=>{const b=await chromium.launch();
 const dec={bg:'s_'+id,frame:'s_'+id,skin:'s_'+id,msg:'s_'+id,bf:'s_'+id,run:true,cm:'sit'};
 const keys=['bg','frame','skin','msg','bf'].map(c=>c+':s_'+id).concat(['run','set:'+id]);
 const {p,e}=await mk(b,{dsf:2,wait:1800,user:{coins:300,fire:{n:5,last:TODAY,best:5},pinv:keys},me:{dec,bio:'Люблю чай и порядок в планах',av:''}});
 await p.screenshot({path:'/tmp/s_'+id+'_home.png'});
 await p.getByText('Профиль',{exact:true}).last().click();await p.waitForTimeout(1500);
 await p.screenshot({path:'/tmp/s_'+id+'_prof.png'});
 console.log('errors',e.slice(0,5));
 await b.close()})();

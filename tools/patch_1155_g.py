import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
old="if(AP)AP.addListener('backButton',async()=>{const d=$('#dlg');if(d.open){d.close();return}if(!me())return AP.minimizeApp();if(subOpen())return go(()=>subClose(),-1);if(tab!=='m')return go(()=>{tab='m'},-1);AP.minimizeApp()});"
new="""/* 1.1.5.5: «Назад» везде: окно -> меню -> подстраница -> главная; на сайте это стрелка браузера/жест, на телефоне кнопка */
function backStep(){const d=$('#dlg');if(d&&d.open){d.close();return true}
 if(MNU){MNU=false;R();return true}
 if(!me())return false;
 if(subOpen()){go(()=>subClose(),-1);return true}
 if(tab!=='m'){go(()=>{tab='m'},-1);return true}
 return false}
let BKT=0;
try{history.replaceState({pm:0},'');history.pushState({pm:1},'')}catch(e){}
addEventListener('popstate',()=>{try{if(backStep()){history.pushState({pm:1},'');return}
 if(me()&&Date.now()-BKT>2500){BKT=Date.now();history.pushState({pm:1},'');toast('Нажмите «назад» ещё раз, чтобы выйти')}}catch(e){}});
if(AP)AP.addListener('backButton',async()=>{if(backStep())return;AP.minimizeApp()});"""
rep(old,new)
save()

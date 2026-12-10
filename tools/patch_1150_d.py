# 1.1.5.0, часть D: имя в карточке не ломается посередине слова
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:100]); s=s.replace(old,new)
rep("function openD(h,k){const d=$('#dlg');d.innerHTML=h;d.dataset.k=k||'';if(!d.open)d.showModal()}",
"function fitNm(root){/* имя в карточке: слово не рвётся посередине - вместо этого уменьшается шрифт */\n for(const nm of root.querySelectorAll('.pc3 .nm')){const b=nm.querySelector('b'),r=nm.querySelector('.nmr')||b;if(!b)continue;let fs=parseFloat(getComputedStyle(b).fontSize)||26,n=0;while(r.scrollWidth>nm.clientWidth+1&&fs>13&&n++<30){fs-=1;b.style.fontSize=fs+'px'}}}\nfunction openD(h,k){const d=$('#dlg');d.innerHTML=h;d.dataset.k=k||'';if(!d.open)d.showModal();try{fitNm(d)}catch(e){}}")
rep("/*IMGD-CSS-END*/",".pc3 .nm b,.pc3 .nmr b{overflow-wrap:break-word!important;word-break:normal!important}\n.pc3 .nmr b{min-width:min-content;flex:0 0 auto}\n.pc3 .nm{overflow:visible}\n/*IMGD-CSS-END*/")
open(P,'w',encoding='utf8').write(s);print('ok D')

from p_lib116 import *
BS=chr(92); Q='"'; NL=BS+'n'
rep("BGS[k]=[d.name,pr.bg||8,d.bg.indexOf('gradient')>=0?d.bg:'linear-gradient(rgba(0,0,0,.05),rgba(0,0,0,.35)),url(decor/'+d.bg+') center/cover no-repeat',0,0];",
    "const fh=d.free?1:0;"+"\n  BGS[k]=[d.name,pr.bg||8,d.bg.indexOf('gradient')>=0?d.bg:'linear-gradient(rgba(0,0,0,.05),rgba(0,0,0,.35)),url(decor/'+d.bg+') center/cover no-repeat',0,fh];")
rep("[d.name,pr.frame||7,d.ring,d.spin?1:0,0,0,0,glow]:[d.name,pr.frame||7,0,d.spin?1:0,0,0,d.ring,glow]","[d.name,pr.frame||7,d.ring,d.spin?1:0,fh,0,0,glow]:[d.name,pr.frame||7,0,d.spin?1:0,fh,0,d.ring,glow]")
rep("SKS[k]=[d.name,pr.skin||7,d.c1,d.c2,0];","SKS[k]=[d.name,pr.skin||7,d.c1,d.c2,fh];")
old="MSS[k]=[d.name,pr.msg||4,'background:linear-gradient(135deg,'+d.msgA+','+d.msgB+');border:2px solid '+d.msgLine+';border-radius:16px 16px 16px 5px;box-shadow:0 0 12px '+d.msgLine+'66;padding:8px 14px;color:'+d.msgText,0];"
new="const mi=d.msgImg?'url(decor/'+d.msgImg[0]+') left 3px top 3px/20px no-repeat,url(decor/'+d.msgImg[1]+') right 3px bottom 3px/20px no-repeat,':'';\n  MSS[k]=[d.name,pr.msg||4,'background:'+mi+'linear-gradient(135deg,'+d.msgA+','+d.msgB+');border:2px solid '+d.msgLine+';border-radius:16px 16px 16px 5px;box-shadow:0 0 12px '+d.msgLine+'66;padding:'+(d.msgImg?'10px 24px':'8px 14px')+';color:'+d.msgText,fh];"
rep(old,new)
rep("BFS[k]=[d.name,pr.bf||5,0];","BFS[k]=[d.name,pr.bf||5,fh];")
rep("const bs=d.bfStyle||'solid',bl=d.msgLine,","const bs=d.bfStyle||'solid',bl=d.bfLine||d.msgLine,bA=d.bfA||d.msgA,bB=d.bfB||d.msgB,bT=d.bfText||d.msgText,bi=d.bfImg,")
rep("background:linear-gradient(160deg,'+d.msgA+','+d.msgB+');box-shadow:'+sh+';box-sizing:border-box;color:'+d.msgText+'}","background:linear-gradient(160deg,'+bA+','+bB+');box-shadow:'+sh+';box-sizing:border-box;color:'+bT+'}")
tail=".bf.bf-'+k+'::after{content:"+Q+"'+bx[2]+'"+Q+";right:-6px;bottom:-12px}"+NL+"';"
assert s.count(tail)==1,s.count(tail)
extra="\n  if(bi)css+='.bf.bf-'+k+'{padding:14px 30px!important}"+NL+".bf.bf-'+k+'::before,.bf.bf-'+k+'::after{content:"+Q+Q+";width:30px;height:26px;background:no-repeat center/contain}"+NL+".bf.bf-'+k+'::before{left:3px;top:2px;background-image:url(decor/'+bi[0]+')}"+NL+".bf.bf-'+k+'::after{right:3px;bottom:2px;background-image:url(decor/'+bi[1]+')}"+NL+"';"
rep(tail,tail+extra)
rep("NEWS[d.id]=[d.name,pr.set||25,d.about||''];","NEWS[d.id]=[d.name,d.free?0:(pr.set||25),d.about||'',d.free||''];")
rep("const PCAT={bg:BGS,frame:FRS,skin:SKS,msg:MSS,bf:BFS},","const PROMO=u=>!u||Date.now()<new Date(u+'T23:59:59').getTime();\nconst PCAT={bg:BGS,frame:FRS,skin:SKS,msg:MSS,bf:BFS},")
rep("else b=Object.keys(SETS).map(t=>{const h=SETS[t],k='set:'+t,o=pOwn(k),sum=setSum(t);return`","else b=Object.keys(SETS).filter(t=>PROMO(SETS[t][3])).map(t=>{const h=SETS[t],k='set:'+t,o=pOwn(k),sum=setSum(t),fr=!!h[3];return`")
rep('<span class='+Q+'bd'+Q+'>−${Math.round((1-h[1]/sum)*100)}%</span>','<span class='+Q+'bd'+Q+">${fr?'Бесплатно до '+h[3].slice(8)+'.'+h[3].slice(5,7):'−'+Math.round((1-h[1]/sum)*100)+'%'}</span>")
rep("""${o?'':`<s style="opacity:.7">${sum}</s>`}${o?'':COIN+h[1]}""","""${o||fr?'':`<s style="opacity:.7">${sum}</s>`}${o||fr?'':COIN+h[1]}""")
rep("${o?'Применить':'Купить набор'}","${o?'Применить':fr?'Забрать бесплатно':'Купить набор'}")
save();print('ok')

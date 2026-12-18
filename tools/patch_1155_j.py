P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
rep("if(!(t>dl))continue}","if(!(t>=dl))continue}")
# огонёк: день считается по Москве для всех
rep("today=()=>ym(new Date());","today=()=>ym(new Date()),MSKT=()=>{try{return new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Moscow'}).format(new Date())}catch(e){return ym(new Date())}};")
rep("async function fireAdd(){const u=me();if(!u||FAB)return false;const t=today();","async function fireAdd(){const u=me();if(!u||FAB)return false;const t=MSKT();")
a=s.index("t=today(),t2=(()=>{if(mine||!F.ftz)return t;");b=s.index("return{n:alive?f.n:0,lit}}",a)
s=s[:a]+"t=MSKT(),lit=f.last===t,alive=lit||f.last===ADD(t,-1);"+s[b:]
# взгляд за последним касанием на телефоне
rep("PLM={x:0,y:0,t:0,on:0};","PLM={x:0,y:0,t:0,on:0},PLT={x:0,y:0,on:0};")
rep("window.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'||e.pointerType==='pen'){","window.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'){PLT.x=e.clientX;PLT.y=e.clientY;PLT.on=1}},true);\n window.addEventListener('pointermove',e=>{if(e.pointerType==='touch'&&PLT.on){PLT.x=e.clientX;PLT.y=e.clientY}if(e.pointerType==='mouse'||e.pointerType==='pen'){")
rep("if(PLM.on&&box.dataset.mine==='1'&&performance.now()-PLM.t<4000){{const dx=PLM.x-(box._br.left+S.x),dy=PLM.y-(box._br.top+S.y-5),","const GP=(PLM.on&&performance.now()-PLM.t<4000)?PLM:(PLT.on?PLT:null);\n    if(GP&&box.dataset.mine==='1'){{const dx=GP.x-(box._br.left+S.x),dy=GP.y-(box._br.top+S.y-5),")
open(P,'w',encoding='utf-8').write(s)

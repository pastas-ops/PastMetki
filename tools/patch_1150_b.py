# 1.1.5.0, часть B: появление огонька на вкладках / в профиле, аниация, пыль, тень
P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,cnt,old[:90]); s=s.replace(old,new)

a=s.index("let PLGL=null;")
b=s.index("setInterval(plgSync,250);")+len("setInterval(plgSync,250);")
new='''/* 1.1.5.0: огонёк живёт в одном месте (PRS.loc: вкладка 0/1/2 или профиль 4). Пришли на другую вкладку - он не появляется сразу: через случайное время (иногда совсем не приходит) он падает сверху, вбегает сбоку или выпрыгивает снизу. Вернулись - он там, где остался */
const PRS={loc:null,view:undefined,due:0,skip:0},plOt=d=>d.ot!=null?!!d.ot:d.cm==='play',
plView=()=>{if(!me()||MNU||document.querySelector('dialog[open]'))return null;
 if(tab==='m')return document.querySelector('#prog')?0:null;
 if(tab==='n')return document.querySelector('#sres')?1:null;
 if(tab==='c')return document.querySelector('.wc')?2:null;
 if(tab==='u'&&!acs)return 4;return null};
function plgSync(){try{
 const u=me(),d=u&&u.dec||{},lit=u?fireOf(u,true).lit:false,run=!!(u&&d.run&&lit),v=plView();let g=document.getElementById('plg');
 if(v!==PRS.view){PRS.view=v;PRS.due=0;PRS.skip=0}
 const want=v==null?false:v===4?run&&d.cm==='play':run&&plOt(d);
 if(!want||v===4){if(g)g.remove();if(!want)return}
 if(PRS.loc!==v){const now=performance.now();
  if(!PRS.due){PRS.due=now+(v===4?700+Math.random()*1900:2500+Math.random()*12500);PRS.skip=v===4?0:(Math.random()<.2?1:0)}
  if(PRS.skip||now<PRS.due)return;
  PRS.loc=v;PRS.due=0;const bx=v===4?document.querySelector('.plb[data-pk="me"]'):null;
  if(v===4){if(!bx)return;plgSpawn(bx,'me',v)}else{if(!g)g=plgMk(v);plgSpawn(g,'g'+v,v)}return}
 if(v===4)return;
 if(!g)g=plgMk(v);
 g.dataset.pk='g'+v;g.dataset.sk=d.skin||'';g.dataset.off=0;g.dataset.fp=d.fp?1:0;g.dataset.tab=String(v)}catch(x){}}
function plgMk(v){const g=document.createElement('div');g.id='plg';g.className='plb plg';g.dataset.pk='g'+v;g.dataset.g='1';g.dataset.mine='1';g.dataset.tab=String(v);const u=me(),d=u.dec||{};g.dataset.sk=d.skin||'';g.dataset.off=0;g.dataset.fp=d.fp?1:0;document.body.appendChild(g);return g}
function plgSpawn(g,key,v){const W=g.clientWidth||innerWidth,H=g.clientHeight||innerHeight;let S=PLS[key];if(!S)S=PLS[key]=plNew(W,H);g._w=null;const w=plWorld(g),pc=DESK(),L=w.L,R=w.R,
  mode=(()=>{const r=Math.random();if(key==='me')return r<.4?'drop':r<.75?'run':'pop';return pc?(r<.3?'drop':r<.55?'run':r<.7?'pop':'tab'):(r<.35?'drop':r<.75?'run':'pop')})();
 S.vx=0;S.vy=0;S.a=0;S.w=0;S.fl=0;S.run=0;S.bn=0;S.hit=0;S.sf='floor';S.nh=.4;S.enter=0;S.hop=2+Math.random()*3;
 if(mode==='run'){const dir=Math.random()<.5?1:-1;S.dir=dir;S.x=dir>0?-34:W+34;S.y=w.floor-PLF;S.spd=210;S.enter=1;const tx=dir>0?60+Math.random()*(W*.45):W-60-Math.random()*(W*.45);S.run=Math.abs(tx-S.x)/S.spd;plSet(S,'stand')}
 else if(mode==='pop'){S.x=L+30+Math.random()*(R-L-60);S.y=w.floor+PLF+24;S.vy=-1050;S.vx=(Math.random()-.5)*60;S.w=(Math.random()-.5)*4;plSet(S,'fly')}
 else if(mode==='tab'){const b=document.querySelector('.tbar .tabs button.on');if(b){const r=b.getBoundingClientRect();S.x=r.left+r.width/2;S.y=r.bottom-8;S.vx=(Math.random()-.5)*90;S.vy=40;plSet(S,'fly')}else{S.x=L+30+Math.random()*(R-L-60);S.y=-30;plSet(S,'fly')}}
 else{S.x=L+30+Math.random()*(R-L-60);S.y=-34;S.vx=(Math.random()-.5)*120;S.vy=60;S.w=(Math.random()-.5)*6;plSet(S,'fly')}}
setInterval(plgSync,250);'''
s=s[:a]+new+s[b:]

# профильный огонёк: пока не пришёл - скрыт
rep("function plStep(box,dt){const k=box.dataset.pk,W=box.clientWidth,H=box.clientHeight;if(!W||!H)return;",
"function plStep(box,dt){const k=box.dataset.pk,W=box.clientWidth,H=box.clientHeight;if(!W||!H)return;\n if(k==='me'){if(PRS.loc!==4){if(box.firstChild){box.innerHTML='';box._c=null}return}}")

# версия отладки
rep("window.__plDbg=()=>({r:PLR,t:PLT,k:Object.keys(PLS),S:PLS});","window.__plDbg=()=>({r:PLR,t:PLT,k:Object.keys(PLS),S:PLS,P:PRS});")
open(P,'w',encoding='utf8').write(s)
print('ok B1')

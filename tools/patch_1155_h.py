import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
rep("  st.v=pos(st.nv,e.clientX);st.nv.style.setProperty('--i',st.v);const k=Math.round(st.v);","  (st.hs=st.hs||[]).push({t:e.timeStamp,x:e.clientX});if(st.hs.length>8)st.hs.shift();st.v=pos(st.nv,e.clientX);st.nv.style.setProperty('--i',st.v);const k=Math.round(st.v);")
rep("const nv=s0.nv,k=e.type==='pointercancel'?null:s0.k,bs=[...nv.querySelectorAll('button')];","const nv=s0.nv,bs=[...nv.querySelectorAll('button')];let k=null;if(e.type!=='pointercancel'){/* итог берём по месту отпускания + небольшая инерция броска (раньше брался последний сдвиг, из-за этого бросок уходил на соседнюю вкладку) */const fx=typeof e.clientX==='number'&&e.clientX>0?e.clientX:s0.cx,hs=(s0.hs||[]).filter(h=>e.timeStamp-h.t<90);let vx=0;if(hs.length>1){const a=hs[0],dt=Math.max(16,e.timeStamp-a.t);vx=(fx-a.x)/dt}const pj=Math.max(-70,Math.min(70,vx*55));k=Math.round(pos(nv,fx+pj))}sup=Date.now();")
rep("  if(k==null||!bs[k]){snap(nv);return}","  if(k==null||!bs[k]){snap(nv);return}")
save()

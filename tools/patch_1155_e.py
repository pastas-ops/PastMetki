import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
rep("fn:(U.fire||{}).n||0,fl:(U.fire||{}).last||''},{merge:true})","fn:(U.fire||{}).n||0,fl:(U.fire||{}).last||'',ftz:tzv()},{merge:true})")
rep("t=today(),lit=f.last===t,alive=lit||f.last===ADD(t,-1);return{n:alive?f.n:0,lit}}","t=today(),t2=(()=>{if(mine||!F.ftz)return t;try{return new Intl.DateTimeFormat('sv-SE',{timeZone:F.ftz}).format(Date.now())}catch(e){return t}})(),lit=mine||F.ftz?f.last===t2:f.last>=t,alive=lit||(mine||F.ftz?f.last===ADD(t2,-1):f.last>=ADD(t,-1));return{n:alive?f.n:0,lit}}")
save()

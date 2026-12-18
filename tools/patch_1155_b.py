import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
import re
# --- настройки: ровные строки
rep(".acc{border-radius:16px;margin:2px 0}",".acc{border-radius:0;margin:0}")
rep(".acs{padding-bottom:0}",".acs{padding:13px 0!important}")
rep(".acxi{overflow:hidden;min-height:0;padding:0 2px}",".acxi{overflow:hidden;min-height:0;padding:0}")
rep(".acxi>.rpt1{padding-top:10px}",".acxi>.rpt1{padding-top:0}.acxi>.rpdw{margin:0}.acn{padding-bottom:12px}")
# --- отметка времени выполнения cdt
rep("if(x.done&&!w)x.cdn=today();else if(!x.done)delete x.cdn}","if(x.done&&!w){x.cdn=today();x.cdt=Date.now()}else if(!x.done){delete x.cdn;delete x.cdt}}")
rep("if(nt.done){nt.cdn=today();plEvent('note')}else delete nt.cdn;","if(nt.done){nt.cdn=today();nt.cdt=Date.now();plEvent('note')}else{delete nt.cdn;delete nt.cdt};")
rep("delete c.cdn;","delete c.cdn;delete c.cdt;")
# --- автоочистка: удаляются только выполненные, отсчёт от момента выполнения
a=s.index("const acNextD=");b=s.index("function acRun(force)")
s=s[:a]+"""const acDueT=(x,a)=>{const n=Math.max(1,a.n||3),d=new Date(x.cdt||((x.cdn||today())+'T00:00'));if(a.u==='m')d.setMonth(d.getMonth()+n);else d.setDate(d.getDate()+(a.u==='w'?7*n:n));return d.getTime()},
acList=()=>{const u=me();if(!u||!u.s||!u.s.ac)return[];const a=u.s.ac,now=Date.now();return u.notes.filter(x=>x.done&&!x.rp&&x.cdt&&acDueT(x,a)<=now)};
"""+s[b:]
a=s.index("function acRun(force)");b=s.index("const t=today(),A=",a)
b2=s.index("const L=acList(",a)
s=s[:a]+"function acRun(force){const u=me();if(!u||!u.notes||!u.s)return false;const a=u.s.ac;if(!force&&(!a||!a.on))return false;let st=false;u.notes.forEach(x=>{if(x.done&&!x.cdt){x.cdt=Date.now();st=true}});const A=a||(u.s.ac={on:0,n:3,u:'d',m:'done',l:''});\n "+s[b2:]
rep("const L=acList(A.m||'done',t);A.l=t;if(!L.length){if(force)toast('Нечего убирать');return true}","const L=acList();if(!L.length){if(force)toast('Пока нечего убирать');return st}")
# описание
a=s.index("const acInfo=s=>");b=s.index(",\nacBox=s=>")
s=s[:a]+"const acInfo=s=>{const a=s.ac||{};if(!a.on)return'';const n=Math.max(1,a.n||3),L=acList().length;return'Выполненные заметки удалятся через '+n+' '+rpUn(n,a.u||'d')+' после выполнения'+(L?' · <button class=\"lnk\" data-a=\"acx\" data-k=\"now\" type=\"button\">Убрать готовые ('+L+')</button>':'')}"+s[b:]
# движок повторов: копия появляется на следующий день после дедлайна
rep("if(t<ADD(nx,-lead))continue;\n  if(r.w!==0&&!(x.done||(x.due&&x.due<t)))continue;","if(r.w===0){if(t<ADD(nx,-lead))continue}else{const dl=x.due||r.a;if(!(t>dl))continue}")
save()

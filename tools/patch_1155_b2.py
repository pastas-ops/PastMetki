P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf-8').read()
a=s.index("const acNextD=");b=s.index("function acRun(force)")
s=s[:a]+"""const acDueT=(x,a)=>{const n=Math.max(1,a.n||3),d=new Date(x.cdt||((x.cdn||today())+'T00:00'));if(a.u==='m')d.setMonth(d.getMonth()+n);else d.setDate(d.getDate()+(a.u==='w'?7*n:n));return d.getTime()},
acList=()=>{const u=me();if(!u||!u.s||!u.s.ac)return[];const a=u.s.ac,now=Date.now();return u.notes.filter(x=>x.done&&!x.rp&&x.cdt&&acDueT(x,a)<=now)};
"""+s[b:]
a=s.index("function acRun(force)");b2=s.index("const L=acList(",a)
s=s[:a]+"function acRun(force){const u=me();if(!u||!u.notes||!u.s)return false;const a=u.s.ac;if(!force&&(!a||!a.on))return false;let st=false;u.notes.forEach(x=>{if(x.done&&!x.cdt){x.cdt=Date.now();st=true}});if(!a)u.s.ac={on:0,n:3,u:'d',m:'done',l:''};\n "+s[b2:]
a=s.index("const acInfo=s=>");b=s.index(",\nacBox=s=>")
s=s[:a]+"const acInfo=s=>{const a=s.ac||{};if(!a.on)return'';const n=Math.max(1,a.n||3),L=acList().length;return'Выполненные заметки удалятся через '+n+' '+rpUn(n,a.u||'d')+' после выполнения'+(L?' · <button class=\"lnk\" data-a=\"acx\" data-k=\"now\" type=\"button\">Убрать готовые ('+L+')</button>':'')}"+s[b:]
s=s.replace("if(a.on)a.l=today();if(d)d.classList.remove('open')}","if(d)d.classList.remove('open')}")
open(P,'w',encoding='utf-8').write(s)

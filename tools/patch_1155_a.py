import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
# 1. одна строка повтора
rep(".rpxi{gap:4px;flex-wrap:wrap;row-gap:6px}",".rpxi{gap:4px;flex-wrap:nowrap}")
rep("@media(max-width:430px){.rpub svg{display:none}.rpa{font-size:13px}.rpt2{width:88px;padding:0 4px}.rpn1{width:40px}.rpc1{padding:0 6px}}","@media(max-width:430px){.rpub svg{display:none}.rpa{font-size:13px}.rpt2{width:80px;padding:0 3px;font-size:13px}.rpn1{width:36px}.rpc1{padding:0 6px}.rpxi{padding-left:2px}}")
# 2. окно редактирования: крестик сверху, без «Отмена», категории чипами
rep("function edHTML(o){return`<b>Редактировать заметку</b>","function edHTML(o){return`<div class=\"hd\"><b style=\"flex:1\">Редактировать заметку</b><button class=\"x\" data-a=\"fx\" aria-label=\"Закрыть\">✕</button></div>")
rep("<button class=\"btn ghost\" data-a=\"fx\">Отмена</button>`}\nconst capMsg","`}\nconst capMsg")
rep("cat:`<div class=\"row\"><select id=\"ec\">${cats().map(c=>`<option value=\"${c.k}\" ${ck2(x)===c.k?'selected':''}>${E(c.n)}</option>`).join('')}</select></div>`}","cat:`<div class=\"chips\" id=\"ecs\" style=\"flex-wrap:wrap\">${cats().map(c=>`<button class=\"chip ${ck2(x)===c.k?'on':''}\" style=\"--a:${c.a};--b:${c.b}\" data-a=\"ecat\" data-i=\"${c.k}\" type=\"button\">${IC(c.ic,14)} ${E(c.n)}</button>`).join('')}</div>`}")
rep("nt.cat=$('#ec').value;","{const ec=document.querySelector('#ecs .chip.on');if(ec)nt.cat=ec.dataset.i}")
rep("else if(a==='dcat'){dr.c=i}","else if(a==='dcat'){dr.c=i}\n else if(a==='ecat'){document.querySelectorAll('#ecs .chip').forEach(c=>c.classList.toggle('on',c.dataset.i===i));return}")
save()

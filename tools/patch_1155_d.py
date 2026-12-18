import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
rep("IT=ITEMS().filter(i=>!i.done&&i.due!==i.note.due)","IT=ITEMS().filter(i=>i.due!==i.note.due)")
rep("od=[...all.filter(x=>x.due&&!x.done&&x.due<t),...IT.filter(z=>z.due<t)]","od=[...all.filter(x=>x.due&&!x.done&&x.due<t),...IT.filter(z=>z.due<t&&!z._i.done)]")
rep("<div class=\"trow\" data-a=\"tocal\" data-i=\"${i.nid}\" data-day=\"${i.due}\"><button class=\"circ\" data-a=\"${i.sh?'st':'tk'}\" data-i=\"${i.nid}\" data-j=\"${i.j}\"></button>","<div class=\"trow${i.done?' dn':''}\" data-a=\"tocal\" data-i=\"${i.nid}\" data-day=\"${i.due}\"><button class=\"circ${i.done?' on':''}\" data-a=\"${i.sh?'st':'tk'}\" data-i=\"${i.nid}\" data-j=\"${i.j}\">${i.done?'✓':''}</button>")
save()

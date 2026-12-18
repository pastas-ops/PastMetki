# 1.1.6.1: баг итогов (класс rcp), раскладка «Новая заметка»/«Редактировать», подписи кружков в чате
import re
P='www/index.html'
s=open(P,encoding='utf8').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:80])
    s=s.replace(old,new)
# 1. баг: число процентов имело класс rcp (= весь экран итогов)
rep("N(pc,'rcn rcp')","N(pc,'rcn rcpc')")
rep("el.classList.contains('rcp')","el.classList.contains('rcpc')")
# 2. Новая заметка: категории сверху, пункты между кнопками и повтором, без надписи «План»
i=s.find('function NEWF()');j=s.find('function atMod',i);f=s[i:j]
cats_m=re.search(r'<div class="chips" style="flex-wrap:wrap">.*?</button>`\).join\(\'\'\)\}</div>',f,re.S)
assert cats_m
cats=cats_m.group(0).replace('class="chips"','class="chips ctop"')
f=f.replace(cats_m.group(0),'')
pl_m=re.search(r'<div class="sm" style="margin:12px 0 0">План</div>(\$\{dr\.i\.map.*?\.join\(\'\'\)\})',f,re.S)
assert pl_m
plan=pl_m.group(1)
f=f.replace(pl_m.group(0),'')
f=f.replace('${rpRow()}<button class="btn" data-a="add">','${plan}${rpRow()}<button class="btn" data-a="add">'.replace('${plan}',plan))
f=f.replace('<div class="card fcard glass nf"><div class="nft lb">','<div class="card fcard glass nf">'+cats+'<div class="nft lb">')
assert f.count('ctop')==1 and 'План</div>' not in f
s=s[:i]+f+s[j:]
# 3. Редактировать: то же
rep("""<div class="hd"><b style="flex:1">Редактировать заметку</b><button class="x" data-a="fx" aria-label="Закрыть">✕</button></div><div class="nft lb">""",
    """<div class="hd"><b style="flex:1">Редактировать заметку</b><button class="x" data-a="fx" aria-label="Закрыть">✕</button></div>${o.cat||''}<div class="nft lb">""")
rep("""${ATE(o.list,'ed',false)}${o.cat||''}${o.rpb?rpRow():''}<div class="sm" style="margin:12px 0 0">План</div>${planRows(o.tasks)}""",
    """${ATE(o.list,'ed',false)}${planRows(o.tasks)}${o.rpb?rpRow():''}""")
rep('<div class="chips" id="ecs" style="flex-wrap:wrap">','<div class="chips ctop" id="ecs" style="flex-wrap:wrap">')
# 4. чат: подписи под кружками
i=s.find('function CMP()');j=s.find('/* ===== 1.1.0: плавное',i);f=s[i:j]
a=f.index('<div class="tbr"><div class="nfi">');b=f.index('</div></div>',a)
blk=f[a:b]
new=blk
new=re.sub(r'(<button class="nfb" data-a="cplus".*?</button>)',r"${NFW(`\1`,'Пункт')}",new,count=1,flags=re.S)
new=new.replace("${NFP('cdt','date',cmp.d,'Дата дедлайна')}","${NFW(NFP('cdt','date',cmp.d,'Дата дедлайна'),'Дата')}")
new=new.replace("${TM()?NFP('cdtm','time',cmp.dt,'Время дедлайна'):''}","${TM()?NFW(NFP('cdtm','time',cmp.dt,'Время дедлайна'),'Время'):''}")
new=re.sub(r'(<button class="nfb\$\{\(cmp\.at.*?</button>)',r"${NFW(`\1`,'Файл')}",new,count=1,flags=re.S)
assert new.count('NFW(')==4,new
f=f[:a]+new+f[b:]
s=s[:i]+f+s[j:]
# 5. CSS
css='''
/* ===== 1.1.6.1: раскладка новой/редактируемой заметки, кружки с подписями ===== */
.chips.ctop{padding:0 0 10px}
.nft.lb .nfi{justify-content:space-between;gap:0;margin-top:8px}
.nft.lb .nfi>.nfw{flex:1}
#dlg .nft.lb>input,.nft.lb>input{padding-right:14px}
.cw .tbr .nfi{flex:1;justify-content:space-between;gap:0}
.cw .tbr .nfi>.nfw{flex:1}
@media (min-width:900px){
.fcard .nft.lb .nfi{position:absolute;right:10px;top:50%;transform:translateY(-50%);margin-top:0;gap:16px;justify-content:flex-end}
.fcard .nft.lb .nfi>.nfw{flex:none;min-width:38px}
.fcard .nft.lb>input{padding-right:240px;height:66px}
}
'''
rep('/*IMGD-CSS-END*/',css+'/*IMGD-CSS-END*/')
open(P,'w',encoding='utf8').write(s)
print('ok')

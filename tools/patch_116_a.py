from p_lib116 import *
# --- состояние меню чата
rep("let ST='bg',SHEET=null,MNU=false;","let ST='bg',SHEET=null,MNU=false,CHM=false;")
rep("function openChat(o){unsubM();","function openChat(o){CHM=false;unsubM();")
# --- закрытие по клику мимо
rep("const A=e.target.closest('.av');if(A&&A.dataset.u&&!A.closest('header [data-a=tab],.suser')){profV(A.dataset.u);return}",
    "if(CHM&&!e.target.closest('.chmw')){CHM=false;if(!e.target.closest('[data-a]'))R()}const A=e.target.closest('.av');if(A&&A.dataset.u&&!A.closest('header [data-a=tab],.suser')){profV(A.dataset.u);return}")
rep("else if(a==='back'){await go(()=>openChat(null),-1);return}",
    "else if(a==='back'){await go(()=>openChat(null),-1);return}\n else if(a==='chm'){CHM=!CHM;R();return}")
# --- шапка чата 1:1 (вариант B): имя крупно, под ним плашка огоньков; справа лупа и меню «ещё»
old='''<button data-a="prof" data-i="${ch}">${av(CF,38)}</button><div class="tt chtt" style="padding-left:6px"><span class="chn">${E(CF.name)}</span>${chfHtml(CF,ch)}</div><button class="x" data-a="csr" aria-label="Поиск в чате">${IC('search',20)}</button><button class="x" data-a="clr" aria-label="Очистить историю">${IC('eraser',20)}</button><button class="x" data-a="dch" aria-label="Удалить чат">${IC('trash',20)}</button></header>`;'''
new='''<button data-a="prof" data-i="${ch}">${av(CF,40)}</button><div class="tt chtt chtt2" style="padding-left:4px"><span class="chn">${E(CF.name)}</span>${chfHtml(CF,ch)}</div><button class="x" data-a="csr" aria-label="Поиск в чате">${IC('search',20)}</button><span class="chmw"><button class="x${CHM?' on':''}" data-a="chm" aria-label="Ещё">${IC('dots',20)}</button>${CHM?`<div class="chmn"><button data-a="clr">${IC('eraser',18)}<span>Очистить чат</span></button><button class="bad" data-a="dch">${IC('trash',18)}<span>Удалить чат</span></button></div>`:''}</span></header>`;'''
rep(old.replace('"','\\"') if False else old,new)
rep('<header class="chh glass"><button class="x" data-a="back" aria-label="Назад">${IC(\'back\',20)}</button><button data-a="prof"','<header class="chh glass chh2"><button class="x" data-a="back" aria-label="Назад">${IC(\'back\',20)}</button><button data-a="prof"')
# --- CSS шапки B
css='''
/* ===== 1.1.6: шапка чата, вариант B ===== */
header.chh2 .chtt2{flex-direction:column;align-items:flex-start!important;justify-content:center;gap:2px;flex:1;min-width:0;max-height:none}
header.chh2 .chn{font-size:17px;font-weight:800;line-height:1.15;max-width:100%}
header.chh2 .chf{margin:0;gap:5px;padding:1px 9px 0 7px;border-radius:13px;background:rgba(127,127,127,.2);align-self:flex-start;max-width:100%}
header.chh2 .chb{bottom:auto;top:100%;margin:2px 0 0;transform:translate(-50%,-3px) scale(.5);transform-origin:50% 0;z-index:3}
header.chh2 .chb.on{transform:translate(-50%,0) scale(1)}
header.chh2 .chb::after{bottom:auto;top:-4px;border:4px solid transparent;border-top:0;border-bottom-color:#fff}
.chmw{position:relative;display:inline-flex;flex:none}
.chmw .x.on{background:rgba(127,127,127,.25)}
.chmn{position:absolute;right:0;top:calc(100% + 10px);min-width:196px;background:var(--sol);border:1px solid var(--bd);border-radius:18px;padding:6px;box-shadow:0 16px 40px rgba(0,0,0,.5);z-index:9;animation:mnuIn .2s cubic-bezier(.22,.9,.28,1);transform-origin:top right}
.chmn button{display:flex;align-items:center;gap:10px;width:100%;padding:11px 12px;border-radius:12px;font-weight:600;color:var(--fg);text-align:left}
.chmn button:hover{background:rgba(255,196,0,.13)}
.chmn button.bad{color:var(--bad)}
'''
rep("\n.chp,.chm{pointer-events:auto;cursor:pointer}","\n.chp,.chm{pointer-events:auto;cursor:pointer}"+css)
save()
print('ok')

import sys;sys.path.insert(0,'/home/claude/proj/tools')
from p_lib import *
# --- глаза: белок, радужка, зрачок, блик; зрачки двигаются отдельно
old='<ellipse cx="19" cy="24" rx="3.6" ry="4.3" fill="#fff" stroke="#00000044" stroke-width=".6"/><ellipse cx="29" cy="24" rx="3.6" ry="4.3" fill="#fff" stroke="#00000044" stroke-width=".6"/><circle cx="19.7" cy="24.8" r="2" fill="#1a1a2a"/><circle cx="29.7" cy="24.8" r="2" fill="#1a1a2a"/><circle cx="20.4" cy="23.8" r=".75" fill="#fff"/><circle cx="30.4" cy="23.8" r=".75" fill="#fff"/>'
new=('<ellipse cx="19" cy="24" rx="3.6" ry="4.3" fill="#fdfdff" stroke="#00000055" stroke-width=".6"/><ellipse cx="29" cy="24" rx="3.6" ry="4.3" fill="#fdfdff" stroke="#00000055" stroke-width=".6"/>'
 '<path d="M15.6 22.4q3.4-2.6 6.8 0M25.6 22.4q3.4-2.6 6.8 0" fill="none" stroke="#00000026" stroke-width="1.1" stroke-linecap="round"/>'
 '<g class="pl-pu"><circle cx="19" cy="24.2" r="2.3" fill="#3d4f86"/><circle cx="19" cy="24.2" r="1.25" fill="#0a0a14"/><circle cx="19.9" cy="23.2" r=".8" fill="#fff"/><circle cx="18.2" cy="25.2" r=".35" fill="#fff" opacity=".7"/></g>'
 '<g class="pl-pu"><circle cx="29" cy="24.2" r="2.3" fill="#3d4f86"/><circle cx="29" cy="24.2" r="1.25" fill="#0a0a14"/><circle cx="29.9" cy="23.2" r=".8" fill="#fff"/><circle cx="28.2" cy="25.2" r=".35" fill="#fff" opacity=".7"/></g>')
rep(old,new)
# --- взгляд: зрачки следуют за курсором (точно по направлению), голова чуть
rep("tx=Math.max(-2,Math.min(2,(PLM.x-box._br.left-S.x)/70));ty=Math.max(-1.2,Math.min(1.4,(PLM.y-box._br.top-S.y)/70))}",
    "{const dx=PLM.x-(box._br.left+S.x),dy=PLM.y-(box._br.top+S.y-5),dd=Math.hypot(dx,dy)||1,kk=Math.min(1,dd/40);tx=dx/dd*kk*2;ty=dy/dd*kk*1.4}}")
rep("S.ex=(S.ex||0)+(tx-(S.ex||0))*Math.min(1,dt*9);S.ey=(S.ey||0)+(ty-(S.ey||0))*Math.min(1,dt*9);fo.style.transform='translate('+S.ex.toFixed(2)+'px,'+S.ey.toFixed(2)+'px)'}",
    "S.ex=(S.ex||0)+(tx-(S.ex||0))*Math.min(1,dt*7);S.ey=(S.ey||0)+(ty-(S.ey||0))*Math.min(1,dt*7);S.px=(S.px||0)+(tx-(S.px||0))*Math.min(1,dt*18);S.py=(S.py||0)+(ty-(S.py||0))*Math.min(1,dt*18);fo.style.transform='translate('+(S.ex*.4).toFixed(2)+'px,'+(S.ey*.4).toFixed(2)+'px)';const pu=fo._pu||(fo._pu=[...fo.querySelectorAll('.pl-pu')]);if(pu.length){const gx=S.px/2,gy=S.py/1.4,nn=Math.hypot(gx,gy),f=nn>1?1/nn:1,t2='translate('+(gx*f*1.45).toFixed(2)+'px,'+(gy*f*1.95).toFixed(2)+'px)';for(const e of pu)e.style.transform=t2}}")
# --- рука: плечо поднимается, предплечье машет вокруг локтя
rep('arms=`<g transform="translate(0 ${dy})"><g class="pl-a1"><path d="M12.5 30q-6 3-5 11" ${st(lc[0],3.2)}/><circle cx="7.5" cy="41.2" r="2.7" fill="${lc[0]}"/></g><g class="pl-a2"><path d="M35.5 30q6 3 5 11" ${st(lc[1],3.2)}/><circle cx="40.5" cy="41.2" r="2.7" fill="${lc[1]}"/></g></g>`;',
    'arms=`<g transform="translate(0 ${dy})"><g class="pl-a1"><path d="M12.5 30q-6 3-5 11" ${st(lc[0],3.2)}/><circle cx="7.5" cy="41.2" r="2.7" fill="${lc[0]}"/></g><g class="pl-a2"><path d="M35.5 30q3.2 1.4 4.2 5.6" ${st(lc[1],3.2)}/><g class="pl-fa2"><path d="M39.7 35.6q1.2 2.8.8 5.6" ${st(lc[1],3.2)}/><circle cx="40.5" cy="41.2" r="2.7" fill="${lc[1]}"/></g></g></g>`;')
rep(".pl .pl-a2{transform-origin:35.5px 30px;animation:plw .55s ease-in-out infinite alternate}",
    ".pl .pl-a2{transform-origin:35.5px 30px;animation:plw3 9s ease-in-out infinite}.pl .pl-fa2{transform-origin:39.7px 35.6px;animation:plfa3 9s ease-in-out infinite}")
rep(".p-talk .pl-a2{animation:plw .3s ease-in-out infinite alternate}",
    ".p-talk .pl-a2{animation:plw2 1.1s ease-in-out infinite alternate}.p-talk .pl-fa2{animation:plfa .34s ease-in-out infinite alternate}")
rep("@keyframes plw{","@keyframes plw3{0%,66%{transform:rotate(0)}71%{transform:rotate(-128deg)}93%{transform:rotate(-132deg)}100%{transform:rotate(0)}}\n@keyframes plfa3{0%,70%{transform:rotate(0)}73%{transform:rotate(-26deg)}77%{transform:rotate(24deg)}81%{transform:rotate(-26deg)}85%{transform:rotate(24deg)}89%{transform:rotate(-24deg)}93%{transform:rotate(18deg)}96%,100%{transform:rotate(0)}}\n@keyframes plw2{from{transform:rotate(-122deg)}to{transform:rotate(-136deg)}}\n@keyframes plfa{from{transform:rotate(-28deg)}to{transform:rotate(26deg)}}\n@keyframes plw{")
# в других позах предплечье не должно махать
rep(".p-held .pl-a1{",".p-held .pl-fa2,.p-fly .pl-fa2,.p-run .pl-fa2,.p-flee .pl-fa2,.p-cling .pl-fa2,.p-lie .pl-fa2,.p-push .pl-fa2,.p-bal .pl-fa2,.p-dance .pl-fa2,.p-hang .pl-fa2,.p-crch .pl-fa2{animation:none}\n.p-held .pl-a1{")
save()

# 1.1.6: рисует фоны, огоньков и уголки для 6 новых наборов (клубничка, розы, лапки, 3 новогодних)
import math,random,os
D='/home/claude/p/www/decor/'
def W(n,t): open(D+n,'w',encoding='utf-8').write(t)
def svg(w,h,body,defs=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{("<defs>"+defs+"</defs>") if defs else ""}{body}</svg>'
R=random.Random(116)
# ---------- общие фигуры ----------
BERRY='<path d="M0-15C13-15 19-6 15 6C12 16 4 23 0 23C-4 23-12 16-15 6C-19-6-13-15 0-15Z" fill="#e8202a" stroke="#a8121c" stroke-width="1.2"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.5" ry="2" fill="#ffd23f"/>' for x,y in [(-7,-6),(5,-8),(-10,3),(9,2),(-3,5),(2,12),(-6,12),(7,10)])+'<path d="M-13-12C-6-20 6-20 13-12C7-13 3-12 0-9C-3-12-7-13-13-12Z" fill="#3fae2a" stroke="#2a7d1a" stroke-width="1"/>'
def berry(x,y,s=1,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{BERRY}</g>'
LEAF='<path d="M0 0C6-9 18-8 22 0C16 8 6 8 0 0Z" fill="#43b02a" stroke="#2c7d1b" stroke-width="1"/><path d="M2 0H18" stroke="#2c7d1b" stroke-width="1"/>'
def leaf(x,y,s=1,r=0,c=None): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{LEAF}</g>'
def rose(x,y,s=1,r=0,fill='#d96b73',line='#8c1d27'):
    p=''.join(f'<ellipse cx="{round(9*math.cos(a),1)}" cy="{round(9*math.sin(a),1)}" rx="8" ry="7" transform="rotate({round(math.degrees(a))} {round(9*math.cos(a),1)} {round(9*math.sin(a),1)})" fill="{fill}" stroke="{line}" stroke-width="1"/>' for a in [i*math.pi*2/5 for i in range(5)])
    sp=f'<circle r="8" fill="{fill}" stroke="{line}" stroke-width="1"/><path d="M-5 0C-5-5 4-6 5-1C6 4-2 6-3 2C-4-1 1-2 1 0" fill="none" stroke="{line}" stroke-width="1.2"/><path d="M-8 4C-5 9 4 10 8 4" fill="none" stroke="{line}" stroke-width="1"/>'
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{p}{sp}</g>'
def petal(x,y,s=1,r=0,c='#a32a2a'): return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0-12C9-8 9 6 0 12C-9 6-9-8 0-12Z" fill="{c}"/>'
def paw(x,y,s=1,r=0,body='#f3c98b',pad='#f2a1be'):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><ellipse cx="0" cy="6" rx="10" ry="8" fill="{body}"/><ellipse cx="-11" cy="-4" rx="4.5" ry="5.5" fill="{body}"/><ellipse cx="-4" cy="-11" rx="4.5" ry="5.5" fill="{body}"/><ellipse cx="4" cy="-11" rx="4.5" ry="5.5" fill="{body}"/><ellipse cx="11" cy="-4" rx="4.5" ry="5.5" fill="{body}"/><ellipse cx="0" cy="6" rx="6" ry="4.6" fill="{pad}"/><ellipse cx="-11" cy="-4" rx="2.3" ry="3" fill="{pad}"/><ellipse cx="-4" cy="-11" rx="2.3" ry="3" fill="{pad}"/><ellipse cx="4" cy="-11" rx="2.3" ry="3" fill="{pad}"/><ellipse cx="11" cy="-4" rx="2.3" ry="3" fill="{pad}"/></g>'
def flake(x,y,s=1,c='#fff',o=1):
    arms=''.join(f'<path d="M0 0L0-10M0-6L-3-9M0-6L3-9" transform="rotate({a})"/>' for a in range(0,360,60))
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round" opacity="{o}">{arms}</g>'
def fall(inner,x,dur,begin,y0=-60,y1=620,sway=0):
    sw=f'<animateTransform attributeName="transform" type="translate" values="0 0;{sway} 0;0 0;{-sway} 0;0 0" dur="{round(dur/2.5,1)}s" repeatCount="indefinite" additive="sum"/>' if sway else ''
    return f'<g transform="translate({x} 0)"><g><animateTransform attributeName="transform" type="translate" values="0 {y0};0 {y1}" dur="{dur}s" begin="-{round(R.uniform(0,dur),1)}s" repeatCount="indefinite"/>{inner}</g></g>'
def rise(inner,x,dur,y0=620,y1=-60): return fall(inner,x,dur,0,y0,y1)
# ---------- фоны 400x560 ----------
def bg_straw():
    b='<rect width="400" height="560" fill="#d93f52"/>'
    for i in range(16):
        x=R.randint(20,380);s=round(R.uniform(.7,1.3),2);r=R.randint(-40,40)
        b+=fall(berry(0,0,s,r),x,R.randint(9,16),0,-50,620,sway=R.randint(4,10))
    for i in range(6): b+=fall(leaf(0,0,.8,R.randint(0,360)),R.randint(20,380),R.randint(12,18),0,-50,620,sway=8)
    W('strawberry_bg.svg',svg(400,560,b))
def bg_rose():
    b='<rect width="400" height="560" fill="#b86f72"/>'
    for (x,y,s) in [(70,90,1.5),(300,70,1.3),(180,200,1.7),(340,260,1.4),(80,330,1.6),(250,410,1.5),(120,500,1.3),(350,520,1.2)]:
        b+=f'<g><animateTransform attributeName="transform" type="rotate" values="-3 {x} {y};3 {x} {y};-3 {x} {y}" dur="{R.randint(6,10)}s" repeatCount="indefinite"/>{rose(x,y,s,R.randint(0,70),"#c98084","#8c1d27")}</g>'
    for i in range(14): b+=fall(petal(0,0,R.uniform(.7,1.3),R.randint(0,360)),R.randint(10,390),R.randint(10,18),0,-40,600,sway=R.randint(8,18))
    W('rose_bg.svg',svg(400,560,b))
def bg_paws():
    b='<rect width="400" height="560" fill="#ffb347"/><rect width="400" height="560" fill="#ffd9a0" opacity=".35"/>'
    for i in range(14): b+=rise(paw(0,0,R.uniform(.9,1.6),R.randint(-30,30),'#fff3dc','#f2a1be'),R.randint(30,370),R.randint(10,18),640,-60)
    W('paws_bg.svg',svg(400,560,b))
def bg_snow():
    b='<rect width="400" height="560" fill="#16264d"/><circle cx="320" cy="90" r="34" fill="#f4f1d0" opacity=".9"/><circle cx="332" cy="82" r="30" fill="#16264d"/>'
    b+='<path d="M0 470C80 440 140 480 220 455C300 430 350 470 400 450V560H0Z" fill="#eef4ff"/>'
    def man(x,y,s):
        return f'<g transform="translate({x} {y}) scale({s})"><circle cy="0" r="22" fill="#fff" stroke="#b9c9e8"/><circle cy="-34" r="14" fill="#fff" stroke="#b9c9e8"/><rect x="-11" y="-58" width="22" height="14" fill="#222"/><rect x="-16" y="-46" width="32" height="4" fill="#222"/><path d="M-12-23C-4-19 4-19 12-23V-18C4-14-4-14-12-18Z" fill="#e53935"/><path d="M0-34L16-31L0-28Z" fill="#ff8c1a"/><circle cx="-5" cy="-38" r="2" fill="#111"/><circle cx="5" cy="-38" r="2" fill="#111"/><circle cy="-6" r="2.5" fill="#111"/><circle cy="4" r="2.5" fill="#111"/></g>'
    b+=man(90,470,1.3)+man(210,480,1)+man(330,468,1.15)
    for i in range(34): b+=fall(f'<circle r="{round(R.uniform(1.5,3.6),1)}" fill="#fff" opacity=".9"/>',R.randint(5,395),R.randint(7,15),0,-20,580,sway=R.randint(6,16))
    W('snow_bg.svg',svg(400,560,b))
def bg_ornament():
    b='<rect width="400" height="560" fill="#1b3a2c"/>'
    b+='<path d="M0 40C60 90 120 10 200 50C280 90 340 10 400 50" fill="none" stroke="#caa24b" stroke-width="2"/>'
    cols=['#e53935','#ffd740','#4fc3f7','#ba68c8','#ff8a65']
    for i,x in enumerate([40,110,185,260,335]):
        y=70+(i%2)*40;c=cols[i%5]
        b+=f'<g><animateTransform attributeName="transform" type="rotate" values="-6 {x} 30;6 {x} 30;-6 {x} 30" dur="{3+i*.6}s" repeatCount="indefinite"/><path d="M{x} 30V{y}" stroke="#caa24b" stroke-width="1.5"/><rect x="{x-6}" y="{y}" width="12" height="7" rx="2" fill="#caa24b"/><circle cx="{x}" cy="{y+27}" r="22" fill="{c}"/><ellipse cx="{x-8}" cy="{y+18}" rx="5" ry="8" fill="#fff" opacity=".4"/></g>'
    for i,(x,y) in enumerate([(30,60),(80,50),(130,58),(180,42),(230,60),(280,48),(330,58),(375,52)]):
        b+=f'<circle cx="{x}" cy="{y}" r="5" fill="{cols[i%5]}"><animate attributeName="opacity" values="1;.25;1" dur="{1.2+i*.2}s" repeatCount="indefinite"/></circle>'
    for yy,c in [(300,'#ffd740'),(360,'#e53935'),(420,'#4fc3f7')]:
        b+=f'<path d="M-20 {yy}C60 {yy-30} 120 {yy+30} 200 {yy}C280 {yy-30} 340 {yy+30} 420 {yy}" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 5" opacity=".85"><animate attributeName="stroke-dashoffset" values="0;28" dur="3s" repeatCount="indefinite"/></path>'
    for i in range(18): b+=fall(f'<circle r="{round(R.uniform(1.2,3),1)}" fill="#ffe9a0"/>',R.randint(5,395),R.randint(8,16),0,-20,580,sway=10)
    W('ornament_bg.svg',svg(400,560,b))
def bg_ginger():
    b='<rect width="400" height="560" fill="#2b1a3f"/><circle cx="60" cy="80" r="2" fill="#fff"/><circle cx="330" cy="140" r="2" fill="#fff"/><circle cx="200" cy="60" r="1.6" fill="#fff"/>'
    b+='<path d="M0 450C100 430 200 465 300 440C350 430 380 440 400 440V560H0Z" fill="#f2f6ff"/>'
    b+='<g transform="translate(110 280)"><rect x="0" y="100" width="180" height="110" fill="#a8672c" stroke="#6e3f17" stroke-width="3"/><path d="M-14 104L90 20L194 104Z" fill="#e8d0a2" stroke="#6e3f17" stroke-width="3"/><path d="M-14 104C10 120 20 98 40 112C60 126 70 100 90 114C110 128 120 100 140 112C160 124 170 98 194 104" fill="#fff"/>'
    b+='<rect x="70" y="140" width="40" height="70" rx="5" fill="#5a3216"/><rect x="18" y="130" width="36" height="34" rx="3" fill="#ffd96b"><animate attributeName="fill" values="#ffd96b;#ffb347;#ffd96b" dur="2.4s" repeatCount="indefinite"/></rect><rect x="126" y="130" width="36" height="34" rx="3" fill="#ffd96b"><animate attributeName="fill" values="#ffb347;#ffd96b;#ffb347" dur="2.4s" repeatCount="indefinite"/></rect>'
    for i,c in enumerate(['#e53935','#43a047','#1e88e5','#fdd835']): b+=f'<circle cx="{16+i*46}" cy="{108+(i%2)*4}" r="7" fill="{c}"/>'
    b+='<path d="M140 40V-10H165V40Z" fill="#a8672c" stroke="#6e3f17" stroke-width="3"/><path d="M140 -10H165" stroke="#fff" stroke-width="5"/></g>'
    for i in range(3): b+=f'<circle cx="270" cy="270" r="{8+i*7}" fill="#fff" opacity="0"><animate attributeName="cy" values="270;110" dur="4s" begin="{i*1.3}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".5;0" dur="4s" begin="{i*1.3}s" repeatCount="indefinite"/></circle>'
    for i in range(30): b+=fall(f'<circle r="{round(R.uniform(1.5,3.4),1)}" fill="#fff" opacity=".92"/>',R.randint(5,395),R.randint(8,16),0,-20,580,sway=R.randint(6,16))
    W('ginger_bg.svg',svg(400,560,b))
# ---------- огоньки 48x56 ----------
def face(cx,cy,gap=5.2,col='#111',r=2.5):
    return f'<ellipse cx="{cx-gap}" cy="{cy}" rx="{r}" ry="{r+.7}" fill="#fff"/><ellipse cx="{cx+gap}" cy="{cy}" rx="{r}" ry="{r+.7}" fill="#fff"/><circle cx="{cx-gap+.3}" cy="{cy+.4}" r="1.4" fill="{col}"/><circle cx="{cx+gap+.3}" cy="{cy+.4}" r="1.4" fill="{col}"/>'
def smile(cx,cy,w=3.4,col='#111'): return f'<path d="M{cx-w} {cy}Q{cx} {cy+w} {cx+w} {cy}" fill="none" stroke="{col}" stroke-width="1.5" stroke-linecap="round"/>'
def ch_straw():
    b='<path d="M24 12C33 12 38 18 36 26C34 34 28 40 24 40C20 40 14 34 12 26C10 18 15 12 24 12Z" fill="#e8202a" stroke="#a8121c" stroke-width="1.2"/>'
    b+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.3" ry="1.7" fill="#ffd23f"/>' for x,y in [(16,19),(32,19),(14,28),(34,28),(24,37),(19,34),(29,34),(24,17)])
    b+=face(24,25)+smile(24,30.5)+'<path d="M10 15C16 8 32 8 38 15C32 14 28 14 24 16C20 14 16 14 10 15Z" fill="#43b02a" stroke="#2c7d1b" stroke-width="1"/><path d="M24 11C24 8 26 6 28 6" fill="none" stroke="#2c7d1b" stroke-width="2" stroke-linecap="round"/>'
    W('strawberry_ch.svg',svg(48,56,b))
def ch_flower():
    b=''.join(f'<circle cx="{round(24+9.5*math.cos(math.radians(a)),1)}" cy="{round(25+9.5*math.sin(math.radians(a)),1)}" r="7.4" fill="#d996b0" stroke="#b8708c" stroke-width="1"/>' for a in [-90,-18,54,126,198])
    b+='<circle cx="24" cy="25" r="8.6" fill="#ffd21a"/>'+face(24,23.6,4.2,r=2.1)+smile(24,28.4,2.6)
    W('rose_ch.svg',svg(48,56,b))
def ch_cat():
    b='<path d="M12 22L11 8L21 14Z" fill="#ff9a1f" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/><path d="M36 22L37 8L27 14Z" fill="#ff9a1f" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/><path d="M13 19L13 11L18 14Z" fill="#fff"/><path d="M35 19L35 11L30 14Z" fill="#fff"/>'
    b+='<ellipse cx="24" cy="26" rx="14" ry="13" fill="#fff" stroke="#111" stroke-width="1.2"/><path d="M11 22C11 15 20 13 24 14C20 17 20 22 17 26C14 27 11 26 11 22Z" fill="#ffb454"/><path d="M33 34C38 30 38 24 36 20C41 26 39 36 33 38Z" fill="#ffb454"/>'
    b+='<ellipse cx="19" cy="24" rx="1.8" ry="2.4" fill="#111"/><ellipse cx="29" cy="24" rx="1.8" ry="2.4" fill="#111"/><circle cx="19.5" cy="23.2" r=".6" fill="#fff"/><circle cx="29.5" cy="23.2" r=".6" fill="#fff"/><path d="M22.6 28.4H25.4L24 30Z" fill="#f2a1be"/><path d="M24 30C24 32 21.5 32.4 21 31M24 30C24 32 26.5 32.4 27 31" fill="none" stroke="#111" stroke-width="1"/>'
    W('paws_ch.svg',svg(48,56,b))
def ch_snowman():
    b='<circle cx="24" cy="31" r="10" fill="#fff" stroke="#9bb7e0" stroke-width="1.2"/><circle cx="24" cy="17" r="8" fill="#fff" stroke="#9bb7e0" stroke-width="1.2"/>'
    b+='<rect x="18" y="3" width="12" height="7" fill="#222"/><rect x="15" y="9" width="18" height="2.6" rx="1" fill="#222"/><path d="M17 24C21 26.5 27 26.5 31 24V27.5C27 30 21 30 17 27.5Z" fill="#e53935"/>'
    b+='<circle cx="20.6" cy="15.5" r="1.4" fill="#111"/><circle cx="27.4" cy="15.5" r="1.4" fill="#111"/><path d="M24 17.5L31 19.5L24 21Z" fill="#ff8c1a"/><path d="M20.5 21.4Q24 23.8 27.5 21.4" fill="none" stroke="#111" stroke-width="1.2" stroke-linecap="round"/><circle cx="24" cy="31" r="1.5" fill="#111"/><circle cx="24" cy="36" r="1.5" fill="#111"/>'
    W('snow_ch.svg',svg(48,56,b))
def ch_bauble():
    cols='#e53935;#fbc02d;#43a047;#1e88e5;#8e24aa;#e53935'
    b=f'<circle cx="24" cy="26" r="13.5" fill="#e53935" stroke="#00000040" stroke-width="1.2"><animate attributeName="fill" values="{cols}" dur="6s" repeatCount="indefinite"/></circle>'
    b+='<rect x="20" y="9.5" width="8" height="4.5" rx="1" fill="#d4a52b"/><path d="M24 9.5C22 5 26 3.5 26 6.5" fill="none" stroke="#d4a52b" stroke-width="1.6" stroke-linecap="round"/><ellipse cx="17" cy="18" rx="3.5" ry="6" fill="#fff" opacity=".4" transform="rotate(25 17 18)"/>'
    b+=face(24,26,4.8)+smile(24,31.2)
    W('ornament_ch.svg',svg(48,56,b))
def ch_ginger():
    b='<circle cx="24" cy="16" r="8.5" fill="#c98a4b" stroke="#8a5a2a" stroke-width="1.2"/><rect x="14" y="22" width="20" height="17" rx="7" fill="#c98a4b" stroke="#8a5a2a" stroke-width="1.2"/><circle cx="24" cy="16" r="8" fill="#c98a4b"/>'
    b+='<circle cx="20.6" cy="14.6" r="1.4" fill="#4a2a10"/><circle cx="27.4" cy="14.6" r="1.4" fill="#4a2a10"/><path d="M20.5 18.6Q24 21.6 27.5 18.6" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/><circle cx="18" cy="18" r="1.4" fill="#f2a1be" opacity=".8"/><circle cx="30" cy="18" r="1.4" fill="#f2a1be" opacity=".8"/>'
    b+='<path d="M17 23C20 25 22 24 24 25C26 24 28 25 31 23" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="24" cy="29" r="2.2" fill="#e53935"/><circle cx="24" cy="34" r="2.2" fill="#43a047"/>'
    W('ginger_ch.svg',svg(48,56,b))
# ---------- уголки рамок (по 40x34) ----------
def corner(n,a,b): W(n+'_c1.svg',svg(40,34,a)); W(n+'_c2.svg',svg(40,34,b))
def corners():
    corner('strawberry',berry(12,16,.62,-10)+berry(24,14,.55,15)+berry(18,24,.5,5),leaf(8,18,.9,-25)+leaf(20,22,.9,25)+leaf(14,10,.7,-80))
    corner('rose',rose(20,18,1.15,10),leaf(6,22,1,-30)+leaf(16,20,1,20)+leaf(10,10,.8,-85))
    corner('paws',paw(20,17,.9,-15),paw(20,17,.9,20,'#ffe2b5'))
    corner('snow',flake(20,17,1.5),f'<circle cx="20" cy="22" r="10" fill="#fff" stroke="#9bb7e0"/><circle cx="20" cy="9" r="6" fill="#fff" stroke="#9bb7e0"/><path d="M20 9L28 11L20 12Z" fill="#ff8c1a"/>')
    corner('ornament','<circle cx="20" cy="20" r="10" fill="#e53935"/><rect x="16" y="6" width="8" height="5" rx="1" fill="#d4a52b"/><ellipse cx="16" cy="16" rx="2.5" ry="4" fill="#fff" opacity=".45"/>','<path d="M4 24C12 10 20 30 28 14C32 8 36 14 38 12" fill="none" stroke="#ffd740" stroke-width="5" stroke-linecap="round" stroke-dasharray="1.5 4"/><path d="M4 28C12 14 20 34 28 18" fill="none" stroke="#e53935" stroke-width="4" stroke-linecap="round" stroke-dasharray="1.5 4"/>')
    corner('ginger','<path d="M12 28V12C12 4 26 4 26 12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M12 22H26M12 16H26" stroke="#e53935" stroke-width="5" stroke-dasharray="3 3"/>','<circle cx="14" cy="18" r="8" fill="#43a047"/><circle cx="28" cy="20" r="7" fill="#e53935"/><ellipse cx="12" cy="15" rx="2" ry="3" fill="#fff" opacity=".45"/>')
for f in [bg_straw,bg_rose,bg_paws,bg_snow,bg_ornament,bg_ginger,ch_straw,ch_flower,ch_cat,ch_snowman,ch_bauble,ch_ginger,corners]: f()
print(sorted(x for x in os.listdir(D) if x.split('_')[0] in('strawberry','rose','paws','snow','ornament','ginger')))

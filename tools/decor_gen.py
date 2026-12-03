#!/usr/bin/env python3
"""Свои ВЕКТОРНЫЕ украшения (SVG, чёткие при любом размере). Запуск из корня: python3 tools/decor_gen.py [outdir]
Пишет <outdir>/<id>_bg.svg, <id>_ring.svg, <id>_char.svg и tools/decor_vec.json (CSS сообщений/описания, имена, цены).
Фон 400x560 (cover), кольцо 160x160 с ДЫРКОЙ r=52 в центре (аватарка = D=104, кольцо снаружи, аватарку не закрывает),
персонаж 48x56. Сообщения и рамка описания - только CSS (градиенты + угловые SVG-значки без растяжения)."""
import sys,os,json,math,random,urllib.parse
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else R+'/www/decor'
os.makedirs(OUT,exist_ok=True)
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def glyph(t,x,y,s,rot,c,c2=None):
    c2=c2 or c; g=''
    if t=='petal': g=f'<ellipse cx="0" cy="-.9" rx=".55" ry=".95" fill="{c}"/><ellipse cx="0" cy="-.9" rx=".2" ry=".6" fill="{c2}" opacity=".7"/>'
    elif t=='spike': g=f'<path d="M-.55 0L0-1.6L.55 0Z" fill="{c}"/><path d="M0-1.6L.55 0H0Z" fill="{c2}" opacity=".6"/>'
    elif t=='star': g=f'<path d="'+' '.join(('M' if i==0 else 'L')+f'{f(math.sin(math.pi*i/5)*(1.1 if i%2==0 else .45))} {f(-math.cos(math.pi*i/5)*(1.1 if i%2==0 else .45)-.9)}' for i in range(10))+f'Z" fill="{c}"/>'
    elif t=='bubble': g=f'<circle cx="0" cy="-.9" r=".85" fill="{c}" fill-opacity=".25" stroke="{c}" stroke-width=".18"/><circle cx="-.3" cy="-1.2" r=".2" fill="#fff" opacity=".9"/>'
    elif t=='gem': g=f'<path d="M0-1.9L.7-.9L0 .1L-.7-.9Z" fill="{c}"/><path d="M0-1.9L.7-.9H-.7Z" fill="{c2}" opacity=".7"/>'
    elif t=='leaf': g=f'<path d="M0 0C-.9-.6-.9-1.6 0-2C.9-1.6.9-.6 0 0Z" fill="{c}"/><path d="M0 0V-1.8" stroke="{c2}" stroke-width=".12" fill="none"/>'
    elif t=='flake': g=''.join(f'<path d="M0-.9L0-2.2M-.35-1.6L0-1.3L.35-1.6" stroke="{c}" stroke-width=".16" fill="none" stroke-linecap="round" transform="rotate({a} 0 -.9)"/>' for a in (0,60,120,180,240,300))
    elif t=='heart': g=f'<path d="M0 0C-1.2-.8-1.2-1.8-.5-1.9C-.2-1.9 0-1.7 0-1.5C0-1.7.2-1.9.5-1.9C1.2-1.8 1.2-.8 0 0Z" fill="{c}"/>'
    elif t=='pixel': g=f'<rect x="-.55" y="-1.45" width="1.1" height="1.1" fill="{c}"/><rect x="-.55" y="-1.45" width=".5" height=".5" fill="{c2}"/>'
    elif t=='gear': g=f'<circle cx="0" cy="-.9" r=".75" fill="none" stroke="{c}" stroke-width=".4" stroke-dasharray=".36 .3"/><circle cx="0" cy="-.9" r=".5" fill="{c}"/><circle cx="0" cy="-.9" r=".2" fill="{c2}"/>'
    elif t=='drip': g=f'<path d="M-.5-1.6C-.5-.9-.6-.5 0-.2C.6-.5.5-.9.5-1.6Z" fill="{c}"/><circle cx="0" cy="-1.5" r=".5" fill="{c}"/>'
    elif t=='crown': g=f'<path d="M-1-.2L-1-1.4L-.5-.9L0-1.7L.5-.9L1-1.4L1-.2Z" fill="{c}"/><rect x="-1" y="-.35" width="2" height=".25" fill="{c2}"/>'
    elif t=='flame': g=f'<path d="M0 0C-.9-.4-1-1.2-.4-1.9C-.4-1.4-.1-1.3 0-1.4C-.1-1.9 .3-2.3 .6-2.6C.9-1.8 1-1 0 0Z" fill="{c}"/><path d="M0 0C-.4-.2-.4-.7 0-1C.4-.7 .4-.2 0 0Z" fill="{c2}"/>'
    elif t=='ball': g=f'<circle cx="0" cy="-.9" r=".9" fill="#fff" stroke="{c}" stroke-width=".12"/><path d="M0-1.3L.35-1.05L.2-.65H-.2L-.35-1.05Z" fill="{c}"/>'
    elif t=='candy': g=f'<circle cx="0" cy="-.9" r=".9" fill="{c}"/><path d="M-.9-.9A.9.9 0 0 1 .9-.9" fill="none" stroke="{c2}" stroke-width=".3"/><path d="M-.6-.3A.9.9 0 0 0 .6-.3" fill="none" stroke="{c2}" stroke-width=".3"/>'
    elif t=='moon': g=f'<path d="M.3-1.9A1 1 0 1 0 .3 0A.8.8 0 0 1 .3-1.9Z" fill="{c}"/>'
    elif t=='book': g=f'<path d="M-1-1.6H0V-.2H-1ZM0-1.6H1V-.2H0Z" fill="{c}"/><path d="M0-1.6V-.2" stroke="{c2}" stroke-width=".12"/>'
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({f(s)})">{g}</g>'
# ---------- сцены ----------
def rnd(seed): return random.Random(seed)
def L_skyline(r,col,col2,win=None,n=11,hmin=90,hmax=260,y0=560,w0=0):
    o='';x=-10
    while x<410:
        w=r.randint(28,54);h=r.randint(hmin,hmax);o+=f'<rect x="{x}" y="{y0-h}" width="{w}" height="{h}" fill="{col}"/>'
        if win:
            for yy in range(y0-h+10,y0-6,16):
                for xx in range(x+5,x+w-6,10):
                    if r.random()<.35:o+=f'<rect x="{xx}" y="{yy}" width="4" height="6" fill="{win}" opacity="{f(r.uniform(.5,1))}"/>'
        x+=w+r.randint(0,5)
    return o
def L_hills(r,col,y,amp=26,ph=0,per=180):
    p=f'M0 560L0 {y}'
    for x in range(0,401,20):p+=f' L{x} {f(y+amp*math.sin((x/per)*math.pi*2+ph))}'
    return f'<path d="{p}L400 560Z" fill="{col}"/>'
def L_pines(r,col,y,n=14,hmin=60,hmax=120):
    o=''
    for i in range(n):
        x=r.randint(-10,410);h=r.randint(hmin,hmax);w=h*.38
        o+=f'<path d="M{x} {y-h}L{f(x+w)} {y}L{f(x-w)} {y}Z" fill="{col}"/><path d="M{x} {y-h*.62}L{f(x+w*1.15)} {y+h*.12}L{f(x-w*1.15)} {y+h*.12}Z" fill="{col}"/>'
    return o+f'<rect x="0" y="{y}" width="400" height="{560-y}" fill="{col}"/>'
def L_peaks(r,col,cap,y):
    o='';x=-40
    while x<420:
        w=r.randint(120,190);h=r.randint(130,230)
        o+=f'<path d="M{x} {y}L{x+w//2} {y-h}L{x+w} {y}Z" fill="{col}"/><path d="M{x+w//2} {y-h}L{f(x+w//2+w*.13)} {f(y-h+h*.22)}L{f(x+w//2+w*.03)} {f(y-h+h*.2)}L{f(x+w//2-w*.06)} {f(y-h+h*.26)}L{f(x+w//2-w*.13)} {f(y-h+h*.22)}Z" fill="{cap}"/>'
        x+=w-r.randint(10,50)
    return o+f'<rect x="0" y="{y-2}" width="400" height="{562-y}" fill="{col}"/>'
def L_waves(r,col,y,amp=10,op=1):
    p=f'M0 560L0 {y}'
    for x in range(0,401,10):p+=f' L{x} {f(y+amp*math.sin(x/38+y))}'
    return f'<path d="{p}L400 560Z" fill="{col}" opacity="{op}"/>'
def L_spires(r,col,y,win=None):
    o=''
    for cx,w,h in [(60,56,190),(150,40,250),(230,64,210),(320,46,260),(380,40,160)]:
        o+=f'<rect x="{cx-w//2}" y="{y-h}" width="{w}" height="{h}" fill="{col}"/><path d="M{cx-w//2-4} {y-h}L{cx} {y-h-w*1.1}L{cx+w//2+4} {y-h}Z" fill="{col}"/>'
        if win:o+=f'<path d="M{cx-5} {y-h+60}v-18a5 5 0 0 1 10 0v18Z" fill="{win}"/>'
    return o+f'<rect x="0" y="{y-4}" width="400" height="{564-y}" fill="{col}"/>'
def L_blocks(r,cols,n=26):
    o=''
    for i in range(n):
        y=r.randint(0,540);h=r.randint(5,26);x=r.randint(-40,300);w=r.randint(50,300);o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{r.choice(cols)}" opacity="{f(r.uniform(.25,.8))}"/>'
    return o
def L_shelves(r,cols,y):
    o=f'<rect x="0" y="{y-330}" width="400" height="{560-y+330}" fill="{cols[0]}"/>'
    for yy in range(y-320,y+10,70):
        o+=f'<rect x="0" y="{yy+58}" width="400" height="8" fill="{cols[1]}"/>';x=4
        while x<396:
            w=r.randint(9,20);h=r.randint(34,56);o+=f'<rect x="{x}" y="{yy+58-h}" width="{w}" height="{h}" rx="2" fill="{r.choice(cols[2:])}"/>';x+=w+r.randint(1,3)
    return o
def L_columns(r,col,hi,y):
    o=''
    for cx in (50,150,250,350):
        o+=f'<rect x="{cx-16}" y="{y-300}" width="32" height="300" fill="{col}"/><rect x="{cx-22}" y="{y-310}" width="44" height="14" fill="{hi}"/><rect x="{cx-22}" y="{y-12}" width="44" height="12" fill="{hi}"/><rect x="{cx-10}" y="{y-290}" width="3" height="280" fill="{hi}" opacity=".5"/>'
    return o+f'<rect x="0" y="{y}" width="400" height="{560-y}" fill="{col}"/><path d="M0 {y+4}H400" stroke="{hi}" stroke-width="2"/>'
def L_candy(r,cols,y):
    o=''
    for i,x in enumerate((30,110,200,290,370)):
        c=cols[i%len(cols)];o+=f'<ellipse cx="{x}" cy="{y+12}" rx="{r.randint(60,90)}" ry="{r.randint(50,80)}" fill="{c}"/>'
    for x in (70,180,320):
        o+=f'<rect x="{x-2}" y="{y-80}" width="4" height="80" fill="#fff" opacity=".9"/><circle cx="{x}" cy="{y-92}" r="18" fill="{cols[0]}"/><path d="M{x-14} {y-92}a14 14 0 0 1 28 0M{x-9} {y-82}a9 9 0 0 0 18 0" stroke="#fff" stroke-width="4" fill="none"/>'
    return o
def L_torii(r,col,y):
    return f'<rect x="130" y="{y-170}" width="14" height="170" fill="{col}"/><rect x="256" y="{y-170}" width="14" height="170" fill="{col}"/><path d="M104 {y-176}Q200 {y-196} 296 {y-176}L296 {y-160}Q200 {y-180} 104 {y-160}Z" fill="{col}"/><rect x="120" y="{y-142}" width="160" height="10" fill="{col}"/>'
def L_fog(r,col,ys):
    return ''.join(f'<ellipse cx="{r.randint(40,360)}" cy="{y}" rx="{r.randint(140,220)}" ry="{r.randint(24,40)}" fill="{col}" opacity="{f(r.uniform(.12,.28))}"/>' for y in ys)
def L_flasks(r,cols,y):
    o=''
    for i,x in enumerate((50,140,240,330)):
        c=cols[i%len(cols)];h=r.randint(90,150)
        o+=f'<rect x="{x-14}" y="{y-h}" width="28" height="{h}" rx="12" fill="{c}" opacity=".35"/><rect x="{x-14}" y="{y-h*.6}" width="28" height="{h*.6}" rx="12" fill="{c}" opacity=".8"/>'
        for k in range(3):o+=f'<circle cx="{x+r.randint(-6,6)}" cy="{y-r.randint(10,int(h*.55))}" r="{r.randint(2,4)}" fill="#fff" opacity=".7"/>'
    return o+f'<rect x="0" y="{y}" width="400" height="{560-y}" fill="#0b1a10"/>'
def L_pitch(r,col,line,y):
    o=f'<path d="M0 {y}L400 {y}L400 560L0 560Z" fill="{col}"/>'
    for i in range(6):o+=f'<path d="M{-100+i*100} 560L{80+i*48} {y}H{128+i*48}L{i*100} 560Z" fill="#fff" opacity=".05"/>'
    o+=f'<ellipse cx="200" cy="{y+120}" rx="120" ry="38" fill="none" stroke="{line}" stroke-width="3" opacity=".7"/><path d="M0 {y+120}H400" stroke="{line}" stroke-width="3" opacity=".7"/>'
    return o
def L_lights(r,col,xs,y=170):
    o=''
    for x in xs:
        o+=f'<path d="M{x} 60L{x-120} 560H{x+120}Z" fill="{col}" opacity=".08"/><rect x="{x-18}" y="40" width="36" height="22" rx="3" fill="#fff"/><rect x="{x-3}" y="62" width="6" height="{y}" fill="#555"/>'
    return o
def L_space(r,cols):
    o=''
    for cx,cy,rr,c in [(300,130,56,cols[0]),(80,300,30,cols[1]),(330,380,22,cols[2])]:
        o+=f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{c}"/><circle cx="{cx-rr*.3}" cy="{cy-rr*.3}" r="{rr*.55}" fill="#fff" opacity=".12"/>'
    o+=f'<ellipse cx="300" cy="130" rx="92" ry="16" fill="none" stroke="{cols[1]}" stroke-width="5" opacity=".8" transform="rotate(-18 300 130)"/>'
    for cx,cy,rr,c in [(110,110,90,cols[1]),(280,330,110,cols[0])]:o+=f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{c}" opacity=".13"/>'
    return o
def L_stars(r,n,col='#fff',ymax=380):
    return ''.join(f'<circle cx="{r.randint(5,395)}" cy="{r.randint(5,ymax)}" r="{f(r.choice([.8,1,1.2,1.8]))}" fill="{col}" opacity="{f(r.uniform(.4,1))}"/>' for _ in range(n))
def L_petals(r,col,n=26):
    return ''.join(f'<ellipse cx="{r.randint(0,400)}" cy="{r.randint(0,540)}" rx="4" ry="2.4" fill="{col}" opacity="{f(r.uniform(.5,.95))}" transform="rotate({r.randint(0,180)} 0 0)"/>' for _ in range(n)).replace('rotate','rotate')
def L_grid(r,col,y):
    o=''
    for i in range(10):o+=f'<path d="M{200+(i-4.5)*20} {y}L{200+(i-4.5)*120} 560" stroke="{col}" stroke-width="1.5" opacity=".6"/>'
    for k in range(7):yy=y+(560-y)*((k/7)**1.7);o+=f'<path d="M0 {f(yy)}H400" stroke="{col}" stroke-width="1.5" opacity=".6"/>'
    return o
def L_sun(cx,cy,rad,c1,c2,stripes=False):
    o=f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="url(#sun)"/>'
    if stripes:
        for k in range(5):o+=f'<rect x="{cx-rad}" y="{cy+rad*.1+k*rad*.18}" width="{rad*2}" height="{2+k}" fill="url(#sky)"/>'
    return o
def L_glow(cx,cy,rad,c):return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{c}" opacity=".16"/><circle cx="{cx}" cy="{cy}" r="{rad*.62}" fill="{c}" opacity=".18"/>'
def L_bubblesbg(r,col,n=20):
    return ''.join(f'<circle cx="{r.randint(10,390)}" cy="{r.randint(10,540)}" r="{r.randint(3,12)}" fill="none" stroke="{col}" stroke-width="1.5" opacity="{f(r.uniform(.25,.7))}"/>' for _ in range(n))
def L_jelly(r,c):
    o=''
    for cx,cy,s in [(110,200,1),(290,330,1.3),(60,430,.7)]:
        o+=f'<g transform="translate({cx} {cy}) scale({s})" opacity=".85"><path d="M-26 0A26 24 0 0 1 26 0Z" fill="{c}"/>'+''.join(f'<path d="M{x} 0q-6 14 0 26t0 20" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/>' for x in (-16,-5,6,17))+'</g>'
    return o
def L_vines(r,col):
    o=''
    for x in (30,120,290,370):
        o+=f'<path d="M{x} 0C{x+20} 90 {x-20} 170 {x+10} 260" stroke="{col}" stroke-width="4" fill="none"/>'
        for y in range(40,250,38):o+=f'<ellipse cx="{x+(8 if (y//38)%2 else -8)}" cy="{y}" rx="9" ry="5" fill="{col}" transform="rotate({35 if (y//38)%2 else -35} {x} {y})"/>'
    return o
def L_mush(r,cols,y):
    o=''
    for x,s in [(60,1),(150,.7),(300,1.2),(360,.8)]:
        o+=f'<g transform="translate({x} {y}) scale({s})"><rect x="-5" y="-26" width="10" height="26" fill="#ece0c8"/><path d="M-26 -22A26 24 0 0 1 26 -22Z" fill="{cols[0]}"/><circle cx="-10" cy="-34" r="4" fill="#fff"/><circle cx="8" cy="-30" r="3" fill="#fff"/></g>'
    return o
def L_pixelcity(r,cols,y):
    o=''
    x=0
    while x<400:
        w=r.choice([24,32,40]);h=r.choice([60,90,120,150]);o+=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{r.choice(cols)}"/>';x+=w
    return o
def L_cabinet(r,c1,c2,y):
    o=''
    for x in (30,150,270):
        o+=f'<rect x="{x}" y="{y-140}" width="86" height="140" rx="6" fill="{c1}"/><rect x="{x+10}" y="{y-128}" width="66" height="56" rx="3" fill="{c2}"/><rect x="{x+12}" y="{y-60}" width="62" height="14" fill="#111"/><circle cx="{x+24}" cy="{y-36}" r="6" fill="#ff4d8d"/><circle cx="{x+46}" cy="{y-36}" r="5" fill="#ffd54a"/>'
    return o
def L_castle(r,col,y,win):
    o=f'<rect x="90" y="{y-130}" width="220" height="130" fill="{col}"/>'
    for cx,h in [(90,190),(200,230),(310,190)]:
        o+=f'<rect x="{cx-22}" y="{y-h}" width="44" height="{h}" fill="{col}"/><path d="M{cx-28} {y-h}L{cx} {y-h-52}L{cx+28} {y-h}Z" fill="{col}"/><path d="M{cx-4} {y-h+50}v-16a4 4 0 0 1 8 0v16Z" fill="{win}"/>'
    return o
def L_icecastle(r,col,hi,y):
    o=''
    for cx,w,h in [(130,40,160),(200,56,230),(270,40,170)]:
        o+=f'<path d="M{cx-w//2} {y}V{y-h}L{cx} {y-h-50}L{cx+w//2} {y-h}V{y}Z" fill="{col}"/><path d="M{cx} {y-h-50}L{cx+w//2} {y-h}V{y}H{cx}Z" fill="{hi}" opacity=".35"/>'
    return o
def L_aurora(c1,c2):
    return f'<path d="M-20 130C80 40 180 200 280 90S400 130 430 70V0H-20Z" fill="{c1}" opacity=".35"/><path d="M-20 190C90 100 170 250 290 150S400 200 430 130V60C330 130 230 40 120 160S-20 120-20 130Z" fill="{c2}" opacity=".3"/>'
def L_orbs(r,c,n=14):
    return ''.join(f'<circle cx="{r.randint(10,390)}" cy="{r.randint(10,520)}" r="{r.randint(2,6)}" fill="{c}" opacity="{f(r.uniform(.3,.9))}"/>' for _ in range(n))
def L_confetti(r,cols,n=30):
    return ''.join(f'<rect x="{r.randint(0,400)}" y="{r.randint(0,540)}" width="8" height="3" fill="{r.choice(cols)}" transform="rotate({r.randint(0,180)} {r.randint(0,400)} {r.randint(0,540)})" opacity=".9"/>' for _ in range(n))
# ---------- темы ----------
T={}
def th(id,name,desc,**k):T[id]=dict(name=name,desc=desc,**k)
th('graf','Граффити','Неоновая стена, баллончики и подтёки краски',sky=('#2a0a4a','#6a1b9a','#ff4d8d'),acc='#ffd54a',acc2='#00e5ff',glow='#ff4d8d',ring=('#ff4d8d','#7c4dff'),rg='drip',rtop='crown',corner='drip',body=('#7c4dff','#2a1a6a'),mc='cap',
   scene=lambda r:L_glow(300,150,110,'#ff4d8d')+L_sun(300,150,52,'#ffd54a','#ff4d8d',True)+L_skyline(r,'#1a0a35','#2a1060',win='#ffd54a',hmin=120,hmax=300)+L_skyline(r,'#10061f','#10061f',win='#00e5ff',hmin=60,hmax=150)+''.join(f'<path d="M{x} 380v{r.randint(30,70)}" stroke="#ff4d8d" stroke-width="5" stroke-linecap="round"/>' for x in range(20,400,45)))
th('city','Киберпанк-город','Неон, дождь и огни ночного города',sky=('#050b2a','#0d1b5e','#1a3bff'),acc='#00e5ff',acc2='#ff2bd6',glow='#00e5ff',ring=('#00e5ff','#ff2bd6'),rg='gear',rtop='gem',corner='gear',body=('#00b8d4','#10206a'),mc='visor',
   scene=lambda r:L_glow(90,140,90,'#ff2bd6')+L_stars(r,40,'#9fe7ff',300)+L_skyline(r,'#0a1240','#0a1240',win='#00e5ff',hmin=150,hmax=330)+L_skyline(r,'#050a24','#050a24',win='#ff2bd6',hmin=70,hmax=200)+L_grid(r,'#ff2bd6',470))
th('moon','Лунная сакура','Сад сакуры под луной, лепестки в воздухе',sky=('#241040','#5a2a7a','#e0709a'),acc='#ffb7d5',acc2='#fff3b0',glow='#ffb7d5',ring=('#ffb7d5','#e0709a'),rg='petal',rtop='moon',corner='petal',body=('#ffd9e8','#e0709a'),mc='fox',
   scene=lambda r:L_stars(r,30,'#fff',260)+f'<circle cx="290" cy="120" r="46" fill="#fff3b0"/>'+L_glow(290,120,100,'#fff3b0')+L_hills(r,'#3a1a5a',330,20,1)+L_torii(r,'#c62a52',420)+L_hills(r,'#1d0b33',430,16,3)+''.join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#ffb7d5" opacity=".9"/>' for x,y,rr in [(60,250,38),(100,220,30),(40,300,28),(130,270,26),(350,300,30)])+L_petals(r,'#ffd9e8'))
th('toxic','Лаборатория','Пробирки, зелёная слизь и знаки опасности',sky=('#06160a','#0f3a14','#3ddc3d'),acc='#b6ff00',acc2='#ffd600',glow='#b6ff00',ring=('#b6ff00','#2e7d32'),rg='drip',rtop='gear',corner='drip',body=('#7cff4d','#1e7a1e'),mc='goggles',
   scene=lambda r:L_glow(200,250,150,'#b6ff00')+L_flasks(r,['#b6ff00','#00e5ff','#ff4081','#ffd600'],450)+''.join(f'<path d="M{x} 0v{r.randint(30,90)}q0 14 -8 14t-8 -14" fill="#7cff4d" opacity=".85"/>' for x in range(30,400,70))+L_bubblesbg(r,'#b6ff00',14))
th('astro','Космонавт','Туманность, планеты и звёздная пыль',sky=('#05031a','#1a0f4a','#4a2a9a'),acc='#ffd54a',acc2='#7ad7ff',glow='#7ad7ff',ring=('#7ad7ff','#7c4dff'),rg='star',rtop='star',corner='star',body=('#ffffff','#9db4ff'),mc='helmet',
   scene=lambda r:L_stars(r,70,'#fff',540)+L_space(r,['#ff8a5c','#7ad7ff','#b388ff']))
th('vamp','Вампир','Кровавая луна и готический замок',sky=('#1a0408','#4a0a14','#a01428'),acc='#ff3d5a',acc2='#e0e0e0',glow='#ff3d5a',ring=('#c62a3a','#4a0a14'),rg='spike',rtop='gem',corner='spike',body=('#e8d8e0','#7a2a3a'),mc='vamp',
   scene=lambda r:L_glow(210,150,120,'#ff3d5a')+'<circle cx="210" cy="150" r="64" fill="#e02040"/><circle cx="195" cy="135" r="20" fill="#ff5a70" opacity=".5"/>'+L_hills(r,'#220509',400,14,2)+L_castle(r,'#12030a',460,'#ffb300')+''.join(f'<path d="M{x} {y}q10 -10 20 0q10 -10 20 0q-10 3 -20 12q-10 -9 -20 -12Z" fill="#12030a"/>' for x,y in [(60,90),(300,60),(330,210)]))
th('sweet','Сладкий замок','Леденцы, глазурь и сладкие облака',sky=('#ffd6ec','#ffb3d9','#ff8fc6'),acc='#ff4d94',acc2='#ffffff',glow='#ff8fc6',ring=('#ff8fc6','#ff4d94'),rg='candy',rtop='heart',corner='heart',body=('#ff6b6b','#c2185b'),mc='berry',txt='dark',
   scene=lambda r:''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" opacity=".85"/>' for x,y,rx,ry in [(80,110,60,26),(110,100,40,30),(300,170,70,28),(330,155,40,30)])+L_candy(r,['#ff8fc6','#ffb3d9','#ffffff','#ffd54a'],470)+''.join(f'<path d="M{x} 0v{r.randint(20,50)}q0 12 -9 12t-9 -12" fill="#fff" opacity=".9"/>' for x in range(20,400,60))+L_confetti(r,['#ff4d94','#ffd54a','#7ad7ff'],22))
th('frost','Ледяной замок','Северное сияние, снег и ледяные башни',sky=('#04122a','#0a3a6a','#1b7fc4'),acc='#bfe9ff',acc2='#ffffff',glow='#7ad7ff',ring=('#bfe9ff','#4aa3ff'),rg='flake',rtop='flake',corner='flake',body=('#e6f7ff','#6bb8ff'),mc='ice',
   scene=lambda r:L_stars(r,40,'#fff',280)+L_aurora('#3dffa0','#7c4dff')+L_peaks(r,'#0e3a66','#e9f7ff',420)+L_icecastle(r,'#9fdcff','#ffffff',430)+L_pines(r,'#06223f',500,16,50,100)+L_orbs(r,'#fff',16))
th('lib','Старая библиотека','Стеллажи, свечи и тёплый свет',sky=('#1a0f08','#3a2410','#6a4220'),acc='#ffcf70',acc2='#fff1c8',glow='#ffb040',ring=('#ffcf70','#8a5a1e'),rg='leaf',rtop='book',corner='leaf',body=('#a0703a','#4a2a10'),mc='owl',
   scene=lambda r:L_shelves(r,['#2a170a','#6a4220','#b0502e','#2e6a50','#c9a227','#5a3a8a','#8a2a2a'],520)+L_glow(330,140,100,'#ffb040')+'<rect x="318" y="150" width="24" height="46" fill="#fff1c8"/><path d="M330 120q-10 20 0 28q10 -8 0 -28Z" fill="#ffb040"/><rect x="0" y="470" width="400" height="90" fill="#1a0f08"/>')
th('glitch','Глитч','Помехи, пиксели и цифровой шум',sky=('#0a0618','#1a0a3a','#3a0a6a'),acc='#00ffd0',acc2='#ff2bd6',glow='#ff2bd6',ring=('#00ffd0','#ff2bd6'),rg='pixel',rtop='pixel',corner='pixel',body=('#c8a8ff','#4a2a9a'),mc='ghost',
   scene=lambda r:L_blocks(r,['#00ffd0','#ff2bd6','#7c4dff','#ffffff'],34)+'<circle cx="200" cy="240" r="90" fill="#0a0618" opacity=".7"/><path d="M200 160a40 44 0 0 1 40 44v10H160v-10a40 44 0 0 1 40-44ZM140 330q60-70 120 0Z" fill="#00ffd0" opacity=".55" transform="translate(6 0)"/><path d="M200 160a40 44 0 0 1 40 44v10H160v-10a40 44 0 0 1 40-44ZM140 330q60-70 120 0Z" fill="#ff2bd6" opacity=".55" transform="translate(-6 0)"/>')
th('royal','Королевский','Золото, мрамор и тронный зал',sky=('#0a0a12','#1a1a2a','#2a2a40'),acc='#ffd54a',acc2='#fff3b0',glow='#ffd54a',ring=('#ffd54a','#b8860b'),rg='crown',rtop='crown',corner='crown',body=('#f4c04a','#8a5a10'),mc='lion',
   scene=lambda r:L_glow(200,220,140,'#ffd54a')+L_columns(r,'#14141f','#ffd54a',480)+'<path d="M40 40C100 10 140 80 200 50S300 10 360 40" stroke="#b8860b" stroke-width="6" fill="none"/><path d="M60 60C60 140 40 200 30 260M340 60C340 140 360 200 370 260" stroke="#7a1a2a" stroke-width="22" fill="none" opacity=".9"/>')
th('deep','Глубина','Подводные руины, коралл и медузы',sky=('#02203a','#04507a','#0aa3c8'),acc='#7af0ff',acc2='#ff9ad5',glow='#7af0ff',ring=('#7af0ff','#2a7bd6'),rg='bubble',rtop='bubble',corner='bubble',body=('#c8a8ff','#7a4ad6'),mc='jelly',
   scene=lambda r:''.join(f'<path d="M{x} 0L{x+60} 560" stroke="#7af0ff" stroke-width="22" opacity=".06"/>' for x in (20,120,230,330))+L_jelly(r,'#ff9ad5')+L_waves(r,'#04507a',440,8,.8)+''.join(f'<path d="M{x} 500q-10 -40 0 -70q10 30 0 70M{x+12} 500q8 -30 0 -50" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x,c in [(40,'#ff6b8a'),(120,'#ffb347'),(300,'#ff6b8a'),(360,'#ffb347')])+L_waves(r,'#02304f',500,6)+L_bubblesbg(r,'#bff6ff',22))
th('elf','Волшебный лес','Светлячки, грибы и светящиеся лозы',sky=('#04140a','#0a3a1a','#1a7a3a'),acc='#d4ff5a',acc2='#fff3a0',glow='#d4ff5a',ring=('#d4ff5a','#2e7d32'),rg='leaf',rtop='leaf',corner='leaf',body=('#a8e063','#2e7d32'),mc='sprout',
   scene=lambda r:L_glow(200,200,150,'#d4ff5a')+L_pines(r,'#0a2a14',340,10,150,260)+L_vines(r,'#2e8b57')+L_pines(r,'#06180c',470,12,90,160)+L_mush(r,['#ff4d6d'],530)+L_orbs(r,'#fff3a0',26))
th('arcade','Аркада','Ретро-автоматы и закат в пикселях',sky=('#1a0a3a','#7a1a8a','#ff6a3d'),acc='#ffd54a',acc2='#00e5ff',glow='#ff2bd6',ring=('#ff2bd6','#7c4dff'),rg='pixel',rtop='star',corner='pixel',body=('#ff6ad5','#7a1a8a'),mc='gamer',
   scene=lambda r:L_sun(200,200,80,'#ffd54a','#ff2bd6',True)+L_pixelcity(r,['#2a0a5a','#3a1070'],390)+L_cabinet(r,'#6a1ad6','#00e5ff',560)+L_stars(r,16,'#fff',150))
th('mist','Дух тумана','Лунный туман, тории и призрачные огни',sky=('#0a0a1e','#1a1a4a','#4a3a8a'),acc='#c8b6ff',acc2='#ffffff',glow='#c8b6ff',ring=('#c8b6ff','#6a4ad6'),rg='flame',rtop='moon',corner='flame',body=('#e8e0ff','#7a6ad6'),mc='hood',
   scene=lambda r:L_stars(r,30,'#fff',250)+L_glow(200,150,100,'#c8b6ff')+'<circle cx="200" cy="150" r="42" fill="#f0eaff"/>'+L_torii(r,'#1a1030',400)+L_fog(r,'#c8b6ff',[300,360,430,500])+L_hills(r,'#0a0618',470,14,1)+L_orbs(r,'#c8b6ff',14))
# ---------- аксессуары персонажа (viewBox 48x56) ----------
def mascot(id,t):
    c1,c2=t['body'];ac,ac2=t['acc'],t['acc2'];mc=t['mc']
    body=f'<defs><radialGradient id="b" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
    b=f'<ellipse cx="24" cy="51" rx="13" ry="3" fill="#000" opacity=".25"/><path d="M24 8C14 8 8 18 8 30C8 42 14 49 24 49C34 49 40 42 40 30C40 18 34 8 24 8Z" fill="url(#b)"/><ellipse cx="18" cy="22" rx="5" ry="7" fill="#fff" opacity=".18" transform="rotate(20 18 22)"/>'
    eyes='<ellipse cx="18" cy="30" rx="4.2" ry="5" fill="#fff"/><ellipse cx="30" cy="30" rx="4.2" ry="5" fill="#fff"/><circle cx="19" cy="31" r="2.4" fill="#1b1030"/><circle cx="31" cy="31" r="2.4" fill="#1b1030"/><circle cx="19.8" cy="30" r=".8" fill="#fff"/><circle cx="31.8" cy="30" r=".8" fill="#fff"/>'
    mouth='<path d="M20 38Q24 42 28 38" stroke="#1b1030" stroke-width="1.6" fill="none" stroke-linecap="round"/><ellipse cx="13" cy="36" rx="2.6" ry="1.6" fill="#ff7a9a" opacity=".55"/><ellipse cx="35" cy="36" rx="2.6" ry="1.6" fill="#ff7a9a" opacity=".55"/>'
    feet=f'<ellipse cx="17" cy="49.5" rx="5" ry="2.6" fill="{c2}"/><ellipse cx="31" cy="49.5" rx="5" ry="2.6" fill="{c2}"/>'
    acs={
     'cap':f'<path d="M8 17C9 8 18 4 26 4C34 4 40 9 40 17Z" fill="#7c4dff"/><path d="M30 15H48Q46 20 36 19Z" fill="#5a30c8"/><path d="M19 10l2 -3l3 2l3 -2l2 3Z" fill="{ac}"/>',
     'visor':f'<rect x="9" y="25" width="30" height="11" rx="5.5" fill="#0a1240"/><rect x="11" y="27" width="26" height="7" rx="3.5" fill="{ac}" opacity=".85"/><path d="M24 8V2" stroke="{ac2}" stroke-width="2"/><circle cx="24" cy="2.5" r="2.4" fill="{ac2}"/>',
     'fox':f'<path d="M9 18L11 4L20 12Z" fill="#fff0f6" stroke="{c2}" stroke-width="1.2"/><path d="M39 18L37 4L28 12Z" fill="#fff0f6" stroke="{c2}" stroke-width="1.2"/><path d="M12 14l1 -6l4 4Z" fill="{ac}"/><path d="M36 14l-1 -6l-4 4Z" fill="{ac}"/><g transform="translate(24 12)"><circle r="3" fill="{ac}"/><circle r="1.2" fill="#fff3b0"/></g>',
     'goggles':f'<rect x="8" y="23" width="32" height="4" rx="2" fill="#3a3a3a"/><circle cx="18" cy="26" r="6.5" fill="{ac}" stroke="#3a3a3a" stroke-width="2"/><circle cx="30" cy="26" r="6.5" fill="{ac}" stroke="#3a3a3a" stroke-width="2"/><path d="M14 40h20l2 10H12Z" fill="#fff" opacity=".9"/>',
     'helmet':f'<circle cx="24" cy="26" r="20" fill="#fff" fill-opacity=".16" stroke="#e8f0ff" stroke-width="2.2"/><path d="M12 18A16 16 0 0 1 22 9" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/><rect x="20" y="45" width="8" height="5" rx="1.5" fill="#cfd8ff"/><path d="M24 3V-2" stroke="#fff"/>',
     'vamp':f'<path d="M8 33L-2 22L4 46Z" fill="#7a1228"/><path d="M40 33L50 22L44 46Z" fill="#7a1228"/><path d="M10 14L7 3L18 10Z" fill="#2a0a14"/><path d="M38 14L41 3L30 10Z" fill="#2a0a14"/><path d="M21 39l1.5 4l1.5 -4Z M24 39l1.5 4l1.5 -4Z" fill="#fff"/><path d="M14 44L24 49L34 44L34 50H14Z" fill="#c62a3a"/>',
     'berry':f'<path d="M12 10Q18 2 24 8Q30 2 36 10Q30 14 24 11Q18 14 12 10Z" fill="#43c463"/><path d="M24 8V3" stroke="#2e9a4a" stroke-width="2.4" stroke-linecap="round"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx=".9" ry="1.4" fill="#ffe9a8"/>' for x,y in [(14,22),(34,24),(24,19),(16,42),(32,43)]),
     'ice':f'<path d="M12 14L14 3L19 11L24 1L29 11L34 3L36 14Z" fill="#e6f7ff" stroke="#8fd0ff" stroke-width="1"/><path d="M8 38L2 36M40 38L46 36" stroke="#bfe9ff" stroke-width="2" stroke-linecap="round"/>',
     'owl':f'<path d="M9 14L8 4L19 10Z M39 14L40 4L29 10Z" fill="{c2}"/><circle cx="18" cy="30" r="7.5" fill="{ac2}" opacity=".9"/><circle cx="30" cy="30" r="7.5" fill="{ac2}" opacity=".9"/><path d="M24 33L21.5 38H26.5Z" fill="{ac}"/><path d="M13 44L24 47L35 44L35 50H13Z" fill="#c9a227" opacity=".0"/>',
     'ghost':'<path d="M8 44q4 6 8 0q4 6 8 0q4 6 8 0q4 6 8 0V30H8Z" fill="#c8a8ff" opacity=".0"/><rect x="9" y="8" width="4" height="4" fill="#00ffd0"/><rect x="35" y="10" width="4" height="4" fill="#ff2bd6"/><rect x="40" y="36" width="3" height="3" fill="#fff"/>',
     'lion':f'<circle cx="24" cy="29" r="21" fill="#c9852a" opacity=".95"/><path d="M12 10l3 -7l5 6l4 -8l4 8l5 -6l3 7Z" fill="{ac}"/>',
     'jelly':f'<path d="M14 49q-3 6 0 10M20 49q2 7 -1 11M28 49q-2 7 1 11M34 49q3 6 0 10" stroke="{c2}" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="8" cy="12" r="3" fill="none" stroke="#fff" stroke-width="1" opacity=".8"/><circle cx="41" cy="8" r="2" fill="none" stroke="#fff" stroke-width="1" opacity=".8"/>',
     'sprout':f'<path d="M24 9V0" stroke="#2e7d32" stroke-width="2.4"/><path d="M24 4C16 6 14 -2 18 -4C22 -4 24 0 24 4Z" fill="#8bd45a"/><path d="M24 4C32 6 34 -2 30 -4C26 -4 24 0 24 4Z" fill="#6bbf3a"/>',
     'gamer':f'<path d="M7 30a17 17 0 0 1 34 0" stroke="#222" stroke-width="3.4" fill="none"/><rect x="3" y="26" width="7" height="12" rx="3" fill="{ac}"/><rect x="38" y="26" width="7" height="12" rx="3" fill="{ac}"/><rect x="15" y="26" width="6" height="2.6" fill="{ac2}" opacity="0"/>',
     'hood':f'<path d="M8 32C6 14 14 5 24 5C34 5 42 14 40 32C34 22 14 22 8 32Z" fill="#5a4ac0"/><path d="M12 28C14 20 34 20 36 28" stroke="#fff" stroke-width="1" fill="none" opacity=".35"/><circle cx="6" cy="14" r="2" fill="{ac}" opacity=".8"/><circle cx="43" cy="22" r="1.6" fill="{ac}" opacity=".8"/>',
     'champ_blue':f'<path d="M12 12Q24 2 36 12L34 16Q24 8 14 16Z" fill="#fff"/><path d="M8 28L6 40M40 28L42 40" stroke="#7ad7ff" stroke-width="3" stroke-linecap="round"/><path d="M12 44H36V48H12Z" fill="#7ab8ff"/><rect x="12" y="45" width="24" height="1.2" fill="#fff"/>',
     'champ_red':f'<path d="M12 12Q24 2 36 12L34 16Q24 8 14 16Z" fill="#d4202a"/><path d="M8 28L6 40M40 28L42 40" stroke="#1b8a3a" stroke-width="3" stroke-linecap="round"/><path d="M12 44H36V48H12Z" fill="#1b8a3a"/><rect x="12" y="45" width="24" height="1.2" fill="#ffd54a"/>',
    }
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -8 60 72">{body}{b}{feet}{acs.get(mc,"")}{eyes}{mouth}</svg>'
def ring_svg(id,t):
    c1,c2=t['ring'];g=t['rg'];tp=t['rtop'];ac,ac2=t['acc'],t['acc2'];o=''
    o+=f'<defs><linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
    n=14;rr=65
    for i in range(n):
        a=i/n*360;x=80+rr*math.sin(math.radians(a));y=80-rr*math.cos(math.radians(a))
        if abs(((a+180)%360)-180)<14: continue
        o+=glyph(g,x,y,8.5 if i%2==0 else 6.5,a,ac if i%2==0 else ac2,c1)
    o+=f'<circle cx="80" cy="80" r="58" fill="none" stroke="url(#r)" stroke-width="12"/><circle cx="80" cy="80" r="52.6" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.2"/><circle cx="80" cy="80" r="63.6" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="1"/>'
    o+=glyph(tp,80,22,12,0,ac,ac2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160">{o}</svg>'
def bg_svg(id,t):
    r=rnd(id);s0,s1,s2=t['sky']
    d=f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s0}"/><stop offset=".55" stop-color="{s1}"/><stop offset="1" stop-color="{s2}"/></linearGradient><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd54a"/><stop offset="1" stop-color="#ff2bd6"/></linearGradient></defs>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 560" preserveAspectRatio="xMidYMid slice">{d}<rect width="400" height="560" fill="url(#sky)"/>{t["scene"](r)}</svg>'
def corner_uri(t):
    ac,ac2=t['acc'],t['acc2']
    base=glyph(t['corner'],12,18,9,0,ac,ac2)
    out=[]
    for tr in ('','translate(24 0) scale(-1 1)','translate(0 24) scale(1 -1)','translate(24 24) scale(-1 -1)'):
        s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g transform="{tr}">{base}</g></svg>'
        out.append("url(\"data:image/svg+xml,"+urllib.parse.quote(s,safe="/:=;,' ")+"\")")
    return out
def css_msg(id,t):
    ac,ac2=t['acc'],t['acc2'];s0,s1,s2=t['sky'];dark=t.get('txt')=='dark'
    tc='#3a1030' if dark else '#ffffff'
    bgc=f'linear-gradient(135deg,{s1},{s0})' if not dark else f'linear-gradient(135deg,#fff,{s0})'
    pat={'drip':f'radial-gradient(circle at 12% 0,{ac} 5px,transparent 6px),radial-gradient(circle at 38% 0,{ac2} 4px,transparent 5px),radial-gradient(circle at 70% 0,{ac} 6px,transparent 7px)',
         'gear':f'repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 1px,transparent 1px 4px)',
         'petal':f'radial-gradient(circle at 92% 30%,{ac} 3px,transparent 4px),radial-gradient(circle at 80% 78%,{ac2} 2px,transparent 3px)',
         'star':f'radial-gradient(circle at 15% 25%,{ac} 1.5px,transparent 2px),radial-gradient(circle at 70% 70%,#fff 1.2px,transparent 2px),radial-gradient(circle at 90% 20%,{ac2} 1.5px,transparent 2px)',
         'spike':f'linear-gradient(135deg,transparent 60%,rgba(255,255,255,.1) 60% 62%,transparent 62%)',
         'candy':f'repeating-linear-gradient(45deg,rgba(255,77,148,.14) 0 6px,transparent 6px 12px)',
         'heart':f'radial-gradient(circle at 90% 25%,{ac} 3px,transparent 4px)',
         'flake':f'radial-gradient(circle at 12% 30%,#fff 1.6px,transparent 2.4px),radial-gradient(circle at 85% 70%,#fff 1.2px,transparent 2px)',
         'leaf':f'repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0 2px,transparent 2px 9px)',
         'pixel':f'repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 4px,transparent 4px 8px)',
         'crown':f'linear-gradient(90deg,transparent,rgba(255,213,74,.18),transparent)',
         'bubble':f'radial-gradient(circle at 12% 70%,rgba(255,255,255,.35) 3px,transparent 4px),radial-gradient(circle at 88% 30%,rgba(255,255,255,.3) 2px,transparent 3px)',
         'flame':f'radial-gradient(ellipse at 50% 120%,rgba(255,255,255,.18),transparent 60%)'}[t['corner']]
    return (f"background:{pat},{bgc};border:2px solid {ac};border-radius:16px 16px 16px 5px;box-shadow:0 0 14px {t['glow']}66,inset 0 0 0 1px rgba(255,255,255,.18);padding:8px 14px;color:{tc}")
def css_bf(id,t):
    ac,ac2=t['acc'],t['acc2'];s0,s1,s2=t['sky'];dark=t.get('txt')=='dark';cu=corner_uri(t)
    tc='#3a1030' if dark else '#ffffff'
    bgc=f'linear-gradient(160deg,{s1},{s0})' if not dark else f'linear-gradient(160deg,#fff,{s0})'
    cs=f"{cu[0]} left 3px top 3px/22px 22px no-repeat,{cu[1]} right 3px top 3px/22px 22px no-repeat,{cu[2]} left 3px bottom 3px/22px 22px no-repeat,{cu[3]} right 3px bottom 3px/22px 22px no-repeat,"
    return (f"border:3px solid {ac};border-radius:14px;background:{cs}{bgc};box-shadow:0 0 0 2px rgba(0,0,0,.35),0 0 0 4px {ac2}55,0 0 16px {t['glow']}66,inset 0 0 18px rgba(0,0,0,.25);padding:14px 30px;min-height:58px;box-sizing:border-box;color:{tc}")
def main():
    meta={}
    for id,t in T.items():
        open(f'{OUT}/{id}_bg.svg','w').write(bg_svg(id,t));open(f'{OUT}/{id}_ring.svg','w').write(ring_svg(id,t));open(f'{OUT}/{id}_char.svg','w').write(mascot(id,t))
        meta[id]=dict(name=t['name'],desc=t['desc'],only=bool(t.get('only')),msg=css_msg(id,t),bf=css_bf(id,t),c1=t['acc'],c2=t['body'][1],tc='#3a1030' if t.get('txt')=='dark' else '#ffffff')
    json.dump(meta,open(R+'/tools/decor_vec.json','w'),ensure_ascii=False,indent=1)
    print('ok',len(T),'sets ->',OUT)
if __name__=='__main__':main()

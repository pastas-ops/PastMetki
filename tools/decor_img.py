#!/usr/bin/env python3
"""Нарезка макетов украшений (PNG-листы 1536x1024) на детали с прозрачным фоном.
Запуск из корня проекта:  python3 tools/decor_img.py [id id ...]   (без аргументов - все сеты из SETSPEC)
Листы лежат в tools/sheets/ (sheet1.png - 15 обычных сетов, sheet2.png - 2 футбольных).
Результат: www/decor/<id>_<bg|ring|char|bar|bf>.webp и tools/decor_meta.json (размеры, дырка кольца).
Потом: python3 tools/decor_inject.py  (вставляет данные и CSS в www/index.html)."""
import sys,os,json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=R+'/www/decor'; os.makedirs(OUT,exist_ok=True)
X0=[8,314,620,927,1232]; Y0=[2,326,656]
Z1={'bg':(0,0,196,150),'ring':(196,0,303,95),'char':(196,95,303,200),'bar':(0,149,198,198),'bf':(0,199,300,316)}
# sheet2: две половины, свои зоны (абсолютные)
Z2={'L':{'bg':(14,16,486,548),'ring':(490,0,760,305),'char':(490,305,760,662),'bar':(14,552,498,672),'bf':(14,676,748,1004)},
    'R':{'bg':(782,16,1256,548),'ring':(1258,0,1528,305),'char':(1258,305,1528,662),'bar':(782,552,1266,672),'bf':(782,676,1524,1004)}}
# id, имя, лист, позиция (строка, столбец) либо 'L'/'R', описание
SETSPEC=[
 ('graf','Граффити',1,(0,0),'Неоновая стена с котом в кепке, цепь и баллончик вместо рамки, стрит-арт'),
 ('city','Киберпанк-город',1,(0,1),'Неоновый город с мостом, кибер-обод, робот-кот в наушниках'),
 ('moon','Лунная сакура',1,(0,2),'Сад сакуры под луной, венок из цветов, лисичка-кицунэ'),
 ('toxic','Лаборатория',1,(0,3),'Токсичная лаборатория, слизь и знаки опасности, зелёный учёный'),
 ('astro','Космонавт',1,(0,4),'Туманность и планеты, обод из звёзд, малыш-космонавт'),
 ('vamp','Вампир',1,(1,0),'Кровавая луна и готический замок, шипы и розы, юный вампир'),
 ('sweet','Сладкий замок',1,(1,1),'Замок из сладостей, глазурь вместо рамки, клубничка-персонаж'),
 ('frost','Ледяной замок',1,(1,2),'Северное сияние и ледяной замок, снежинки и кристаллы, ледяной дракончик'),
 ('lib','Старая библиотека',1,(1,3),'Библиотека при свечах, золотой венок, мудрая сова'),
 ('glitch','Глитч',1,(1,4),'Помехи и силуэт в пикселях, глитч-обод, пиксельное привидение'),
 ('royal','Королевский',1,(2,0),'Золотой зал с мрамором, лавровый венок, лев с короной'),
 ('deep','Глубина',1,(2,1),'Подводные руины и медузы, пузыри и ракушки, медуза-персонаж'),
 ('elf','Волшебный лес',1,(2,2),'Светящийся лес с фонарём и грибами, обод из лозы, лесной дух'),
 ('arcade','Аркада',1,(2,3),'Ретро-аркада в закате, пиксельная рамка, котик-геймер'),
 ('mist','Дух тумана',1,(2,4),'Туман, тории и призрак, дымчатый обод, дух в плаще'),
 ('arg','Аргентина · 10',2,'L','Стадион, голубо-белая лента, золотой кубок, число 10, малыш с кубком'),
 ('por','Португалия · 7',2,'R','Стадион, красно-зелёная лента, кубок, число 7, малыш-герой'),
]
def alpha_cut(a,hole=False):
    """a: RGB uint8 -> RGBA. Чёрный фон снаружи (и дырка кольца) -> прозрачный, у края мягко."""
    lum=a.max(axis=2).astype(float)
    low=lum<26
    lab,n=ndi.label(low)
    edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]); edge.discard(0)
    bgm=np.isin(lab,list(edge))
    hb=None
    if hole:
        for i in range(1,n+1):
            if i in edge: continue
            m=lab==i
            if m.sum()>0.03*lab.size:
                bgm|=m; ys,xs=np.where(m); hb=(int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1)
    # зона вокруг фона: мягкое затухание свечения
    near=ndi.binary_dilation(bgm,iterations=7)
    al=np.ones(lum.shape)
    al[bgm]=0
    soft=np.clip((lum-18)/70,0,1)
    zone=near&~bgm
    al[zone]=np.minimum(1,soft[zone]*1.15)
    al=ndi.gaussian_filter(al,0.6)
    al[bgm&(ndi.binary_erosion(bgm,iterations=1))]=0
    rgba=np.dstack([a,(al*255).astype(np.uint8)])
    return rgba,hb
def tight(rgba,pad=1):
    al=rgba[:,:,3]>10
    al=ndi.binary_opening(al,iterations=1)
    lab,n=ndi.label(ndi.binary_dilation(al,iterations=3))
    if n==0: return rgba,(0,0)
    sz=ndi.sum(al,lab,range(1,n+1)); k=int(np.argmax(sz))+1
    keep=ndi.binary_dilation(lab==k,iterations=4)
    rgba=rgba.copy(); rgba[~keep,3]=0
    ys,xs=np.where((lab==k)&al)
    x0,x1,y0,y1=max(0,xs.min()-pad),min(rgba.shape[1],xs.max()+1+pad),max(0,ys.min()-pad),min(rgba.shape[0],ys.max()+1+pad)
    return rgba[y0:y1,x0:x1],(x0,y0)
def run(ids):
    sh={1:Image.open(R+'/tools/sheets/sheet1.png').convert('RGB'),2:Image.open(R+'/tools/sheets/sheet2.png').convert('RGB')}
    meta=json.load(open(R+'/tools/decor_meta.json')) if os.path.exists(R+'/tools/decor_meta.json') else {}
    for sid,name,s,pos,desc in SETSPEC:
        if ids and sid not in ids: continue
        im=sh[s]; m={'name':name,'desc':desc}
        for part in ['bg','ring','char','bar','bf']:
            if s==1:
                r,c=pos; z=Z1[part]; box=(X0[c]+z[0],Y0[r]+z[1],X0[c]+z[2],Y0[r]+z[3])
            else:
                box=Z2[pos][part]
            a=np.array(im.crop(box))
            rgba,hb=alpha_cut(a,hole=(part=='ring'))
            if part=='ring' and hb:
                # дырку считаем в координатах после обрезки
                rgba2,(ox,oy)=tight(rgba)
                hb=tuple(int(v) for v in (hb[0]-ox,hb[1]-oy,hb[2]-ox,hb[3]-oy)); rgba=rgba2
            else:
                rgba,_=tight(rgba)
            img=Image.fromarray(rgba,'RGBA')
            if part=='bg':
                ins=max(5,round(min(img.size)*.035)); img=img.crop((ins,ins,img.width-ins,img.height-ins))
                if max(img.size)<400: img=img.resize((img.width*2,img.height*2),Image.LANCZOS)
            # слишком большие картинки ужимаем (фон/рамка до 560 px по длинной стороне)
            L=560 if part in('bg','bf') else 420
            if part=='bg': L=600
            if max(img.size)>L:
                k=L/max(img.size); img=img.resize((round(img.width*k),round(img.height*k)),Image.LANCZOS)
                if hb: hb=tuple(round(v*k) for v in hb)
            img.save(f'{OUT}/{sid}_{part}.webp','WEBP',quality=86,method=6)
            m[part]={'w':img.width,'h':img.height}
            if part=='ring': m[part]['hole']=hb
        meta[sid]=m
        print(sid,{p:(m[p]['w'],m[p]['h']) for p in ['bg','ring','char','bar','bf']},m['ring'].get('hole'))
    json.dump(meta,open(R+'/tools/decor_meta.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': run(sys.argv[1:])

/* =====================================================================
   ВСЕ УКРАШЕНИЯ-НАБОРЫ ЛЕЖАТ ЗДЕСЬ. Этот файл можно править в обычном Блокноте.
   Подробная инструкция: файл КАК_ДОБАВИТЬ_УКРАШЕНИЯ.md в корне проекта.

   Один набор = один блок {...} ниже. Чтобы добавить свой:
     1) скопируй любой блок целиком (от { до },) и вставь в конец списка, перед ];
     2) поменяй id (латиницей, без пробелов, не как у других), name и цвета;
     3) положи картинку фона в эту же папку (decor) и впиши её имя в bg;
     4) загрузи проект на GitHub как обычно.

   Что значит каждая строка (смотри на первый набор «chai»):
     id        - короткое имя набора латиницей
     name      - название в магазине
     about     - описание набора (видно в «Сетах»)
     bg        - файл фона из папки decor (svg, png, jpg, webp, gif; можно анимированный)
                 ИЛИ готовый градиент без файла, например 'linear-gradient(160deg,#1a2a6c,#b21f1f)'
     ring      - рамка аватарки: список цветов (круг-градиент) ИЛИ готовая строка CSS-градиента
     spin      - 1: рамка вращается, 0: стоит
     glow      - цвет свечения вокруг рамки (можно убрать строку)
     body      - форма огонька-человечка: cup boat bulb note sticky gear target firefly gem balloon bubble kite moon
                 drop cloud leaf flame cat donut ball ember (ручки рисуются сами)
     c1, c2    - цвета тела огонька: сверху и снизу
     arms      - цвет ручек
     line      - цвет контура / шапки (можно убрать строку)
     charImg   - вместо формы свой рисунок огонька-человечка (файл в decor, 48 на 48). Тогда body не нужен
     msgA,msgB - цвета фона сообщений (градиент от A к B);  msgLine - цвет рамки;  msgText - цвет текста
     bfStyle   - рамка описания: solid (сплошная), double (двойная), dash (пунктир), glow (свечение)
     price     - цены (можно убрать, тогда: фон 8, рамка 7, огонёк 7, сообщения 4, описание 5, набор 25)
   ===================================================================== */
window.MYDECOR=[

  {id:'chai', name:'Чайная',
   about:'Тёплая чайная: пар над чашкой и падающие чайные листья',
   bg:'chai_bg.svg',
   ring:['#ffd9a0','#ff9d3c','#fff1d6','#ffb454','#ffd9a0'], spin:0, glow:'#ffb45466',
   body:'cup', c1:'#fff1d6', c2:'#d9822b', arms:'#c46a14', line:'#a85a14',
   msgA:'#14524f', msgB:'#0b2f2e', msgLine:'#ffb454', msgText:'#fff4e0',
   bfStyle:'solid'},

  {id:'lava', name:'Лава-лампа',
   about:'Лампа с медленными цветными пузырями, которые плывут вверх и вниз',
   bg:'lava_bg.svg',
   ring:['#ff3d81','#ffb347','#ffe66d','#ff3d81'], spin:1, glow:'#ff3d8166',
   body:'drop', c1:'#ffd166', c2:'#ff3d81', arms:'#ff3d81',
   msgA:'#5b1a6e', msgB:'#2a0a4a', msgLine:'#ff7ab0', msgText:'#ffffff',
   bfStyle:'solid'},

  {id:'boat', name:'Бумажный флот',
   about:'Волны из цветной бумаги и кораблики, которые качаются',
   bg:'boat_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#ffffff 0 12deg,#3a86ff 12deg 24deg)', spin:1, glow:'#3a86ff55',
   body:'boat', c1:'#ffffff', c2:'#ff8a3d', arms:'#3a86ff', line:'#e0661a',
   msgA:'#1b4f9c', msgB:'#0d2c5e', msgLine:'#ffffff', msgText:'#ffffff',
   bfStyle:'dash'},

  {id:'lamp', name:'Гирлянда',
   about:'Тёмная стена и гирлянда, лампочки которой мигают',
   bg:'lamp_bg.svg',
   ring:['#ff5252','#ffd740','#69f0ae','#40c4ff','#e040fb','#ff5252'], spin:1, glow:'#ffd74077',
   body:'bulb', c1:'#fff3a8', c2:'#ffb300', arms:'#ffb300',
   msgA:'#1a1f4a', msgB:'#0b0e26', msgLine:'#ffd740', msgText:'#ffffff',
   bfStyle:'glow'},

  {id:'tetrad', name:'Тетрадь',
   about:'Тетрадный лист в клетку, на котором сами рисуются каракули',
   bg:'tetrad_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#3b5bdb 0 14deg,#fffdf2 14deg 22deg)', spin:0,
   body:'note', c1:'#fffdf2', c2:'#dfe6ff', arms:'#3b5bdb', line:'#8aa4d6',
   msgA:'#fffdf2', msgB:'#eef1ff', msgLine:'#3b5bdb', msgText:'#1d2a5a',
   bfStyle:'dash'},

  {id:'sticky', name:'Стикеры',
   about:'Разноцветные стикеры на стене, они покачиваются',
   bg:'sticky_bg.svg',
   ring:'conic-gradient(from var(--fa,0deg),#fff176 0 25%,#f48fb1 0 50%,#80deea 0 75%,#a5d6a7 0)', spin:0,
   body:'sticky', c1:'#fff59d', c2:'#ffd54f', arms:'#f06292',
   msgA:'#fff59d', msgB:'#ffe082', msgLine:'#f9a825', msgText:'#3b2f00',
   bfStyle:'solid'},

  {id:'gear', name:'Шестерёнки',
   about:'Медные шестерёнки, которые медленно крутятся в разные стороны',
   bg:'gear_bg.svg',
   ring:['#f6d28a','#9a6b2f','#ffeab5','#7a4f1f','#f6d28a'], spin:0, glow:'#c98b3a66',
   body:'gear', c1:'#ffe0a3', c2:'#b8702a', arms:'#8a5a2a', line:'#6e4316',
   msgA:'#4a2f18', msgB:'#251509', msgLine:'#d8a05a', msgText:'#fff1dc',
   bfStyle:'double'},

  {id:'opart', name:'Оп-арт',
   about:'Чёрно-белые волны, которые бегут и создают эффект движения',
   bg:'opart_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#111 0 9deg,#fff 9deg 18deg)', spin:1,
   body:'target', c1:'#ffffff', c2:'#ff3d3d', arms:'#ff3d3d', line:'#111111',
   msgA:'#111111', msgB:'#2a2a2a', msgLine:'#ff3d3d', msgText:'#ffffff',
   bfStyle:'double'},

  {id:'firefly', name:'Светлячки',
   about:'Сумерки над лугом: светлячки летают и мигают, трава качается',
   bg:'firefly_bg.svg',
   ring:['#fff59d','#9ccc65','#33691e','#fff59d'], spin:0, glow:'#e6ee9c88',
   body:'firefly', c1:'#9ccc65', c2:'#2e5d1e', arms:'#2e5d1e',
   msgA:'#16331f', msgB:'#0a1a10', msgLine:'#cddc39', msgText:'#f4ffd0',
   bfStyle:'glow'},

  {id:'kalei', name:'Калейдоскоп',
   about:'Узор из цветных стёкол, который вращается и переливается',
   bg:'kalei_bg.svg',
   ring:['#ff4081','#ffab40','#ffff00','#69f0ae','#40c4ff','#7c4dff','#ff4081'], spin:1, glow:'#b388ff66',
   body:'gem', c1:'#ff80ab', c2:'#7c4dff', arms:'#7c4dff',
   msgA:'#3a1a7a', msgB:'#1a0a3e', msgLine:'#ff80ab', msgText:'#ffffff',
   bfStyle:'solid'},

  {id:'balloon', name:'Воздушные шары',
   about:'Разноцветные шары поднимаются в небо и покачиваются',
   bg:'balloon_bg.svg',
   ring:'conic-gradient(from var(--fa,0deg),#ff5252 0 25%,#ffd740 0 50%,#40c4ff 0 75%,#69f0ae 0)', spin:1,
   body:'balloon', c1:'#ff8a80', c2:'#e53935', arms:'#e53935',
   msgA:'#4aa3ff', msgB:'#2672d6', msgLine:'#ffffff', msgText:'#ffffff',
   bfStyle:'solid'},

  {id:'bubble', name:'Мыльные пузыри',
   about:'Переливающиеся мыльные пузыри плывут вверх',
   bg:'bubble_bg.svg',
   ring:['#ff9ff3','#a0e7ff','#c8ffb0','#fff3a0','#ff9ff3'], spin:1, glow:'#a0e7ff88',
   body:'bubble', c1:'#e0f7ff', c2:'#c9a7ff', arms:'#8fb8ff',
   msgA:'#2a3f8f', msgB:'#1a2160', msgLine:'#a0e7ff', msgText:'#ffffff',
   bfStyle:'glow'},

  {id:'rain', name:'Дождь за окном',
   about:'Окно вечером: капли стекают по стеклу, вдали мерцают огни',
   bg:'rain_bg.svg',
   ring:['#e3f2fd','#7aa2d6','#3b5f94','#e3f2fd'], spin:0, glow:'#7aa2d655',
   body:'cloud', c1:'#cfd8e3', c2:'#6d84a3', arms:'#6d84a3',
   msgA:'#2b3a52', msgB:'#151d2c', msgLine:'#8fb3e8', msgText:'#ffffff',
   bfStyle:'solid'},

  {id:'kite', name:'Воздушные змеи',
   about:'Яркие змеи парят в небе и качают хвостами',
   bg:'kite_bg.svg',
   ring:'conic-gradient(from var(--fa,0deg),#ff7043 0 50%,#4fc3f7 0)', spin:1,
   body:'kite', c1:'#ff8a65', c2:'#ffcc80', arms:'#ef6c00', line:'#e65100',
   msgA:'#2a86c9', msgB:'#175a99', msgLine:'#ffcc80', msgText:'#ffffff',
   bfStyle:'dash'},

  {id:'mobile', name:'Мобиль',
   about:'Ночная колыбельная: над кроваткой качаются луна, звезда и облачко',
   bg:'mobile_bg.svg',
   ring:['#ffe29a','#5c6bc0','#1a237e','#ffe29a'], spin:0, glow:'#ffe29a55',
   body:'moon', c1:'#fff3c4', c2:'#ffd37a', arms:'#ffd37a', line:'#3f51b5',
   msgA:'#1a237e', msgB:'#0d1245', msgLine:'#ffe29a', msgText:'#ffffff',
   bfStyle:'glow'},


  /* ===== 1.1.6: новые наборы ===== */
  {id:'strawberry', name:'Клубничка',
   about:'Красный фон, с которого падают клубнички, ягодная рамка и весёлый огонёк-клубничка',
   bg:'strawberry_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#e8202a 0 20deg,#a8121c 20deg 28deg,#43b02a 28deg 36deg)', spin:0, glow:'#e8202a66',
   charImg:'strawberry_ch.svg', c1:'#ff5a5f', c2:'#d1202b',
   msgA:'#ffffff', msgB:'#fff1f1', msgLine:'#c4202c', msgText:'#7a0f16', msgImg:['strawberry_c1.svg','strawberry_c2.svg'],
   bfA:'#f95b5b', bfB:'#e8454d', bfLine:'#a8121c', bfText:'#ffffff', bfImg:['strawberry_c1.svg','strawberry_c2.svg'], bfStyle:'solid'},

  {id:'rose', name:'Розы',
   about:'Пыльно-розовый фон с розами и лепестками, которые падают, и огонёк-цветочек',
   bg:'rose_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#c0121b 0 18deg,#7d0a12 18deg 30deg,#4cb82a 30deg 36deg)', spin:0, glow:'#c0121b66',
   charImg:'rose_ch.svg', c1:'#e9a8be', c2:'#b8708c',
   msgA:'#cf8c90', msgB:'#b86f72', msgLine:'#8c1d27', msgText:'#fff5f5', msgImg:['rose_c1.svg','rose_c2.svg'],
   bfA:'#c98084', bfB:'#b36669', bfLine:'#8c1d27', bfText:'#fff5f5', bfImg:['rose_c1.svg','rose_c2.svg'], bfStyle:'solid'},

  {id:'paws', name:'Лапки',
   about:'Тёплый оранжевый фон, по которому плывут отпечатки лапок, и рыжий котик-огонёк',
   bg:'paws_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#ff9a1f 0 22deg,#ffd9a0 22deg 29deg,#f2a1be 29deg 36deg)', spin:0, glow:'#ff9a1f66',
   charImg:'paws_ch.svg', c1:'#ffffff', c2:'#ff9a1f',
   msgA:'#ffffff', msgB:'#fff7ea', msgLine:'#ff9a1f', msgText:'#2b1d08', msgImg:['paws_c1.svg','paws_c2.svg'],
   bfA:'#ffffff', bfB:'#fff7ea', bfLine:'#ff9a1f', bfText:'#2b1d08', bfImg:['paws_c1.svg','paws_c2.svg'], bfStyle:'solid'},

  /* новогодние: бесплатно до 15 января (free:'ГГГГ-ММ-ДД' - последний день), потом исчезают из магазина; у кого забрал, остаются */
  {id:'snow', name:'Снеговики', free:'2027-01-15',
   about:'Новогодняя ночь: снегопад, луна, снеговики на сугробах и огонёк-снеговичок',
   bg:'snow_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#ffffff 0 24deg,#e53935 24deg 36deg)', spin:0, glow:'#9bc4ff77',
   charImg:'snow_ch.svg', c1:'#ffffff', c2:'#cfd8e8',
   msgA:'#2c4a86', msgB:'#16264d', msgLine:'#ffffff', msgText:'#ffffff', msgImg:['snow_c1.svg','snow_c2.svg'], bfStyle:'dash', bfImg:['snow_c1.svg','snow_c2.svg']},

  {id:'ornament', name:'Мишура и шарики', free:'2027-01-15',
   about:'Ёлочные шарики качаются на нитках, мигает гирлянда, переливается мишура; огонёк-шарик меняет цвет',
   bg:'ornament_bg.svg',
   ring:['#e53935','#ffd740','#43a047','#1e88e5','#e53935'], spin:1, glow:'#ffd74088',
   charImg:'ornament_ch.svg', c1:'#ffd740', c2:'#d4a52b',
   msgA:'#256b48', msgB:'#1b3a2c', msgLine:'#ffd740', msgText:'#fff8e1', msgImg:['ornament_c1.svg','ornament_c2.svg'], bfStyle:'glow', bfImg:['ornament_c1.svg','ornament_c2.svg']},

  {id:'ginger', name:'Пряничный домик', free:'2027-01-15',
   about:'Пряничный домик с горящими окнами, дымок из трубы, снег и огонёк-пряничный человечек',
   bg:'ginger_bg.svg',
   ring:'repeating-conic-gradient(from var(--fa,0deg),#d32f2f 0 18deg,#ffffff 18deg 36deg)', spin:0, glow:'#ffb47455',
   charImg:'ginger_ch.svg', c1:'#e0a463', c2:'#c98a4b',
   msgA:'#8a5a2a', msgB:'#5a3216', msgLine:'#fff3dc', msgText:'#fff3dc', msgImg:['ginger_c1.svg','ginger_c2.svg'], bfStyle:'dash', bfImg:['ginger_c1.svg','ginger_c2.svg']},

];

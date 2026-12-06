# -*- coding: utf-8 -*-
# Рисует анимированные фоны для наборов украшений в www/decor/<id>_bg.svg
# Запуск (нужен только Python): python3 tools/decor_bg.py
# Это просто пример, как можно сделать фон кодом. Свои фоны можно рисовать в любой программе (см. КАК_ДОБАВИТЬ_УКРАШЕНИЯ.md)
import math, random, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www', 'decor')
SPL = 'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'

def svg(defs, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 560" preserveAspectRatio="xMidYMid slice">'
            '<defs>%s</defs>%s</svg>' % (defs, body))

def lin(i, a, b, x2=0, y2=1):
    return '<linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (i, x2, y2, a, b)

def rad(i, c, op1=1, op2=0, cx='.5', cy='.5', r='.5'):
    return '<radialGradient id="%s" cx="%s" cy="%s" r="%s"><stop offset="0" stop-color="%s" stop-opacity="%s"/><stop offset="1" stop-color="%s" stop-opacity="%s"/></radialGradient>' % (i, cx, cy, r, c, op1, c, op2)

def tr(kind, values, dur, begin=0, spline=True, extra=''):
    """animateTransform: kind translate|rotate|scale, values через ;"""
    sp = SPL if spline and values.count(';') == 2 else ''
    return '<animateTransform attributeName="transform" type="%s" values="%s" dur="%ss" begin="-%ss" repeatCount="indefinite" %s %s/>' % (kind, values, dur, begin, sp, extra)

def an(attr, values, dur, begin=0):
    return '<animate attributeName="%s" values="%s" dur="%ss" begin="-%ss" repeatCount="indefinite"/>' % (attr, values, dur, begin)

def wave(y, amp, wl, x0=-300, x1=700):
    n = int((x1 - x0) / (wl / 2)) + 2
    d = 'M%d %d q%s %s %s 0' % (x0, y, wl / 4, -amp, wl / 2)
    d += ' t%s 0' % (wl / 2) * (n - 1)
    return d

def bez(p0, p1, p2, t):
    x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
    y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
    return x, y

def star_path(cx, cy, R, r, n=5):
    pts = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n
        rr = R if i % 2 == 0 else r
        pts.append('%.1f %.1f' % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M' + 'L'.join(pts) + 'z'

def gear_path(cx, cy, R, n, depth=.17):
    pts = []
    k = n * 4
    for i in range(k):
        a = i * 2 * math.pi / k
        r = R if (i // 2) % 2 == 0 else R * (1 - depth)
        pts.append('%.1f %.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return 'M' + 'L'.join(pts) + 'z'

SCENES = {}
def scene(f):
    SCENES[f.__name__] = f
    return f

@scene
def chai():
    r = random.Random(1)
    defs = lin('b', '#0f3d3b', '#06201f') + rad('g', '#ffb454', .55, 0, '.5', '1', '.9') + lin('cup', '#fff4dc', '#e0a468') + lin('tea', '#c9722a', '#7a3a10')
    o = '<rect width="400" height="560" fill="url(#b)"/><rect width="400" height="560" fill="url(#g)"/>'
    # стол и чашка внизу
    o += '<rect y="490" width="400" height="70" fill="#24150d"/><rect y="490" width="400" height="3" fill="#ffb454" opacity=".25"/>'
    o += '<ellipse cx="200" cy="492" rx="105" ry="13" fill="#f3e2c2"/><ellipse cx="200" cy="489" rx="86" ry="9" fill="#fff4dc"/>'
    o += '<path d="M135 410h130v28a65 56 0 0 1-130 0z" fill="url(#cup)"/><path d="M265 424h12a20 20 0 0 1 0 40h-18" fill="none" stroke="#e8c28f" stroke-width="9" stroke-linecap="round"/>'
    o += '<ellipse cx="200" cy="410" rx="65" ry="12" fill="#fff4dc"/><ellipse cx="200" cy="411" rx="57" ry="9" fill="url(#tea)"/>'
    # пар: волнистые полосы поднимаются и тают
    for i, x in enumerate([170, 200, 232, 186, 216]):
        wob = r.choice([-14, 14])
        o += ('<g opacity="0"><path d="M%d 400q-22 -34 0 -68t0 -68t0 -68" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".16"/>'
              '%s%s</g>') % (x, tr('translate', '0 0;%d -150;0 0' % wob, 9 + i, i * 1.7, False).replace('0 0;%d -150;0 0' % wob, '0 0;%d -120;%d -260' % (wob, -wob)), an('opacity', '0;1;0', 9 + i, i * 1.7))
    # падающие чайные листья
    cols = ['#8fbf5a', '#c9a05b', '#6fa04a', '#d8b36a']
    for i in range(9):
        x = r.randint(10, 390); s = r.uniform(.8, 1.5); d = r.randint(15, 24)
        o += ('<g><g>%s<g transform="translate(%d 0) scale(%.2f)"><g>%s<path d="M0 0c6-9 15-9 20 0-6 9-14 9-20 0z" fill="%s"/><path d="M1 0h17" stroke="#fff" opacity=".35" stroke-width=".8"/></g></g></g></g>') % (
            tr('translate', '0 -40;%d 620' % r.randint(-60, 60), d, r.uniform(0, d), False, 'calcMode="linear"').replace('values="0 -40;', 'values="0 -40;'),
            x, s, tr('rotate', '-50;50;-50', r.randint(4, 8), r.uniform(0, 5)), r.choice(cols))
    return svg(defs, o)

@scene
def lava():
    r = random.Random(2)
    defs = lin('b', '#321058', '#12042a') + rad('h', '#ff7a2a', .6, 0, '.5', '1.05', '.8')
    for i, (a, b) in enumerate([('#ffb347', '#ff3d81'), ('#ffe66d', '#ff7a2a'), ('#ff8bd0', '#c2185b'), ('#ffd166', '#ff5252')]):
        defs += '<radialGradient id="p%d" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>' % (i, a, b)
    o = '<rect width="400" height="560" fill="url(#b)"/><rect width="400" height="560" fill="url(#h)"/>'
    o += '<rect x="26" y="0" width="16" height="560" rx="8" fill="#fff" opacity=".07"/><rect x="358" y="0" width="8" height="560" rx="4" fill="#fff" opacity=".05"/>'
    blobs = [(70, 470, 70), (210, 520, 90), (340, 450, 64), (130, 330, 46), (300, 280, 56), (80, 190, 52), (230, 150, 70), (350, 60, 44), (150, 40, 38), (40, 330, 30), (260, 400, 34), (190, 260, 28)]
    for i, (x, y, rr) in enumerate(blobs):
        dx = r.randint(-35, 35); dy = r.randint(-170, -70); d = r.randint(9, 16)
        o += ('<g transform="translate(%d %d)"><g>%s<circle r="%d" fill="url(#p%d)" opacity=".93">%s</circle></g></g>') % (
            x, y, tr('translate', '0 0;%d %d;0 0' % (dx, dy), d, r.uniform(0, d)), rr, i % 4, an('r', '%d;%d;%d' % (rr, rr * 1.18, rr), d * .7, r.uniform(0, 5)))
    return svg(defs, o)

@scene
def boat():
    defs = lin('s', '#223a6b', '#7aa6e0') + lin('m', '#fff7e0', '#ffe2a8')
    o = '<rect width="400" height="560" fill="url(#s)"/>'
    o += '<circle cx="300" cy="105" r="52" fill="url(#m)"/><circle cx="318" cy="92" r="46" fill="#fff7e0" opacity=".35"/>'
    r = random.Random(3)
    for i in range(14):
        x = r.randint(10, 390); y = r.randint(10, 250)
        o += '<path d="%s" fill="#fff7e0" opacity=".8">%s</path>' % (star_path(x, y, 4.5, 2, 4), an('opacity', '.9;.25;.9', r.uniform(2, 4), r.uniform(0, 3)))
    layers = [(330, 14, 180, '#2c4a8a', 15, 1), (368, 17, 150, '#2f67b5', 11, -1), (408, 20, 130, '#3f86cf', 9, 1), (450, 22, 110, '#5aa6e0', 7, -1), (498, 18, 100, '#86c4f0', 6, 1)]
    boats = {1: (95, 354, 1.0), 2: (290, 392, .9), 3: (180, 438, 1.15)}
    for i, (y, amp, wl, col, d, dr) in enumerate(layers):
        o += '<g><path d="%s V600 H-300z" fill="%s">%s</path><path d="%s" fill="none" stroke="#fff" stroke-width="2" opacity=".25">%s</path></g>' % (
            wave(y, amp, wl), col, '', wave(y, amp, wl), '')
        # анимация сдвигом всего слоя
        o = o.replace('<g><path d="%s V600 H-300z"' % wave(y, amp, wl), '<g>%s<path d="%s V600 H-300z"' % (tr('translate', '0 0;%d 0' % (-wl * dr), d, 0, False, 'calcMode="linear"'), wave(y, amp, wl)))
        if i in boats:
            bx, by, sc = boats[i]
            o += ('<g transform="translate(%d %d) scale(%.2f)"><g>%s<g>%s<path d="M-26 0h52l-9 15h-34z" fill="#ff8a3d"/><path d="M0 -48L24 -5H0z" fill="#fff"/><path d="M-3 -40L-24 -5H-3z" fill="#ffe9bf"/></g></g></g>') % (
                bx, by, sc, tr('translate', '0 0;0 -6;0 0', 5 + i, i), tr('rotate', '-5;5;-5', 6 + i, i * 2, True, 'additive="replace"'))
    return svg(defs, o)

@scene
def lamp():
    r = random.Random(4)
    defs = lin('w', '#0f1334', '#1d2352') + rad('gl', '#ffd35a', .9, 0) + '<pattern id="pt" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="13" cy="13" r="1.3" fill="#fff" opacity=".07"/></pattern>'
    o = '<rect width="400" height="560" fill="url(#w)"/><rect width="400" height="560" fill="url(#pt)"/>'
    cols = ['#ff5252', '#ffd740', '#69f0ae', '#40c4ff', '#e040fb', '#ff9a3c']
    swags = [((-20, 30), (200, 140), (420, 30), 3), ((-20, 200), (200, 310), (420, 200), 5), ((-20, 370), (200, 480), (420, 370), 7)]
    for si, (p0, p1, p2, ph) in enumerate(swags):
        sw = '<path d="M%d %d Q%d %d %d %d" fill="none" stroke="#06081c" stroke-width="2.4"/>' % (p0 + p1 + p2)
        n = 9
        for k in range(1, n):
            x, y = bez(p0, p1, p2, k / n)
            c = cols[(k + si) % 6]
            b = r.uniform(0, 3)
            sw += ('<g transform="translate(%.1f %.1f)"><circle cy="14" r="26" fill="url(#gl)" opacity=".5">%s</circle><rect x="-3.5" y="0" width="7" height="7" fill="#1a1a2a"/>'
                   '<ellipse cy="15" rx="7.5" ry="10" fill="%s">%s</ellipse><ellipse cx="-2.5" cy="11" rx="2" ry="3" fill="#fff" opacity=".6"/></g>') % (
                x, y, an('opacity', '.9;.2;.9', 2.4 + (k % 3) * .6, b), c, an('opacity', '1;.55;1', 2.4 + (k % 3) * .6, b))
        o += '<g>%s%s</g>' % (tr('rotate', '-1.2 200 0;1.2 200 0;-1.2 200 0', 8 + si, si * 2), sw)
    return svg(defs, o)

@scene
def tetrad():
    defs = lin('b', '#16254c', '#0f1a38') + '<pattern id="gr" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="#fff" stroke-width="1" opacity=".09"/></pattern>'
    o = '<rect width="400" height="560" fill="url(#b)"/><rect width="400" height="560" fill="url(#gr)"/>'
    o += '<path d="M40 0V560M47 0V560" stroke="#ff6b6b" stroke-width="1.4" opacity=".4"/>'
    for y in range(40, 560, 70):
        o += '<circle cx="14" cy="%d" r="6" fill="#0a1226" stroke="#fff" stroke-opacity=".15"/>' % y
    # каракули: каждая сама рисуется, держится и стирается
    dd = {
        'star': (star_path(0, 0, 30, 13), '#ffd54a', (330, 95)),
        'spiral': ('M0 0c4-6 12-4 12 3s-10 12-18 6-6-20 6-24 28 4 28 20-14 30-30 24', '#5ce1e6', (95, 150)),
        'heart': ('M0 14C-30 -6 -14 -28 0 -12 14 -28 30 -6 0 14z', '#ff8fb1', (320, 300)),
        'arrow': ('M-40 10C-20 -20 20 -20 40 10M40 10l-14 -2M40 10l-4 -14', '#8dff8d', (95, 300)),
        'bolt': ('M6 -34L-14 4H2L-6 34 18 -8H2z', '#ffd54a', (335, 455)),
        'house': ('M-26 22V-4L0 -26 26 -4V22zM-7 22V6H7V22', '#fff', (90, 455)),
        'sun': ('M-14 0a14 14 0 1 0 28 0a14 14 0 1 0 -28 0M0 -24V-34M0 24V34M-24 0H-34M24 0H34M17 -17L24 -24M17 17L24 24M-17 17L-24 24M-17 -17L-24 -24', '#ff9a3c', (205, 55)),
        'wavy': ('M-60 0q15 -22 30 0t30 0t30 0t30 0', '#5ce1e6', (205, 520)),
    }
    for i, (k, (d, c, (x, y))) in enumerate(dd.items()):
        o += ('<g transform="translate(%d %d) scale(1.7)"><path d="%s" pathLength="1" fill="none" stroke="%s" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 1">'
              '<animate attributeName="stroke-dashoffset" values="1;0;0;-1" keyTimes="0;.35;.8;1" dur="10s" begin="-%ss" repeatCount="indefinite"/></path></g>') % (x, y, d, c, i * 1.25)
    return svg(defs, o)

@scene
def sticky():
    r = random.Random(5)
    defs = lin('b', '#14383f', '#0a2227')
    o = '<rect width="400" height="560" fill="url(#b)"/>'
    cols = ['#fff59d', '#f8bbd0', '#b3e5fc', '#c5e1a5', '#ffcc80', '#d1c4e9']
    pos = [(60, 70, 92, -8), (190, 40, 80, 5), (320, 90, 96, 9), (50, 230, 80, 6), (350, 250, 84, -6), (60, 400, 96, -5), (190, 500, 84, 7), (335, 420, 92, 4), (330, 530, 70, -9), (40, 520, 70, 8), (120, 160, 70, 12), (270, 190, 66, -11)]
    for i, (x, y, s, rot) in enumerate(pos):
        c = cols[i % 6]
        lines = ''.join('<rect x="%d" y="%d" width="%d" height="4" rx="2" fill="#000" opacity=".17"/>' % (-s / 2 + 10, -s / 2 + 22 + j * 12, r.randint(int(s * .35), int(s * .8))) for j in range(4))
        o += ('<g transform="translate(%d %d) rotate(%d)"><g>%s<g>%s<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s"/>%s'
              '<path d="M%.1f %.1fl18 0 -18 -18z" fill="#000" opacity=".13"/><rect x="-14" y="%.1f" width="28" height="10" fill="#fff" opacity=".5"/></g></g></g>') % (
            x, y, rot, tr('rotate', '-3;3;-3', 5 + i % 4, i * .8), tr('translate', '0 0;0 -5;0 0', 6 + i % 3, i * .5), -s / 2, -s / 2, s, s, c, lines, s / 2, s / 2, -s / 2 - 4)
    return svg(defs, o)

@scene
def gear():
    defs = lin('b', '#2c1d12', '#110905') + lin('m', '#f0be78', '#8a5a2a') + lin('m2', '#d9a863', '#6e4316')
    o = '<rect width="400" height="560" fill="url(#b)"/>'
    gs = [(70, 90, 64, 16, 1), (157, 140, 44, 11, -1), (139, 244, 70, 18, 1), (232, 278, 36, 9, -1), (255, 364, 60, 15, 1), (168, 396, 40, 10, -1), (356, 382, 50, 13, -1), (383, 309, 34, 9, 1), (330, 70, 52, 13, 1), (60, 410, 56, 14, -1), (270, 500, 46, 12, -1), (150, 520, 52, 13, 1)]
    for i, (x, y, R, n, d) in enumerate(gs):
        dur = n * 1.8
        o += ('<g opacity=".9"><g>%s<path d="%s" fill="url(#m%s)" stroke="#3b2210" stroke-width="2"/><circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="#3b2210" stroke-opacity=".5" stroke-width="2"/>'
              '<circle cx="%d" cy="%d" r="%.1f" fill="#3b2210" opacity=".75"/>%s</g></g>') % (
            tr('rotate', '0 %d %d;%d %d %d' % (x, y, 360 * d, x, y), dur, 0, False, 'calcMode="linear"'), gear_path(x, y, R, n), '' if i % 2 else '2', x, y, R * .62, x, y, R * .2,
            ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#3b2210" opacity=".6"/>' % (x + R * .42 * math.cos(a * math.pi / 3), y + R * .42 * math.sin(a * math.pi / 3), R * .09) for a in range(6)))
    return svg(defs, o)

@scene
def opart():
    defs = rad('v', '#000', 0, .75, '.5', '.5', '.75')
    o = '<rect width="400" height="560" fill="#0b0b0e"/>'
    n = 27
    for i in range(n):
        y = 10 + i * 21
        amp = 8 + 26 * math.sin(math.pi * i / (n - 1))
        col = '#ff3d3d' if i % 5 == 2 else '#ffffff'
        dr = -1 if i % 2 else 1
        o += '<g>%s<path d="%s" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round" opacity="%s"/></g>' % (
            tr('translate', '0 0;%d 0' % (-110 * dr), 5.5, 0, False, 'calcMode="linear"'), wave(y, amp, 110), col, '.4' if col == '#ff3d3d' else '.2')
    o += '<rect width="400" height="560" fill="url(#v)"/>'
    return svg(defs, o)

@scene
def firefly():
    r = random.Random(9)
    defs = lin('s', '#08202b', '#1a3d2c') + rad('f', '#f6ff8a', 1, 0)
    o = '<rect width="400" height="560" fill="url(#s)"/>'
    for i in range(30):
        o += '<circle cx="%d" cy="%d" r="%.1f" fill="#fff" opacity=".6">%s</circle>' % (r.randint(5, 395), r.randint(5, 260), r.uniform(.6, 1.4), an('opacity', '.7;.15;.7', r.uniform(2, 5), r.uniform(0, 4)))
    o += '<path d="M-10 470Q90 420 200 455T420 440V560H-10z" fill="#0d2418"/><path d="M-10 510Q110 470 230 500T420 490V560H-10z" fill="#07160e"/>'
    for i in range(34):
        x = r.randint(-5, 405); h = r.randint(40, 95); lean = r.randint(-14, 14)
        o += '<g>%s<path d="M%d 565q3 -%d %d -%d" fill="none" stroke="#06130b" stroke-width="3.4" stroke-linecap="round"/></g>' % (
            tr('rotate', '-4 %d 565;4 %d 565;-4 %d 565' % (x, x, x), r.uniform(3, 6), r.uniform(0, 5)), x, h // 2, lean, h)
    for i in range(20):
        x = r.randint(20, 380); y = r.randint(250, 500); d = r.randint(14, 26); s = r.uniform(1.2, 2.0)
        dx = r.randint(40, 90) * r.choice([-1, 1]); dy = r.randint(30, 80)
        path = 'M0 0C%d %d %d %d %d 0S%d %d 0 0' % (dx // 3, -dy, dx * 2 // 3, -dy, dx, dx // 2, dy)
        o += ('<g transform="translate(%d %d) scale(%.2f)"><g><animateMotion dur="%ss" begin="-%.1fs" repeatCount="indefinite" path="%s"/>'
              '<circle r="12" fill="url(#f)">%s</circle><circle r="2.3" fill="#f9ffb0">%s</circle></g></g>') % (
            x, y, s, d, r.uniform(0, d), path, an('opacity', '.3;1;.3', r.uniform(2, 4), r.uniform(0, 3)), an('opacity', '.6;1;.6', r.uniform(2, 4), r.uniform(0, 3)))
    return svg(defs, o)

@scene
def kalei():
    defs = rad('bg', '#3a1a7a', 1, 1, '.5', '.5', '.8').replace('stop-opacity="1"/></radialGradient>', 'stop-opacity="1"/></radialGradient>')
    defs = '<radialGradient id="bg" cx=".5" cy=".5" r=".8"><stop offset="0" stop-color="#3a1a7a"/><stop offset="1" stop-color="#0f0626"/></radialGradient>' + lin('k1', '#ff4081', '#7c4dff') + lin('k2', '#40c4ff', '#69f0ae')
    w = ('<path d="M0 0L380 -105L380 105z" fill="url(#k1)" opacity=".55"/><path d="M0 0L240 -40L240 40z" fill="url(#k2)" opacity=".55"/>'
         '<circle cx="120" cy="0" r="28" fill="#ffd54a" opacity=".85">%s</circle><circle cx="190" cy="-26" r="15" fill="#40c4ff" opacity=".9"/><circle cx="260" cy="12" r="20" fill="#ff80ab" opacity=".85"/>'
         '<path d="M50 -14L105 0 50 14z" fill="#69f0ae" opacity=".9"/><path d="M290 -40L340 -20 290 0z" fill="#ffd54a" opacity=".8"/><path d="M170 20L215 34 170 48z" fill="#e040fb" opacity=".85"/>') % an('r', '28;36;28', 5)
    defs += '<g id="w">%s</g>' % w
    o = '<rect width="400" height="560" fill="url(#bg)"/><g transform="translate(200 280)"><g>%s' % tr('rotate', '0;360', 90, 0, False, 'calcMode="linear"')
    for k in range(6):
        o += '<use href="#w" transform="rotate(%d)"/><use href="#w" transform="rotate(%d) scale(1 -1)"/>' % (k * 60, k * 60)
    o += '</g><g>%s<circle r="42" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-dasharray="3 9"/></g><circle r="14" fill="#fff" opacity=".85">%s</circle></g>' % (tr('rotate', '360;0', 40, 0, False, 'calcMode="linear"'), an('opacity', '.85;.45;.85', 4))
    return svg(defs, o)

@scene
def balloon():
    r = random.Random(11)
    defs = lin('s', '#27479a', '#9fd0ff')
    cols = ['#ff6b6b', '#ffd93d', '#6bcb77', '#4d96ff', '#ff8fd0', '#b388ff']
    for i, c in enumerate(cols):
        defs += '<radialGradient id="b%d" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".35" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>' % (i, c, c)
    o = '<rect width="400" height="560" fill="url(#s)"/>'
    for i in range(5):
        y = r.randint(40, 500); s = r.uniform(.8, 1.6)
        o += '<g transform="translate(0 %d) scale(%.2f)"><g>%s<ellipse cx="80" cy="0" rx="46" ry="12" fill="#fff" opacity=".22"/><ellipse cx="110" cy="-8" rx="30" ry="12" fill="#fff" opacity=".22"/></g></g>' % (y, s, tr('translate', '-120 0;520 0', r.randint(50, 90), r.uniform(0, 50), False, 'calcMode="linear"'))
    for i in range(14):
        x = r.randint(20, 380); s = r.uniform(.7, 1.5); d = r.randint(16, 32); c = i % 6
        o += ('<g><g>%s<g transform="translate(%d 0) scale(%.2f)"><g>%s<path d="M0 22q-8 22 0 44t0 44" fill="none" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
              '<path d="M-4 22L0 17 4 22z" fill="#00000033"/><ellipse rx="19" ry="23" fill="url(#b%d)"/></g></g></g></g>') % (
            tr('translate', '0 640;%d -140' % r.randint(-50, 50), d, r.uniform(0, d), False, 'calcMode="linear"'), x, s, tr('rotate', '-7 0 24;7 0 24;-7 0 24', r.uniform(3, 5), r.uniform(0, 4)), c)
    return svg(defs, o)

@scene
def bubble():
    r = random.Random(13)
    defs = lin('b', '#181548', '#2d2468') + lin('st', '#ff9ff3', '#a0e7ff') + '<radialGradient id="bb" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#a0e7ff" stop-opacity="0"/><stop offset=".85" stop-color="#c8b6ff" stop-opacity=".22"/><stop offset="1" stop-color="#ff9ff3" stop-opacity=".6"/></radialGradient>'
    o = '<rect width="400" height="560" fill="url(#b)"/>'
    for i in range(18):
        x = r.randint(10, 390); rr = r.choice([12, 16, 22, 30, 38, 52]); d = r.randint(16, 34)
        o += ('<g><g>%s<g transform="translate(%d 0)"><g>%s<circle r="%d" fill="url(#bb)" stroke="url(#st)" stroke-width="2" stroke-opacity=".8"/>'
              '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(-38 %.1f %.1f)" fill="#fff" opacity=".8"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" opacity=".5"/></g></g></g></g>') % (
            tr('translate', '0 620;%d -120' % r.randint(-60, 60), d, r.uniform(0, d), False, 'calcMode="linear"'), x,
            tr('scale', '1 1;1.06 .95;1 1', r.uniform(2.5, 4.5), r.uniform(0, 3)), rr,
            -rr * .42, -rr * .5, rr * .26, rr * .14, -rr * .42, -rr * .5, rr * .42, rr * .45, max(1.2, rr * .07))
    return svg(defs, o)

@scene
def rain():
    r = random.Random(17)
    defs = lin('b', '#18213a', '#0a0f1e')
    cols = ['#ffb454', '#ff7a59', '#7ad7ff', '#fff1a8', '#ff9ed2']
    for i, c in enumerate(cols):
        defs += rad('k%d' % i, c, .55, 0)
    o = '<rect width="400" height="560" fill="url(#b)"/>'
    for i in range(16):
        x = r.randint(0, 400); y = r.randint(80, 520); rr = r.randint(16, 46)
        o += '<circle cx="%d" cy="%d" r="%d" fill="url(#k%d)">%s%s</circle>' % (x, y, rr, i % 5, an('opacity', '.9;.35;.9', r.uniform(3, 6), r.uniform(0, 5)), an('r', '%d;%d;%d' % (rr, rr * 1.2, rr), r.uniform(4, 8), r.uniform(0, 5)))
    # капли на стекле
    for i in range(24):
        x = r.randint(14, 386); y = r.randint(10, 300); d = r.randint(9, 15); s = r.uniform(.8, 1.7); run = r.randint(90, 230)
        o += ('<g transform="translate(%d %d) scale(%.2f)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 %d;0 %d;0 %d" keyTimes="0;.25;.45;.65;1" dur="%ss" begin="-%.1fs" repeatCount="indefinite"/>'
              '<animate attributeName="opacity" values="0;1;1;1;0" keyTimes="0;.08;.6;.9;1" dur="%ss" begin="-%.1fs" repeatCount="indefinite"/>'
              '<line y1="-8" y2="-40" stroke="#cfe6ff" stroke-opacity=".18" stroke-width="3" stroke-linecap="round"/>'
              '<path d="M0 -8C6 0 7 7 0 9 -7 7 -6 0 0 -8z" fill="#cfe6ff" fill-opacity=".35" stroke="#fff" stroke-opacity=".55" stroke-width=".8"/><circle cx="-2" cy="1" r="1.6" fill="#fff" opacity=".85"/></g></g>') % (
            x, y, s, run // 4, run // 2, run, d, r.uniform(0, d), d, r.uniform(0, d))
    # рама окна
    o += '<path d="M0 0H400V560H0z M16 16V544H384V16z" fill="#05080f" fill-rule="evenodd" opacity=".95"/><rect x="190" y="16" width="20" height="528" fill="#05080f" opacity=".7"/><rect x="16" y="300" width="368" height="16" fill="#05080f" opacity=".7"/>'
    return svg(defs, o)

@scene
def kite():
    r = random.Random(19)
    defs = lin('s', '#1f6fb5', '#a8e0ff') + rad('sun', '#fff3b0', .9, 0)
    o = '<rect width="400" height="560" fill="url(#s)"/><circle cx="320" cy="470" r="150" fill="url(#sun)"/>'
    o += '<path d="M-10 500Q100 440 220 490T420 470V560H-10z" fill="#2a9a72"/><path d="M-10 530Q130 490 260 525T420 510V560H-10z" fill="#1c6e55"/>'
    pal = [('#ff5252', '#ffd740'), ('#7c4dff', '#40c4ff'), ('#ff8fb1', '#fff176'), ('#69f0ae', '#ff9a3c'), ('#ffffff', '#ff5252')]
    ks = [(90, 120, 1.0), (305, 95, .8), (205, 250, 1.25), (70, 390, .9), (320, 340, 1.0)]
    for i, (x, y, s) in enumerate(ks):
        a, b = pal[i]
        tail = 'M0 40q-12 14 0 28t0 28t0 28t0 28'
        bows = ''.join('<path d="M0 %d l-7 -4 0 8z M0 %d l7 -4 0 8z" fill="%s"/>' % (y2, y2, a if j % 2 else b) for j, y2 in enumerate([54, 82, 110, 138]))
        o += ('<g transform="translate(%d %d) scale(%.2f)"><g>%s<g>%s<g>%s<path d="%s" fill="none" stroke="#fff" stroke-width="2.4" opacity=".85"/>%s</g>'
              '<path d="M0 -40L-28 -6 0 40z" fill="%s"/><path d="M0 -40L28 -6 0 40z" fill="%s"/><path d="M0 -40V40M-28 -6H28" stroke="#fff" stroke-width="1.2" opacity=".55"/></g></g></g>') % (
            x, y, s, tr('translate', '0 0;%d %d;0 0' % (r.randint(-30, 30), r.randint(-40, -15)), r.randint(11, 18), r.uniform(0, 8)),
            tr('rotate', '-9;9;-9', r.uniform(5, 7), r.uniform(0, 4)), tr('rotate', '-7 0 40;7 0 40;-7 0 40', r.uniform(2.5, 3.5), r.uniform(0, 2)), tail, bows, a, b)
    return svg(defs, o)

@scene
def mobile():
    r = random.Random(23)
    defs = lin('b', '#0f1740', '#232f7a')
    o = '<rect width="400" height="560" fill="url(#b)"/>'
    for i in range(44):
        o += '<path d="%s" fill="#fff" opacity=".7">%s</path>' % (star_path(r.randint(5, 395), r.randint(5, 555), r.uniform(1.6, 3.4), .8, 4), an('opacity', '.8;.15;.8', r.uniform(2, 5), r.uniform(0, 4)))
    def mob(cx, cy, sc, op, ph, hang=300):
        items = [(-90, 82, '<path d="M0 -18a20 20 0 1 0 14 34a16 16 0 0 1 -14 -34z" fill="#ffe29a"/>'),
                 (90, 96, '<path d="%s" fill="#fff"/>' % star_path(0, 0, 20, 8.5)),
                 (0, 118, '<g fill="#cfd8ff"><circle r="14" cx="-10"/><circle r="17" cx="6" cy="-4"/><circle r="12" cx="18" cy="2"/><rect x="-22" y="0" width="48" height="12" rx="6"/></g>'),
                 (-45, 150, '<circle r="12" fill="#ff9ec7"/><ellipse rx="22" ry="5" fill="none" stroke="#ffe29a" stroke-width="2.5" transform="rotate(-20)"/>'),
                 (50, 170, '<circle r="9" fill="#9be7ff"/>')]
        g = '<g transform="translate(%d %d) scale(%.2f)" opacity="%s"><g>%s' % (cx, cy, sc, op, tr('rotate', '-4;4;-4', 9, ph))
        g += '<path d="M0 -%d V0" stroke="#e8c27a" stroke-width="3"/>' % hang + '<path d="M-100 0H100" stroke="#e8c27a" stroke-width="5" stroke-linecap="round"/><circle r="6" fill="#e8c27a"/>'
        for k, (x, y, shape) in enumerate(items):
            top = 0 if k < 2 else (0)
            ax = x if k < 2 else x
            g += ('<g transform="translate(%d 0)"><g>%s<path d="M0 0V%d" stroke="#e8c27a" stroke-width="2"/><g transform="translate(0 %d)">%s</g></g></g>') % (
                ax if k < 2 else int(x * .6), tr('rotate', '-9;9;-9', 4 + k * .7, ph + k), y, y + 14, shape)
        return g + '</g></g>'
    o += mob(200, 100, 1.3, 1, 0) + mob(62, 360, .7, .65, 2, 36) + mob(342, 410, .75, .65, 4, 36)
    return svg(defs, o)

def main():
    for name, f in SCENES.items():
        open(os.path.join(OUT, name + '_bg.svg'), 'w', encoding='utf-8').write(f())
    print('готово: %d фонов' % len(SCENES))

if __name__ == '__main__':
    main()

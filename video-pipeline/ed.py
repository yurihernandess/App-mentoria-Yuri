"""Motor editorial (referencia '10 animacoes Claude'). Uso: ed.render(cfg, out)."""
import os, sys, math, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
import engine as E
from engine import fl, ease, W, H, FPS

PAPER = (246, 245, 241); INK = (17, 17, 17); GREY = (140, 140, 136); RED = (214, 48, 39); YEL = (230, 246, 92); CARD = (14, 14, 16)
BLUE = (28, 74, 190); CITY = (242, 241, 236)
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
SERIFB = '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf'
MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
MONOR = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf'
CX0, CY0, CW, CH, RAD = 300, 400, 720, 1280, 44
_fc = {}
def F(path, s):
    k = (path, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, s) if path.startswith('/') else fl(path, s)
    return _fc[k]
def clamp(x): return max(0.0, min(1.0, x))
def fitf(d, s, path, size, maxw):
    while size > 20 and d.textlength(s, font=F(path, size)) > maxw: size -= 2
    return F(path, size)
def star(d, x, y, r, col):
    for k in range(4):
        a = k * math.pi / 4; dx, dy = math.cos(a) * r, math.sin(a) * r
        d.line((x - dx, y - dy, x + dx, y + dy), fill=col, width=max(3, r // 4))
def dots(im):
    d = ImageDraw.Draw(im)
    for y in range(30, H, 36):
        for x in range(18, W, 36): d.point((x, y), fill=(214, 213, 208))

# ================= cards (720x1280) =================
def bg(dark=True, col=None):
    c = Image.new('RGBA', (CW, CH), (col or (CARD if dark else (252, 251, 248))) + (255,)); return c, ImageDraw.Draw(c)
def kick(d, s, dark=True, y=70):
    d.text((56, y), s, font=F(MONO, 22), fill=(150, 150, 150) if dark else GREY); d.line((56, y + 40, 116, y + 40), fill=RED, width=4)
def head(d, a, b, dark=True, y=190, size=62):
    d.text((56, y), a, font=fitf(d, a, 'InterDisplay-Black.otf', size, CW - 100), fill=(245, 245, 245) if dark else INK)
    d.text((56, y + 72), b, font=fitf(d, b, SERIF, size - 6, CW - 100), fill=RED)
def note(d, s, dark=True): d.text((56, 1225), s, font=fitf(d, s, MONOR, 18, CW - 100), fill=(120, 120, 120) if dark else GREY)
_img = {}
def photo(path, w, h):
    k = (path, w, h)
    if k not in _img: _img[k] = ImageOps.fit(Image.open(path).convert('RGB'), (w, h), Image.LANCZOS).convert('RGBA')
    return _img[k]
def rmask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m

def c_num(t, dur, p):
    """contador grande: kicker, pre, value(int|str), prefix, suffix, accent, note"""
    c, d = bg(); kick(d, p['kicker']); d.text((56, 220), p['pre'], font=fitf(d, p['pre'], 'Inter-Bold.otf', 44, CW - 100), fill=(220, 220, 220))
    v = p['value']
    if isinstance(v, int):
        q = ease(clamp((t - 0.1) / 1.1)); n = round(v * q); s = f"{n:,}".replace(',', '.')
    else: s = v
    s = p.get('prefix', '') + s; f = fitf(d, s + p.get('suffix', ''), 'InterDisplay-Black.otf', 260, CW - 90)
    d.text((48, 560), s, font=f, fill=(250, 250, 250), anchor='ls'); nw = d.textlength(s, font=f)
    if p.get('suffix'): d.text((48 + nw + 8, 560), p['suffix'], font=F('InterDisplay-Black.otf', int(f.size * 0.42)), fill=(250, 250, 250), anchor='ls')
    d.line((56, 600, 56 + 600 * ease(clamp((t - 0.3) / 0.8)), 600), fill=RED, width=8)
    a = ease(clamp((t - 0.7) / 0.4))
    if a > 0:
        y = 700
        for line in p['accent'].split('\n'):
            d.text((56, y + 20 * (1 - a)), line, font=fitf(d, line, SERIF, 58, CW - 100), fill=RED); y += 70
    note(d, p['note']); return c

def c_quote(t, dur, p):
    c, d = bg(False); kick(d, p['kicker'], False)
    d.text((40, 330), '“', font=F(SERIFB, 260), fill=RED)
    words = p['text'].split(); lines = []; cur = ''
    f = F(SERIFB, p.get('size', 76))
    for w in words:
        if d.textlength((cur + ' ' + w).strip(), font=f) > CW - 120: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur); n = len(words); shown = int(clamp((t - 0.2) / 1.4) * n + 0.999); k = 0; y = 480
    for ln in lines:
        ws = ln.split(); vis = ' '.join(ws[:max(0, shown - k)]); k += len(ws)
        d.text((60, y), vis, font=f, fill=INK); y += int(f.size * 1.26)
    a = ease(clamp((t - 1.8) / 0.4))
    if a > 0:
        fw = F('Inter-Bold.otf', 34); ww = d.textlength(p['who'], font=fw) + 28; d.rectangle((56, y + 40, 56 + ww * a, y + 100), fill=YEL); d.text((70, y + 70), p['who'], font=fw, fill=INK, anchor='lm')
    return c

def c_compare(t, dur, p):
    """COMPRAR vs ALUGAR da referencia: duas colunas + linhas ilustrativas"""
    c = Image.new('RGBA', (CW, CH), CARD + (255,)); g = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse((-200, 900, CW + 200, 1700), fill=(190, 80, 20, 120)); c.alpha_composite(g.filter(ImageFilter.GaussianBlur(120))); d = ImageDraw.Draw(c)
    kick(d, p['kicker'])
    L, R = p['left'], p['right']
    for i, (col, x) in enumerate([(L, 56), (R, CW / 2 + 20)]):
        a = ease(clamp((t - 0.1 - i * 0.2) / 0.35))
        d.text((x, 200), col['name'], font=fitf(d, col['name'], 'InterDisplay-Black.otf', 52, CW / 2 - 80), fill=(255, 255, 255, int(255 * a)))
        d.line((x, 270, x + (CW / 2 - 90) * a, 270), fill=(255, 255, 255) if i == 0 else RED, width=4)
        for j, (k, v) in enumerate(col['rows']):
            b = ease(clamp((t - 0.5 - j * 0.25 - i * 0.12) / 0.3)); y = 310 + j * 110
            if b <= 0: continue
            d.text((x, y), k, font=F(MONOR, 20), fill=(150, 150, 150))
            d.text((x, y + 30), v, font=fitf(d, v, 'Inter-Bold.otf', 38, CW / 2 - 80), fill=(250, 250, 250) if i == 0 else (255, 120, 100))
    # grafico ilustrativo
    x0, y0, x1, y1 = 70, 760, CW - 70, 1080; d.line((x0, y1, x1, y1), fill=(90, 90, 90), width=2)
    q = ease(clamp((t - 0.9) / 1.4), 'io'); pts1 = []; pts2 = []
    for i in range(41):
        u = i / 40
        if u > q: break
        x = x0 + (x1 - x0) * u; pts1.append((x, y0 + 200)); pts2.append((x, y0 + 200 - 170 * u ** 1.6))
    if len(pts1) > 1:
        d.line(pts1, fill=(240, 240, 240), width=6); d.line(pts2, fill=RED, width=6)
        d.text((pts1[-1][0] - 4, pts1[-1][1] + 30), L['tag'], font=F(MONO, 20), fill=(230, 230, 230), anchor='rm')
        d.text((pts2[-1][0] - 4, pts2[-1][1] - 26), R['tag'], font=F(MONO, 20), fill=(255, 120, 100), anchor='rm')
    note(d, p['note']); return c

# ---- isometrico ----
CO, SI = math.cos(math.pi / 6), math.sin(math.pi / 6)
def iso(cx, cy, s, x, y, z): return (cx + (x - y) * CO * s, cy + (x + y) * SI * s - z * s)
def box(d, cx, cy, s, x, y, w, l, h, top, left, right, outline=None):
    P = lambda a, b, c: iso(cx, cy, s, a, b, c)
    d.polygon([P(x, y + l, 0), P(x + w, y + l, 0), P(x + w, y + l, h), P(x, y + l, h)], fill=left, outline=outline)
    d.polygon([P(x + w, y, 0), P(x + w, y + l, 0), P(x + w, y + l, h), P(x + w, y, h)], fill=right, outline=outline)
    d.polygon([P(x, y, h), P(x + w, y, h), P(x + w, y + l, h), P(x, y + l, h)], fill=top, outline=outline)

def c_city(t, dur, p):
    c, d = bg(False, CITY); kick(d, p['kicker'], False); head(d, p['t1'], p['t2'], False)
    cx, cy, s = CW / 2, 500, 44; import random; rnd = random.Random(7)
    blocks = []
    for gx in range(6):
        for gy in range(6):
            blocks.append((gx * 1.6, gy * 1.6, 0.4 + rnd.random() * 1.8, (gx, gy) == (3, 2)))
    blocks.sort(key=lambda b: b[0] + b[1])
    for i, (x, y, h, hero) in enumerate(blocks):
        q = ease(clamp((t - 0.05 * ((x + y) / 1.6)) / 0.5), 'out')
        hh = (3.6 if hero else h) * (q if not hero else ease(clamp((t - 0.7) / 0.6), 'back'))
        if hh <= 0.02: continue
        if hero and p.get('photo'): continue
        if hero: box(d, cx, cy, s, x, y, 1.1, 1.1, hh, (255, 214, 0), (226, 180, 0), (200, 150, 0))
        else: box(d, cx, cy, s, x, y, 1.1, 1.1, hh, (255, 255, 255), (226, 226, 222), (206, 206, 202))
    if p.get('photo'):  # predio real subindo do chao
        fw, fh, fb = 340, 520, 870; q = ease(clamp((t - 0.55) / 1.0), 'io')
        im = plan_img(p['photo'], p.get('pcrop', (0, 0, 1, 1)), 2000, 2000); im = ImageOps.fit(im.convert('RGB'), (fw, fh), Image.LANCZOS).convert('RGBA')
        hh = int(fh * q)
        if hh > 2:
            sh = Image.new('RGBA', (fw + 60, fh + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 30 + fh - hh, fw + 30, fh + 30), 18, fill=(0, 0, 0, 90))
            c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(cx - fw / 2 - 30), fb - fh - 18))
            m = rmask(fw, fh, 18); cut = im.crop((0, fh - hh, fw, fh)); mm = m.crop((0, 0, fw, hh)); lay = Image.new('RGBA', (fw, hh), (0, 0, 0, 0)); lay.paste(cut, (0, 0), mm)
            c.alpha_composite(lay, (int(cx - fw / 2), fb - hh)); d = ImageDraw.Draw(c)
            d.rounded_rectangle((cx - fw / 2 - 5, fb - hh - 5, cx + fw / 2 + 5, fb + 5), 22, outline=(255, 214, 0), width=6)
            if q < 1: d.line((cx - fw / 2 - 30, fb - hh, cx + fw / 2 + 30, fb - hh), fill=(255, 214, 0), width=4)
        b = ease(clamp((t - 1.5) / 0.4), 'back')
        if b > 0 and p.get('badge'):
            f = F('InterDisplay-Black.otf', 34); tw = d.textlength(p['badge'], font=f); y0 = fb - 70
            d.rounded_rectangle((cx - tw / 2 - 20, y0, cx + tw / 2 + 20, y0 + 52), 26, fill=(255, 214, 0)); d.text((cx, y0 + 27), p['badge'], font=f, fill=INK, anchor='mm')
    b = ease(clamp((t - 1.2) / 0.4), 'back') if not p.get('photo') else 0
    if b > 0:
        px, py = iso(cx, cy, s, 3 * 1.6 + 0.55, 2 * 1.6 + 0.55, 3.6)
        py -= 30 + 30 * b
        if p.get('badge'): d.text((px, py - 46), p['badge'], font=F('InterDisplay-Black.otf', 40), fill=(230, 180, 0), anchor='ms')
        d.ellipse((px - 22, py - 22, px + 22, py + 22), fill=RED); d.polygon([(px - 14, py + 12), (px + 14, py + 12), (px, py + 44)], fill=RED); d.ellipse((px - 8, py - 8, px + 8, py + 8), fill=(255, 255, 255))
    a = ease(clamp((t - 1.5) / 0.4))
    if a > 0 and p.get('stats'):
        d.rounded_rectangle((56, 900, CW - 56, 1040), 14, fill=(28, 28, 30)); n = len(p['stats']); cw_ = (CW - 112) / n
        for i, (v, lab) in enumerate(p['stats']):
            q = ease(clamp((t - 1.5 - i * 0.15) / 0.3)); x = 56 + 28 + i * cw_
            d.text((x, 960), v, font=fitf(d, v, 'InterDisplay-Black.otf', 44, cw_ - 30), fill=(255, 214, 0, int(255 * q)), anchor='lm')
            d.text((x, 1008), lab, font=F('Inter-Medium.otf', 20), fill=(190, 190, 190, int(255 * q)), anchor='lm')
    elif a > 0:
        d.rounded_rectangle((56, 900, CW - 56, 1030), 18, fill=(17, 17, 17)); d.text((84, 942), p['tag1'], font=F('Inter-Bold.otf', 36), fill=(255, 255, 255), anchor='lm')
        d.text((84, 992), p['tag2'], font=F(MONOR, 22), fill=(180, 180, 180), anchor='lm')
    note(d, p.get('pnote', 'FACHADA: IMAGEM ILUSTRATIVA INOVARIC · MAPA ESQUEMÁTICO') if p.get('photo') else 'REPRESENTAÇÃO ESQUEMÁTICA · SEM ESCALA', False); return c

def c_exploded(t, dur, p):
    c, d = bg(); kick(d, p['kicker']); head(d, p['t1'], p['t2'])
    cx, cy, s = CW / 2 - 70, 700, 62; q = ease(clamp((t - 0.4) / 1.2), 'io'); fl_ = p['floors']
    order = list(enumerate(fl_))
    for i, (name, area) in order:  # base primeiro (desenho de tras pra frente: base fica embaixo)
        z = i * (0.45 + 2.3 * q); top = (78, 78, 84) if i != len(fl_) - 1 else (92, 92, 100)
        P = lambda a, b, cc: iso(cx, cy + 150, s, a, b, cc + z)
        d.polygon([P(0, 3, 0), P(4, 3, 0), P(4, 3, 0.4), P(0, 3, 0.4)], fill=(36, 36, 40))
        d.polygon([P(4, 0, 0), P(4, 3, 0), P(4, 3, 0.4), P(4, 0, 0.4)], fill=(50, 50, 56))
        d.polygon([P(0, 0, 0.4), P(4, 0, 0.4), P(4, 3, 0.4), P(0, 3, 0.4)], fill=top, outline=(140, 140, 146))
        for (a1, b1, a2, b2) in p['walls'][i]:
            d.line([P(a1, b1, 0.4), P(a2, b2, 0.4)], fill=RED, width=4)
        a = ease(clamp((t - 0.9 - i * 0.2) / 0.35))
        if a > 0:
            lx, ly = P(4, 1.5, 0.4); lx += 40
            d.line((lx - 30, ly, lx + 10, ly), fill=(200, 200, 200), width=2)
            d.text((lx + 18, ly - 18), name, font=F('Inter-Bold.otf', 32), fill=(255, 255, 255, int(255 * a)), anchor='lm')
            d.text((lx + 18, ly + 18), area, font=F(MONO, 26), fill=(255, 120, 100, int(255 * a)), anchor='lm')
    note(d, p['note']); return c

_bp = {}
def blueprint(path, box_):
    if path not in _bp:
        im = Image.open(path).convert('L'); w, h = im.size; im = im.crop((int(w * box_[0]), int(h * box_[1]), int(w * box_[2]), int(h * box_[3])))
        im.thumbnail((CW - 120, 640), Image.LANCZOS); a = im.point(lambda v: max(0, min(255, int((170 - v) * 3.2))))
        lay = Image.new('RGBA', im.size, (255, 255, 255, 0)); lay.putalpha(a); _bp[path] = lay
    return _bp[path]
def c_blueprint(t, dur, p):
    c, d = bg(False, BLUE);
    for x in range(0, CW, 40): d.line((x, 0, x, CH), fill=(44, 92, 205))
    for y in range(0, CH, 40): d.line((0, y, CW, y), fill=(44, 92, 205))
    d.text((56, 70), p['kicker'], font=F(MONO, 22), fill=(200, 215, 255)); d.line((56, 110, 116, 110), fill=(255, 255, 255), width=4)
    d.text((56, 150), p['t1'], font=F('InterDisplay-Black.otf', 66), fill=(255, 255, 255))
    d.text((56, 232), p['t2'], font=F(SERIF, 54), fill=(255, 230, 120))
    bp = blueprint(p['img'], p['crop']); q = ease(clamp((t - 0.2) / 1.4), 'io')
    x, y = (CW - bp.width) // 2, 330; cut = bp.crop((0, 0, bp.width, max(1, int(bp.height * q))))
    c.alpha_composite(cut, (x, y)); d = ImageDraw.Draw(c)
    if q < 1: yy = y + bp.height * q; d.line((x - 20, yy, x + bp.width + 20, yy), fill=(255, 230, 120), width=3)
    a = ease(clamp((t - 1.5) / 0.4))
    if a > 0:
        d.rounded_rectangle((56, 990, CW - 56, 1066), 14, fill=(255, 255, 255)); d.text((84, 1028), p['tag'], font=fitf(d, p['tag'], 'Inter-Bold.otf', 34, CW - 170), fill=BLUE, anchor='lm')
    d.text((56, 1225), p['note'], font=F(MONOR, 18), fill=(200, 215, 255)); return c

def c_slider(t, dur, p):
    """antes/depois: 'Mesma sala. Duas versões.'"""
    c, d = bg(False); A = photo(p['a'], CW, CH); B = photo(p['b'], CW, CH); c.alpha_composite(A)
    q = ease(clamp((t - 0.5) / 1.6), 'io'); x = int(CW * (1 - q))
    if x < CW: c.alpha_composite(B.crop((x, 0, CW, CH)), (x, 0))
    sh = Image.new('RGBA', (CW, 420), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i in range(420): sd.line((0, i, CW, i), fill=(0, 0, 0, int(170 * (1 - i / 420))))
    c.alpha_composite(sh); d = ImageDraw.Draw(c)
    d.text((56, 70), p['kicker'], font=F(MONO, 22), fill=(230, 230, 230)); d.line((56, 110, 116, 110), fill=RED, width=4)
    d.text((56, 150), p['t1'], font=F('InterDisplay-Black.otf', 66), fill=(255, 255, 255)); d.text((56, 228), p['t2'], font=F(SERIF, 58), fill=(255, 230, 120))
    if 0 < q < 1 or q >= 1:
        xx = max(4, min(CW - 4, x)); d.line((xx, 0, xx, CH), fill=(255, 255, 255), width=5)
        d.ellipse((xx - 30, CH / 2 - 30, xx + 30, CH / 2 + 30), fill=(255, 255, 255)); d.text((xx, CH / 2), '‹ ›', font=F('Inter-Bold.otf', 30), fill=INK, anchor='mm')
    for s, xx, al in [(p['la'], 40, 'la'), (p['lb'], CW - 40, 'ra')]:
        f = F(MONO, 22); tw = d.textlength(s, font=f); x0 = xx if al == 'la' else xx - tw - 24
        d.rounded_rectangle((x0, 1010, x0 + tw + 24, 1050), 8, fill=(255, 255, 255)); d.text((x0 + 12, 1030), s, font=f, fill=INK, anchor='lm')
    d.text((56, 1225), 'IMAGENS ILUSTRATIVAS', font=F(MONOR, 18), fill=(230, 230, 230)); return c

def c_reveal(t, dur, p):
    """'A casa em cinco imagens.'"""
    c, d = bg(); kick(d, p['kicker']); head(d, p['t1'], p['t2'])
    slots = [(56, 350, CW - 56, 610), (56, 626, CW / 2 - 8, 826), (CW / 2 + 8, 626, CW - 56, 826), (56, 842, CW / 2 - 8, 1042), (CW / 2 + 8, 842, CW - 56, 1042)]
    for i, ((x0, y0, x1, y1), (path, lab)) in enumerate(zip(slots, p['imgs'])):
        a = ease(clamp((t - 0.25 - i * 0.32) / 0.35), 'out'); w, h = int(x1 - x0), int(y1 - y0)
        d.rounded_rectangle((x0, y0, x1, y1), 16, fill=(30, 30, 34), outline=(60, 60, 64), width=2)
        if a < 1:
            lx, ly = (x0 + x1) / 2, (y0 + y1) / 2; d.rounded_rectangle((lx - 16, ly - 4, lx + 16, ly + 22), 5, fill=(150, 150, 150)); d.arc((lx - 11, ly - 22, lx + 11, ly + 4), 180, 360, fill=(150, 150, 150), width=4)
            d.text((x0 + 16, y1 - 28), lab, font=F(MONO, 16), fill=(110, 110, 110), anchor='lm')
        if a <= 0: continue
        ph = photo(path, w, h).copy(); ph.putalpha(Image.eval(rmask(w, h, 16), lambda v: int(v * a)))
        c.alpha_composite(ph, (int(x0), int(y0 + 20 * (1 - a)))); d = ImageDraw.Draw(c)
        f = F(MONO, 18); tw = d.textlength(lab, font=f)
        d.rounded_rectangle((x0 + 12, y1 - 44, x0 + 28 + tw, y1 - 12), 6, fill=(0, 0, 0, 180)); d.text((x0 + 20, y1 - 28), lab, font=f, fill=(255, 255, 255), anchor='lm')
    note(d, 'IMAGENS ILUSTRATIVAS'); return c

CARDS = dict(num=c_num, quote=c_quote, compare=c_compare, city=c_city, exploded=c_exploded, blueprint=c_blueprint, slider=c_slider, reveal=c_reveal)


def c_still(t, dur, p):
    c = photo(p['img'], CW, CH).copy(); return c
CARDS['still'] = c_still

_PL = {}
def plan_img(path, crop, mw, mh):
    k = (path, crop, mw, mh)
    if k not in _PL:
        im = Image.open(path).convert('RGBA'); w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h))); im.thumbnail((mw, mh), Image.LANCZOS); _PL[k] = im
    return _PL[k]
def c_plantas(t, dur, p):
    """plantas reais lado a lado no tempo: p['plans']=[(img,crop,nome,area,sub)], p['at']=[t de entrada de cada uma]"""
    c, d = bg(False); kick(d, p['kicker'], False); head(d, p['t1'], p['t2'], False)
    at = p['at']; i = max([j for j, a in enumerate(at) if t >= a] or [-1])
    box_ = (56, 330, CW - 56, 975); bw, bh = box_[2] - box_[0], box_[3] - box_[1]
    d.rounded_rectangle(box_, 22, fill=(236, 233, 226))
    def put(j, x0=None, x1=None):
        img, crop, *_ = p['plans'][j]; im = plan_img(img, crop, bw - 40, bh - 40)
        ox, oy = box_[0] + (bw - im.width) // 2, box_[1] + (bh - im.height) // 2
        if x0 is None: c.alpha_composite(im, (ox, oy)); return
        a, b = max(ox, x0), min(ox + im.width, x1)
        if b > a: c.alpha_composite(im.crop((a - ox, 0, b - ox, im.height)), (a, oy))
    if i >= 0:
        q = ease(clamp((t - at[i]) / 0.45), 'io'); x = box_[0] + int(bw * q)
        if i > 0: put(i - 1, x, box_[2])
        put(i, box_[0], x)
        d = ImageDraw.Draw(c)
        if q < 1: d.line((x, box_[1] - 10, x, box_[3] + 10), fill=INK, width=4)
        _, _, nome, area, sub = p['plans'][i]; a = ease(clamp((t - at[i] - 0.15) / 0.35), 'out')
        d.rounded_rectangle((56, 995, CW - 56, 1075), 14, fill=INK)
        d.text((84, 1035), nome, font=F('InterDisplay-Black.otf', 40), fill=(255, 255, 255), anchor='lm')
        f = F(SERIFB, 46); d.text((CW - 84, 1035 + 8 * (1 - a)), area, font=f, fill=YEL, anchor='rm')
        for j in range(len(at)):
            d.ellipse((CW / 2 - 40 + j * 30 - 6, 1205 - 6, CW / 2 - 40 + j * 30 + 6, 1205 + 6), fill=INK if j == i else (200, 198, 192))
    d.text((56, 1240), p['note'], font=F(MONOR, 18), fill=GREY); return c
CARDS['plantas'] = c_plantas

def c_list(t, dur, p):
    """checklist: itens entram e ganham check no tempo da fala. p: kicker,t1,t2,items=[(texto,t)],dark"""
    dk = p.get('dark', False); c, d = bg(dk); kick(d, p['kicker'], dk); head(d, p['t1'], p['t2'], dk)
    y = 420
    for i, (txt, at) in enumerate(p['items']):
        a = ease(clamp((t - at + 0.25) / 0.3), 'out')
        if a <= 0: y += 150; continue
        col = (250, 250, 250) if dk else INK; x = 56 - int(40 * (1 - a))
        d.rounded_rectangle((x, y, CW - 56, y + 120), 18, fill=(30, 30, 34) if dk else (238, 236, 230))
        b = ease(clamp((t - at) / 0.25), 'back'); cx, cy = x + 62, y + 60
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=YEL if b > 0.05 else ((60, 60, 64) if dk else (210, 208, 202)))
        if b > 0.05: d.line([(cx - 14, cy), (cx - 4, cy + 11), (cx + 15, cy - 12)], fill=INK, width=7, joint='curve')
        d.text((x + 116, cy), txt, font=fitf(d, txt, 'InterDisplay-Black.otf', 46, CW - 56 - x - 140), fill=col, anchor='lm'); y += 150
    if p.get('note'): note(d, p['note'], dk)
    return c

def c_steps(t, dur, p):
    """escada de patrimonio: degraus sobem um a um. p: kicker,t1,t2,steps=[(texto,t)]"""
    c, d = bg(False); kick(d, p['kicker'], False); head(d, p['t1'], p['t2'], False)
    n = len(p['steps']); base = 1060; sw = (CW - 112) / n
    d.line((40, base, CW - 40, base), fill=(200, 198, 192), width=3)
    for i, (txt, at) in enumerate(p['steps']):
        a = ease(clamp((t - at + 0.2) / 0.5), 'back'); h = (150 + i * 170) * max(0, a)
        x0 = 56 + i * sw; col = [(225, 223, 216), (190, 188, 180), YEL][min(i, 2)] if i < n - 1 else YEL
        if h > 2: d.rectangle((x0 + 6, base - h, x0 + sw - 6, base), fill=col if i < n - 1 else YEL)
        if a > 0.3:
            d.text((x0 + 18, base - h - 20), f'{i + 1:02d}', font=F(MONO, 24), fill=RED, anchor='ls')
            lines = txt.split('\n'); yy = base - h + 50
            for ln in lines: d.text((x0 + 18, yy), ln, font=fitf(d, ln, 'InterDisplay-Black.otf', 36, sw - 36), fill=INK, anchor='ls'); yy += 42
    # bonequinho/seta subindo
    k = max([i for i, (_, at) in enumerate(p['steps']) if t >= at] or [-1])
    if k >= 0:
        x = 56 + k * sw + sw / 2; hh = 150 + k * 170; d.polygon([(x - 18, base - hh - 70), (x + 18, base - hh - 70), (x, base - hh - 40)], fill=RED)
    if p.get('note'): note(d, p['note'], False)
    return c

def c_calendar(t, dur, p):
    """meses de aluguel indo embora: grade 4x3 vira vermelho mes a mes"""
    c, d = bg(); kick(d, p['kicker']); head(d, p['t1'], p['t2'])
    M = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ']; gw, gh = (CW - 112 - 2 * 16) / 3, 118
    q = clamp((t - 0.4) / max(0.5, dur - 1.4)) * 12
    for i, m in enumerate(M):
        r, col = divmod(i, 3); x = 56 + col * (gw + 16); y = 400 + r * (gh + 16); on = q > i
        d.rounded_rectangle((x, y, x + gw, y + gh), 14, fill=RED if on else (34, 34, 38))
        d.text((x + 18, y + 28), m, font=F(MONO, 24), fill=(255, 255, 255) if on else (120, 120, 120), anchor='lm')
        if on: d.text((x + gw - 18, y + gh - 26), p.get('tag', 'ALUGUEL'), font=F(MONO, 18), fill=(255, 220, 210), anchor='rm')
    d.text((56, 1000), p['foot'], font=fitf(d, p['foot'], SERIF, 50, CW - 100), fill=YEL)
    if p.get('note'): note(d, p['note'])
    return c

def c_question(t, dur, p):
    """pergunta errada riscada -> pergunta certa. p: kicker, wrong, right, t2(at)"""
    c, d = bg(False); kick(d, p['kicker'], False)
    f = F('InterDisplay-Black.otf', 58)
    def wrap(txt, f, mw):
        ws = txt.split(); ls = []; cur = ''
        for w in ws:
            if d.textlength((cur + ' ' + w).strip(), font=f) > mw: ls.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        return ls + [cur]
    a = ease(clamp((t - 0.1) / 0.35)); y = 230
    d.text((56, 190), 'NÃO É', font=F(MONO, 24), fill=GREY)
    for ln in wrap(p['wrong'], f, CW - 120):
        d.text((56, y + 20 * (1 - a)), ln, font=f, fill=(150, 150, 146)); w = d.textlength(ln, font=f)
        s = ease(clamp((t - p['at'] + 0.6) / 0.4), 'io')
        if s > 0: d.line((52, y + 36, 52 + (w + 8) * s, y + 36), fill=RED, width=8)
        y += 72
    b = ease(clamp((t - p['at']) / 0.4), 'out')
    if b > 0:
        y += 70; d.text((56, y), 'É', font=F(MONO, 24), fill=RED); y += 44; f2 = F('InterDisplay-Black.otf', 72)
        for ln in wrap(p['right'], f2, CW - 120):
            tw = d.textlength(ln, font=f2); d.rectangle((50, y + 4, 50 + (tw + 14) * b, y + 86), fill=YEL); d.text((56, y + 8 + 10 * (1 - b)), ln, font=f2, fill=INK); y += 96
    if p.get('note'): note(d, p['note'], False)
    return c

def c_kinetic(t, dur, p):
    """tipografia cinetica: linhas entram empilhadas no tempo da fala. p: lines=[(texto,t,estilo)] estilo: big|serif|hl"""
    c, d = bg(); kick(d, p['kicker']); y = 260
    for txt, at, st in p['lines']:
        a = ease(clamp((t - at + 0.1) / 0.3), 'back')
        if a <= 0: continue
        if st == 'big': f = fitf(d, txt, 'InterDisplay-Black.otf', 150, CW - 100); col = (250, 250, 250)
        elif st == 'serif': f = fitf(d, txt, SERIF, 92, CW - 100); col = YEL
        else: f = fitf(d, txt, 'InterDisplay-Black.otf', 76, CW - 120); col = INK
        hgt = f.size * 1.12; yy = y + int(40 * (1 - a))
        if st == 'hl': tw = d.textlength(txt, font=f); d.rectangle((50, yy + 6, 50 + (tw + 16) * clamp(a), yy + hgt), fill=RED)
        d.text((56, yy), txt, font=f, fill=col if st != 'hl' else (255, 255, 255)); y += hgt + 18
    if p.get('note'): note(d, p['note'])
    return c
CARDS.update(list=c_list, steps=c_steps, calendar=c_calendar, question=c_question, kinetic=c_kinetic)

# ================= montagem =================
def wipe_line(im, x, y_mid):
    d = ImageDraw.Draw(im); d.line((x, 0, x, im.height), fill=(255, 255, 255), width=5)
    d.ellipse((x - 26, y_mid - 26, x + 26, y_mid + 26), fill=(255, 255, 255), outline=(200, 200, 200))
    d.rectangle((x - 8, y_mid - 9, x - 3, y_mid + 9), fill=INK); d.rectangle((x + 3, y_mid - 9, x + 8, y_mid + 9), fill=INK)

def render(cfg, OUT):
    SRC = cfg['src']; SEGS = [(round(a * FPS) / FPS, round(a * FPS) / FPS + round((b - a) * FPS) / FPS) for a, b in cfg['segs']]
    FIX = cfg.get('fix', {}); END = cfg.get('end', 4.2)
    BODY = sum(round((e - s) * FPS) for s, e in SEGS) / FPS; TOTAL = BODY + END
    words = []
    for a, b, w in cfg.get('words', []):
        if not any(s - 0.2 <= a < e for s, e in SEGS): continue
        w2 = FIX.get(w.strip(',.?!'), w.strip(',.?!'))
        if w2: words.append((a, b, w2))
    groups = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w[2].lower() in cfg.get('breaks', ()): groups.append(cur); cur = []
    if cur: groups.append(cur)
    items, sect, cards = cfg['items'], cfg['sect'], cfg['cards']
    page = Image.new('RGBA', (W, H), PAPER + (255,))
    vg = Image.new('RGBA', (W, 500), (0, 0, 0, 0)); vd = ImageDraw.Draw(vg)
    for i in range(500): vd.line((0, i, W, i), fill=(225, 224, 220, int(150 * (1 - i / 500))))
    page.alpha_composite(vg); dots(page); d = ImageDraw.Draw(page)
    d.text((60, 52), '@imobiliariahernandes', font=F(MONOR, 22), fill=(170, 170, 166))
    d.text((W / 2, 175), cfg['title'], font=fitf(d, cfg['title'], 'InterDisplay-Black.otf', 104, W - 100), fill=INK, anchor='ms')
    f = fitf(d, cfg['accent'], SERIF, 58, W - 160); tw = d.textlength(cfg['accent'], font=f)
    d.text((W / 2 - 22, 250), cfg['accent'], font=f, fill=RED, anchor='ms'); star(d, W / 2 + tw / 2 + 6, 232, 15, RED)
    d.text((W / 2, 300), cfg['sub'], font=F('Inter-Medium.otf', 28), fill=GREY, anchor='ms')
    base = page.copy(); sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((CX0 + 6, CY0 + 18, CX0 + CW + 6, CY0 + CH + 18), RAD, fill=(0, 0, 0, 60)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    MASK = rmask(CW, CH, RAD)
    def timer(fr, ot):
        r = max(0, int(math.ceil(TOTAL - ot))); ImageDraw.Draw(fr).text((W - 60, 52), f'0:{r:02d}', font=F(MONOR, 22), fill=(170, 170, 166), anchor='ra')
    def index(fr, T):
        d = ImageDraw.Draw(fr); act = max([i for i, s in enumerate(sect) if T >= s - 0.01] or [-1])
        for i, (n, name) in enumerate(items):
            y = CY0 + 30 + i * 62
            if i == act:
                f = F('Inter-Bold.otf', 27); tw = d.textlength(name, font=f); p = ease(clamp((T - sect[i]) / 0.35)); d.rectangle((50, y - 22, 50 + 46 * min(1, p * 3), y + 22), fill=YEL)
            d.text((60, y), n, font=F(MONO, 26), fill=INK if i <= act else (190, 190, 186), anchor='lm')
            if i <= act:
                vis = name if i != act else name[:int(len(name) * clamp((T - sect[i]) / 0.3) + 0.999)]
                d.text((104, y), vis, font=F('Inter-Bold.otf' if i == act else 'Inter-Medium.otf', 27), fill=INK if i == act else (110, 110, 106), anchor='lm')
    def bottom(fr):
        if cfg.get('no_scene_cta'): return
        d = ImageDraw.Draw(fr); y = 1765; a, k = cfg['cta'][0], cfg['cta'][1]; f = F('InterDisplay-Black.otf', 44)
        wa, wk = d.textlength(a, font=f), d.textlength(k, font=F(SERIFB, 50)); x = W / 2 - (wa + wk) / 2
        d.text((x, y), a, font=f, fill=INK, anchor='ls'); d.rectangle((x + wa - 6, y - 40, x + wa + wk + 6, y + 10), fill=YEL); d.text((x + wa, y), k, font=F(SERIFB, 50), fill=INK, anchor='ls')
        d.text((W / 2, y + 48), cfg['cta'][2], font=F('Inter-Medium.otf', 24), fill=GREY, anchor='ms')
    def captions(fr, T):
        g = next((g for g in groups if g[0][0] - 0.05 <= T < g[-1][1] + 0.1), None)
        if not g: return
        d = ImageDraw.Draw(fr); f = F('InterDisplay-Black.otf', 58); ws = [w[2].upper() for w in g]
        wd = [d.textlength(w, font=f) for w in ws]; sp = 18; tot = sum(wd) + sp * (len(ws) - 1)
        if tot > CW - 60: f = F('InterDisplay-Black.otf', 44); wd = [d.textlength(w, font=f) for w in ws]; tot = sum(wd) + sp * (len(ws) - 1)
        x = CX0 + CW / 2 - tot / 2; y = CY0 + CH - 150
        for (a, b, _), w, ww in zip(g, ws, wd):
            on = a - 0.05 <= T
            if on and T < b + 0.1: d.rounded_rectangle((x - 10, y - 40, x + ww + 10, y + 34), 10, fill=YEL); d.text((x, y), w, font=f, fill=INK, anchor='lm')
            else: d.text((x, y), w, font=f, fill=(255, 255, 255) if on else (230, 230, 230), anchor='lm', stroke_width=5, stroke_fill=(0, 0, 0))
            x += ww + sp
    TRACK = cfg.get('track'); TZ = cfg.get('track_zoom', (1.0,)); LAY = cfg.get('layout', 'editorial')
    OS = (CW, CH) if LAY == 'editorial' else (W, H)
    def track_crop(im, T):
        ks = TRACK
        if T <= ks[0][0]: k = ks[0][1:]
        elif T >= ks[-1][0]: k = ks[-1][1:]
        else:
            for (t0, *a), (t1, *b) in zip(ks, ks[1:]):
                if t0 <= T <= t1:
                    u = (T - t0) / (t1 - t0) if t1 > t0 else 1; u = u * u * (3 - 2 * u); k = [x + (y - x) * u for x, y in zip(a, b)]; break
        cx, cy, z = k; z = z * TZ[sum(1 for s_, _ in SEGS if T >= s_) % len(TZ)]; h = im.height / z; w = h * OS[0] / OS[1]
        x0 = min(max(cx * im.width - w / 2, 0), im.width - w); y0 = min(max(cy * im.height - h / 2, 0), im.height - h)
        return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize(OS, Image.BICUBIC)
    ZL = cfg.get('zoom', (1.0, 1.18)) if not TRACK else (1.0,)
    def zoom_at(T): return ZL[sum(1 for s, _ in SEGS if T >= s) % len(ZL)]
    WIPE = 0.42
    def frame(vid, T, ot):
        if LAY == 'full': return frame_full(vid, T, ot)
        if LAY == 'pip': return frame_pip(vid, T, ot)
        fr = base.copy(); index(fr, T); timer(fr, ot); z = zoom_at(T)
        if z > 1: cw, ch = CW / z, CH / z; cx, cy = CW / 2, CH * cfg.get('face_y', 0.36); vid = vid.crop((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).resize((CW, CH), Image.BICUBIC)
        inner = vid.convert('RGBA'); line = None
        for a, b, k, p in cards:
            if a <= T < b:
                ci = CARDS[k](T - a, b - a, p)
                pin = clamp((T - a) / WIPE); pout = clamp((T - (b - WIPE)) / WIPE) if b < cfg.get('hold_last', 9e9) else 0
                if pin < 1:  # linha entra da esquerda e revela o card
                    x = int(CW * ease(pin, 'io')); inner.alpha_composite(ci.crop((0, 0, max(1, x), CH)), (0, 0)); line = x
                elif pout > 0:  # linha sai e devolve o video
                    x = int(CW * ease(pout, 'io'))
                    if x < CW: inner.alpha_composite(ci.crop((x, 0, CW, CH)), (x, 0))
                    line = x
                else: inner.alpha_composite(ci)
        if line is not None and 0 < line < CW: wipe_line(inner, line, CH // 2)
        lay = Image.new('RGBA', (CW, CH), (0, 0, 0, 0)); lay.paste(inner, (0, 0), MASK); fr.alpha_composite(lay, (CX0, CY0)); captions(fr, T); bottom(fr)
        return fr

    # ---------- layouts alternativos ----------
    def zoomv(vid, T):
        z = zoom_at(T)
        if z > 1:
            w0, h0 = vid.size; cw, ch = w0 / z, h0 / z; cx, cy = w0 / 2, h0 * cfg.get('face_y', 0.36)
            y0 = min(max(cy - ch / 2, 0), h0 - ch); vid = vid.crop((cx - cw / 2, y0, cx + cw / 2, y0 + ch)).resize((w0, h0), Image.BICUBIC)
        return vid.convert('RGBA')
    def card_full(k, p, t, dur): return CARDS[k](t, dur, p).resize((W, H), Image.BILINEAR)
    def act_sec(T): return max([i for i, s0 in enumerate(sect) if T >= s0 - 0.01] or [0])
    GT = Image.new('RGBA', (W, 420), (0, 0, 0, 0)); gd = ImageDraw.Draw(GT)
    for i in range(420): gd.line((0, i, W, i), fill=(0, 0, 0, int(150 * (1 - i / 420) ** 1.6)))
    GB = GT.transpose(Image.FLIP_TOP_BOTTOM)
    def intro(fr, T):
        a = clamp((T - SEGS[0][0]) / 0.4) * (1 - clamp((T - SEGS[0][0] - 2.6) / 0.4))
        if a <= 0: return
        d = ImageDraw.Draw(fr); y = 330 + int(30 * (1 - ease(clamp((T - SEGS[0][0]) / 0.4), 'out')))
        f = fitf(d, cfg['title'], 'InterDisplay-Black.otf', 110, W - 120)
        d.text((W / 2, y), cfg['title'], font=f, fill=(255, 255, 255, int(255 * a)), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, int(200 * a)))
        f2 = fitf(d, cfg['accent'], SERIFB, 60, W - 140); tw = d.textlength(cfg['accent'], font=f2)
        bx = int((tw + 28) * ease(clamp((T - SEGS[0][0] - 0.3) / 0.4), 'io'))
        if bx > 2:
            L = Image.new('RGBA', (int(tw + 28), 78), YEL + (255,)); ImageDraw.Draw(L).text((14, 62), cfg['accent'], font=f2, fill=INK, anchor='ls')
            fr.alpha_composite(L.crop((0, 0, bx, 78)), (int(W / 2 - tw / 2 - 14), y + 30))
    def cap_band(fr, T, y):
        g = next((g for g in groups if g[0][0] - 0.05 <= T < g[-1][1] + 0.1), None)
        if not g: return
        d = ImageDraw.Draw(fr); f = F('InterDisplay-Black.otf', 76); ws = [w[2].upper() for w in g]
        wd = [d.textlength(w, font=f) for w in ws]; sp = 22; tot = sum(wd) + sp * (len(ws) - 1)
        if tot > W - 100: f = F('InterDisplay-Black.otf', 58); wd = [d.textlength(w, font=f) for w in ws]; tot = sum(wd) + sp * (len(ws) - 1)
        x = W / 2 - tot / 2
        for (a, b, _), w, ww in zip(g, ws, wd):
            on = a - 0.05 <= T
            if on and T < b + 0.1: d.rounded_rectangle((x - 12, y - 52, x + ww + 12, y + 44), 12, fill=YEL); d.text((x, y), w, font=f, fill=INK, anchor='lm')
            else: d.text((x, y), w, font=f, fill=(255, 255, 255) if on else (220, 220, 220), anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0))
            x += ww + sp
    def cap_word(fr, T, y):  # uma palavra por vez, com pop
        w = next((w for w in words if w[0] - 0.04 <= T < max(w[1], w[0] + 0.28) + 0.05), None)
        if not w: return
        d = ImageDraw.Draw(fr); s0 = w[2].upper(); k = ease(clamp((T - w[0] + 0.04) / 0.12), 'back')
        f = fitf(d, s0, 'InterDisplay-Black.otf', int(118 * (0.8 + 0.2 * k)), W - 120)
        hot = any(c.isdigit() for c in s0) or s0.strip('.,') in ('MINHA', 'CASA', 'VIDA', 'JUROS', 'TAXAS', 'BANCOS', 'HERNANDES', 'ESPERAR')
        d.text((W / 2, y), s0, font=f, fill=YEL if hot else (255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
    def wipe_cards(inner, T, push=False):
        line = None; on = False
        for a, b, k, p in cards:
            if not (a <= T < b): continue
            on = True; ci = card_full(k, p, T - a, b - a)
            pin = clamp((T - a) / WIPE); pout = clamp((T - (b - WIPE)) / WIPE) if b < cfg.get('hold_last', 9e9) else 0
            if push:  # card sobe de baixo / desce de volta
                if pin < 1: inner.alpha_composite(ci, (0, int(H * (1 - ease(pin, 'out')))))
                elif pout > 0: inner.alpha_composite(ci, (0, int(H * ease(pout, 'io'))))
                else: inner.alpha_composite(ci)
            else:
                if pin < 1: x = int(W * ease(pin, 'io')); inner.alpha_composite(ci.crop((0, 0, max(1, x), H)), (0, 0)); line = x
                elif pout > 0:
                    x = int(W * ease(pout, 'io'))
                    if x < W: inner.alpha_composite(ci.crop((x, 0, W, H)), (x, 0))
                    line = x
                else: inner.alpha_composite(ci)
        if line is not None and 0 < line < W: wipe_line(inner, line, H // 2)
        return on
    def frame_full(vid, T, ot):
        fr = zoomv(vid, T); fr.alpha_composite(GT); fr.alpha_composite(GB, (0, H - 420))
        on = wipe_cards(fr, T); d = ImageDraw.Draw(fr)
        n = len(items); gw = (W - 80 - 10 * (n - 1)) / n; i0 = act_sec(T)
        for i in range(n):  # barras estilo stories
            x0 = 40 + i * (gw + 10); e1 = sect[i + 1] if i + 1 < n else SEGS[-1][1]
            q = 1 if i < i0 else (clamp((T - sect[i]) / max(0.1, e1 - sect[i])) if i == i0 else 0)
            d.rounded_rectangle((x0, 34, x0 + gw, 42), 4, fill=(255, 255, 255, 90)); d.rounded_rectangle((x0, 34, x0 + max(8, gw * q), 42), 4, fill=(255, 255, 255))
        d.text((40, 66), '@imobiliariahernandes', font=F(MONO, 24), fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        # selo de capitulo
        tt = T - sect[i0]
        if 0 <= tt < 2.2 and not on and T > SEGS[0][0] + 3.0:
            a = ease(clamp(tt / 0.3), 'back') * (1 - clamp((tt - 1.8) / 0.4)); n_, nm = items[i0]
            f1, f2 = F(MONO, 30), F('InterDisplay-Black.otf', 54); w2 = d.textlength(nm.upper(), font=f2)
            x = 40 - int(500 * (1 - a)); y = 1180
            d.rectangle((x, y, x + 86, y + 78), fill=INK); d.text((x + 43, y + 39), n_, font=f1, fill=YEL, anchor='mm')
            d.rectangle((x + 86, y, x + 86 + w2 + 40, y + 78), fill=YEL); d.text((x + 106, y + 40), nm.upper(), font=f2, fill=INK, anchor='lm')
        intro(fr, T)
        cap_band(fr, T, 1695)
        if not on and not cfg.get('no_scene_cta'):
            a, k = cfg['cta'][0], cfg['cta'][1]; f = F('Inter-Bold.otf', 34); fk = F(SERIFB, 38)
            wa, wk = d.textlength(a, font=f), d.textlength(k, font=fk); x = W / 2 - (wa + wk) / 2 - 20
            d.rounded_rectangle((x, 1812, x + wa + wk + 40, 1876), 32, fill=(255, 255, 255)); d.text((x + 20, 1844), a, font=f, fill=INK, anchor='lm')
            d.rectangle((x + 20 + wa - 4, 1822, x + 20 + wa + wk + 4, 1866), fill=YEL); d.text((x + 20 + wa, 1844), k, font=fk, fill=INK, anchor='lm')
        return fr
    BUB = 250; BM = Image.new('L', (BUB, BUB), 0); ImageDraw.Draw(BM).ellipse((0, 0, BUB - 1, BUB - 1), fill=255)
    def frame_pip(vid, T, ot):
        v = zoomv(vid, T); fr = v.copy(); fr.alpha_composite(GB, (0, H - 420))
        on = wipe_cards(fr, T, push=True); d = ImageDraw.Draw(fr)
        cur = next(((a, b) for a, b, *_ in cards if a <= T < b), None)
        if cur:  # bolha com o rosto enquanto o grafico ocupa a tela
            a = ease(clamp((T - cur[0] - 0.25) / 0.3), 'back') * (1 - ease(clamp((T - (cur[1] - 0.3)) / 0.25)))
            if a > 0.02:
                fy = cfg.get('face_y', 0.36); side = int(W * 0.62); y0 = int(max(0, H * fy - side / 2))
                face = v.crop(((W - side) // 2, y0, (W + side) // 2, y0 + side)).resize((BUB, BUB), Image.BILINEAR)
                sz = max(2, int(BUB * a)); fc = face.resize((sz, sz)); m = BM.resize((sz, sz))
                cx, cy = W - 60 - BUB // 2, 60 + BUB // 2
                ring = Image.new('RGBA', (sz + 16, sz + 16), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, sz + 15, sz + 15), fill=YEL)
                fr.alpha_composite(ring, (cx - sz // 2 - 8, cy - sz // 2 - 8)); fr.paste(fc, (cx - sz // 2, cy - sz // 2), m)
        else:
            d.text((44, 52), '@imobiliariahernandes', font=F(MONO, 24), fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
            tr = max(0, int(math.ceil(TOTAL - ot))); d.text((W - 44, 52), f'0:{tr:02d}', font=F(MONO, 24), fill=(255, 255, 255), anchor='ra', stroke_width=2, stroke_fill=(0, 0, 0))
        intro(fr, T)
        cap_word(fr, T, 1560 if not on else 1695)
        # linha do tempo horizontal
        if on and cfg.get('pip_hide_tl'): return fr
        n = len(items); i0 = act_sec(T); x0, x1, y = 80, W - 80, 1888; d = ImageDraw.Draw(fr)
        pr = (T - SEGS[0][0]) / max(0.1, SEGS[-1][1] - SEGS[0][0])
        d.line((x0, y, x1, y), fill=(255, 255, 255, 110) if not on else (180, 180, 176), width=4); d.line((x0, y, x0 + (x1 - x0) * clamp(pr), y), fill=YEL if not on else RED, width=6)
        for i, s0 in enumerate(sect):
            px = x0 + (x1 - x0) * clamp((s0 - SEGS[0][0]) / max(0.1, SEGS[-1][1] - SEGS[0][0])); r = 11 if i == i0 else 7
            d.ellipse((px - r, y - r, px + r, y + r), fill=(YEL if not on else RED) if i <= i0 else (200, 200, 200))
            if i == i0: d.text((px, y - 22), items[i][1].upper(), font=F(MONO, 22), fill=(255, 255, 255) if not on else INK, anchor='ms', stroke_width=0 if on else 2, stroke_fill=(0, 0, 0))
        return fr
    LG = Image.open(E.ROOT + '/brand/logo_full.png').convert('RGBA'); LG.thumbnail((300, 225), Image.LANCZOS)
    LGD = Image.open(E.ROOT + '/brand/logo_full_dark.png').convert('RGBA'); LGD.thumbnail((300, 225), Image.LANCZOS)
    def end_frames(dur, last):
        th = cfg['end_thumbs'][:6]; TW, TH = 280, 498; out = []
        xs = [W / 2 - TW * 1.5 - 22 + i * (TW + 22) for i in range(3)]
        DK = cfg.get('end_style') == 'dark'; TX = (250, 250, 250) if DK else INK
        LM = cfg.get('end_style') == 'lime'
        bgi = Image.new('RGBA', (W, H), (CARD if DK else YEL if LM else PAPER) + (255,))
        if not DK and not LM: dots(bgi)
        for i in range(int(round(dur * FPS))):
            t = i / FPS; ot = BODY + t
            sc = ease(clamp(t / 0.55), 'io')
            fr = bgi.copy()
            if sc < 1:  # pagina rola pra cima
                fr.alpha_composite(last, (0, int(-H * 0.75 * sc)))
            for j, (k, p, t0) in enumerate(th):
                row, col = j // 3, j % 3; a = ease(clamp((t - 0.35 - j * 0.07) / 0.45), 'out')
                if a <= 0: continue
                tt = t0 + ((t - 0.35) % 2.6) if k not in ('still',) else 0
                im = CARDS[k](min(tt, t0 + 2.6), 3.0, p).resize((TW, TH), Image.BILINEAR); l = Image.new('RGBA', (TW, TH), (0, 0, 0, 0)); l.paste(im, (0, 0), rmask(TW, TH, 20))
                y = (80 if row == 0 else 900) + int(120 * (1 - a)) * (1 if row else -1) * -1
                l.putalpha(Image.eval(l.getchannel('A'), lambda v: int(v * a))); fr.alpha_composite(l, (int(xs[col]), y))
            d = ImageDraw.Draw(fr); a = ease(clamp((t - 0.6) / 0.4))
            if a > 0:
                s1, s2 = cfg['end_cta']; f = F('InterDisplay-Black.otf', 78); fb = F(SERIFB, 86); w1, w2 = d.textlength(s1, font=f), d.textlength(s2, font=fb); x = W / 2 - (w1 + w2) / 2; y = 720
                d.text((x, y), s1, font=f, fill=TX, anchor='ls'); d.rectangle((x + w1 - 8, y - 72, x + w1 + (w2 + 16) * a - 8, y + 16), fill=(255, 255, 255) if LM else YEL); d.text((x + w1, y), s2, font=fb, fill=INK, anchor='ls')
                d.text((W / 2, y + 70), cfg['end_sub'], font=fitf(d, cfg['end_sub'], 'InterDisplay-Black.otf', 40, W - 120), fill=TX, anchor='ms')
            b = ease(clamp((t - 1.0) / 0.4))
            if b > 0:
                lg = (LGD if DK else LG).copy(); lg.putalpha(Image.eval(lg.getchannel('A'), lambda v: int(v * b))); fr.alpha_composite(lg, ((W - lg.width) // 2, 1430))
                d.text((W / 2, 1700), 'WhatsApp (47) 92001-5396 · @imobiliariahernandes · CRECI 11540J', font=F('Inter-SemiBold.otf', 24), fill=TX, anchor='ms')
                for j, ln in enumerate(cfg['legal'].split('\n')): d.text((W / 2, 1745 + j * 30), ln, font=F('Inter-Regular.otf', 21), fill=GREY, anchor='ms')
            timer(fr, ot); out.append(fr)
        return out
    if os.environ.get('TEST'):
        ims = []
        for T in [float(x) for x in os.environ['TEST'].split(',')]:
            DW, DH = cfg['land'] if cfg.get('land') else (1080, 1920) if (TRACK or LAY != 'editorial') else (CW, CH)
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(T), '-i', SRC, '-frames:v', '1', '-vf', f'scale={DW}:{DH}:force_original_aspect_ratio=increase,crop={DW}:{DH}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            im = Image.frombytes('RGB', (DW, DH), raw)
            if TRACK: im = track_crop(im, T)
            ims.append(frame(im, T, 5.0).convert('RGB').resize((432, 768)))
        ef = end_frames(END, frame(Image.new('RGB', OS), 30, 30))
        for k in (8, 30, 110): ims.append(ef[k].convert('RGB').resize((432, 768)))
        s = Image.new('RGB', (432 * len(ims), 768))
        for i, im in enumerate(ims): s.paste(im, (i * 432, 0))
        s.save(OUT + '.test.jpg'); return
    vidf = OUT + '.v.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', vidf], stdin=subprocess.PIPE)
    n = 0; QC = []; fr = None
    for s, e in SEGS:
        DW, DH = cfg['land'] if cfg.get('land') else (1080, 1920) if (TRACK or LAY != 'editorial') else (CW, CH)
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(s), '-t', str(e - s + 0.2), '-i', SRC, '-vf', f'scale={DW}:{DH}:force_original_aspect_ratio=increase,crop={DW}:{DH},fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        last = None
        for k in range(round((e - s) * FPS)):
            raw = dec.stdout.read(DW * DH * 3)
            if len(raw) < DW * DH * 3: raw = last
            last = raw; T = s + k / FPS; im = Image.frombytes('RGB', (DW, DH), raw)
            if TRACK: im = track_crop(im, T)
            fr = frame(im, T, n / FPS)
            if n % int(FPS * 2) == 0: QC.append(fr.convert('RGB').resize((216, 384)))
            enc.stdin.write(fr.convert('RGB').tobytes()); n += 1
        dec.kill()
    for f2 in end_frames(END, fr):
        if n % int(FPS * 1) == 0: QC.append(f2.convert('RGB').resize((216, 384)))
        enc.stdin.write(f2.convert('RGB').tobytes()); n += 1
    enc.stdin.close(); enc.wait(); total = n / FPS
    cols = 12; rows = math.ceil(len(QC) / cols); sheet = Image.new('RGB', (216 * cols, 384 * rows), 'white')
    for i, q in enumerate(QC): sheet.paste(q, ((i % cols) * 216, (i // cols) * 384))
    sheet.save(OUT + '.qc.jpg')
    ASRC = cfg.get('asrc', SRC)
    parts = ''.join(f"[1:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e - s - 0.03}:d=0.03[a{i}];" for i, (s, e) in enumerate(SEGS))
    cat = ''.join(f'[a{i}]' for i in range(len(SEGS))) + f'concat=n={len(SEGS)}:v=0:a=1[c];'
    if cfg.get('raw_audio'): proc = f"afade=t=out:st={BODY - 0.6}:d=0.6,loudnorm=I=-14:TP=-1.5"
    else: proc = "highpass=f=85,lowpass=f=12000,afftdn=nf=-28,equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=3,acompressor=ratio=4:threshold=-24dB:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,alimiter=limit=0.95"
    flt = parts + cat + f"[c]{proc},apad=whole_dur={total}[out]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vidf, '-i', ASRC, '-filter_complex', flt, '-map', '0:v', '-map', '[out]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(total), '-movflags', '+faststart', OUT], check=True)
    os.remove(vidf)
    v, a_ = [float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', st, '-show_entries', 'stream=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout) for st in ('v', 'a')]
    print(OUT, 'total', round(total, 2), 'video', v, 'audio', a_, 'OK' if abs(v - a_) < 0.05 else 'DESSINCRONIZADO')

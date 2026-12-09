"""Cards de follow-up (bom dia / boa tarde / boa noite) no padrão Hernandes. Uso: python3 fu.py jobs.json outdir"""
import sys, json, os, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ed import F, fitf, SERIF, SERIFB
W, H = 1080, 1350
NAVY = (9, 26, 54); GOLD = (179, 144, 88); GOLDL = (214, 184, 128); PAPER = (247, 244, 238); WHITE = (255, 255, 255); MUTE = (120, 126, 140)
LOGO = Image.open('brand/logo_full.png').convert('RGBA'); LOGOD = Image.open('brand/logo_full_dark.png').convert('RGBA')
LOGO = LOGO.crop(LOGO.getchannel('A').getbbox()); LOGOD = LOGOD.crop(LOGOD.getchannel('A').getbbox())
WHY = 'POR QUE INVESTIR'
FOOT = 'WhatsApp (47) 92001-5396  ·  @imobiliariahernandes  ·  CRECI 11540J'

def cover(im, w, h, fx=0.5, fy=0.5, zoom=1.0):
    im = ImageOps.exif_transpose(im).convert('RGB'); s = max(w / im.width, h / im.height) * zoom
    im = im.resize((max(w, int(im.width * s)), max(h, int(im.height * s))), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))

def wrap(d, txt, font, maxw):
    out = []
    for para in txt.split('\n'):
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def rmask(w, h, r):
    m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255); return m.resize((w, h), Image.LANCZOS)

ICON = Image.open('brand/logo_icon.png').convert('RGBA'); ICOND = Image.open('brand/logo_icon_dark.png').convert('RGBA')
def logo(fr, dark_bg, x, y, h, center=False):
    """lockup horizontal: ícone H + HERNANDES / NEGÓCIOS IMOBILIÁRIOS"""
    ic = (ICOND if dark_bg else ICON).copy(); ic = ic.resize((int(ic.width * h / ic.height), h), Image.LANCZOS)
    d = ImageDraw.Draw(fr); f1 = F('InterDisplay-Black.otf', int(h * 0.40)); f2 = F(MONO_B, int(h * 0.17))
    t1, t2 = 'HERNANDES', 'NEGÓCIOS IMOBILIÁRIOS'
    tw = max(d.textlength(t1, font=f1) + len(t1) * h * 0.03, d.textlength(t2, font=f2)); total = ic.width + h * 0.22 + tw
    x0 = int(x - total / 2) if center else int(x)
    fr.alpha_composite(ic, (x0, int(y))); tx = x0 + ic.width + h * 0.22
    cx = tx
    for ch in t1: d.text((cx, y + h * 0.58), ch, font=f1, fill=WHITE if dark_bg else NAVY, anchor='ls'); cx += d.textlength(ch, font=f1) + h * 0.03
    d.text((tx + 2, y + h * 0.86), t2, font=f2, fill=GOLDL if dark_bg else GOLD, anchor='ls')

def grade(im, warm=0.0, bright=1.0, sat=1.0):
    im = ImageEnhance.Brightness(im).enhance(bright); im = ImageEnhance.Color(im).enhance(sat)
    if warm:
        r, g, b = im.split(); r = r.point(lambda v: min(255, int(v * (1 + 0.10 * warm)))); b = b.point(lambda v: int(v * (1 - 0.12 * warm))); im = Image.merge('RGB', (r, g, b))
    return im

def phrase_block(d, txt, x, y, maxw, col, hl, size=44):
    f = F('Inter-SemiBold.otf', size); lh = int(size * 1.32)
    for i, ln in enumerate(wrap(d, txt, f, maxw)): d.text((x, y + i * lh), ln, font=f, fill=col)
    return y + len(wrap(d, txt, f, maxw)) * lh

def icon(d, kind, cx, cy, col, r=26):
    if kind == 'dia':
        d.ellipse((cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55), fill=col)
        for k in range(8):
            a = k * math.pi / 4; d.line((cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8, cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * 1.15), fill=col, width=5)
    elif kind == 'tarde':
        d.pieslice((cx - r, cy - r * .6, cx + r, cy + r * 1.4), 180, 360, fill=col); d.line((cx - r * 1.4, cy + r * .45, cx + r * 1.4, cy + r * .45), fill=col, width=5)
    else:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col); d.ellipse((cx - r * .45, cy - r * 1.15, cx + r * 1.3, cy + r * .65), fill=NAVY)

def kicker(d, kind, txt, x, y, col):
    icon(d, kind, x + 22, y + 2, col, 20); d.text((x + 62, y + 14), txt, font=F(MONO_B, 26), fill=col, anchor='ls')

MONO_B = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'

def chip(fr, name, sub, x, y, dark):
    d = ImageDraw.Draw(fr); f1 = F('InterDisplay-Black.otf', 34); f2 = F('Inter-Medium.otf', 24)
    w = int(max(d.textlength(name, font=f1), d.textlength(sub, font=f2))) + 56; h = 104
    bg = Image.new('RGBA', (w, h), (*NAVY, 235) if not dark else (*PAPER, 240)); fr.alpha_composite(bg, (x, y)) if False else None
    m = rmask(w, h, 20); lay = Image.new('RGBA', (w, h), (*NAVY, 238) if not dark else (247, 244, 238, 242)); lay.putalpha(Image.eval(m, lambda v: int(v * (238 if not dark else 242) / 255)))
    fr.alpha_composite(lay, (x, y)); d = ImageDraw.Draw(fr)
    d.rectangle((x + 22, y + 22, x + 28, y + h - 22), fill=GOLD)
    d.text((x + 42, y + 48), name, font=f1, fill=WHITE if not dark else NAVY, anchor='ls'); d.text((x + 42, y + 82), sub, font=f2, fill=GOLDL if not dark else MUTE, anchor='ls')

def tag_ilustr(d, x, y, col):
    d.text((x, y), 'IMAGEM ILUSTRATIVA', font=F(MONO_B, 18), fill=col, anchor='rs')

def card_dia(job):
    fr = Image.new('RGBA', (W, H), (*PAPER, 255)); ph = cover(Image.open(job['img']), W - 80, 760, *job.get('crop', (0.5, 0.4, 1.0)))
    ph = grade(ph, 0.0, 1.04, 1.06); fr.paste(ph, (40, 40), rmask(W - 80, 760, 34))
    chip(fr, job['name'], job['sub'], 70, 680, False); d = ImageDraw.Draw(fr); tag_ilustr(d, W - 70, 86, WHITE)
    kicker(d, 'dia', 'BOM DIA', 70, 862, GOLD)
    d.text((70, 968), 'Bom dia!', font=F(SERIFB, 92), fill=NAVY, anchor='ls')
    d.text((70, 1030), job.get('why', WHY), font=F(MONO_B, 22), fill=GOLD, anchor='ls')
    y = phrase_block(d, job['phrase'], 70, 1046, W - 140, NAVY, GOLD, 38)
    d.line((70, 1222, W - 70, 1222), fill=(222, 214, 198), width=2)
    logo(fr, False, 70, 1244, 76); d.text((W - 70, 1278), 'WhatsApp (47) 92001-5396', font=F('Inter-SemiBold.otf', 24), fill=NAVY, anchor='rs')
    d.text((W - 70, 1310), '@imobiliariahernandes · CRECI 11540J', font=F('Inter-Regular.otf', 21), fill=MUTE, anchor='rs')
    return fr

def card_tarde(job):
    ph = cover(Image.open(job['img']), W, H, *job.get('crop', (0.5, 0.4, 1.0))); ph = grade(ph, 0.9, 1.0, 1.05)
    fr = ph.convert('RGBA'); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for yy in range(H):
        a = 0 if yy < 560 else int(min(1, (yy - 560) / 430) ** 1.3 * 246); gd.line((0, yy, W, yy), fill=(*NAVY, a))
    for yy in range(200): gd.line((0, yy, W, yy), fill=(*NAVY, int((1 - yy / 200) * 120)))
    fr.alpha_composite(g); d = ImageDraw.Draw(fr)
    kicker(d, 'tarde', 'BOA TARDE', 60, 78, GOLDL); tag_ilustr(d, W - 60, 90, (235, 235, 235))
    chip(fr, job['name'], job['sub'], 60, 690, False); d = ImageDraw.Draw(fr)
    d.text((60, 900), 'Boa tarde!', font=F(SERIFB, 92), fill=WHITE, anchor='ls')
    d.text((60, 962), job.get('why', WHY), font=F(MONO_B, 22), fill=GOLDL, anchor='ls')
    phrase_block(d, job['phrase'], 60, 980, W - 120, WHITE, GOLD, 38)
    logo(fr, True, W / 2, 1196, 80, center=True); d.text((W / 2, 1318), FOOT, font=F('Inter-Medium.otf', 22), fill=(220, 222, 230), anchor='ms')
    return fr

def card_noite(job):
    fr = Image.new('RGBA', (W, H), (*NAVY, 255)); d = ImageDraw.Draw(fr)
    import random; rnd = random.Random(7)
    for _ in range(70):
        x, y = rnd.randint(0, W), rnd.randint(0, 260); r = rnd.choice([1, 1, 2]); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, rnd.randint(60, 170)))
    kicker(d, 'noite', 'BOA NOITE', 60, 78, GOLDL)
    d.text((60, 214), 'Boa noite!', font=F(SERIFB, 96), fill=WHITE, anchor='ls')
    pw, phh = W - 120, 600; ph = cover(Image.open(job['img']), pw, phh, *job.get('crop', (0.5, 0.45, 1.0))); ph = grade(ph, 0.6, 0.97, 1.0)
    fr.paste(ph, (60, 262), rmask(pw, phh, 30)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle((60, 262, 60 + pw, 262 + phh), 30, outline=GOLD, width=3); tag_ilustr(d, W - 84, 300, WHITE)
    chip(fr, job['name'], job['sub'], 84, 262 + phh - 128, True); d = ImageDraw.Draw(fr)
    d.text((60, 930), job.get('why', WHY), font=F(MONO_B, 22), fill=GOLDL, anchor='ls')
    phrase_block(d, job['phrase'], 60, 950, W - 120, (236, 236, 242), GOLD, 40)
    d.line((60, 1186, W - 60, 1186), fill=(40, 58, 92), width=2)
    logo(fr, True, 60, 1214, 76); d.text((W - 60, 1250), 'WhatsApp (47) 92001-5396', font=F('Inter-SemiBold.otf', 24), fill=WHITE, anchor='rs')
    d.text((W - 60, 1284), '@imobiliariahernandes · CRECI 11540J', font=F('Inter-Regular.otf', 21), fill=(170, 176, 196), anchor='rs')
    return fr


def footer_light(fr, y=1236):
    d = ImageDraw.Draw(fr); d.line((70, y - 14, W - 70, y - 14), fill=(222, 214, 198), width=2)
    logo(fr, False, 70, y + 8, 76); d.text((W - 70, y + 42), 'WhatsApp (47) 92001-5396', font=F('Inter-SemiBold.otf', 24), fill=NAVY, anchor='rs')
    d.text((W - 70, y + 74), '@imobiliariahernandes · CRECI 11540J', font=F('Inter-Regular.otf', 21), fill=MUTE, anchor='rs')

def footer_dark(fr, y=1214):
    d = ImageDraw.Draw(fr); d.line((60, y - 28, W - 60, y - 28), fill=(40, 58, 92), width=2)
    logo(fr, True, 60, y, 76); d.text((W - 60, y + 36), 'WhatsApp (47) 92001-5396', font=F('Inter-SemiBold.otf', 24), fill=WHITE, anchor='rs')
    d.text((W - 60, y + 70), '@imobiliariahernandes · CRECI 11540J', font=F('Inter-Regular.otf', 21), fill=(170, 176, 196), anchor='rs')

def numbered(d, items, x, y, maxw, col_t, col_b, numcol, gap=34, ts=38, bs=28, numbg=None):
    ft = F('InterDisplay-Black.otf', ts); fb = F('Inter-Regular.otf', bs)
    for i, (t, b) in enumerate(items):
        if numbg: d.ellipse((x, y - 6, x + 64, y + 58), fill=numbg)
        d.text((x + 32, y + 26), str(i + 1), font=F(SERIFB, 44), fill=numcol, anchor='mm')
        tx = x + 92; lines = wrap(d, t, ft, maxw - 92)
        for k, ln in enumerate(lines): d.text((tx, y + k * int(ts * 1.15)), ln, font=ft, fill=col_t, anchor='lt')
        yy = y + len(lines) * int(ts * 1.15) + 8
        if b:
            bl = wrap(d, b, fb, maxw - 92)
            for k, ln in enumerate(bl): d.text((tx, yy + k * int(bs * 1.35)), ln, font=fb, fill=col_b, anchor='lt')
            yy += len(bl) * int(bs * 1.35)
        y = max(yy, y + 64) + gap
    return y

def card_bairro(job):
    fr = Image.new('RGBA', (W, H), (*PAPER, 255)); ph = cover(Image.open(job['img']), W, 470, *job.get('crop', (0.5, 0.5, 1.0))); ph = grade(ph, 0.2, 1.03, 1.05)
    fr.paste(ph, (0, 0)); g = Image.new('RGBA', (W, 470), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for yy in range(470): gd.line((0, yy, W, yy), fill=(*NAVY, int(max(0, (yy - 120) / 350) ** 1.1 * 240)))
    fr.alpha_composite(g); d = ImageDraw.Draw(fr); tag_ilustr(d, W - 60, 50, WHITE)
    d.text((70, 330), 'POR QUE MORAR NO', font=F(MONO_B, 28), fill=GOLDL, anchor='ls')
    d.text((70, 430), job['bairro'], font=fitf(d, job['bairro'], SERIFB, 104, W - 140), fill=WHITE, anchor='ls')
    y = numbered(d, job['items'], 70, 548, W - 140, NAVY, (70, 76, 92), WHITE, gap=46, ts=42, bs=31, numbg=NAVY)
    chip(fr, job['name'], job['sub'], 70, min(max(y + 20, 1010), 1078), False)
    if job.get('src'): ImageDraw.Draw(fr).text((70, 1206), 'Fonte: ' + job['src'], font=F('Inter-Regular.otf', 17), fill=MUTE, anchor='ls')
    footer_light(fr); return fr

def card_motivos(job):
    fr = Image.new('RGBA', (W, H), (*NAVY, 255)); ph = cover(Image.open(job['img']), W, 680, *job.get('crop', (0.5, 0.5, 1.0))); ph = grade(ph, 0.3, 1.0, 1.05)
    fr.paste(ph, (0, 0)); g = Image.new('RGBA', (W, 680), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for yy in range(680): gd.line((0, yy, W, yy), fill=(*NAVY, int(min(1, max(0, (yy - 330) / 230)) ** 0.8 * 255)))
    fr.alpha_composite(g); d = ImageDraw.Draw(fr); tag_ilustr(d, W - 60, 50, WHITE)
    d.text((60, 520), '3 motivos para', font=F(SERIFB, 64), fill=GOLDL, anchor='ls')
    d.text((60, 606), job.get('title', 'investir no ' + job['name']), font=fitf(d, job.get('title', 'investir no ' + job['name']), 'InterDisplay-Black.otf', 74, W - 120), fill=WHITE, anchor='ls')
    d.text((60, 652), job['sub'].upper(), font=F(MONO_B, 24), fill=GOLD, anchor='ls')
    numbered(d, job['items'], 60, 716, W - 120, WHITE, (196, 202, 220), NAVY, gap=38, ts=40, bs=30, numbg=GOLD)
    if job.get('src'): d.text((W - 60, 1166), 'Fonte: ' + job['src'], font=F('Inter-Regular.otf', 17), fill=(130, 140, 165), anchor='rs')
    footer_dark(fr); return fr

def card_sabia(job):
    ph = cover(Image.open(job['img']), W, H, *job.get('crop', (0.5, 0.5, 1.0))); ph = grade(ph, 0.2, 0.7, 0.85).filter(ImageFilter.GaussianBlur(1.5))
    fr = ph.convert('RGBA'); fr.alpha_composite(Image.new('RGBA', (W, H), (*NAVY, 150))); d = ImageDraw.Draw(fr)
    d.rounded_rectangle((60, 70, 380, 130), 30, fill=GOLD); d.text((220, 101), 'VOCÊ SABIA?', font=F('InterDisplay-Black.otf', 32), fill=NAVY, anchor='mm')
    y = 430 if job.get('big') else 470
    if job.get('big'):
        f = fitf(d, job['big'], 'InterDisplay-Black.otf', 190, W - 120); d.text((60, y), job['big'], font=f, fill=GOLDL, anchor='ls'); y += 30
        if job.get('unit'): d.text((64, y + 30), job['unit'], font=F(MONO_B, 30), fill=WHITE, anchor='ls'); y += 60
    f = F(SERIFB, 58); 
    for ln in wrap(d, job['head'], f, W - 120): y += 70; d.text((60, y), ln, font=f, fill=WHITE, anchor='ls')
    y += 40; d.rectangle((60, y, 160, y + 6), fill=GOLD); y += 40
    fb = F('Inter-Medium.otf', 38)
    for ln in wrap(d, job['body'], fb, W - 120): d.text((60, y), ln, font=fb, fill=(226, 230, 240), anchor='lt'); y += 52
    if job.get('name'): chip(fr, job['name'], job['sub'], 60, max(y + 40, 1010), False)
    d = ImageDraw.Draw(fr)
    if job.get('src'): d.text((60, 1150), 'Fonte: ' + job['src'], font=F('Inter-Regular.otf', 19), fill=(170, 178, 200), anchor='ls')
    footer_dark(fr); return fr

if __name__ == '__main__':
    jobs = json.load(open(sys.argv[1])); out = sys.argv[2]
    for j in jobs:
        fr = {'dia': card_dia, 'tarde': card_tarde, 'noite': card_noite, 'bairro': card_bairro, 'motivos': card_motivos, 'sabia': card_sabia}[j['theme']](j)
        p = os.path.join(out, j['file']); os.makedirs(os.path.dirname(p), exist_ok=True)
        fr.convert('RGB').save(p, quality=92, subsampling=0); print(p)

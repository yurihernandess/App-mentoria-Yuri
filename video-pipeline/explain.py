"""Explainers animados MCMV no padrao Hernandes (narracao do Yuri + animacao 2D).
Uso: python3 explain.py V1|V2|V3 out.mp4   (TEST=t1,t2,... gera so previa em tempo NOVO)"""
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import ed
from ed import F, fitf, clamp, PAPER, INK, GREY, RED, YEL, CARD, SERIF, SERIFB, MONO, MONOR
from engine import ease, W, H, FPS, ROOT
K, OUT = sys.argv[1], sys.argv[2]
BLK = 'InterDisplay-Black.otf'; BOLD = 'Inter-Bold.otf'; MED = 'Inter-Medium.otf'
GREEN = (46, 160, 90); WHITE = (255, 255, 255)

# ---------------- audio: palavras, cortes de pausa, mapa de tempo ----------------
TR = json.load(open('mcmv/tv.json'))[K]['words']
PATCH = {'V1': {14.8: 16.9, 52.9: 55.3}, 'V2': {52.6: 54.2}, 'V3': {}}[K]
EXCL = {'V1': [(36.4, 40.95)], 'V2': [(96.9, 999)], 'V3': []}[K]
words = []
for a, b, w in TR:
    a = PATCH.get(round(a, 1), a); b = max(b, a + 0.05)
    if any(x <= a < y for x, y in EXCL): continue
    words.append([a, b, w])
words.sort()
blocks = []
for a, b, w in words:
    s, e = max(0, a - 0.30), b + 0.28
    if blocks and s - blocks[-1][1] < 0.30: blocks[-1][1] = max(blocks[-1][1], e)
    else: blocks.append([s, e])
for x, y in EXCL:  # nao deixar o bloco invadir o trecho excluido
    for bl in blocks:
        if bl[0] < x < bl[1]: bl[1] = x
cum = []; acc = 0
for s, e in blocks: cum.append(acc); acc += e - s
BODY = acc
def M(t):
    for (s, e), c in zip(blocks, cum):
        if t < s: return c
        if t <= e: return c + t - s
    return BODY
def find(key, after=0.0):
    for a, b, w in words:
        if a >= after - 0.01 and w.lower().strip(',.?!«»').startswith(key.lower()): return a
    raise KeyError(key)
def T(key, after=0.0): return M(find(key, after))

# legendas: junta tokens de dinheiro ("R $ 3 .200" -> "R$ 3.200") e aplica correcoes
FIX = {'brusa': 'bruta', 'anote': 'me chama', 'Comenta,': 'Comenta', 'conta': 'conta'}
cap = []
for a, b, w in words:
    w = FIX.get(w, w)
    if cap and (w == '$' or (cap[-1][2] in ('R$',) and w[:1].isdigit()) or (w.startswith('.') and w[1:2].isdigit()) or w == '%'):
        sep = '' if w in ('$', '%') or w.startswith('.') else ' '
        cap[-1][2] += sep + w; cap[-1][1] = b; continue
    cap.append([a, b, w])
if K == 'V1':  # whisper ouviu "3.000" onde a fala e "treze mil"
    cap = [c for c in cap if not (67.5 < c[0] < 68.5)]; cap.append([67.6, 68.0, '13']); cap.append([68.0, 68.4, 'mil']); cap.sort()
if K == 'V2':
    for c in cap:
        if c[2] == 'conta' and c[0] > 94: c[2] = '«CONTA»'
for c in cap: c[2] = c[2].rstrip(',')
CAP = [(M(a), M(b), w) for a, b, w in cap]

# ---------------- primitivas de desenho ----------------
def E(t, k='out'): return ease(clamp(t), k)
def win(t, a, b, fi=0.35, fo=0.3):
    """opacidade de uma cena [a,b) com entrada/saida"""
    if t < a or t >= b: return 0.0
    return min(E((t - a) / fi), 1 - E((t - (b - fo)) / fo, 'io') if b - fo > a else 1)
def rgba(c, a): return tuple(c[:3]) + (int(255 * clamp(a)),)
def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def comp(fr, L, a):
    if a <= 0: return
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    fr.alpha_composite(L)
def ctext(d, x, y, s, font, fill, anchor='mm', **k): d.text((x, y), s, font=font, fill=fill, anchor=anchor, **k)
def person(d, cx, by, s, col, a=1.0):
    r = 34 * s; d.ellipse((cx - r, by - 230 * s, cx + r, by - 230 * s + 2 * r), fill=rgba((245, 210, 180), a), outline=rgba(INK, a), width=max(2, int(4 * s)))
    d.rounded_rectangle((cx - 58 * s, by - 150 * s, cx + 58 * s, by), int(40 * s), fill=rgba(col, a), outline=rgba(INK, a), width=max(2, int(4 * s)))
def house(d, cx, by, s, col=YEL, a=1.0, outline=INK, empty=False):
    w = 150 * s; h = 120 * s
    d.polygon([(cx - w * 0.62, by - h), (cx, by - h - 95 * s), (cx + w * 0.62, by - h)], fill=rgba(RED if not empty else PAPER, a), outline=rgba(outline, a))
    d.rectangle((cx - w / 2, by - h, cx + w / 2, by), fill=rgba(col if not empty else PAPER, a), outline=rgba(outline, a), width=max(2, int(5 * s)))
    if not empty: d.rectangle((cx - 22 * s, by - 62 * s, cx + 22 * s, by), fill=rgba(INK, a))
def building(d, cx, by, s, col=WHITE, a=1.0, dash=False):
    w, h = 130 * s, 260 * s
    d.rectangle((cx - w / 2, by - h, cx + w / 2, by), fill=rgba(col, a) if not dash else None, outline=rgba(INK, a), width=max(2, int(5 * s)))
    for r in range(5):
        for c in range(3):
            x0 = cx - w / 2 + 18 * s + c * 34 * s; y0 = by - h + 22 * s + r * 44 * s
            d.rectangle((x0, y0, x0 + 20 * s, y0 + 26 * s), fill=rgba((150, 190, 230), a) if not dash else None, outline=rgba(INK, a * (0.4 if dash else 1)))
def check(d, cx, cy, r, ok, a=1.0):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgba(GREEN if ok else RED, a))
    if ok: d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.38)], fill=rgba(WHITE, a), width=max(3, int(r * 0.22)), joint='curve')
    else:
        q = r * 0.4; d.line((cx - q, cy - q, cx + q, cy + q), fill=rgba(WHITE, a), width=max(3, int(r * 0.22))); d.line((cx - q, cy + q, cx + q, cy - q), fill=rgba(WHITE, a), width=max(3, int(r * 0.22)))
def pill(d, x, y, s, font, bg, fg, a=1.0, pad=22, h=None, anchor='l'):
    tw = d.textlength(s, font=font); h = h or font.size + 26
    x0 = x if anchor == 'l' else x - (tw + 2 * pad) / 2
    d.rounded_rectangle((x0, y, x0 + tw + 2 * pad, y + h), h // 2, fill=rgba(bg, a)); d.text((x0 + pad, y + h / 2), s, font=font, fill=rgba(fg, a), anchor='lm')
    return x0 + tw + 2 * pad
def hl_text(d, x, y, s, font, fg, hl, p, a=1.0, anchor='ls'):
    """texto com marca-texto que cresce (p 0..1)"""
    tw = d.textlength(s, font=font); x0 = x - tw / 2 if anchor == 'ms' else x
    if p > 0: d.rectangle((x0 - 10, y - font.size * 0.82, x0 - 10 + (tw + 20) * E(p, 'io'), y + font.size * 0.16), fill=rgba(hl, a))
    d.text((x, y), s, font=font, fill=rgba(fg, a), anchor=anchor)
def money(v): return f"R$ {v:,.0f}".replace(',', '.')
def count(t, a, d_, v0, v1): return v0 + (v1 - v0) * E((t - a) / d_, 'io')

# ---------------- legendas (3 estilos, um por video) ----------------
HOT = ('faixa', 'juros', 'joinville', 'fgts', 'patrimônio', 'aluguel', 'documentos', 'whatsapp', '«conta»', 'faixa.', 'análise', 'simulação', 'assinatura', 'chaves.')
def groups(n=3):
    gs, cur = [], []
    for c in CAP:
        cur.append(c)
        if len(cur) == n or c[2][-1:] in '.?!': gs.append(cur); cur = []
    if cur: gs.append(cur)
    return gs
GR3 = groups(3)
def cap_band(fr, t, y, dark=False):
    g = next((g for g in GR3 if g[0][0] - 0.05 <= t < g[-1][1] + 0.12), None)
    if not g: return
    d = ImageDraw.Draw(fr); ws = [w.upper().strip('.?!') for _, _, w in g]; f = F(BLK, 64)
    wd = [d.textlength(w, font=f) for w in ws]; tot = sum(wd) + 20 * (len(ws) - 1)
    if tot > W - 120: f = F(BLK, 50); wd = [d.textlength(w, font=f) for w in ws]; tot = sum(wd) + 20 * (len(ws) - 1)
    x = W / 2 - tot / 2
    for (a, b, _), w, ww in zip(g, ws, wd):
        on = t >= a - 0.05; cur = on and t < b + 0.1
        if cur: d.rounded_rectangle((x - 12, y - 46, x + ww + 12, y + 40), 12, fill=YEL); d.text((x, y), w, font=f, fill=INK, anchor='lm')
        else: d.text((x, y), w, font=f, fill=(INK if not dark else WHITE) if on else ((185, 185, 180) if not dark else (110, 110, 110)), anchor='lm')
        x += ww + 20
def cap_pop(fr, t, y):
    w = next((c for c in CAP if c[0] - 0.04 <= t < max(c[1], c[0] + 0.3) + 0.05), None)
    if not w: return
    d = ImageDraw.Draw(fr); s0 = w[2].upper().strip('.?!,'); k = E((t - w[0] + 0.04) / 0.12, 'back')
    f = fitf(d, s0, BLK, int(112 * (0.82 + 0.18 * k)), W - 140)
    hot = any(ch.isdigit() for ch in s0) or s0.lower() in HOT
    d.text((W / 2, y), s0, font=f, fill=YEL if hot else WHITE, anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0))
SENT = []
for c in CAP:
    if not SENT or SENT[-1][-1][2][-1:] in '.?!' or len(SENT[-1]) >= 9: SENT.append([])
    SENT[-1].append(c)
def cap_sub(fr, t, y):
    g = next((g for g in SENT if g[0][0] - 0.1 <= t < g[-1][1] + 0.25), None)
    if not g: return
    d = ImageDraw.Draw(fr); f = F(BOLD, 44); lines = [[]]
    for c in g:
        if d.textlength(' '.join(x[2] for x in lines[-1] + [c]), font=f) > W - 200: lines.append([])
        lines[-1].append(c)
    bh = 66 * len(lines) + 30; d.rounded_rectangle((70, y - bh / 2, W - 70, y + bh / 2), 26, fill=(17, 17, 17, 235))
    for i, ln in enumerate(lines):
        yy = y - bh / 2 + 15 + 33 + i * 66; s = ' '.join(x[2] for x in ln); x = W / 2 - d.textlength(s, font=f) / 2
        for a, b, w in ln:
            col = YEL if a - 0.05 <= t < b + 0.1 else (WHITE if t >= a else (130, 130, 130))
            d.text((x, yy), w, font=f, fill=col, anchor='lm'); x += d.textlength(w + ' ', font=f)

# ---------------- moldura comum ----------------
LG = Image.open(ROOT + '/brand/logo_full.png').convert('RGBA'); LG.thumbnail((330, 250), Image.LANCZOS)
LGD = Image.open(ROOT + '/brand/logo_full_dark.png').convert('RGBA'); LGD.thumbnail((330, 250), Image.LANCZOS)
def frame_top(fr, t, ep, chap, dark=False):
    d = ImageDraw.Draw(fr); fg = WHITE if dark else INK
    d.text((60, 70), '@imobiliariahernandes', font=F(MONO, 24), fill=(160, 160, 156) if not dark else (150, 150, 150))
    pill(d, W - 60 - d.textlength(f'MCMV SEM ENROLAÇÃO · {ep}', font=F(MONO, 22)) - 44, 54, f'MCMV SEM ENROLAÇÃO · {ep}', F(MONO, 22), INK if not dark else YEL, YEL if not dark else INK)
    d.rounded_rectangle((60, 120, W - 60, 128), 4, fill=(220, 219, 214) if not dark else (50, 50, 52)); d.rounded_rectangle((60, 120, 60 + (W - 120) * clamp(t / BODY), 128), 4, fill=RED)
    if chap: d.text((60, 175), chap.upper(), font=F(MONO, 26), fill=RED)

def end_card(t, style, cta, sub, legal):
    bgc = {'paper': PAPER, 'dark': CARD, 'yel': YEL}[style]; fg = WHITE if style == 'dark' else INK
    fr = Image.new('RGBA', (W, H), bgc + (255,))
    if style == 'paper': ed.dots(fr)
    d = ImageDraw.Draw(fr); a = E(t / 0.5)
    lg = (LGD if style == 'dark' else LG).copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v * a))); fr.alpha_composite(lg, ((W - lg.width) // 2, 420))
    b = E((t - 0.3) / 0.45, 'back')
    if b > 0:
        f = F(BLK, 84); s1, s2 = cta; w1 = d.textlength(s1, font=f); fb = F(SERIFB, 92); w2 = d.textlength(s2, font=fb); x = W / 2 - (w1 + w2) / 2; y = 900
        d.text((x, y), s1, font=f, fill=fg, anchor='ls'); d.rectangle((x + w1 - 8, y - 78, x + w1 + (w2 + 16) * clamp(b), y + 16), fill=WHITE if style == 'yel' else YEL); d.text((x + w1, y), s2, font=fb, fill=INK, anchor='ls')
        d.text((W / 2, y + 80), sub, font=fitf(d, sub, BLK, 42, W - 140), fill=fg, anchor='ms')
    c = E((t - 0.7) / 0.4)
    if c > 0:
        pill(d, W / 2, 1120, 'WhatsApp (47) 92001-5396', F(BLK, 50), GREEN, WHITE, c, pad=40, h=104, anchor='m')
        d.text((W / 2, 1320), '@imobiliariahernandes · CRECI 11540J', font=F('Inter-SemiBold.otf', 32), fill=rgba(fg, c), anchor='ms')
        for j, ln in enumerate(legal.split('\n')): d.text((W / 2, 1700 + j * 34), ln, font=F('Inter-Regular.otf', 25), fill=rgba(GREY if style != 'dark' else (140, 140, 140), c), anchor='ms')
    return fr

# =============================== V1 · ELEVADOR DE RENDA ===============================
def v1_scenes():
    s = dict(hook=(0, T('Em')), why=(T('Em'), T('conta')), renda=(T('conta'), T('Até')), elev=(T('Até'), T('Para')),
             rules=(T('Para'), T('Quer')), cta=(T('Quer'), BODY))
    k = dict(f1=T('Até'), f2=T('3', 31.9) - 0.1, menor=T('menores'), jlle=T('Joinville'), f3=T('5', 55.0), f4=T('E', 66.0), cl=T('classe'), i600=T('600'),
             r1=T('imóvel', 78.5), r2=T('financiamento', 80.0), r3=T('FGTS', 84), soma=T('Somando'), casado=T('casado'), soma2=T('Soma'), valor=T('valor'), juros=T('juros', 13), faixaw=T('FAIXA', 96), whats=T('WhatsApp', 98))
    return s, k
FAIXAS = [('1', 3200, 'Até R$ 3.200'), ('2', 5000, 'R$ 3.200 a R$ 5.000'), ('3', 9600, 'R$ 5.000 a R$ 9.600'), ('4', 13000, 'R$ 9.600 a R$ 13.000')]
def v1_frame(t, S, K_):
    fr = Image.new('RGBA', (W, H), PAPER + (255,)); ed.dots(fr); d = ImageDraw.Draw(fr)
    chap = {'hook': '', 'why': '01 · Por que importa', 'renda': '02 · A regra', 'elev': '03 · As 4 faixas', 'rules': '04 · Pra entrar', 'cta': '05 · Sua simulação'}
    cur = next((n for n, (a, b) in S.items() if a <= t < b), 'cta')
    frame_top(fr, t, '01', chap[cur])
    # HOOK
    a = win(t, *S['hook'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L); tt = t - S['hook'][0]
        f = F(BLK, 120); g.text((W / 2, 470), 'EM QUAL', font=f, fill=rgba(INK, a), anchor='ms')
        hl_text(g, W / 2, 610, 'FAIXA', F(BLK, 150), INK, YEL, (tt - 0.3) / 0.5, a, 'ms')
        g.text((W / 2, 720), 'você entra?', font=F(SERIF, 96), fill=rgba(RED, a), anchor='ms')
        bob = math.sin(tt * 3) * 10; house(g, W / 2, 1300 + bob, 1.9, YEL, a)
        for i, (dx, dy) in enumerate([(-220, -380), (0, -470), (220, -380)]):
            q = E((tt - 0.5 - i * 0.2) / 0.3, 'back'); ctext(g, W / 2 + dx, 1300 + dy + bob, '?', F(BLK, int(110 * q) + 1), rgba(RED, a * clamp(q)))
        comp(fr, L, 1)
    # WHY: a faixa define imovel + juros
    a = win(t, *S['why'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L); tt = t - S['why'][0]
        g.text((W / 2, 420), 'A sua faixa define:', font=F(BLK, 76), fill=rgba(INK, a), anchor='ms')
        for i, (lab, at, ic) in enumerate([('O VALOR DO IMÓVEL', K_['valor'], 'h'), ('OS JUROS', K_['juros'], '%')]):
            q = E((t - at + 0.15) / 0.4, 'back')
            if q <= 0: continue
            y = 560 + i * 420; g.rounded_rectangle((110, y, W - 110, y + 340), 36, fill=rgba(WHITE, a), outline=rgba(INK, a), width=5)
            if ic == 'h': house(g, 280, y + 290, 1.0, YEL, a)
            else: g.ellipse((190, y + 80, 370, y + 260), fill=rgba(YEL, a), outline=rgba(INK, a), width=5); ctext(g, 280, y + 170, '%', F(BLK, 110), rgba(INK, a))
            g.text((420, y + 170), lab, font=fitf(g, lab, BLK, 62, W - 560), fill=rgba(INK, a * clamp(q)), anchor='lm')
        comp(fr, L, 1)
    # RENDA: soma da familia
    a = win(t, *S['renda'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L); tt = t - S['renda'][0]
        g.text((W / 2, 400), 'RENDA BRUTA', font=F(BLK, 96), fill=rgba(INK, a), anchor='ms'); g.text((W / 2, 480), 'da família, por mês', font=F(SERIF, 64), fill=rgba(RED, a), anchor='ms')
        q1 = E(tt / 0.4, 'back'); q2 = E((t - K_['soma2']) / 0.4, 'back')
        person(g, 330, 1060, 1.6 * max(q1, 0.01), (90, 140, 210), a);
        if q2 > 0: ctext(g, W / 2, 900, '+', F(BLK, 160), rgba(RED, a * clamp(q2))); person(g, 750, 1060, 1.6 * q2, (230, 140, 160), a)
        q3 = E((t - K_['soma2'] - 0.6) / 0.5, 'io')
        if q3 > 0:
            g.rounded_rectangle((150, 1130, 150 + (W - 300) * q3, 1240), 24, fill=rgba(INK, a));
            if q3 > 0.6: ctext(g, W / 2, 1185, 'SOMA DE QUEM COMPRA JUNTO', F(BLK, 44), rgba(YEL, a))
        q4 = E((t - K_['casado'] + 0.6) / 0.4, 'back')
        if q4 > 0: check(g, 250, 1350, 44, True, a); g.text((320, 1350), 'Não precisa ser casado', font=F(BLK, 58), fill=rgba(INK, a * clamp(q4)), anchor='lm')
        comp(fr, L, 1)
    # ELEVADOR
    a = win(t, *S['elev'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        x0, x1, yb, yt = 80, 220, 1500, 330; ys = lambda v: yb - (yb - yt) * v / 13000
        g.rounded_rectangle((x0 - 14, yt - 30, x1 + 14, yb + 14), 30, fill=rgba(WHITE, a), outline=rgba(INK, a), width=6)
        steps = [(K_['f1'], 3200), (K_['f2'], 5000), (K_['f3'], 9600), (K_['f4'], 13000)]
        lvl = 0; act = -1
        for i, (at, v) in enumerate(steps):
            if t >= at: lvl = count(t, at, 0.9, steps[i - 1][1] if i else 0, v); act = i
        if lvl > 0: g.rounded_rectangle((x0, ys(lvl), x1, yb), 18, fill=rgba(RED if act < 2 else (INK if act == 3 else (230, 120, 40)), a))
        for i, (n, v, lab) in enumerate(FAIXAS):
            y = ys(v); on = i <= act
            g.line((x1 + 14, y, x1 + 40, y), fill=rgba(INK, a), width=5)
            g.text((x0 + (x1 - x0) / 2, y + 40), f'F{n}', font=F(BLK, 40), fill=rgba(WHITE if on and lvl >= v - 1 else (200, 200, 196), a), anchor='mm')
            g.text((x1 + 50, y), money(v), font=F(MONO, 26), fill=rgba(INK if on else (190, 190, 186), a), anchor='lm')
        if act >= 0:  # cartao da faixa ativa
            n, v, lab = FAIXAS[act]; at = steps[act][0]; q = E((t - at) / 0.45, 'back')
            cx0, cy0, cx1, cy1 = 470, 470, W - 50, 1480
            L2 = layer(); h = ImageDraw.Draw(L2)
            h.rounded_rectangle((cx0, cy0, cx1, cy1), 40, fill=(17, 17, 17, 255))
            h.text((cx0 + 50, cy0 + 70), 'FAIXA', font=F(MONO, 34), fill=(160, 160, 160), anchor='lm')
            h.text((cx0 + 50, cy0 + 300), n, font=F(BLK, 230), fill=YEL, anchor='ls')
            h.text((cx0 + 50, cy0 + 360), 'Renda familiar', font=F(MED, 34), fill=(170, 170, 170), anchor='lm')
            h.text((cx0 + 50, cy0 + 415), lab, font=fitf(h, lab, BLK, 50, cx1 - cx0 - 100), fill=WHITE, anchor='lm')
            items = {0: [], 1: [('Menores juros do programa', K_['menor']), ('Joinville: imóvel até', K_['jlle']), ('R$ 255 mil', K_['jlle'] + 1.2)],
                     2: [('Juros abaixo do mercado', T('juros', 59)), ('Imóvel até', T('imóvel', 62)), ('R$ 400 mil', T('400') - 0.2)],
                     3: [('Classe média', K_['cl']), ('Imóvel até', T('imóvel', 71.5)), ('R$ 600 mil', K_['i600'] - 0.2)]}[act]
            if act == 0 and t >= K_['f2'] - 0.01: items = []
            y = cy0 + 530
            for txt_, at2 in items:
                p = E((t - at2 + 0.1) / 0.35)
                if p <= 0: continue
                big = txt_.startswith('R$')
                if big: hl_text(h, cx0 + 50, y + 60, txt_, F(BLK, 92), INK, YEL, p, 1); y += 130
                else:
                    if not txt_.endswith('até'): check(h, cx0 + 78, y + 10, 26, True, p)
                    h.text((cx0 + (118 if not txt_.endswith('até') else 50), y + 10), txt_, font=fitf(h, txt_, BOLD, 42, cx1 - cx0 - 160), fill=rgba(WHITE, p), anchor='lm'); y += 90
            if q < 1: L2 = L2.resize((W, H)).transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -int(160 * (1 - q))))
            comp(L, L2, clamp(q) * a)
        g.text((60, 1560), 'Renda bruta familiar mensal · regras MCMV 2026', font=F(MONOR, 22), fill=rgba(GREY, a))
        comp(fr, L, 1)
    # REGRAS
    a = win(t, *S['rules'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        g.text((100, 420), 'Pra entrar,', font=F(BLK, 96), fill=rgba(INK, a)); g.text((100, 530), 'três regras.', font=F(SERIF, 90), fill=rgba(RED, a))
        rows = [('Ter imóvel no seu nome', K_['r1'], False, ''), ('Ter financiamento habitacional ativo', K_['r2'], False, ''), ('FGTS: 3 anos de carteira', K_['r3'], True, 'somando todos os empregos')]
        for i, (lab, at, ok, sub) in enumerate(rows):
            q = E((t - at + 0.3) / 0.4, 'back')
            if q <= 0: continue
            y = 740 + i * 250; g.rounded_rectangle((90, y, W - 90, y + 200), 30, fill=rgba(WHITE, a), outline=rgba(INK, a), width=5)
            check(g, 190, y + 100, 56 * clamp(q), ok, a)
            g.text((280, y + (80 if sub else 100)), lab, font=fitf(g, lab, BLK, 50, W - 420), fill=rgba(INK, a), anchor='lm')
            if sub and t >= K_['soma'] - 0.2: g.text((280, y + 145), sub, font=F(MED, 36), fill=rgba(GREY, a), anchor='lm')
            if not ok: g.text((W - 130, y + 30), 'NÃO PODE', font=F(MONO, 22), fill=rgba(RED, a), anchor='ra')
        comp(fr, L, 1)
    # CTA
    a = win(t, S['cta'][0], BODY + 1, fo=0.01)
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        g.text((W / 2, 470), 'Sua faixa exata', font=F(BLK, 90), fill=rgba(INK, a), anchor='ms'); g.text((W / 2, 570), 'e quanto você financia', font=F(SERIF, 76), fill=rgba(RED, a), anchor='ms')
        q = E((t - K_['faixaw'] + 0.4) / 0.4, 'back')
        if q > 0:
            g.rounded_rectangle((120, 720, W - 120, 900), 40, fill=rgba(WHITE, a), outline=rgba(INK, a), width=5)
            g.text((180, 810), 'Comente:', font=F(MED, 46), fill=rgba(GREY, a), anchor='lm')
            typed = 'FAIXA'[:int(clamp((t - K_['faixaw']) / 0.6) * 5 + 0.999)]
            hl_text(g, 420, 840, typed, F(BLK, 96), INK, YEL, 1 if typed else 0, a)
        q2 = E((t - K_['whats'] + 0.3) / 0.4, 'back')
        if q2 > 0: pill(g, W / 2, 1000, 'ou me chama no WhatsApp', F(BLK, 52), GREEN, WHITE, a * clamp(q2), pad=40, h=110, anchor='m')
        comp(fr, L, 1)
    cap_band(fr, t, 1720)
    return fr

# =============================== V2 · PLACAR ===============================
def v2_scenes():
    s = dict(hook=(0, T('Imagina')), calc=(T('Imagina'), T('Só')), r1=(T('Só'), T('se', 54)), r2=(T('se', 54), T('E', 69)), r3=(T('E', 69), T('Financiar', 82)), fim=(T('Financiar', 82), T('Quer')), cta=(T('Quer'), BODY))
    k = dict(serah=T('Será'), dir=T('Vamos'), p250=T('250'), parc=T('Parcela'), m360=T('360'), calc=T('calculadora'), dois=T('Parece'), infl=T('inflação'), hoje=T('320'), leve=T('parcela', 49),
             alug=T('aluguel', 56), tot=T('468'), nada=T('nada'), prazo=T('prazo'), fgts=T('FGTS', 74), dec=T('13'), extra=T('extra'), quita=T('quita'), pat=T('patrimônio'), conta=T('conta', 94), cust=T('custo'))
    return s, k
def scoreboard(fr, t, K_, S):
    d = ImageDraw.Draw(fr); y = 230
    d.rounded_rectangle((60, y, W - 60, y + 150), 28, fill=(28, 28, 30))
    d.text((100, y + 45), 'CONTA DO MEDO', font=F(MONO, 24), fill=(255, 120, 100), anchor='lm')
    v = 504000 if t >= K_['calc'] else 0
    s = money(count(t, K_['calc'], 1.0, 0, 504000)) if t >= K_['calc'] else '—'
    d.text((100, y + 105), s, font=F(BLK, 58), fill=WHITE, anchor='lm')
    if t >= S['r1'][0]:  # risco progressivo
        p = E((t - S['r1'][0]) / 0.6, 'io'); tw = d.textlength(s, font=F(BLK, 58)); d.line((96, y + 105, 96 + (tw + 10) * p, y + 105), fill=RED, width=8)
    d.text((W - 100, y + 45), 'RODADAS', font=F(MONO, 24), fill=(170, 170, 170), anchor='rm')
    for i, (key, lab) in enumerate([('r1', 'TEMPO'), ('r2', 'ALUGUEL'), ('r3', 'PRAZO')]):
        on = t >= S[key][0]; x = W - 100 - (2 - i) * 150
        d.rounded_rectangle((x - 135, y + 78, x, y + 128), 25, fill=YEL if on else (55, 55, 58)); d.text((x - 67, y + 103), lab, font=F(MONO, 20), fill=INK if on else (130, 130, 130), anchor='mm')
def v2_frame(t, S, K_):
    fr = Image.new('RGBA', (W, H), CARD + (255,)); d = ImageDraw.Draw(fr)
    chap = {'hook': '', 'calc': 'A conta do medo', 'r1': 'Rodada 1 · O tempo', 'r2': 'Rodada 2 · O aluguel', 'r3': 'Rodada 3 · O prazo', 'fim': 'O placar', 'cta': 'Com os seus números'}
    cur = next((n for n, (a, b) in S.items() if a <= t < b), 'cta')
    frame_top(fr, t, '02', '', dark=True)
    if cur != 'hook': scoreboard(fr, t, K_, S); ImageDraw.Draw(fr).text((60, 440), chap[cur].upper(), font=F(MONO, 28), fill=YEL)
    a = win(t, *S['hook'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L); tt = t - S['hook'][0]
        g.text((W / 2, 420), 'Quem financia', font=F(BLK, 100), fill=rgba(WHITE, a), anchor='ms'); g.text((W / 2, 530), 'paga dois apês?', font=F(SERIF, 96), fill=rgba(YEL, a), anchor='ms')
        q = E((tt - 0.4) / 0.5, 'back'); building(g, 380, 1300, 1.7 * max(q, .01), WHITE, a)
        q2 = E((tt - 1.0) / 0.5, 'back')
        if q2 > 0: building(g, 700, 1300, 1.7 * q2, (60, 60, 64), a, dash=True); ctext(g, 700, 1300 - 230 * q2, '?', F(BLK, int(150 * q2) + 1), rgba(RED, a))
        q3 = E((t - K_['serah']) / 0.35, 'back')
        if q3 > 0: g.rounded_rectangle((W / 2 - 230, 1420, W / 2 + 230, 1560), 30, fill=rgba(RED, a)); ctext(g, W / 2, 1490, 'SERÁ?', F(BLK, int(90 * q3) + 1), rgba(WHITE, a))
        comp(fr, L, 1)
    a = win(t, *S['calc'])
    if a > 0:  # calculadora
        L = layer(); g = ImageDraw.Draw(L)
        g.rounded_rectangle((170, 540, W - 170, 1420), 50, fill=rgba((235, 235, 230), a), outline=rgba(WHITE, a), width=4)
        g.rounded_rectangle((220, 590, W - 220, 820), 26, fill=rgba((40, 52, 40), a))
        rows = [('Apartamento', 'R$ 250 mil', K_['p250']), ('Parcela', 'R$ 1.400', K_['parc']), ('× meses', '360', K_['m360'])]
        for i, (l, v, at) in enumerate(rows):
            q = E((t - at + 0.1) / 0.3)
            if q > 0: y = 880 + i * 110; g.text((240, y), l, font=F(MED, 44), fill=rgba(INK, a * q), anchor='lm'); g.text((W - 240, y), v, font=F(BLK, 58), fill=rgba(INK, a * q), anchor='rm')
        if t >= K_['calc']: g.text((W - 260, 730), money(count(t, K_['calc'], 1.0, 0, 504000)), font=F(MONO, 76), fill=rgba((160, 255, 160), a), anchor='rm')
        else: g.text((W - 260, 730), '0', font=F(MONO, 76), fill=rgba((160, 255, 160), a), anchor='rm')
        q = E((t - K_['dois']) / 0.4, 'back')
        if q > 0:
            g.rounded_rectangle((170, 1460, W - 170, 1580), 30, fill=rgba(RED, a)); ctext(g, W / 2, 1520, '= 2 APARTAMENTOS?', F(BLK, int(60 * q) + 1), rgba(WHITE, a))
        comp(fr, L, 1)
    a = win(t, *S['r1'])
    if a > 0:  # inflacao: moeda encolhe
        L = layer(); g = ImageDraw.Draw(L)
        q = E((t - K_['infl'] + 0.2) / 0.4)
        g.text((W / 2, 600), 'Dinheiro de épocas diferentes', font=F(BLK, 58), fill=rgba(WHITE, a), anchor='ms')
        if q > 0: pill(g, W / 2, 650, 'inflação de 5% ao ano', F(MONO, 30), YEL, INK, a * q, anchor='m')
        p = E((t - K_['infl'] - 0.8) / (max(0.5, K_['hoje'] - K_['infl'] - 0.8)), 'io')
        r = 230 - 140 * p; cx, cy = W / 2 + 0 * p, 1050
        g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgba((240, 200, 60), a), outline=rgba(WHITE, a), width=6)
        val = int(count(t, K_['infl'] + 0.8, max(0.5, K_['hoje'] - K_['infl'] - 0.8), 1400, 320))
        ctext(g, cx, cy, f'R$ {val:,}'.replace(',', '.'), F(BLK, max(30, int(r * 0.42))), rgba(INK, a))
        g.line((160, 1380, W - 160, 1380), fill=rgba((90, 90, 90), a), width=6); g.line((160, 1380, 160 + (W - 320) * p, 1380), fill=rgba(YEL, a), width=8)
        g.text((160, 1430), 'HOJE', font=F(MONO, 28), fill=rgba(WHITE, a)); g.text((W - 160, 1430), 'DAQUI A 30 ANOS', font=F(MONO, 28), fill=rgba(WHITE, a), anchor='ra')
        if t >= K_['leve'] - 0.2: pill(g, W / 2, 1490, 'A PARCELA FICA MAIS LEVE', F(BLK, 44), YEL, INK, a * E((t - K_['leve'] + 0.2) / 0.3), anchor='m')
        g.text((W / 2, 1610), 'Poder de compra em valores de hoje · simulação ilustrativa', font=F(MONOR, 22), fill=rgba((130, 130, 130), a), anchor='ms')
        comp(fr, L, 1)
    a = win(t, *S['r2'])
    if a > 0:  # aluguel acumulando
        L = layer(); g = ImageDraw.Draw(L)
        g.text((W / 2, 600), 'Não financiou? Mora onde?', font=F(BLK, 60), fill=rgba(WHITE, a), anchor='ms')
        p = E((t - K_['alug']) / max(0.5, K_['tot'] - K_['alug']), 'io') if t >= K_['alug'] else 0
        for i in range(30):
            if i / 30 > p: break
            x = 150 + (i % 10) * 80; y = 1180 - (i // 10) * 120
            g.rounded_rectangle((x, y, x + 64, y + 96), 10, fill=rgba((255, 120, 100), a)); g.text((x + 32, y + 48), '1', font=F(BLK, 30), fill=rgba(WHITE, a), anchor='mm')
        g.text((150, 1330), 'cada bloco = 1 ano de aluguel de R$ 1.300', font=F(MONOR, 26), fill=rgba((170, 170, 170), a))
        g.text((W / 2, 780), money(468000 * p), font=F(BLK, 120), fill=rgba((255, 120, 100), a), anchor='ms')
        q = E((t - K_['nada'] + 0.3) / 0.4, 'back')
        if q > 0:
            house(g, W / 2, 1600, 1.0, a=a, outline=WHITE, empty=True); g.text((W / 2 + 160, 1540), 'R$ 0', font=F(BLK, 70), fill=rgba(WHITE, a * clamp(q)), anchor='lm')
            g.text((W / 2 + 160, 1600), 'no seu nome', font=F(MED, 36), fill=rgba((170, 170, 170), a * clamp(q)), anchor='lm')
        comp(fr, L, 1)
    a = win(t, *S['r3'])
    if a > 0:  # prazo encolhe com amortizacao
        L = layer(); g = ImageDraw.Draw(L)
        g.text((W / 2, 600), '30 anos é o prazo máximo.', font=F(BLK, 58), fill=rgba(WHITE, a), anchor='ms'); g.text((W / 2, 680), 'Não uma obrigação.', font=F(SERIF, 64), fill=rgba(YEL, a), anchor='ms')
        hits = [(K_['fgts'], 'FGTS'), (K_['dec'], '13º'), (K_['extra'], 'EXTRA')]; cut = sum(0.16 * E((t - at - 0.3) / 0.4, 'io') for at, _ in hits)
        x0, x1, y = 140, W - 140, 1100; xe = x1 - (x1 - x0) * cut
        g.rounded_rectangle((x0, y, x1, y + 90), 20, outline=rgba((90, 90, 90), a), width=4); g.rounded_rectangle((x0, y, xe, y + 90), 20, fill=rgba(YEL, a))
        g.text((x0, y + 140), 'HOJE', font=F(MONO, 28), fill=rgba(WHITE, a)); g.text((x1, y + 140), '30 ANOS', font=F(MONO, 28), fill=rgba((130, 130, 130), a), anchor='ra')
        for i, (at, lab) in enumerate(hits):
            q = E((t - at) / 0.35, 'back')
            if q <= 0: continue
            cx = 300 + i * 240; pill(g, cx, 850, lab, F(BLK, 44), WHITE, INK, a * clamp(q), anchor='m'); g.line((cx, 930, xe + 10 if i == 2 else cx + 120, 1090), fill=rgba(WHITE, a * clamp(q)), width=5)
        if t >= K_['quita'] - 0.1: pill(g, W / 2, 1330, 'QUITA ANTES, PAGA MENOS JUROS', F(BLK, 44), GREEN, WHITE, a * E((t - K_['quita'] + 0.1) / 0.3), anchor='m')
        comp(fr, L, 1)
    a = win(t, *S['fim'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        g.text((W / 2, 620), 'Os dois têm custo.', font=F(BLK, 76), fill=rgba(WHITE, a), anchor='ms')
        for i, (lab, col, res, ic) in enumerate([('ALUGUEL', (255, 120, 100), 'R$ 0 de patrimônio', 0), ('FINANCIAMENTO', YEL, 'Imóvel no seu nome', 1)]):
            q = E((t - S['fim'][0] - 0.4 - i * 0.6) / 0.4, 'back')
            if q <= 0: continue
            y = 760 + i * 380; g.rounded_rectangle((90, y, W - 90, y + 320), 34, fill=rgba((28, 28, 30), a), outline=rgba(col, a), width=5)
            g.text((150, y + 70), lab, font=F(MONO, 30), fill=rgba(col, a), anchor='lm'); g.text((150, y + 180), res, font=fitf(g, res, BLK, 66, W - 480), fill=rgba(WHITE, a), anchor='lm')
            house(g, W - 230, y + 270, 0.9, YEL, a, outline=WHITE, empty=not ic)
        q = E((t - K_['pat'] + 0.2) / 0.4)
        if q > 0: hl_text(g, W / 2, 1600, 'Um vira patrimônio.', F(SERIFB, 80), INK, YEL, q, a, 'ms')
        comp(fr, L, 1)
    a = win(t, S['cta'][0], BODY + 1, fo=0.01)
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        g.text((W / 2, 640), 'Quer ver essa conta', font=F(BLK, 80), fill=rgba(WHITE, a), anchor='ms'); g.text((W / 2, 740), 'com os seus números?', font=F(SERIF, 76), fill=rgba(YEL, a), anchor='ms')
        q = E((t - K_['conta'] + 0.5) / 0.4, 'back')
        if q > 0:
            g.rounded_rectangle((120, 880, W - 120, 1060), 40, fill=rgba(WHITE, a)); g.text((180, 970), 'Comente:', font=F(MED, 46), fill=rgba(GREY, a), anchor='lm')
            hl_text(g, 420, 1000, 'CONTA'[:int(clamp((t - K_['conta']) / 0.6) * 5 + 0.999)], F(BLK, 96), INK, YEL, 1, a)
            pill(g, W / 2, 1150, 'ou me chama no WhatsApp', F(BLK, 52), GREEN, WHITE, a * clamp(q), pad=40, h=110, anchor='m')
        comp(fr, L, 1)
    if cur in ('hook',): cap_pop(fr, t, 1720)
    else: cap_pop(fr, t, 1760)
    return fr

# =============================== V3 · TRILHA ===============================
def v3_scenes():
    s = dict(hook=(0, T('Primeiro')), trail=(T('Primeiro'), T('O', 46.4)), cta=(T('O', 46.4), BODY))
    k = dict(oi=T('Oi'), mostrar=T('mostrar'), s1=T('análise'), s2=T('simulação'), s3=T('escolhe'), s4=T('assinatura'), s5=T('chaves'), entrada=T('entrada'), parcela=T('parcela'), fgts=T('FGTS'),
             bolso=T('bolso'), docs=T('documentos', 48), wa=T('WhatsApp', 50), esp=T('esperando'), libera=T('libera'), faixa=T('faixa'))
    return s, k
STOPS = [('Análise de crédito', 's1', 'quanto o banco libera + sua faixa'), ('Simulação', 's2', 'entrada · parcela · FGTS'), ('Escolha do imóvel', 's3', 'o que cabe no seu bolso'),
         ('Assinatura', 's4', 'contrato assinado'), ('Chaves', 's5', 'acompanhar até a entrega')]
def v3_frame(t, S, K_):
    fr = Image.new('RGBA', (W, H), YEL + (255,)); d = ImageDraw.Draw(fr)
    frame_top(fr, t, '03', '')
    a = win(t, *S['hook'])
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L); tt = t - S['hook'][0]
        g.text((W / 2, 470), 'Me cadastrei.', font=F(BLK, 112), fill=rgba(INK, a), anchor='ms')
        hl_text(g, W / 2, 610, 'E agora?', F(SERIFB, 120), INK, WHITE, (tt - 0.4) / 0.5, a, 'ms')
        q = E((tt - 0.3) / 0.5, 'back'); px, py = W / 2, 1120
        g.rounded_rectangle((px - 190 * q, py - 340 * q, px + 190 * q, py + 340 * q), int(50 * q) + 1, fill=rgba(INK, a))
        g.rounded_rectangle((px - 165 * q, py - 300 * q, px + 165 * q, py + 300 * q), int(30 * q) + 1, fill=rgba(WHITE, a))
        if q > 0.9:
            check(g, px, py - 80, 80, True, a); g.text((px, py + 70), 'Cadastro', font=F(BLK, 52), fill=rgba(INK, a), anchor='mm'); g.text((px, py + 130), 'recebido', font=F(SERIF, 48), fill=rgba(RED, a), anchor='mm')
        q2 = E((t - K_['mostrar']) / 0.4, 'back')
        if q2 > 0: pill(g, W / 2, 1500, '4 passos até as chaves', F(BLK, 50), INK, YEL, a * clamp(q2), pad=40, h=104, anchor='m')
        comp(fr, L, 1)
    a = win(t, S['trail'][0], BODY + 1, fo=0.01)
    if a > 0:
        L = layer(); g = ImageDraw.Draw(L)
        pts = [(170, 1540), (330, 1290), (170, 1040), (330, 790), (250, 540)]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for k in range(0, 40, 2):
                u0, u1 = k / 40, (k + 1) / 40
                g.line((x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0, x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1), fill=rgba(INK, a * 0.35), width=8)
        act = -1
        for i, (lab, key, sub) in enumerate(STOPS):
            if t >= K_[key] - 0.15: act = i
        if act >= 1:  # caminho percorrido
            for i in range(act):
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]; p = E((t - K_[STOPS[i + 1][1]] + 0.15) / 0.5, 'io')
                g.line((x0, y0, x0 + (x1 - x0) * p, y0 + (y1 - y0) * p), fill=rgba(INK, a), width=12)
        for i, ((x, y), (lab, key, sub)) in enumerate(zip(pts, STOPS)):
            on = i <= act; q = E((t - K_[key] + 0.15) / 0.4, 'back') if on else 0
            r = 58 + 10 * clamp(q) * (1 if i == act else 0)
            g.ellipse((x - r, y - r, x + r, y + r), fill=rgba(INK if on else WHITE, a), outline=rgba(INK, a), width=6)
            if i < 4: ctext(g, x, y, str(i + 1), F(BLK, 56), rgba(YEL if on else INK, a))
            else:  # chave
                g.ellipse((x - 26, y - 30, x + 6, y + 2), outline=rgba(YEL if on else INK, a), width=8); g.line((x - 2, y - 2, x + 30, y + 30), fill=rgba(YEL if on else INK, a), width=8)
            tx = 440; anc = 'l'; ty = y
            col = INK if on else (120, 120, 60)
            g.text((tx, ty - 24), lab, font=F(BLK, 58), fill=rgba(col, a), anchor=anc + 'm')
            if on: g.text((tx, ty + 36), sub, font=F(MED, 36), fill=rgba(INK, a * clamp(q)), anchor=anc + 'm')
        dim = 1 - 0.75 * E((t - S['cta'][0]) / 0.5) if t >= S['cta'][0] else 1
        comp(fr, L, dim)
    if t >= S['cta'][0]:
        q = E((t - S['cta'][0]) / 0.5, 'back'); L = layer(); g = ImageDraw.Draw(L); y0 = 560 + int(120 * (1 - clamp(q)))
        g.rounded_rectangle((90, y0, W - 90, y0 + 760), 44, fill=INK)
        g.ellipse((W / 2 - 70, y0 + 60, W / 2 + 70, y0 + 200), fill=YEL); ctext(g, W / 2, y0 + 130, '1', F(BLK, 90), INK)
        g.text((W / 2, y0 + 270), 'O PRIMEIRO PASSO', font=F(MONO, 30), fill=(170, 170, 170), anchor='mm')
        g.text((W / 2, y0 + 370), 'Mande seus', font=F(BLK, 84), fill=WHITE, anchor='mm')
        hl_text(g, W / 2, y0 + 495, 'documentos', F(SERIFB, 96), INK, YEL, (t - K_['docs'] + 0.2) / 0.4, 1, 'ms')
        q2 = E((t - K_['wa'] + 0.2) / 0.4, 'back')
        if q2 > 0: pill(g, W / 2, y0 + 580, 'aqui no WhatsApp', F(BLK, 52), GREEN, WHITE, clamp(q2), pad=40, h=110, anchor='m')
        comp(fr, L, clamp(q))
    cap_sub(fr, t, 1760)
    return fr

# ---------------- render ----------------
CFG = {'V1': (v1_scenes, v1_frame, ('Comente ', '«FAIXA»'), 'que eu faço a sua simulação', 'paper',
              'Regras do Minha Casa Minha Vida 2026 · teto de imóvel de Joinville.\nSujeito a análise de crédito e às regras do programa.'),
       'V2': (v2_scenes, v2_frame, ('Comente ', '«CONTA»'), 'que eu faço a conta com os seus números', 'dark',
              'Valores ilustrativos, sem reajustes e sem juros.\nSimulação real sujeita a análise de crédito.'),
       'V3': (v3_scenes, v3_frame, ('Mande seus ', 'documentos'), 'que eu já começo a sua análise', 'yel',
              'Sujeito a análise de crédito e às regras do programa.')}[K]
SC, FRAME, CTA, SUB, STY, LEGAL = CFG; S, K_ = SC()
END = 3.6; TOTAL = BODY + END
def make(t):
    if t < BODY: return FRAME(t, S, K_)
    return end_card(t - BODY, STY, CTA, SUB, LEGAL)
if os.environ.get('TEST'):
    ts = [float(x) for x in os.environ['TEST'].split(',')]
    ims = [make(t).convert('RGB').resize((360, 640)) for t in ts]; sh = Image.new('RGB', (360 * len(ims), 640))
    for i, im in enumerate(ims): sh.paste(im, (i * 360, 0))
    sh.save(OUT + '.test.jpg'); print('BODY', round(BODY, 2), {k: (round(a, 1), round(b, 1)) for k, (a, b) in S.items()}); sys.exit()
# audio: concatena os blocos e trata a voz
src = f'mcmv/clean/{K}.wav'; vo = OUT + '.vo.wav'  # src: RNNoise + máscara de fala (clean.py)
parts = ''.join(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e - s - 0.04:.3f}:d=0.04[a{i}];" for i, (s, e) in enumerate(blocks))
cat = ''.join(f'[a{i}]' for i in range(len(blocks))) + f'concat=n={len(blocks)}:v=0:a=1[c];'
chain = "highpass=f=80,lowpass=f=12000,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=2.5,agate=threshold=0.01:ratio=2:range=0.25:attack=3:release=60,acompressor=ratio=3.5:threshold=-22dB:attack=5:release=90:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', parts + cat + f'[c]{chain},apad=whole_dur={TOTAL}[o]', '-map', '[o]', '-ar', '48000', '-t', f'{TOTAL:.3f}', vo], check=True)
vf = OUT + '.v.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', vo, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', vf], stdin=subprocess.PIPE)
n = int(round(TOTAL * FPS)); QC = []
for i in range(n):
    t = i / FPS; fr = make(t).convert('RGB'); enc.stdin.write(fr.tobytes())
    if i % (FPS * 3) == 0: QC.append(fr.resize((216, 384)))
enc.stdin.close(); enc.wait()
cols = 12; rows = math.ceil(len(QC) / cols); sh = Image.new('RGB', (216 * cols, 384 * rows), 'white')
for i, q in enumerate(QC): sh.paste(q, ((i % cols) * 216, (i // cols) * 384))
sh.save(OUT + '.qc.jpg')
subprocess.run(['python3', 'music.py', vf, OUT, 'chill', str(END), '-', '-', '-30'], check=True)
os.remove(vf); os.remove(vo)
json.dump({'blocks': blocks, 'body': BODY}, open(OUT + '.map.json', 'w'))
print(OUT, 'total', round(TOTAL, 2))

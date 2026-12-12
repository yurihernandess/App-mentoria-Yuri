"""Kit Operacao Bate o Sino com identidade Hernandes (stories 1080x1920 e carrossel 1080x1350)."""
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(D)
OUT = f'{D}/out'; os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
def fl(n, s): return ImageFont.truetype(F + n, s)
NAVY = (9, 26, 54); NAVY2 = (4, 12, 28); GOLD = (179, 144, 88); GOLD_L = (226, 196, 138); WHITE = (255, 255, 255); CREAM = (244, 236, 220)
LOGO = Image.open(f'{ROOT}/brand/logo_full_dark.png').convert('RGBA')
ICON = Image.open(f'{ROOT}/brand/logo_icon_dark.png').convert('RGBA')
I = f'{D}/img/'
UN = [  # nome, preco, unidade, torre, condicao, foto
    ('URBAN AZALÉIA', '325', '304', '1', 'itbi', 'u-019-057.jpg'),
    ('URBAN BAVIERA', '325', '805', '2', 'itbi', 'u-021-085.jpg'),
    ('FLORATTA URBAN CLUB', '360', '403', '2', 'itbi', 'u-017-029.jpg'),
    ('POLINÉSIA URBAN CLUB', '361', '502', '3', 'itbi', 'u-016-015.jpg'),
    ('DRESDEN URBAN CLUB', '390', '506', '1', '10x', 'v-022-001.jpg'),
    ('TORRES DO GLÓRIA', '399', '602', '3', 'itbi', 'u-018-043.jpg'),
    ('EVOLUTION URBAN CLUB', '441', '108', '1', 'itbi', 'u-020-071.jpg'),
    ('SUPREME HOME CLUB', '699', '1203', '1', 'ultima', 'u-015-001.jpg'),
]
COND = {'itbi': 'ITBI E REGISTRO GRÁTIS*', '10x': 'ITBI E REGISTRO EM 10X DIRETO COM A RÔGGA*', 'ultima': 'PRONTO PRA MORAR'}
COND_LEGAL = {'itbi': 'ITBI e registro grátis em unidades financiadas.', '10x': 'ITBI e registro em 10x direto com a Rôgga em unidades financiadas.', 'ultima': 'Última unidade disponível.'}


def bg(w, h, seed=1):
    y = Image.linear_gradient('L').resize((w, h))
    im = Image.composite(Image.new('RGB', (w, h), NAVY2), Image.new('RGB', (w, h), NAVY), y)
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = random.Random(seed)
    for _ in range(46):  # bokeh dourado discreto
        x, yy, s = r.randint(0, w), r.randint(0, h), r.randint(6, 46)
        d.ellipse((x - s, yy - s, x + s, yy + s), fill=GOLD_L + (r.randint(10, 38),))
    lay = lay.filter(ImageFilter.GaussianBlur(6))
    im = im.convert('RGBA'); im.alpha_composite(lay)
    for _ in range(70):  # brilhos pequenos
        x, yy = r.randint(0, w), r.randint(0, h); a = r.randint(60, 170)
        ImageDraw.Draw(im).ellipse((x - 2, yy - 2, x + 2, yy + 2), fill=GOLD_L + (a,))
    ImageDraw.Draw(im).rectangle((26, 26, w - 27, h - 27), outline=GOLD + (150,), width=2)
    return im


def T(im, xy, s, font, fill, anchor='mm', spacing=8):
    ImageDraw.Draw(im).multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=spacing, align='center')


def fit(s, name, size, maxw):
    while fl(name, size).getlength(s) > maxw and size > 20: size -= 2
    return fl(name, size)


def bell(im, cx, cy, s, col=GOLD_L):
    d = ImageDraw.Draw(im)
    d.ellipse((cx - s * 0.16, cy - s * 0.62, cx + s * 0.16, cy - s * 0.38), outline=col, width=max(3, int(s * 0.06)))
    pts = []
    for i in range(41):
        t = i / 40; y = cy - s * 0.45 + t * s * 0.85
        half = s * (0.18 + 0.32 * t ** 1.8)
        pts.append((cx - half, y))
    pts += [(2 * cx - x, y) for x, y in reversed(pts)]
    d.polygon(pts, fill=col)
    d.rounded_rectangle((cx - s * 0.56, cy + s * 0.36, cx + s * 0.56, cy + s * 0.46), int(s * 0.05), fill=col)
    d.ellipse((cx - s * 0.11, cy + s * 0.44, cx + s * 0.11, cy + s * 0.64), fill=col)


def pill(im, cx, cy, s, font, fg=GOLD_L, fill=None, outline=GOLD, padx=34, h=None):
    d = ImageDraw.Draw(im); w = font.getlength(s) + 2 * padx; h = h or font.size + 34
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h // 2, fill=fill, outline=outline, width=3)
    T(im, (cx, cy), s, font, fg)


def logo(im, cx, y, w):
    l = LOGO.copy(); l.thumbnail((w, w)); im.alpha_composite(l, (int(cx - l.width / 2), int(y)))
    return l.height


def photo(im, path, box, rad=34):
    x0, y0, x1, y1 = box; ph = ImageOps.fit(Image.open(path).convert('RGB'), (x1 - x0, y1 - y0), Image.LANCZOS)
    m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), rad, fill=255)
    im.paste(ph, (x0, y0), m); ImageDraw.Draw(im).rounded_rectangle(box, rad, outline=GOLD, width=4)
    T(im, (x1 - 16, y1 - 18), 'Imagem ilustrativa', fl('Inter-Medium.otf', 20), (255, 255, 255), 'rs')


def footer(im, legal, y=None):
    w, h = im.size; y = y or h - 150
    T(im, (w / 2, y), legal, fl('Inter-Regular.otf', 21), (175, 182, 200), spacing=6)
    T(im, (w / 2, h - 66), 'WhatsApp (47) 92001-5396  ·  @imobiliariahernandes  ·  CRECI 11540J', fl('Inter-SemiBold.otf', 25), GOLD_L)


def kicker(im, y):
    w = im.size[0]
    pill(im, w / 2, y, 'OPERAÇÃO BATE O SINO · RÔGGA', fl('Inter-ExtraBold.otf', 30))


def wrap_legal(s, n=74):
    out, line = [], ''
    for word in s.split():
        if len(line) + len(word) + 1 > n: out.append(line); line = word
        else: line = (line + ' ' + word).strip()
    out.append(line); return '\n'.join(out)


EVENT_LEGAL0 = 'Evento da Rôgga em 19/12, das 9h às 21h, no Centreventos Cau Hansen, Joinville. Estacionamento gratuito.\nCondições da Operação Bate o Sino conforme regulamento da Rôgga. Sujeitas a análise de crédito e disponibilidade.'


EVENT_LEGAL = wrap_legal(EVENT_LEGAL0.replace(chr(10),' '), 80)

# ---------- STORIES 1080x1920 ----------
def st_convite():
    im = bg(1080, 1920, 3); logo(im, 540, 90, 300); kicker(im, 420)
    bell(im, 540, 600, 150)
    T(im, (540, 830), '19/12', fl('InterDisplay-Black.otf', 250), WHITE)
    T(im, (540, 990), '9H ÀS 21H', fl('InterDisplay-ExtraBold.otf', 70), GOLD_L)
    T(im, (540, 1070), 'Centreventos Cau Hansen · Joinville', fl('Inter-SemiBold.otf', 40), CREAM)
    ImageDraw.Draw(im).line((340, 1150, 740, 1150), fill=GOLD, width=3)
    T(im, (540, 1265), 'VÁ COM A HERNANDES\nE CHEGUE COM O CRÉDITO\nJÁ ANALISADO', fl('InterDisplay-Black.otf', 62), WHITE, spacing=14)
    T(im, (540, 1440), 'Quem chega aprovado escolhe a unidade primeiro.', fl('Inter-Medium.otf', 36), CREAM)
    pill(im, 540, 1580, 'COMENTA  SINO', fl('InterDisplay-Black.otf', 58), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=60, h=120)
    footer(im, EVENT_LEGAL, 1720); return im


def st_parcela():
    im = bg(1080, 1920, 5); logo(im, 540, 80, 250); kicker(im, 370)
    T(im, (540, 500), 'APÊS COM PARCELAS A PARTIR DE', fl('Inter-ExtraBold.otf', 40), CREAM)
    T(im, (540, 640), 'R$ 990*', fl('InterDisplay-Black.otf', 210), GOLD_L)
    photo(im, I + 'u-021-085.jpg', (90, 790, 990, 1380))
    T(im, (540, 1450), 'Joinville · 8 empreendimentos Rôgga em condição especial', fl('Inter-SemiBold.otf', 34), WHITE)
    pill(im, 540, 1570, 'COMENTA  SINO', fl('InterDisplay-Black.otf', 58), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=60, h=120)
    footer(im, wrap_legal('*Parcela de referência: Urban Baviera, unidade 805, torre 2. Valor sujeito a análise de crédito e condições da Operação Bate o Sino, conforme regulamento da Rôgga. Imagem ilustrativa.', 80), 1710)
    return im


def st_tabela():
    im = bg(1080, 1920, 7); logo(im, 540, 70, 230); kicker(im, 340)
    T(im, (540, 450), 'TABELA DE NATAL', fl('InterDisplay-Black.otf', 92), WHITE)
    T(im, (540, 535), 'Unidades a partir de', fl('Inter-Medium.otf', 36), CREAM)
    d = ImageDraw.Draw(im); y = 600
    for i, (n, p, u, t, c, _) in enumerate(UN):
        d.rounded_rectangle((80, y, 1000, y + 106), 20, fill=(16, 38, 74, 255) if i % 2 == 0 else (12, 30, 60, 255), outline=(GOLD + (120,)) if c == 'ultima' else None, width=2)
        T(im, (115, y + 40), n, fl('Inter-ExtraBold.otf', 34), WHITE, 'lm')
        T(im, (115, y + 80), ('ÚLTIMA UNIDADE · PRONTA' if c == 'ultima' else 'ITBI + registro em 10x' if c == '10x' else 'ITBI + registro grátis') + f'  ·  unid. {u}', fl('Inter-Medium.otf', 24), GOLD_L, 'lm')
        T(im, (970, y + 53), f'R$ {p} mil', fl('InterDisplay-Black.otf', 52), GOLD_L, 'rm')
        y += 118
    pill(im, 540, 1630, 'COMENTA  SINO', fl('InterDisplay-Black.otf', 54), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=60, h=112)
    footer(im, 'Valores das unidades indicadas. ITBI e registro em unidades financiadas.\nCondições da Operação Bate o Sino conforme regulamento da Rôgga. Sujeito a disponibilidade.', 1745)
    return im


def st_contagem(label, big, sub):
    im = bg(1080, 1920, 11 + len(big)); logo(im, 540, 90, 300); kicker(im, 420)
    bell(im, 540, 590, 120)
    T(im, (540, 760), label, fl('InterDisplay-ExtraBold.otf', 64), CREAM)
    T(im, (540, 960), big, fit(big, 'InterDisplay-Black.otf', 330, 900), GOLD_L)
    T(im, (540, 1150), sub, fl('InterDisplay-ExtraBold.otf', 54), WHITE, spacing=12)
    T(im, (540, 1330), 'Garanta sua análise de crédito com a Hernandes\nantes do evento e chegue pronto pra escolher.', fl('Inter-Medium.otf', 36), CREAM, spacing=10)
    pill(im, 540, 1530, 'COMENTA  SINO', fl('InterDisplay-Black.otf', 58), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=60, h=120)
    footer(im, EVENT_LEGAL, 1700); return im


# ---------- CARROSSEL 1080x1350 ----------
def fd_capa():
    im = bg(1080, 1350, 21); logo(im, 540, 60, 230); kicker(im, 320)
    T(im, (540, 470), 'O NATAL DA RÔGGA\nCHEGOU EM JOINVILLE', fl('InterDisplay-Black.otf', 74), WHITE, spacing=14)
    T(im, (540, 640), 'Unidades a partir de', fl('Inter-Medium.otf', 38), CREAM)
    T(im, (540, 740), 'R$ 325 MIL*', fl('InterDisplay-Black.otf', 130), GOLD_L)
    T(im, (540, 860), '+ ITBI e registro grátis em unidades financiadas*', fl('Inter-SemiBold.otf', 34), WHITE)
    T(im, (540, 980), '19/12 · 9h às 21h · Centreventos Cau Hansen', fl('Inter-ExtraBold.otf', 38), GOLD_L)
    T(im, (540, 1080), 'ARRASTA PRO LADO  →', fl('Inter-ExtraBold.otf', 34), CREAM)
    footer(im, '*Urban Azaléia unid. 304 e Urban Baviera unid. 805. Condições conforme regulamento da Rôgga.', 1220); return im


def fd_unid(n, p, u, t, c, f):
    im = bg(1080, 1350, hash(n) % 99); kicker(im, 90)
    photo(im, I + f, (70, 160, 1010, 760))
    T(im, (540, 830), n, fit(n, 'InterDisplay-Black.otf', 72, 940), WHITE)
    T(im, (540, 905), 'Última unidade por' if c == 'ultima' else 'Unidades a partir de', fl('Inter-Medium.otf', 36), CREAM)
    T(im, (540, 1000), f'R$ {p} MIL*', fl('InterDisplay-Black.otf', 118), GOLD_L)
    pill(im, 540, 1110, COND[c], fit(COND[c], 'Inter-ExtraBold.otf', 30, 860), fg=WHITE, outline=GOLD)
    footer(im, wrap_legal(f'*Unidade {u}, torre {t}{"" if c == "ultima" else ", Joinville"}. {COND_LEGAL[c]} Condições da Operação Bate o Sino conforme regulamento da Rôgga. Imagem ilustrativa.', 86), 1205)
    return im


def fd_cta():
    im = bg(1080, 1350, 33); logo(im, 540, 70, 300)
    bell(im, 540, 470, 110)
    T(im, (540, 640), 'COMO GARANTIR\nA SUA UNIDADE', fl('InterDisplay-Black.otf', 78), WHITE, spacing=12)
    steps = ['Comenta SINO ou chama no WhatsApp', 'A gente faz sua análise de crédito antes', 'No dia 19, você chega pronto pra escolher']
    for i, s in enumerate(steps):
        y = 830 + i * 105
        ImageDraw.Draw(im).ellipse((120, y - 36, 192, y + 36), fill=GOLD_L)
        T(im, (156, y), str(i + 1), fl('InterDisplay-Black.otf', 44), NAVY)
        T(im, (222, y), s, fl('Inter-SemiBold.otf', 38), WHITE, 'lm')
    footer(im, 'Evento Rôgga · 19/12 · 9h às 21h · Centreventos Cau Hansen, Joinville.', 1210); return im


if __name__ == '__main__':
    S = {'story_01_convite': st_convite(), 'story_02_parcela_990': st_parcela(), 'story_03_tabela': st_tabela(),
         'story_04_faltam_10': st_contagem('FALTAM', '10', 'DIAS PRA OPERAÇÃO\nBATE O SINO'),
         'story_05_faltam_7': st_contagem('FALTA', '1 SEMANA', 'PRA OPERAÇÃO\nBATE O SINO'),
         'story_06_faltam_3': st_contagem('FALTAM', '3', 'DIAS. JÁ FEZ SUA\nANÁLISE DE CRÉDITO?'),
         'story_07_amanha': st_contagem('É', 'AMANHÃ', 'SÁBADO, 19/12\n9H ÀS 21H'),
         'story_08_hoje': st_contagem('É', 'HOJE', 'ATÉ 21H NO\nCENTREVENTOS CAU HANSEN')}
    C = {'feed_00_capa': fd_capa()}
    for i, u in enumerate(UN): C[f'feed_{i + 1:02d}_{u[0].split()[0].lower() if u[0].split()[0] != "URBAN" else u[0].split()[1].lower()}'] = fd_unid(*u)
    C['feed_09_como_garantir'] = fd_cta()
    for k, v in {**S, **C}.items(): v.convert('RGB').save(f'{OUT}/{k}.jpg', quality=93)
    print(len(S) + len(C), 'pecas')

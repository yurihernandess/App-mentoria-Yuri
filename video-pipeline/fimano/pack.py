"""Pack Fim de Ano Hernandes: feed 1080x1350 e stories 1080x1920, dois publicos (sair do aluguel / investidor).
Sem nome de construtora nas artes (regra de anuncio). So dados confirmados em material oficial."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sino'))
import kit as K
from PIL import Image, ImageDraw

D = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(D)
OUT = f'{D}/out'; os.makedirs(OUT, exist_ok=True)
fl, T, pill, photo, logo, bell, fit = K.fl, K.T, K.pill, K.photo, K.logo, K.bell, K.fit
NAVY, GOLD, GOLD_L, WHITE, CREAM = K.NAVY, K.GOLD, K.GOLD_L, K.WHITE, K.CREAM
SI = f'{SP}/sino/img/'; FI = f'{SP}/fu/img/'
CONTACT = 'WhatsApp (47) 92001-5396  ·  @imobiliariahernandes  ·  CRECI 11540J'
AUD = {'aluguel': 'SAIR DO ALUGUEL', 'invest': 'PARA INVESTIR'}

LEG_ITBI = ('Valor da unidade {u}, torre {t}, na campanha de fim de ano da incorporadora (evento em 19/12). '
            'ITBI e registro grátis em unidades financiadas, conforme regulamento. Sujeito a análise de crédito e disponibilidade. Imagem ilustrativa.')
LEG_10X = ('Valor da unidade {u}, torre {t}, na campanha de fim de ano da incorporadora (evento em 19/12). '
           'ITBI e registro em 10x direto com a incorporadora em unidades financiadas, conforme regulamento. Sujeito a análise de crédito e disponibilidade. Imagem ilustrativa.')
LEG_ULT = ('Unidade {u}, torre {t}, na campanha de fim de ano da incorporadora (evento em 19/12). Última unidade, pronta. '
           'Conforme regulamento. Sujeito a análise de crédito e disponibilidade. Imagem ilustrativa.')
LEG_CP = ('Condição de lançamento divulgada pela incorporadora em 17/11/2026: entrada de R$ 20.000 + 37 parcelas + 3 balões de R$ 5.000 + financiamento. '
          'Sujeita a alteração de tabela, análise de crédito e disponibilidade. Imagem ilustrativa.')

# nome, aud, preco grande, linha de condicao, legal, foto, gancho
PROD = [
    ('Urban Azaléia', 'aluguel', 'R$ 325 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='304', t='1'), SI + 'u-019-057.jpg', 'Clube completo a partir de R$ 325 mil.'),
    ('Urban Baviera', 'aluguel', 'R$ 325 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='805', t='2'), SI + 'u-021-085.jpg', 'Saia do aluguel com a condição de fechamento do ano.'),
    ('Floratta Urban Club', 'aluguel', 'R$ 360 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='403', t='2'), SI + 'u-017-029.jpg', 'Clube no condomínio, parcela no lugar do aluguel.'),
    ('Polinésia Urban Club', 'aluguel', 'R$ 361 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='502', t='3'), SI + 'u-016-015.jpg', 'Comece 2027 com o seu apê encaminhado.'),
    ('Dresden Urban Club', 'aluguel', 'R$ 390 MIL*', 'ITBI E REGISTRO EM 10X*', LEG_10X.format(u='506', t='1'), SI + 'v-022-001.jpg', 'Custos de cartório parcelados em 10x.'),
    ('Torres do Glória', 'aluguel', 'R$ 399 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='602', t='3'), SI + 'u-018-043.jpg', 'Condição de fim de ano no bairro Glória.'),
    ('Evolution Urban Club', 'aluguel', 'R$ 441 MIL*', 'ITBI E REGISTRO GRÁTIS*', LEG_ITBI.format(u='108', t='1'), SI + 'u-020-071.jpg', 'Sem ITBI e registro para pagar na compra financiada.'),
    ('Home Club Costa Park', 'aluguel', 'R$ 389.999*', 'SUÍTE + 1 · ENTRADA R$ 20 MIL*', LEG_CP, FI + 'inovar_costa-park_noite.jpg', 'Suíte + 1 no Costa e Silva, com piscina aquecida.'),
    ('Home Club Costa Park', 'aluguel', 'R$ 474.999*', 'SUÍTE + 2 · ENTRADA R$ 20 MIL*', LEG_CP, FI + 'inovar_costa-park_dia.jpg', 'Espaço para a família crescer, no Costa e Silva.'),
    ('Home Club Costa Park', 'invest', 'R$ 279.999*', 'STUDIO · ENTRADA R$ 20 MIL*', LEG_CP, FI + 'inovar_costa-park_lazer.jpg', 'Studio com academia, coworking e piscina aquecida.'),
    ('Supreme Home Club', 'invest', 'R$ 699 MIL*', 'ÚLTIMA UNIDADE · PRONTA*', LEG_ULT.format(u='1203', t='1'), SI + 'u-015-001.jpg', 'Pronto: compre e já pode morar ou alugar.'),
]


def base(h, seed):
    im = K.bg(1080, h, seed); return im


def top(im, aud=None):
    l = K.ICON.copy(); l.thumbnail((92, 92)); im.alpha_composite(l, (64, 58))
    T(im, (172, 84), 'HERNANDES', fl('InterDisplay-ExtraBold.otf', 34), WHITE, 'lm')
    T(im, (172, 120), 'NEGÓCIOS IMOBILIÁRIOS', fl('Inter-SemiBold.otf', 18), GOLD_L, 'lm')
    if aud:
        f = fl('Inter-ExtraBold.otf', 26); w = f.getlength(AUD[aud]) + 56
        pill(im, 1016 - w / 2, 100, AUD[aud], f, fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=28, h=58)


def legal(im, s, y, n=86, size=20):
    T(im, (540, y), K.wrap_legal(s, n), fl('Inter-Regular.otf', size), (170, 178, 198), spacing=5)


def foot(im):
    h = im.size[1]
    T(im, (540, h - 64), CONTACT, fl('Inter-SemiBold.otf', 25), GOLD_L)


def lines(im, items, y0, gap, x=110, num=True, fs=38, sub=None):
    for i, s in enumerate(items):
        y = y0 + i * gap
        if num:
            ImageDraw.Draw(im).ellipse((x, y - 34, x + 68, y + 34), fill=GOLD_L)
            T(im, (x + 34, y), str(i + 1), fl('InterDisplay-Black.otf', 40), NAVY)
        else:
            ImageDraw.Draw(im).ellipse((x + 22, y - 12, x + 46, y + 12), fill=GOLD_L)
        t, b = s if isinstance(s, tuple) else (s, None)
        if b:
            T(im, (x + 100, y - 20), t, fl('Inter-ExtraBold.otf', fs), WHITE, 'lm')
            T(im, (x + 100, y + 24), b, fl('Inter-Regular.otf', 28), CREAM, 'lm')
        else:
            T(im, (x + 100, y), t, fl('Inter-SemiBold.otf', fs), WHITE, 'lm')


# ---------- CONCEITO ----------
def capa(h):
    im = base(h, 11); top(im); s = 0 if h == 1350 else 285
    bell(im, 540, 300 + s, 140)
    pill(im, 540, 500 + s, 'FIM DE ANO · CONDIÇÕES ESPECIAIS', fl('Inter-ExtraBold.otf', 28))
    T(im, (540, 690 + s), 'DEZEMBRO É O MÊS\nDAS MELHORES\nCONDIÇÕES', fl('InterDisplay-Black.otf', 84), WHITE, spacing=10)
    T(im, (540, 900 + s), 'As construtoras correm para fechar a meta do ano.\nQuem está pronto, aproveita.', fl('Inter-Medium.otf', 34), CREAM, spacing=10)
    y = 1020 + s
    pill(im, 300, y, 'SAIR DO ALUGUEL', fl('Inter-ExtraBold.otf', 30), fg=NAVY, fill=GOLD_L, outline=GOLD_L)
    pill(im, 780, y, 'INVESTIR', fl('Inter-ExtraBold.otf', 30), fg=NAVY, fill=GOLD_L, outline=GOLD_L)
    T(im, (540, y + 90), 'Os dois têm a sua melhor janela agora.', fl('Inter-SemiBold.otf', 30), GOLD_L)
    foot(im); return im


def porque(h):
    im = base(h, 12); top(im); s = 0 if h == 1350 else 285
    pill(im, 540, 250 + s, 'POR QUE COMPRAR EM DEZEMBRO', fl('Inter-ExtraBold.otf', 28))
    T(im, (540, 380 + s), 'O FIM DO ANO\nJOGA A SEU FAVOR', fl('InterDisplay-Black.otf', 76), WHITE, spacing=8)
    lines(im, [('Meta do ano', 'Construtoras querem fechar dezembro vendendo.'),
               ('Campanhas de fim de ano', 'Tabelas especiais e custos de cartório facilitados.'),
               ('Quem chega pronto, escolhe', 'Com crédito analisado, você pega a melhor unidade.')],
          600 + s, 150, fs=38)
    T(im, (540, 1100 + s), 'A gente faz a sua análise de crédito grátis.', fl('Inter-SemiBold.otf', 32), GOLD_L)
    foot(im); return im


def aluguel(h):
    im = base(h, 13); top(im, 'aluguel'); s = 0 if h == 1350 else 285
    T(im, (540, 290 + s), 'COMECE 2027\nPAGANDO O QUE\nÉ SEU', fl('InterDisplay-Black.otf', 86), WHITE, spacing=8)
    T(im, (540, 500 + s), 'Troque o recibo do aluguel pela parcela do seu apê.', fl('Inter-Medium.otf', 33), CREAM)
    photo(im, SI + 'u-016-015.jpg', (90, 560 + s, 990, 900 + s))
    lines(im, ['Análise de crédito gratuita', 'Condições de fim de ano das construtoras', 'Acompanhamento até a entrega das chaves'],
          975 + s, 72, num=False, fs=33)
    T(im, (540, 1200 + s), '+500 famílias já saíram do aluguel com a Hernandes', fl('Inter-ExtraBold.otf', 30), GOLD_L)
    foot(im); return im


def invest(h):
    im = base(h, 14); top(im, 'invest'); s = 0 if h == 1350 else 285
    T(im, (540, 290 + s), 'INVESTIDOR COMPRA\nNA CONDIÇÃO.\nELA APARECE AGORA.', fl('InterDisplay-Black.otf', 74), WHITE, spacing=8)
    T(im, (540, 480 + s), 'Dezembro concentra as tabelas especiais do ano.', fl('Inter-Medium.otf', 33), CREAM)
    photo(im, FI + 'inovar_costa-park_lazer.jpg', (90, 540 + s, 990, 880 + s))
    lines(im, ['Studios e compactos para renda', 'Compra na planta, paga durante a obra', 'Opções prontas para alugar já'],
          960 + s, 72, num=False, fs=33)
    T(im, (540, 1190 + s), 'Fale com um especialista Hernandes', fl('Inter-ExtraBold.otf', 30), GOLD_L)
    foot(im); return im


def cta(h):
    im = base(h, 15); top(im); s = 0 if h == 1350 else 285
    bell(im, 540, 260 + s, 110)
    T(im, (540, 430 + s), 'COMO GARANTIR A\nSUA CONDIÇÃO', fl('InterDisplay-Black.otf', 78), WHITE, spacing=8)
    lines(im, [('Chame a Hernandes', 'WhatsApp (47) 92001-5396'),
               ('Análise de crédito grátis', 'Você descobre quanto pode comprar.'),
               ('Escolha e garanta', 'Antes que as unidades da condição acabem.')], 640 + s, 150)
    pill(im, 540, 1130 + s, 'COMENTA 2027', fl('InterDisplay-Black.otf', 46), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=60, h=96)
    foot(im); return im


def faltam(h, n):
    im = base(h, 20 + n); top(im); s = 0 if h == 1350 else 285
    T(im, (540, 330 + s), 'FALTAM' if n > 1 else 'FALTA', fl('InterDisplay-ExtraBold.otf', 70), GOLD_L)
    T(im, (540, 560 + s), str(n), fl('InterDisplay-Black.otf', 360), WHITE)
    T(im, (540, 790 + s), 'DIAS PARA 2027' if n > 1 else 'DIA PARA 2027', fl('InterDisplay-Black.otf', 76), WHITE)
    T(im, (540, 920 + s), 'As condições de fim de ano acabam junto com ele.\nSair do aluguel ou investir: a hora é agora.', fl('Inter-Medium.otf', 32), CREAM, spacing=10)
    pill(im, 540, 1090 + s, 'CHAMA NO WHATSAPP', fl('Inter-ExtraBold.otf', 34), fg=NAVY, fill=GOLD_L, outline=GOLD_L)
    foot(im); return im


# ---------- PRODUTO ----------
def prod(h, p):
    name, aud, price, cond, leg, img, hook = p
    im = base(h, hash(name + price) % 97); top(im, aud)
    ph1 = 830 if h == 1350 else 1130
    photo(im, img, (60, 170, 1020, ph1 - 100))
    y = ph1 - 40
    pill(im, 540, y, 'CONDIÇÃO DE FIM DE ANO', fl('Inter-ExtraBold.otf', 24), padx=26, h=52)
    T(im, (540, y + 78), name.upper(), fit(name.upper(), 'InterDisplay-ExtraBold.otf', 56, 900), WHITE)
    T(im, (540, y + 130), 'JOINVILLE · A PARTIR DE' if 'ÚLTIMA' not in cond else 'JOINVILLE · ÚLTIMA UNIDADE POR', fl('Inter-SemiBold.otf', 26), GOLD_L)
    T(im, (540, y + 222), price, fl('InterDisplay-Black.otf', 120), GOLD_L)
    pill(im, 540, y + 320, cond, fl('Inter-ExtraBold.otf', 28), fg=NAVY, fill=GOLD_L, outline=GOLD_L, padx=30, h=60)
    if h > 1350:
        T(im, (540, y + 420), hook, fl('Inter-Medium.otf', 34), CREAM)
        legal(im, leg, h - 200, 90, 20)
    else:
        legal(im, leg, h - 128, 100, 17)
    foot(im); return im


def slug(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return s.replace(' ', '_').replace('+', '').replace('.', '')


if __name__ == '__main__':
    n = 0
    for fmt, h in (('feed', 1350), ('story', 1920)):
        d = f'{OUT}/{fmt}'; os.makedirs(d, exist_ok=True)
        pieces = {'00_capa_dezembro': capa(h), '01_por_que_dezembro': porque(h), '02_sair_do_aluguel': aluguel(h),
                  '03_investidor': invest(h), '04_como_garantir': cta(h)}
        for i, p in enumerate(PROD):
            tag = 'ALUGUEL' if p[1] == 'aluguel' else 'INVEST'
            extra = '' if 'Costa Park' not in p[0] else '_' + p[3].split('·')[0].strip().title().replace(' ', '')
            pieces[f'{10 + i}_{tag}_{slug(p[0])}{slug(extra)}'] = prod(h, p)
        if fmt == 'story':
            for k in (15, 10, 7, 3, 1):
                pieces[f'30_faltam_{k:02d}_dias'] = faltam(h, k)
        for k, v in pieces.items():
            v.convert('RGB').save(f'{d}/{k}.jpg', quality=92); n += 1
    print(n, 'pecas')

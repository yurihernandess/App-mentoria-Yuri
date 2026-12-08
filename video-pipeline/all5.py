"""Refacao dos 5 videos no motor editorial v2. Uso: python3 all5.py P|Z|A|B|C out.mp4"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ed, cuts
K, OUT = sys.argv[1], sys.argv[2]

def port(path, start, end):
    """reaproveita os cards dos scripts antigos (assinatura t, dur)"""
    src = open(path).read(); a = src.index(start); b = src.index(end)
    ns = dict(vars(ed)); ns['card_bg'] = lambda dark=True: ed.bg(dark); ns['kicker'] = ed.kick
    exec(src[a:b], ns); return ns

ORG = dict(cta=('Salve o post e comente ', '«APÊ»', 'que eu te mando as opções do Minha Casa Minha Vida em Joinville'),
           end_cta=('Comente ', '«APÊ»'), legal='Sujeito a análise de crédito e às regras do programa.')

if K == 'P':
    ns = port('poder.py', '# ---------- cards animados', 'BUILD = {')
    for k, fn in [('bis', lambda t, d, p: ns['c_bis'](t, d)), ('bis2', lambda t, d, p: ns['c_bis'](t, d, True)), ('m2', lambda t, d, p: ns['c_m2'](t, d)),
                  ('shrink', lambda t, d, p: ns['c_shrink'](t, d)), ('bars', lambda t, d, p: ns['c_bars'](t, d)), ('hora', lambda t, d, p: ns['c_hora'](t, d))]:
        ed.CARDS[k] = fn
    SIL = [(8.38, 8.85), (9.23, 10.08), (11.89, 12.80), (13.36, 13.82), (15.12, 15.52), (16.88, 17.33), (20.27, 20.70), (22.06, 22.55),
           (25.59, 26.85), (31.50, 31.97), (37.74, 38.25), (45.54, 45.94), (46.34, 46.67)]
    segs = []; s0 = 5.27
    for a, b in SIL: segs.append((s0, a + 0.10)); s0 = b - 0.08
    segs.append((s0, 50.95))
    cfg = dict(src='poder/raw/pp.mov', words=json.load(open('poder/t.json'))['pp']['words'], segs=segs, hold_last=50.9,
               title='Poder de compra', accent='explicado com uma caixa de Bis', sub='(para quem quer sair do aluguel)',
               items=[('01', 'O Bis'), ('02', 'Os 63 m²'), ('03', 'A lógica'), ('04', 'O dinheiro'), ('05', 'A hora')], sect=[5.0, 13.3, 26.7, 41.0, 47.6],
               cards=[(7.45, 11.95, 'bis', {}), (22.35, 25.70, 'm2', {}), (30.0, 33.15, 'bis2', {}), (36.70, 39.60, 'shrink', {}), (43.55, 47.40, 'bars', {}), (47.95, 51.0, 'hora', {})],
               breaks=('menor', 'pequeno', 'programa', 'unidades', 'espaços', 'ainda', 'ano', 'ontem', 'hora', 'vida', 'atrás'),
               end_thumbs=[('bis', {}, 3.0), ('m2', {}, 2.4), ('hora', {}, 2.6), ('shrink', {}, 2.4), ('bars', {}, 2.4), ('bis2', {}, 2.4)],
               end_sub='para receber as opções que cabem no seu bolso', **ORG)
elif K == 'Z':
    ns = port('zr3.py', '# ---------- cards ----------', 'BUILD = {')
    ed.CARDS['intro'] = lambda t, d, p: ns['c_intro'](t, d); ed.CARDS['lista'] = lambda t, d, p: ns['c_lista'](t, d)
    os.makedirs('zr3/st', exist_ok=True); st = []
    for i, t in enumerate([15.5, 9.5, 22.5, 19.5]):
        f = f'zr3/st/{i}.jpg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', 'zr3/raw/zr3.mp4', '-frames:v', '1', f]); st.append(('still', dict(img=f), 0))
    cfg = dict(src='zr3/raw/zr3.mp4', words=[], segs=[(0.0, 25.96)], zoom=(1.0,), raw_audio=True, hold_last=25.9,
               title='Decorado ZR3', accent='um tour pelo apê por dentro', sub='(Minha Casa Minha Vida · Joinville)',
               items=[('01', 'O convite'), ('02', 'Sala e cozinha'), ('03', 'Banheiro'), ('04', 'Quartos'), ('05', 'Cadastro')], sect=[0.0, 6.4, 18.6, 20.6, 24.0],
               cards=[(6.35, 8.25, 'intro', {}), (23.95, 25.96, 'lista', {})],
               end_thumbs=[st[0], ('intro', {}, 1.6), st[1], st[2], ('lista', {}, 1.8), st[3]],
               end_sub='que eu te mando valores e a simulação', **ORG)
    cfg['cta'] = ('Salve o post e comente ', '«APÊ»', 'que eu te mando valores e como financiar pelo programa')
else:
    TR = json.load(open('costapark/transcript.json')); J = lambda n: f'costapark/jpg/{n}.jpg'
    FIX = {'Meia': 'Benjamin', 'Boa': 'Constant', 'Inconstante': '', 'Lândima': '', 'mantence': 'mantém', 'costes': 'Costa e', 'Costa': 'Costa e',
           'cadastre': 'cadastre-se', '-se': '', '%': '', '10': '10%'}
    LOC = 'COSTA E SILVA · JOINVILLE'
    COMMON = dict(cta=('Toque em ', '«Saiba mais»', 'e faça seu cadastro no Costa Park · Costa e Silva'), fix=FIX,
                  end_cta=('Toque em ', '«Saiba mais»'), end_sub='e faça seu cadastro: eu te mando valores e plantas',
                  legal='Imagens ilustrativas. Sujeito a análise de crédito, às regras do programa e à disponibilidade.',
                  breaks=('mercado', 'outubro', 'alterações', 'vida', 'silva', 'aquecida', 'festas', 'completa', 'reais', 'ano', 'recentemente',
                          'taxas', 'forma', 'hernandes', 'club', 'família', 'quartos', 'imóveis', 'região', 'mão', 'você', 'constant'))
    REVEAL = dict(kicker='COSTA PARK · ÁREAS COMUNS', t1='O home club em', t2='cinco imagens.', imgs=[(J('piscina_diurna'), 'PISCINA AQUECIDA'), (J('academia'), 'ACADEMIA'),
                  (J('salao_festas'), 'SALÃO DE FESTAS'), (J('gourmet_piscina'), 'ESPAÇO GOURMET'), (J('brinquedoteca'), 'BRINQUEDOTECA')])
    CITY = dict(kicker=LOC, t1='Um home club', t2='no Costa e Silva.', badge='Costa Park', photo='costapark/inovar/fachada_d.jpg', pcrop=(0.19, 0.06, 0.80, 0.93),
                stats=[('33 a 63 m²', 'Área privativa'), ('3', 'Tipos de planta'), ('MCMV', 'Financiamento')])
    SLIDER = dict(a=J('piscina_diurna'), b=J('piscina_noturna'), kicker='PISCINA AQUECIDA · COSTA PARK', t1='Mesma piscina.', t2='De dia e de noite.', la='DIA', lb='NOITE')
    WALLS = [[(1.6, 0, 1.6, 3), (1.6, 1.8, 4, 1.8)], [(1.4, 0, 1.4, 3), (2.6, 0, 2.6, 1.6), (0, 1.6, 4, 1.6)], [(1.3, 0, 1.3, 3), (2.7, 0, 2.7, 3), (0, 1.5, 4, 1.5)]]
    EXPL = dict(kicker='COSTA PARK · PLANTAS', t1='Três plantas,', t2='um só home club.', floors=[('Studio', '33 m²'), ('Suíte + 1Q', '51 a 52 m²'), ('Suíte + 2Q', '63 m²')],
                walls=WALLS, note='PLANTAS ESQUEMÁTICAS · ÁREAS CONFORME MATERIAL DA INOVARIC')
    BLUE = dict(img='costapark/inovar/planta_8.png', crop=(0.30, 0.04, 0.72, 0.97), kicker='PLANTA DO IMÓVEL · STUDIO', t1='Studio · 33 m²',
                t2='a partir de R$ 279.999', tag='Entrada de R$ 20 mil', note='PLANTA ILUSTRATIVA · CONDIÇÕES SUJEITAS A ALTERAÇÃO')
    COMPARE = dict(kicker='MCMV × BANCOS PRIVADOS', note='REPRESENTAÇÃO ILUSTRATIVA · SEM ESCALA',
                   left=dict(name='MCMV', tag='MCMV', rows=[('TAXAS', 'Mantidas'), ('DESDE', 'Outubro')]),
                   right=dict(name='Bancos', tag='BANCOS', rows=[('TAXAS', 'Subindo'), ('TENDÊNCIA', 'Em alta')]))
    RENDA = dict(kicker='QUEM PODE COMPRAR', pre='Renda familiar a partir de', value=6, prefix='R$ ', suffix=' mil', accent='financiado pelo\nMinha Casa Minha Vida',
                 note='SUJEITO A ANÁLISE DE CRÉDITO E ÀS REGRAS DO PROGRAMA')
    QUOTE_A = dict(kicker='O QUE MUITA GENTE PENSA', text='O mercado está difícil. Vou esperar.', who='Calma.')
    QUOTE_C = dict(kicker='A PERGUNTA QUE MAIS OUÇO', text='Acho melhor esperar o ano que vem.', who='Será mesmo?')
    JUROS = dict(kicker='JUROS DO MCMV', pre='Taxas em torno de', value='6 a 10', suffix='%', accent='ao ano, conforme\na faixa de renda',
                 note='TAXAS DEFINIDAS PELAS REGRAS DO PROGRAMA PARA CADA FAIXA')
    PLANTAS = dict(kicker='COSTA PARK · PLANTAS', t1='Três plantas,', t2='um só home club.', at=[0.55, 2.95, 4.0],
                   plans=[('costapark/inovar/planta_8.png', (0.235, 0.025, 0.765, 0.955), 'Studio', '33 m²', ''),
                          ('costapark/inovar/planta_7.png', (0.33, 0.005, 0.775, 0.98), 'Suíte + 1Q', '51 a 52 m²', ''),
                          ('costapark/inovar/planta_4.png', (0.15, 0.035, 0.81, 0.975), 'Suíte + 2Q', '63 m²', '')],
                   note='PLANTAS HUMANIZADAS INOVARIC · IMAGENS ILUSTRATIVAS')
    CITY2 = dict(CITY, t1='Transversal da', t2='Benjamin Constant.')
    STUDIO = dict(kicker='STUDIO · 33 m²', pre='Sair do aluguel a partir de', value='279.999', prefix='R$ ', accent='com entrada de\nR$ 20 mil',
                  note='TABELA INOVARIC · VALORES SUJEITOS A ALTERAÇÃO E ANÁLISE DE CRÉDITO')
    if K == 'A':
        cfg = dict(src='costapark/sdr/IMG_9109.mp4', asrc='costapark/videos/IMG_9109.mov', words=TR['IMG_9109']['words'],
                   segs=cuts.tight('costapark/videos/IMG_9109.mov', 2.75, 50.68, minsil=0.38),
                   title='Desanimou com o mercado?', accent='o Minha Casa Minha Vida não mudou', sub='(Costa Park · Costa e Silva · Joinville)',
                   items=[('01', 'O mercado'), ('02', 'As taxas'), ('03', 'O bairro'), ('04', 'O clube'), ('05', 'A renda')], sect=[2.75, 14.85, 29.0, 35.0, 44.75],
                   cards=[(8.60, 14.20, 'quote', QUOTE_A), (21.60, 26.55, 'compare', COMPARE), (29.20, 33.95, 'city', CITY), (35.25, 41.30, 'reveal', REVEAL), (45.10, 48.10, 'num', RENDA)],
                   end_thumbs=[('city', CITY, 2.0), ('reveal', REVEAL, 1.2), ('compare', COMPARE, 2.0), ('quote', QUOTE_A, 1.4), ('num', RENDA, 1.2), ('slider', SLIDER, 1.0)])
    elif K == 'B':
        cfg = dict(src='costapark/sdr/IMG_9107.mp4', asrc='costapark/videos/IMG_9107.mov', words=TR['IMG_9107']['words'],
                   segs=cuts.tight('costapark/videos/IMG_9107.mov', 3.05, 45.40, minsil=0.38),
                   track=[(0, .52, .53, 2.6), (10, .5, .53, 2.5), (14, .5, .54, 2.1), (18, .5, .56, 1.6), (22, .5, .60, 1.2), (25.05, .5, .62, 1.12),
                          (25.06, .5, .58, 2.0), (41.32, .5, .58, 2.0), (41.33, .5, .42, 1.08), (46, .5, .42, 1.08)], track_zoom=(1.0, 1.08), layout='full', end_style='dark',
                   title='Costa Park', accent='home club pelo Minha Casa Minha Vida', sub='(Costa e Silva · Joinville)',
                   items=[('01', 'O bairro'), ('02', 'O lazer'), ('03', 'O clube'), ('04', 'As plantas'), ('05', 'O studio')], sect=[3.05, 18.7, 25.3, 30.45, 36.5],
                   cards=[(7.55, 10.90, 'city', CITY2), (20.50, 24.90, 'reveal', REVEAL), (25.30, 30.42, 'slider', SLIDER),
                          (30.45, 36.40, 'plantas', PLANTAS), (36.50, 41.20, 'num', STUDIO)],
                   end_thumbs=[('plantas', PLANTAS, 2.2), ('city', CITY2, 2.0), ('reveal', REVEAL, 1.2), ('plantas', PLANTAS, 3.2), ('slider', SLIDER, 1.0), ('plantas', PLANTAS, 4.3)])
    else:
        cfg = dict(src='costapark/sdr/IMG_9108.mp4', asrc='costapark/videos/IMG_9108.mov', words=TR['IMG_9108']['words'],
                   segs=cuts.tight('costapark/videos/IMG_9108.mov', 3.40, 38.62, minsil=0.38), layout='pip', zoom=(1.0, 1.15), end_style='lime',
                   title='Esperar o ano que vem?', accent='ou comprar pelo Minha Casa Minha Vida', sub='(Costa Park · Costa e Silva · Joinville)',
                   items=[('01', 'A dúvida'), ('02', 'O programa'), ('03', 'Os juros'), ('04', 'Os bancos'), ('05', 'O Costa Park')], sect=[3.4, 15.15, 23.7, 28.95, 34.95],
                   cards=[(7.20, 11.40, 'quote', QUOTE_C), (23.70, 28.30, 'num', JUROS), (28.95, 34.65, 'compare', COMPARE), (34.95, 37.05, 'city', CITY)],
                   end_thumbs=[('quote', QUOTE_C, 1.4), ('num', JUROS, 1.2), ('compare', COMPARE, 2.0), ('city', CITY, 2.0), ('blueprint', BLUE, 1.0), ('reveal', REVEAL, 1.2)])
    cfg.update(COMMON)
ed.render(cfg, OUT)

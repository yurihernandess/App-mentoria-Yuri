"""Leva 'primeiro imovel' (gravacoes no escritorio, 4K horizontal). Uso: python3 novos.py V1|V2|V3 out.mp4"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ed, cuts
K, OUT = sys.argv[1], sys.argv[2]
TR = json.load(open('novos/t.json')); TK = json.load(open('novos/track.json'))
def words(n, patch=()):
    w = [list(x) for x in TR[n]['words']]
    for at, new in patch:  # troca a palavra mais proxima de 'at'
        i = min(range(len(w)), key=lambda j: abs(w[j][0] - at)); w[i][2] = new
    return [tuple(x) for x in w if x[2]]
def track(n, z=1.0): return [(t, x, 0.5, z) for t, x, _ in TK[f'novos/raw/{n}.mov']]
LEGAL = 'Conteúdo informativo. Condições de financiamento sujeitas\na análise de crédito e às regras de cada programa.'
COMMON = dict(land=(2880, 1620), legal=LEGAL, cta=('Salve o post e comente ', '«APÊ»', 'que eu te mostro por onde começar'),
              end_cta=('Comente ', '«APÊ»'), end_sub='que eu te mostro o seu primeiro passo')
if K == 'V1':  # Quanto voce pode comprar: formato EXPLICADOR (pip)
    n = 'IMG_4219'; FX = {'R': 'R$', '$1': '1.500', '.500': ''}
    Q = dict(kicker='PODE SONHAR GRANDE', text='O apartamento do Neymar?', who='Sem problema nenhum.')
    NUM = dict(kicker='O PONTO DE PARTIDA', pre='Hoje você paga de aluguel', value=1500, prefix='R$ ', accent='numa kitnet,\ntodo mês.', note='EXEMPLO CITADO NO VÍDEO')
    QU = dict(kicker='A PRIMEIRA PERGUNTA', wrong='Qual imóvel você quer?', right='Qual imóvel você consegue comprar hoje?', at=3.2)
    cfg = dict(src=f'novos/sdr/{n}.mp4', asrc=f'novos/raw/{n}.mov', words=words(n), fix=FX, segs=cuts.tight(f'novos/raw/{n}.mov', 1.15, 25.15, minsil=0.38),
               track=track(n, 1.0), track_zoom=(1.0, 1.12), layout='pip', end_style='lime', face_y=0.42,
               title='Quanto você pode comprar?', accent='antes de escolher o imóvel', sub='',
               items=[('01', 'O sonho'), ('02', 'A realidade'), ('03', 'A pergunta'), ('04', 'A jornada')], sect=[1.15, 6.0, 15.2, 22.1],
               cards=[(5.95, 10.55, 'quote', Q), (11.05, 14.95, 'num', NUM), (15.25, 21.75, 'question', QU)],
               end_thumbs=[('question', QU, 3.6), ('num', NUM, 1.4), ('quote', Q, 2.2), ('quote', Q, 0.9), ('question', QU, 2.4), ('num', NUM, 0.6)],
               breaks=('comprar', 'neymar', 'nenhum', 'grande', 'aluguel', 'kitnet', 'quer', 'hoje', 'jornada'))
elif K == 'V2':  # O que eu queria que tivessem me explicado: formato EDITORIAL
    n = 'IMG_4220'
    Q1 = dict(kicker='O QUE EU QUERIA TER OUVIDO', text='O primeiro imóvel não precisa ser o da sua vida.', who='Precisa ser o começo.')
    CAL = dict(kicker='ENQUANTO ESPERA', t1='A casa, o quintal…', t2='e o aluguel continua.', foot='Todo mês, mais um aluguel pago.')
    LST = dict(kicker='DEPOIS DA PRIMEIRA COMPRA', t1='O que pode', t2='jogar a seu favor.', items=[('Sua renda aumenta', 1.3), ('FGTS', 3.1), ('Valorização do imóvel', 4.9), ('Vender e partir pro próximo', 6.3)])
    STP = dict(kicker='É UM PROCESSO', t1='Primeiro sai do zero.', t2='Depois, upgrade.', steps=[('Sai do\nzero', 0.9), ('Upgrade', 2.8), ('O próximo,\nse quiser', 3.9)])
    Q2 = dict(kicker='O NOSSO OBJETIVO', text='Não é só vender um imóvel.', who='É te ajudar a construir patrimônio.')
    cfg = dict(src=f'novos/sdr/{n}.mp4', asrc=f'novos/raw/{n}.mov', words=words(n, [(50.1, 'Hernandes'), (63.9, 'E'), (64.0, 'daqui')]), segs=cuts.tight(f'novos/raw/{n}.mov', 1.3, 74.55, minsil=0.38),
               track=track(n, 1.0), track_zoom=(1.0, 1.1), layout='editorial',
               title='O primeiro imóvel', accent='não precisa ser o da sua vida', sub='(o que eu queria que tivessem me explicado)',
               items=[('01', 'O conselho'), ('02', 'A armadilha'), ('03', 'O patrimônio'), ('04', 'O processo'), ('05', 'O nosso papel')], sect=[1.3, 12.6, 24.4, 40.1, 47.4],
               cards=[(7.55, 12.4, 'quote', Q1), (19.0, 24.2, 'calendar', CAL), (30.1, 40.0, 'list', LST), (41.7, 46.9, 'steps', STP), (67.9, 74.55, 'quote', Q2)],
               hold_last=74.5,
               end_thumbs=[('steps', STP, 3.9), ('list', LST, 7.0), ('calendar', CAL, 4.5), ('quote', Q1, 2.4), ('quote', Q2, 2.4), ('steps', STP, 1.6)],
               breaks=('imóvel', 'vida', 'começo', 'compra', 'quintal', 'aluguel', 'hoje', 'patrimônio', 'aumentar', 'fgts', 'valorizar', 'vender', 'melhor', 'processo',
                       'zero', 'quiser', 'hernandes', 'dele', 'cabe', 'consegue', 'aqui', 'lá'))
else:  # Casa ou apartamento: formato TELA CHEIA
    n = 'IMG_4216'
    LST = dict(kicker='O QUE MUITA GENTE PEDE', t1='O sonho de quem', t2='cresceu numa casa.', items=[('Uma casa', 2.4), ('Um geminado', 3.4), ('Um quintal', 4.5)])
    KIN = dict(kicker='A REALIDADE', lines=[('Joinville', 0.5, 'big'), ('hoje é diferente.', 1.6, 'serif'), ('Terra valorizada.', 3.9, 'hl'), ('O preço dos imóveis mudou.', 5.3, 'hl')])
    Q = dict(kicker='A MINHA HISTÓRIA', text='Não era o imóvel que eu sonhava. Era o que cabia no bolso.', who='E me tirou do zero.', size=60)
    STP = dict(kicker='NÃO É DESISTIR DA CASA', t1='O apê é o', t2='primeiro degrau.', steps=[('Apê no\nMCMV', 1.8), ('Patrimônio', 10.1), ('A casa', 11.9)])
    CMP = dict(kicker='A DECISÃO', note='REPRESENTAÇÃO ILUSTRATIVA · SEM ESCALA',
               left=dict(name='Esperar', tag='ESPERANDO', rows=[('HOJE', 'Paga aluguel'), ('À ESPERA DO', 'Imóvel perfeito')]),
               right=dict(name='Começar', tag='COMEÇANDO', rows=[('HOJE', 'O que cabe'), ('CONSTRÓI', 'Patrimônio')]))
    cfg = dict(src=f'novos/sdr/{n}.mp4', asrc=f'novos/raw/{n}.mov', words=words(n, [(0.0, ''), (65.5, '')]), segs=cuts.tight(f'novos/raw/{n}.mov', 0.0, 102.2, minsil=0.38),
               track=track(n, 1.0), track_zoom=(1.0, 1.1), layout='full', end_style='dark', face_y=0.30,
               title='Casa ou apartamento?', accent='o primeiro passo', sub='',
               items=[('01', 'O sonho'), ('02', 'Joinville hoje'), ('03', 'A minha história'), ('04', 'O primeiro passo'), ('05', 'A decisão')], sect=[0.0, 22.9, 35.1, 57.0, 75.6],
               cards=[(8.25, 13.6, 'list', LST), (22.85, 29.7, 'kinetic', KIN), (41.85, 52.3, 'quote', Q), (62.25, 74.6, 'steps', STP), (88.05, 98.4, 'compare', CMP)],
               end_thumbs=[('steps', STP, 12.5), ('kinetic', KIN, 6.0), ('quote', Q, 2.4), ('list', LST, 5.0), ('compare', CMP, 2.6), ('steps', STP, 2.5)],
               breaks=('imóvel', 'casa', 'geminado', 'quintal', 'entendo', 'grande', 'avós', 'lar', 'diferente', 'valorizada', 'mudou', 'momento', 'isso', 'sonhava', 'bolso',
                       'zero', 'entendam', 'imagina', 'vida', 'nela', 'chegar', 'lá', 'aluguel', 'perfeito', 'realidade', 'família'))
cfg.update(COMMON)
ed.render(cfg, OUT)

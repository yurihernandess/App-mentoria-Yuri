"""ZR3 · campanha investidores. Uso: python3 zr3inv.py DUAL|A02|A07|G8 out.mp4  (TEST=t1,t2 para previa)"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ed
K, OUT = sys.argv[1], sys.argv[2]
R = lambda n: f'zr3n/raw/{n}.mp4'; S = lambda n: f'zr3n/st/{n}.jpg'

def phr(*ps, step=0.36):
    """legenda sintetica: [(t, 'frase')] -> palavras temporizadas"""
    ws, br = [], []
    for t, txt in ps:
        for i, w in enumerate(txt.split()): ws.append((t + i * step, t + (i + 1) * step - 0.04, w))
        br.append(txt.split()[-1].strip(',.?!').lower())
    return ws, tuple(br)

SRC_NOTE = 'IMAGENS ILUSTRATIVAS · INFORMAÇÕES SUJEITAS A ALTERAÇÃO'
COMMON = dict(raw_audio=True, zoom=(1.0,), end=4.4,
              cta=('Toque em ', '«Saiba mais»', 'e receba plantas, valores e condições'),
              end_cta=('Toque em ', '«Saiba mais»'),
              legal='Imagens ilustrativas.\nInformações sujeitas a alteração e à disponibilidade.')

if K == 'DUAL':  # layout FULL, fim escuro
    body = 31.35
    CITY = dict(kicker='GLÓRIA · JOINVILLE', t1='Bairro Glória,', t2='a 2 min da BR-101.', badge='Dualité', photo=S('dual'), pcrop=(0.0, 0.08, 1.0, 0.62),
                pnote='FACHADA: IMAGEM ILUSTRATIVA · MAPA ESQUEMÁTICO', stats=[('50 a 62 m²', 'Área privativa'), ('1 suíte + 1', 'Dormitórios'), ('800 m²+', 'Lazer')])
    LAZER = dict(kicker='DUALITÉ · ALTO PADRÃO COMPACTO', pre='Lazer exclusivo com mais de', value=800, suffix='m²',
                 accent='Planta compacta,\npadrão de alto nível.', note=SRC_NOTE)
    LIST = dict(kicker='CHECKLIST DO INVESTIDOR', t1='Por que olhar', t2='o Dualité agora.', dark=True, note=SRC_NOTE,
                items=[('Entrada parcelada direto com a construtora', 0.5), ('Plantas de 50 a 62 m²', 1.0), ('A 2 minutos da BR-101', 1.5), ('Acabamentos que você escolhe', 2.0)])
    words, br = phr((7.4, 'Da obra crua'), (9.0, 'ao apartamento pronto'), (12.9, 'Plantas inteligentes e integradas'), (20.9, 'Sala, cozinha e suíte'))
    cfg = dict(src=R('ddualv2'), segs=[(0.0, body)], layout='full', end_style='dark', words=words, breaks=br,
               title='Dualité · Glória', accent='o lançamento mais aguardado', sub='',
               items=[('01', 'Localização'), ('02', 'Obra × pronto'), ('03', 'Os números'), ('04', 'Condição')], sect=[0.0, 7.07, 16.3, 25.9],
               cards=[(3.3, 6.95, 'city', CITY), (16.35, 20.65, 'num', LAZER), (26.0, body, 'list', LIST)], hold_last=body - 0.05,
               end_thumbs=[('city', CITY, 2.2), ('still', dict(img=S('dual_int')), 0), ('num', LAZER, 1.4), ('list', LIST, 2.6), ('still', dict(img=S('dual')), 0), ('city', CITY, 1.2)],
               end_sub='e receba plantas, valores e a condição de entrada', **COMMON)

elif K == 'A02':  # layout PIP (cards sobem), fim lima, legenda palavra a palavra
    body = 23.6
    CITY = dict(kicker='ANITA GARIBALDI · JOINVILLE', t1='Torre única', t2='de 16 andares.', badge='Artus', photo=S('a02'), pcrop=(0.12, 0.08, 0.88, 0.66),
                pnote='FACHADA: IMAGEM ILUSTRATIVA · MAPA ESQUEMÁTICO', stats=[('96', 'Unidades'), ('21,8 a 53 m²', 'Área privativa'), ('mar/2028', 'Entrega prevista')])
    Q = dict(kicker='ARTUS · PENSE COMO INVESTIDOR', wrong='Quanto custa o metro quadrado?', right='Quem vai querer morar aqui, e por quanto?', at=1.3, note='O ALUGUEL É DEFINIDO PELO INQUILINO, NÃO PELA TABELA')
    words, br = phr((3.2, 'Anita'), (6.6, 'Esta é a obra.'), (8.4, 'Agora olha pronto.'), (17.6, 'Unidades compactas no Anita Garibaldi.'), step=0.34)
    cfg = dict(src=R('a02v2'), segs=[(0.0, body)], layout='pip', end_style='lime', pip_hide_tl=True, words=[w for w in words if w[0] > 6], breaks=br, face_y=0.45,
               title='Artus', accent='para quem pensa em renda', sub='',
               items=[('01', 'Torre'), ('02', 'Obra'), ('03', 'Pronto'), ('04', 'Renda')], sect=[0.0, 6.27, 10.3, 17.5],
               cards=[(3.05, 6.2, 'city', CITY), (12.65, 17.3, 'question', Q)],
               end_thumbs=[('city', CITY, 2.2), ('still', dict(img=S('a02_int')), 0), ('question', Q, 2.6), ('still', dict(img=S('a02')), 0), ('city', CITY, 1.2), ('question', Q, 1.0)],
               end_sub='e receba tabela, plantas e prazo de entrega', **COMMON)

elif K == 'A07':  # layout EDITORIAL (pagina + indice), fim claro
    body = 25.3
    CITY = dict(kicker='ANITA GARIBALDI · JOINVILLE', t1='Artus · Final 07', t2='Anita Garibaldi.', badge='Artus', photo=S('a07'), pcrop=(0.12, 0.08, 0.88, 0.66),
                pnote='FACHADA: IMAGEM ILUSTRATIVA · MAPA ESQUEMÁTICO', tag1='Torre única · 16 andares', tag2='96 UNIDADES · ENTREGA PREVISTA MAR/2028')
    LIST = dict(kicker='CHECKLIST DO INVESTIDOR', t1='O que pesa', t2='na decisão.', note=SRC_NOTE,
                items=[('Bairro Anita Garibaldi', 0.5), ('Unidades de 21,80 a 53,09 m²', 1.0), ('Torre única com 96 unidades', 1.5), ('Entrega prevista: março/2028', 2.0)])
    words, br = phr((6.5, 'A obra hoje'), (9.4, 'o apartamento pronto'), (13.0, 'Sala integrada'), (18.4, 'Suíte com vista'))
    cfg = dict(src=R('a07v2'), segs=[(0.0, body)], layout='editorial', words=words, breaks=br,
               title='Artus · Final 07', accent='da obra ao decorado', sub='(Anita Garibaldi · Joinville)',
               items=[('01', 'A torre'), ('02', 'A obra'), ('03', 'O decorado'), ('04', 'Para investir')], sect=[0.0, 6.27, 12.8, 20.4],
               cards=[(2.6, 6.2, 'city', CITY), (20.5, body, 'list', LIST)], hold_last=body - 0.05,
               end_thumbs=[('city', CITY, 2.2), ('still', dict(img=S('a07_int')), 0), ('list', LIST, 2.6), ('still', dict(img=S('a07')), 0), ('city', CITY, 1.2), ('list', LIST, 1.4)],
               end_sub='e receba plantas e valores do Final 07', **COMMON)

elif K == 'G8':  # layout FULL com fim lima e outra sequencia de cards
    body = 24.0
    NUM = dict(kicker='STUDIO G8 · BAIRRO AMÉRICA', pre='Studios a partir de', value='21,18', suffix='m²', accent='Pré-lançamento.\nEntrega prevista em 2029.', note=SRC_NOTE)
    KIN = dict(kicker='STUDIO G8 · PARA INVESTIR', note=SRC_NOTE, lines=[('Compacto.', 0.2, 'big'), ('Bairro América.', 0.7, 'big'), ('Entrar antes', 1.3, 'serif'), ('do lançamento.', 1.8, 'hl')])
    CITY = dict(kicker='AMÉRICA · JOINVILLE', t1='Do terreno', t2='à entrega em 2029.', badge='Studio G8', photo=S('g8'), pcrop=(0.1, 0.1, 0.9, 0.7),
                pnote='FACHADA: IMAGEM ILUSTRATIVA · MAPA ESQUEMÁTICO', stats=[('21', 'Unidades'), ('~21 m²', 'Studio'), ('2029', 'Entrega prevista')])
    words, br = phr((5.9, 'Studio compacto'), (13.3, 'Cada metro pensado'), (19.2, 'Pra morar ou alugar'))
    cfg = dict(src=R('g8v2'), segs=[(0.0, body)], layout='full', end_style='lime', words=words, breaks=br,
               title='Studio G8', accent='entrar antes do lançamento', sub='',
               items=[('01', 'O terreno'), ('02', 'O studio'), ('03', 'O bairro'), ('04', 'A entrega')], sect=[0.0, 5.6, 15.3, 21.7],
               cards=[(8.65, 13.0, 'num', NUM), (15.35, 19.0, 'kinetic', KIN), (21.0, body, 'city', CITY)], hold_last=body - 0.05,
               end_thumbs=[('num', NUM, 1.6), ('still', dict(img=S('g8_int')), 0), ('city', CITY, 2.2), ('kinetic', KIN, 2.6), ('still', dict(img=S('g8')), 0), ('city', CITY, 1.2)],
               end_sub='e receba a tabela de pré-lançamento', **COMMON)

elif K == 'DART':  # layout PIP com fim escuro, slider antes/depois e degraus
    body = 30.6
    CITY = dict(kicker='DECORADO · JOINVILLE', t1='Uma planta,', t2='dois endereços.', badge='Artus', photo=S('dartus'), pcrop=(0.12, 0.08, 0.88, 0.66),
                pnote='FACHADA: IMAGEM ILUSTRATIVA · MAPA ESQUEMÁTICO', tag1='Mesma planta: Artus e Dualité', tag2='ANITA GARIBALDI · GLÓRIA')
    SLIDER = dict(a=S('dartus_a'), b=S('dartus_b'), kicker='DECORADO · COZINHA', t1='Mesmo ângulo.', t2='Obra e decorado.', la='OBRA', lb='DECORADO')
    STEPS = dict(kicker='ARTUS · DO PAPEL À CHAVE', t1='O caminho', t2='do investidor.', note='ENTREGA PREVISTA · SUJEITA A ALTERAÇÃO',
                 steps=[('Compra na planta', 0.4), ('Obra em andamento', 1.1), ('Entrega mar/2028', 1.8)])
    words, br = phr((6.6, 'A obra hoje.'), (10.1, 'O decorado.'), (20.3, 'A mesma planta existe no Artus e no Dualité.'), step=0.34)
    cfg = dict(src=R('dartusv2'), segs=[(0.0, body)], layout='pip', end_style='dark', pip_hide_tl=True, words=words, breaks=br, face_y=0.45,
               title='Uma planta', accent='dois endereços', sub='',
               items=[('01', 'Endereços'), ('02', 'Obra'), ('03', 'Decorado'), ('04', 'Entrega')], sect=[0.0, 6.27, 9.93, 25.9],
               cards=[(2.8, 6.2, 'city', CITY), (15.6, 19.9, 'slider', SLIDER), (26.0, body, 'steps', STEPS)], hold_last=body - 0.05,
               end_thumbs=[('city', CITY, 2.2), ('still', dict(img=S('dartus_int')), 0), ('slider', SLIDER, 2.0), ('steps', STEPS, 2.4), ('still', dict(img=S('dartus')), 0), ('slider', SLIDER, 0.8)],
               end_sub='e receba plantas e valores no Artus e no Dualité', **COMMON)

if os.environ.get('WA'):  # versão convite WhatsApp oficial: sem botão "Saiba mais"
    cfg.update(cta=('Responda ', 'aqui', 'e agende sua visita'), end_cta=('Responda ', 'aqui'), end_sub='e agende sua visita')
    if os.environ.get('WA') == '2': cfg['no_scene_cta'] = True
ed.render(cfg, OUT)
if not os.environ.get('TEST'):  # musica original segue por baixo da tela final
    tot = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT], capture_output=True, text=True).stdout)
    tmp = OUT + '.a.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-i', cfg['src'], '-filter_complex',
                    f'[1:a]apad,atrim=0:{tot},afade=t=out:st={tot - 1.6}:d=1.6,loudnorm=I=-14:TP=-1.5[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(tot), '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, OUT); print('audio ok', OUT)

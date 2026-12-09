import json
I='fu/img/'
P = {  # slug: (marca, nome, sub, dia, tarde, noite, motivos_img, bairro)
 'benjamin':  ('Inovar','Home Club Benjamin','Glória · Joinville', I+'inovar_benjamin_dia.jpg', I+'inovar_benjamin_lazer.jpg', I+'inovar_benjamin_noite.jpg', I+'inovar_benjamin_noite.jpg','Glória'),
 'celebra':   ('Inovar','Celebra','América · Joinville', I+'inovar_celebra_dia.jpg', I+'inovar_celebra_dia.jpg', I+'inovar_celebra_noite.jpg', I+'inovar_celebra_lazer.jpg','América'),
 'costapark': ('Inovar','Home Club Costa Park','Costa e Silva · Joinville', I+'inovar_costa-park_dia.jpg', I+'inovar_costa-park_lazer.jpg', I+'inovar_costa-park_noite.jpg', I+'inovar_costa-park_noite.jpg','Costa e Silva'),
 'costaesilva':('Inovar','Home Club Costa e Silva','Costa e Silva · Joinville', I+'inovar_costa-e-silva_dia.jpg', I+'inovar_costa-e-silva_lazer.jpg', I+'inovar_costa-e-silva_aerea_extra.jpg', I+'inovar_costa-e-silva_lazer.jpg','Costa e Silva'),
 'brasil70':  ('Inovar','Home Club Brasil 70','Saguaçu · Joinville', I+'inovar_brasil-70_dia.jpg', I+'inovar_brasil-70_lazer.jpg', I+'inovar_brasil-70_noite.jpg', I+'inovar_brasil-70_piscina_extra.jpg','Saguaçu'),
 'dresden':   ('Rogga','Dresden Urban Club','Glória · Joinville', I+'rogga_dresden_dia.jpg', I+'rogga_dresden_lazer.jpg', I+'rogga_dresden_noite.jpg', I+'rogga_dresden_lazer.jpg','Glória'),
 'azaleia':   ('Rogga','Urban Azaléia','Pirabeiraba · Joinville', I+'rogga_azaleia_lazer.jpg', I+'rogga_azaleia_dia.jpg', I+'rogga_azaleia_noite.jpg', I+'rogga_azaleia_noite.jpg','Pirabeiraba'),
 'baviera':   ('Rogga','Urban Baviera','Itaum · Joinville', I+'rogga_baviera_dia.jpg', I+'rogga_baviera_lazer.jpg', I+'rogga_baviera_noite.jpg', I+'rogga_baviera_dia.jpg','Itaum'),
 'floratta':  ('Rogga','Floratta Urban Club','Floresta · Joinville', I+'rogga_floratta_dia.jpg', I+'rogga_floratta_lazer.jpg', I+'rogga_floratta_noite.jpg', I+'rogga_floratta_lazer.jpg','Floresta'),
 'torres':    ('Rogga','Torres do Glória','Glória · Joinville', I+'rogga_torres-do-gloria_dia.jpg', I+'rogga_torres-do-gloria_lazer.jpg', I+'rogga_torres-do-gloria_noite.jpg', I+'rogga_torres-do-gloria_lazer.jpg','Glória'),
}
CLUB = [
 'Morar compacto em condomínio clube: você paga pelos metros que usa e ganha piscina, academia e espaço gourmet sem sair de casa.',
 'Sair do aluguel começa pelo primeiro imóvel. O compacto é a porta de entrada mais acessível para ter algo no seu nome.',
 'Comprar na planta dá tempo para se organizar: você planeja a entrada enquanto o prédio sobe.',
 'Lazer completo é um dos itens mais procurados por quem aluga. Condomínio clube é argumento forte para o inquilino.',
 'Maior cidade de SC e polo industrial, Joinville tem gente chegando para trabalhar e procurando onde morar.',
 'Menos área para limpar e manter, mais tempo para você. Praticidade é o que faz o compacto ser tão procurado.',
 'Imóvel novo dispensa reforma: você recebe as chaves e já pode morar ou alugar.',
 'Planta inteligente aproveita cada metro: qualidade de vida sem pagar por espaço que você não usa.',
 'Ter imóvel próprio protege a sua família do reajuste anual do aluguel.',
]
MOT = {
 'benjamin': ([('Lazer de clube','Piscina aquecida com prainha, academia, coworking e 2 salões gourmet.'),('Plantas para todo perfil','De 1 quarto (31,90 m²) a Suíte+1 com giardino (59,15 m²).'),('Condomínio sustentável','Placa solar e carregador para carro elétrico. Entrega prevista: fev/2028.')],'Apresentação Home Club Benjamin'),
 'celebra':   ([('Torre única, 15 andares','124 apartamentos no bairro América, na Rua Timbó.'),('Do studio à Suíte+2','Plantas de 26,29 m² a 60,27 m²: para morar ou investir.'),('Lazer completo','Piscina aquecida, quiosque com churrasqueira, academia, salão gourmet e coworking.')],'Apresentação Celebra'),
 'costapark': ([('O maior lançamento da Inovar','2 torres, 10 pavimentos e 160 apartamentos na Zona Norte.'),('Plantas de 33 a 63 m²','Studio, Suíte+1 e Suíte+2. Entrega prevista: dez/2029.'),('Lazer climatizado','Piscina com aquecimento, academia, coworking e salão gourmet.')],'Apresentação Home Club Costa Park'),
 'costaesilva':([('Studio a Suíte+2','Plantas de 23,25 m² a 66,35 m²: do investidor à família.'),('Opção Giardino','Suíte+1 com área privativa ao ar livre.'),('Lazer de clube','Piscina adulto e infantil, salão de festas, gourmet, academia e coworking.')],'Apresentação Home Club Costa e Silva'),
 'brasil70':  ([('Rooftop','Área de lazer no alto do prédio, com vista.'),('Plantas maiores','Suíte+2 de 62,67 a 64,61 m² e Giardino Suíte+1 até 76,98 m².'),('Lazer para toda a família','Piscina adulto e infantil, petplace, coworking e salão gourmet.')],'Apresentação Home Club Brasil 70'),
 'dresden':   ([('2 dormitórios','De 51,59 a 52,48 m², com opções de giardino até 63,36 m².'),('Lazer completo','Piscina adulto e infantil, salão de festas, gourmet, quiosque com churrasqueira e petplace.'),('Tempo para planejar','Lançamento 2026, com entrega prevista para jul/2029.')],'Treinamento Dresden Urban Club'),
 'azaleia':   ([('2 dormitórios','De 47,60 a 48,35 m², com giardinos até 67,20 m².'),('Lazer ao ar livre','Piscina adulto e infantil, praça do fogo, pista de caminhada e playground.'),('Chave mais cedo','Entrega prevista para jun/2027.')],'Treinamento Urban Azaléia'),
 'baviera':   ([('Feito para sair do aluguel','Linha Urban: financiamento facilitado, ideal para o primeiro apartamento.'),('Plantas com giardino','De 47,60 a 48,35 m², e giardinos até 67,15 m².'),('Lazer com prainha','Piscina adulto e infantil, praça do fogo, gourmet e playground.')],'Treinamento Urban Baviera'),
 'floratta':  ([('2 dormitórios','De 50,26 a 51,06 m², com giardinos até 68,49 m².'),('Lazer completo','Piscina adulto e infantil, gourmet, quiosque com churrasqueira, playground e pergolado.'),('Chave mais cedo','Entrega prevista para jun/2027.')],'Treinamento Floratta Urban Club'),
 'torres':    ([('Plantas com giardino','De 50,26 a 51,06 m², e giardinos até 77,27 m².'),('Lazer de clube','Piscina com prainha, quadra de areia, academia, salão de festas e gourmet.'),('Obra em andamento','Início em out/2024, entrega prevista para jun/2027.')],'Treinamento Torres do Glória'),
}
def fn(m, n): return f'{m} - {n}.jpg'
jobs=[]
for pi,(s,(m,n,sub,dia,tarde,noite,mi,b)) in enumerate(P.items()):
    for ti,(th,img,crop) in enumerate( (('dia',dia,(0.5,0.4,1.0)),('tarde',tarde,(0.5,0.5,1.0)),('noite',noite,(0.5,0.5,1.0)))):
        folder={'dia':'Bom dia','tarde':'Boa tarde','noite':'Boa noite'}[th]
        jobs.append(dict(theme=th,file=f'{folder}/{fn(m,n)}',img=img,crop=list(crop),name=n,sub=sub,phrase=CLUB[(pi+ti*3)%9],why='POR QUE O COMPACTO'))
    it,src=MOT[s]; short=n.replace('Home Club ','').replace(' Urban Club','').replace('Urban ','')
    jobs.append(dict(theme='motivos',file=f'3 motivos para investir/{fn(m,n)}',img=mi,crop=[0.5,0.5,1.0],name=n,title='investir no '+short,sub=sub,items=it,src=src))
json.dump(jobs,open('fu/jobs_main.json','w'),ensure_ascii=False,indent=1); print(len(jobs))

import json
I='fu/img/'; Z='zr3n/st/'
J=[]
def B(file,bairro,img,items,name,sub,src,crop=(0.5,0.5,1.0)):
    J.append(dict(theme='bairro',file='Por que morar no bairro/'+file,bairro=bairro,img=img,crop=list(crop),items=items,name=name,sub=sub,src=src))
G=[('Perto do Centro e do distrito industrial','Endereço estratégico para quem trabalha na indústria ou no comércio central.'),
   ('Acesso rápido à BR-101','Saída fácil para o resto da cidade e para o litoral.'),
   ('Expoville no bairro','O centro de eventos e exposições da cidade fica no Glória.')]
GS='Material comercial do empreendimento; Visite Joinville'
B('Glória - Home Club Benjamin.jpg','Glória',I+'inovar_benjamin_dia.jpg',G,'Home Club Benjamin','Glória · Joinville',GS)
B('Glória - Dresden Urban Club.jpg','Glória',I+'rogga_dresden_dia.jpg',G,'Dresden Urban Club','Glória · Joinville',GS)
B('Glória - Torres do Glória.jpg','Glória',I+'rogga_torres-do-gloria_dia.jpg',G,'Torres do Glória','Glória · Joinville',GS)
B('América - Celebra.jpg','América',I+'inovar_celebra_dia.jpg',
  [('Um dos bairros de maior renda','Renda familiar média de 7,8 salários mínimos, a 2ª maior da cidade.'),
   ('Torre única de 15 andares','124 apartamentos na Rua Timbó, no coração do América.'),
   ('Do studio à Suíte+2','Plantas de 26,29 m² a 60,27 m²: para morar ou investir.')],'Celebra','América · Joinville','Joinville Bairro a Bairro 2026 (via NSC); Apresentação Celebra')
CS=[('Bairro que não para de crescer','2º mais populoso de Joinville: 34.028 moradores.'),
    ('IFSC no bairro','O Câmpus Joinville do Instituto Federal fica no Costa e Silva.'),
    ('Entre a indústria e o Centro','Ligação entre a zona industrial e o Centro, com acesso à BR-101.')]
CSS='IBGE Censo 2022; IFSC; material comercial da região'
B('Costa e Silva - Home Club Costa Park.jpg','Costa e Silva',I+'inovar_costa-park_dia.jpg',CS,'Home Club Costa Park','Costa e Silva · Joinville',CSS)
B('Costa e Silva - Home Club Costa e Silva.jpg','Costa e Silva',I+'inovar_costa-e-silva_dia.jpg',CS,'Home Club Costa e Silva','Costa e Silva · Joinville',CSS)
B('Floresta - Floratta Urban Club.jpg','Floresta',I+'rogga_floratta_dia.jpg',
  [('Bairro consolidado','22.084 moradores: o 8º mais populoso da cidade.'),
   ('Terminal Sul no bairro','Linhas de ônibus para toda Joinville a partir da Rua Santa Catarina.'),
   ('Chave mais cedo','Entrega prevista para jun/2027.')],'Floratta Urban Club','Floresta · Joinville','IBGE Censo 2022; Prefeitura de Joinville; Treinamento Floratta')
B('Itaum - Urban Baviera.jpg','Itaum',I+'rogga_baviera_dia.jpg',
  [('Terminal Itaum','Transporte coletivo integrado com toda a cidade.'),
   ('Escola e comércio por perto','CEDUP, Mercado Albino e comércio de bairro no entorno.'),
   ('Bairro com vida própria','14.449 moradores, com serviços a poucos passos.')],'Urban Baviera','Itaum · Joinville','IBGE Censo 2022; Prefeitura de Joinville; Treinamento Urban Baviera')
B('Pirabeiraba - Urban Azaléia.jpg','Pirabeiraba',I+'rogga_azaleia_dia.jpg',
  [('Acesso fácil à BR-101','Ligação rápida com o resto da cidade e a região.'),
   ('Saúde perto de casa','Hospital Bethesda e Centro Comercial de Pirabeiraba no bairro.'),
   ('Trabalho e lazer por perto','Polo industrial, Perini Business Park e Garten Shopping na região.')],'Urban Azaléia','Pirabeiraba · Joinville','Treinamento Urban Azaléia; Instituição Bethesda')

def S(file,img,head,body,src,name=None,sub=None,big=None,unit=None,crop=(0.5,0.5,1.0)):
    j=dict(theme='sabia',file='Você sabia/'+file,img=img,crop=list(crop),head=head,body=body,src=src)
    if name: j.update(name=name,sub=sub)
    if big: j.update(big=big)
    if unit: j.update(unit=unit)
    J.append(j)
S('Joinville - 01 Maior cidade de SC.jpg',I+'inovar_costa-park_noite.jpg','Joinville é a maior cidade de Santa Catarina.','À frente da Capital. Mais gente morando e trabalhando aqui significa mais procura por moradia.','IBGE, Censo 2022',big='616 mil',unit='HABITANTES')
S('Joinville - 02 Mais de 100 mil novos moradores.jpg',I+'rogga_dresden_noite.jpg','Joinville ganhou mais de 100 mil moradores em 12 anos.','Entre os Censos de 2010 e 2022. Cidade que cresce precisa de novos apartamentos.','IBGE, Censos 2010 e 2022',big='+100 mil',unit='MORADORES DESDE 2010')
S('Joinville - 03 IDH muito alto.jpg',I+'inovar_benjamin_noite.jpg','O IDH de Joinville é considerado muito alto.','21º lugar entre mais de 5 mil municípios do Brasil, com destaque para a longevidade.','PNUD, Atlas do Desenvolvimento Humano (2010)',big='0,809',unit='IDHM · 21º DO BRASIL')
S('Joinville - 04 Economia forte.jpg',I+'rogga_torres-do-gloria_noite.jpg','Joinville está entre as maiores economias do país.','2º maior PIB de Santa Catarina e 25º do Brasil. Emprego forte sustenta a procura por moradia.','IBGE, PIB dos Municípios 2021',big='R$ 45 bi',unit='PIB MUNICIPAL')
S('Joinville - 05 Bolshoi.jpg',I+'inovar_celebra_noite.jpg','A única escola do Teatro Bolshoi fora da Rússia fica em Joinville.','Desde 2000 a cidade forma bailarinos para o mundo. Cultura também é qualidade de vida.','Escola do Teatro Bolshoi no Brasil',big='Bolshoi',unit='DESDE 2000')
S('Joinville - 06 Festival de Dança.jpg',I+'rogga_floratta_noite.jpg','O maior festival de dança do mundo acontece aqui.','Reconhecido pelo Guinness pelo número de participantes, o Festival de Dança de Joinville existe desde 1983.','Guinness World Records; Visite Joinville',big='Nº 1',unit='DO MUNDO EM DANÇA')
S('Inovar - Home Club Costa Park.jpg',I+'inovar_costa-park_dia.jpg','O Costa Park é o maior lançamento da história da construtora.','2 torres, 10 pavimentos e 160 apartamentos no Costa e Silva, de 33 a 63 m².','Apresentação Home Club Costa Park','Home Club Costa Park','Costa e Silva · Joinville',big='160',unit='APARTAMENTOS')
S('Inovar - Home Club Benjamin.jpg',I+'inovar_benjamin_lazer.jpg','O Benjamin tem placa solar e carregador para carro elétrico.','Energia limpa no condomínio ajuda a reduzir custos das áreas comuns e valoriza o imóvel.','Apresentação Home Club Benjamin','Home Club Benjamin','Glória · Joinville')
S('Rogga - Dresden Urban Club.jpg',I+'rogga_dresden_lazer.jpg','A construtora do Dresden já está presente em 14 bairros de Joinville.','34 empreendimentos e 27 entregas na cidade. Experiência local conta na hora de escolher onde investir.','Treinamento Dresden Urban Club','Dresden Urban Club','Glória · Joinville',big='27',unit='ENTREGAS EM JOINVILLE')
S('Rogga - Urban Baviera.jpg',I+'rogga_baviera_lazer.jpg','A linha Urban foi pensada para quem quer sair do aluguel.','Imóveis em regiões centrais, com financiamento facilitado, ideais para o primeiro apartamento.','Treinamento Urban Baviera','Urban Baviera','Itaum · Joinville')
S('Rogga - Urban Azaléia.jpg',I+'rogga_azaleia_lazer.jpg','O Azaléia tem um terreno de mais de 48 mil m².','6 torres e 336 apartamentos de 2 dormitórios, com entrega prevista para jun/2027.','Treinamento Urban Azaléia','Urban Azaléia','Pirabeiraba · Joinville',big='48 mil m²',unit='DE TERRENO')
S('ZR3 - Dualite.jpg',Z+'dual_sala.jpg','O Dualité tem mais de 800 m² de lazer.','Duas torres com suíte + 1 dormitório, de 50 a 132 m², a 2 minutos da BR-101.','LP Alto Padrão Compacto (ZR3)','Dualité','Decorado · Glória',big='800 m²',unit='DE LAZER')
S('ZR3 - Artus.jpg',Z+'a07_int.jpg','O Artus tem mais de 1.000 m² de lazer.','Piscina com borda infinita e prainha, beach tennis, futevôlei, spa com sauna e academia. Entrega prevista: mar/2028.','LP Alto Padrão Compacto (ZR3)','Artus','Anita Garibaldi · Joinville',big='1.000 m²',unit='DE LAZER')

def M(file,img,title,sub,items,src,name,crop=(0.5,0.5,1.0)):
    J.append(dict(theme='motivos',file='3 motivos para investir/'+file,img=img,crop=list(crop),name=name,title=title,sub=sub,items=items,src=src))
LPS='LP Alto Padrão Compacto (ZR3)'
M('ZR3 - Dualite.jpg',Z+'dual.jpg','investir no Dualité','Glória · Joinville',
  [('Duas torres no Glória','Suíte + 1 dormitório, de 50 a 132 m², com unidades Giardino.'),
   ('Mais de 800 m² de lazer','Piscina com prainha e borda infinita, coworking e minimercado.'),
   ('Entrada facilitada','Entrada parcelada direto com a construtora, a 2 min da BR-101.')],LPS,'Dualité',(0.5,0.35,1.0))
M('ZR3 - Artus.jpg',Z+'a02.jpg','investir no Artus','Anita Garibaldi · Joinville',
  [('Mais de 1.000 m² de lazer','Piscina com borda infinita, beach tennis, spa e academia.'),
   ('13 tipologias, 22 a 53 m²','Lofts e suíte + 1 dormitório, com sacada e churrasqueira.'),
   ('Vizinho do Cidade das Águas','A poucos metros de um dos lançamentos que movimentam a região.')],LPS+'; Hernandes','Artus',(0.5,0.3,1.0))
M('ZR3 - Studio G8.jpg',Z+'g8.jpg','investir no Studio G8','América · Joinville',
  [('Pensado para render','Studios de 21 a 22 m² projetados para locação de curta temporada.'),
   ('Perto do Cau Hansen','A menos de 1 km do Centro de Eventos, no bairro América.'),
   ('Planta otimizada','Cozinha integrada, bancada de trabalho e 9 tipologias. Entrega 2029.')],LPS,'Studio G8',(0.5,0.3,1.0))
S('ZR3 - Studio G8.jpg',Z+'g8_int.jpg','O Studio G8 foi projetado para locação de curta temporada.','Studios de 21 a 22 m² a menos de 1 km do Centro de Eventos Cau Hansen, no América.','LP Alto Padrão Compacto (ZR3)','Studio G8','América · Joinville',big='21 m²',unit='STUDIO PARA RENDA')
S('ZR3 - Decorado Artus e Dualite.jpg',Z+'dartus_b.jpg','O decorado que você visita vale para dois endereços.','A mesma planta existe no Artus e no Dualité: você conhece o apartamento e escolhe a localização.','Material ZR3','Artus e Dualité','Decorado ZR3',crop=(0.5,0.55,1.0))
B('Anita Garibaldi - Artus.jpg','Anita Garibaldi',Z+'a02.jpg',
  [('Vizinho do Cidade das Águas','O Artus fica a poucos metros do lançamento que movimenta a região.'),
   ('Região em valorização','Um dos bairros que mais se valorizam em Joinville.'),
   ('Lazer de resort','Mais de 1.000 m² de lazer, com piscina de borda infinita e spa.')],'Artus','Anita Garibaldi · Joinville','Hernandes Negócios Imobiliários; LP Alto Padrão Compacto (ZR3)',(0.5,0.3,1.0))
B('Glória - Dualite.jpg','Glória',Z+'dual.jpg',G,'Dualité','Glória · Joinville',GS,(0.5,0.35,1.0))
B('América - Studio G8.jpg','América',Z+'g8.jpg',
  [('Um dos bairros de maior renda','Renda familiar média de 7,8 salários mínimos, a 2ª maior da cidade.'),
   ('Perto do Cau Hansen','A menos de 1 km do Centro de Eventos Cau Hansen.'),
   ('Comércio na porta','Na Rua Marechal Floriano Peixoto, atrás do Balaroti.')],'Studio G8','América · Joinville','Joinville Bairro a Bairro 2026 (via NSC); LP Alto Padrão Compacto (ZR3)',(0.5,0.3,1.0))
B('Saguaçu - Home Club Brasil 70.jpg','Saguaçu',I+'inovar_brasil-70_dia.jpg',
  [('A poucos metros do Alvorada','Localização prática no Saguaçu, perto do dia a dia.'),
   ('Rooftop com vista','Área de lazer no alto do prédio.'),
   ('Plantas maiores','Suíte+2 de 62,67 a 64,61 m² e Giardino Suíte+1 até 76,98 m².')],'Home Club Brasil 70','Saguaçu · Joinville','Hernandes Negócios Imobiliários; Apresentação Home Club Brasil 70')
json.dump(J,open('fu/jobs_extra.json','w'),ensure_ascii=False,indent=1); print(len(J))

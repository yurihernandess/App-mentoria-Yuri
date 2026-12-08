# Playbook – Vídeos de acompanhamento de obra Rogga (Hernandes Negócios Imobiliários)

Rotina semanal executada por uma tarefa agendada. Objetivo: assim que a Rogga publicar
as fotos de drone de um novo mês, gerar os vídeos e um calendário de postagem que cubra as semanas seguintes.

## Quando a Rogga publica (levantado em 25/11/2026)
- Joinville: todas as obras no mesmo lote, entre os dias 10 e 20 do mês seguinte
  (set/26 publicado em 20/10; out/26 em 11/11; ago/26 em 10/09).
- Litoral (Penha, Balneário Piçarras, Barra Velha): lote separado, cerca de 1 semana depois
  (out/26 publicado em 16/11).
- Responsável na Rogga: Letícia Fernandes (pasta "Drones Obras").

## Fontes (Drive Rogga, compartilhado por link)
- Drones Obras: `1OZNZ9tSaI42g2g3zJ8ukidaWoLOVZuDg`
  - Joinville `1fSIHUE1akzse1LhFal1tz1pmV3P-6tYU` · Penha `1KLIlI1Whh8p5Xh6N1byoat2qZMrc5NaP`
  - Balneário Piçarras `1SnI85jAlND5yWGA3UzU9fBVpLbGaPS6u` · Barra Velha `1Wapmr2H5ajN06WWlMs-OfAmqhYlOvyss`
- Produtos (renders 3D, logos, plantas): `1S3qZploO2HCxv0HE4wFnRYQsDoBgw0jn` (Joinville `1m7FNMqRswqAboULSrIkG6_usESzlGZHl`).
  `tools/prod_files.json` já tem o mapeamento dos renders de Joinville.
- Listar pasta pública: `node tools/list2.js <folderId> <profundidade>`.
- Baixar arquivo: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`.
- Data de publicação de uma pasta: Google Drive MCP `get_file_metadata` (campo createdTime).

## Estado
`state.json` guarda o último mês processado por obra. Depois de cada rodada, atualize, faça commit e push
na branch `claude/real-estate-video-editing-pzs9xv`. Nunca versione fotos ou vídeos (ver `.gitignore`).

## Passo a passo semanal
1. Liste as pastas de mês de cada obra. Se nenhuma obra tiver um mês mais novo que o `state.json`, encerre a rodada
   sem produzir nada, apenas com uma notificação curta ("sem fotos novas").
2. Para as obras com mês novo:
   - Baixe o histórico de meses em `joinville/months/` com `tools/fetch_all.py` e escolha as fotos com `tools/pick.py`
     (mesmo ângulo mês a mês). Faça uma folha de contato e confira visualmente.
   - **Reels 9:16 por empreendimento** (`evo.py`, um spec por obra). Rodar os 7 estilos
     `morph, slider, hyper, mosaic, polaroid, triptych, rewind`, trocando o estilo de cada obra todo mês
     (estilo = lista[(índice_da_obra + número_do_mês) % 7]), para não repetir o padrão.
   - **Reel do litoral** com Penha + Piçarras + Barra Velha juntas (`engine.py`, modelo `specs/O_litoral3.py`).
   - **Resumão YouTube 16:9 Joinville** (`yt_obras.py`, modelo `specs/YT_obras_jv.py`): projeto (renders), obra (timelapse), hoje.
3. Faça a conferência (QC) extraindo quadros de cada vídeo e olhando: textos sem corte, datas certas, nome certo.
4. Monte `CALENDARIO_<mes>.md`: 1 Reel por dia útil, intercalando Joinville e litoral, até cobrir as semanas
   até o próximo lote. YouTube na primeira segunda-feira.
5. Entregue os MP4 com SendUserFile e envie uma notificação push resumindo o que ficou pronto e o calendário.

## Regras de conteúdo
- Usar só informação confirmada. Em renders, sempre "Imagem ilustrativa". Na legenda, citar "Imagens: Rogga".
- Urban Orquídeas já foi ENTREGUE (confirmado pelo Yuri em 25/11/2026).
- Identidade: azul #091A36 e dourado #B39058, WhatsApp (47) 92001-5396, @imobiliariahernandes, CRECI 11540J.
- Sem trilha musical (o Yuri coloca no Edits); só efeitos sonoros.
- Não pedir confirmação para detalhes de edição. Decida e entregue.

## Dependências
ffmpeg, Python 3 com Pillow e numpy, Node com Playwright (já vêm no ambiente). Fontes Inter e JetBrains Mono do sistema.

## Referência de estilo: Renan Monteiro (@renanmonteirox), aplicar sempre
- YouTube: entregar **3 títulos + 3 thumbnails** por vídeo, para usar no "Testar e comparar" do YouTube Studio.
  Variações: (A) grade/visão geral, (B) antes × depois com faixa vermelha, (C) pergunta provocativa ("Vale a pena comprar na planta?").
- Gancho em tom de alerta ("Se você ___, está errando"), com faixa de texto vermelha/desgastada sobre o vídeo.
- Corte de quebra de padrão (meme/imagem inesperada) a cada 5–8 s em vídeos falados.
- Legenda: frases curtas, uma ideia por linha, números concretos, "dados e não achismo".
- Gancho para o dia seguinte no fim da legenda ("amanhã eu mostro…"), criando série.
- Chamada por palavra-chave nos comentários ("Comenta OBRA que eu te mando a tabela") com resposta automática na DM.
- Prova com dados (prints de CRM/resultados) e bastidores ("POV: …").

## Referência de estilo: "10 animações Claude" (editorial), para vídeos explicativos
Referência enviada pelo Yuri em 08/12/2026. Use em vídeos de "explicar um conceito" (poder de compra, MCMV, comprar × alugar, financiamento). Primeiro vídeo nesse estilo: "Poder de compra explicado com uma caixa de Bis" (`poder.py`).

**Página**
- Fundo off-white (#F6F5F1) com grid de pontos discreto. Nada de gradiente escuro nem dourado na página.
- No topo, um título preto e pesado (InterDisplay Black, cerca de 100px) com 2 a 3 palavras.
- Abaixo dele, uma linha de acento em serifa itálica vermelha (#D63027) com uma estrela ✱, e depois um subtítulo cinza entre parênteses dizendo o público, ex.: "(para quem quer sair do aluguel)".
- Microtextos em fonte mono (JetBrains Mono), cinza e em caixa alta: marca à esquerda, @ à direita.

**Estrutura**
- **Índice numerado à esquerda (01, 02…):** os nomes dos itens aparecem conforme o vídeo avança. O item ativo ganha uma marca-texto amarela (#FFE94A) que "pinta" da esquerda para a direita.
- **Card arredondado à direita (raio ~44px, sombra suave, 720×1280):**
  - Mostra o vídeo falado (talking head) ou a animação do item.
  - A animação entra por cima do vídeo com fade de 0,18s e um "pop" de escala (0,965 → 1).
  - O áudio da fala continua por baixo.
- **Cards de animação:**
  - Fundo preto (#0E0E10), ou claro no card final de virada.
  - Kicker mono "0X · TEMA" com um traço vermelho embaixo.
  - Frase curta em branco pesado, mais uma linha em serifa itálica vermelha.
  - Um número gigante animado (contador 20→10, 0→63 m²) com sublinhado vermelho.
  - Desenho em contorno vermelho (planta, área encolhendo, barras).
- **Legendas dentro do card:** caixa alta, branco com contorno. A palavra falada no momento ganha um fundo amarelo com texto preto.
- **Rodapé fixo:** "Salve o post e comente «PALAVRA»". A palavra vai em serifa itálica vermelha com marca-texto amarelo, seguida de uma linha cinza explicando o que a pessoa recebe.
- **Cartela final:** grade com 3 dos cards do vídeo, depois "Comente «PALAVRA»" grande (o amarelo pinta a palavra) e, por fim, logo, WhatsApp, CRECI e a linha legal.

**Ritmo**
- Uma animação a cada 4 a 6 segundos de fala, sincronizada com a palavra-chave dita ("20", "63 metros", "diminuir", "ontem").
- Corte todos os silêncios acima de 0,35s.
- Alterne zoom 1,0 / 1,22 a cada corte, ancorado no rosto.

**Regras**
- Número que não tem fonte não vira dado: o gráfico leva "REPRESENTAÇÃO ILUSTRATIVA · SEM ESCALA" e não mostra valores.
- Comparação contada pelo corretor é identificada como tal ("COMPARAÇÃO CONTADA PELO YURI").
- Planta desenhada leva "PLANTA ILUSTRATIVA".
- Cada palavra do CTA precisa de um gatilho criado no Kommo antes de postar.

**Biblioteca de cards (`video-pipeline/ed.py`, criada em 08/12/2026 para os anúncios do Costa Park).** Cada card é uma função e pode ser reaproveitado em qualquer vídeo:
- `num`: contador gigante (20→10, 63 m², R$ 6 mil, "6 a 10%").
- `quote`: a objeção do cliente entre aspas, digitada palavra por palavra, com resposta em marca-texto ("Será mesmo?").
- `compare`: duas colunas, como em "COMPRAR × ALUGAR" (ex.: MCMV × bancos), com linhas ilustrativas e brilho laranja no rodapé.
- `city`: cidade 3D branca isométrica, prédios subindo, o empreendimento em amarelo e um pin vermelho.
- `exploded`: vista explodida, com as lajes das plantas se separando e a metragem ao lado.
- `blueprint`: planta real convertida em traço branco sobre azul e revelada de cima para baixo.
- `slider`: antes/depois com barra arrastando (ex.: piscina de dia × de noite).
- `reveal`: "o clube em cinco imagens", grade que vai se preenchendo.

Ainda não usados: o mapa 3D com trajeto e o mapa do Brasil com contador.

**Regras extras:**
- Anúncio pago usa o CTA "Toque em «Saiba mais»", porque anúncio não tem comentário.
- Post orgânico usa "Comente «PALAVRA»".
- Deixe a faixa das legendas (y 1090 a 1170 dentro do card) livre de conteúdo do card.

## Processo obrigatório ao receber uma referência nova (desde 08/12/2026)
1. **Destrinchar antes de editar.** Extrair quadros em alta de cada trecho, transcrever a narração e listar cada recurso: layout, tipografia, cores, transição, ritmo, CTA, elementos fixos e final.
2. **Montar a lista de recursos** e decidir o que entra e o que não entra. O que não entrar precisa ter um motivo escrito (ex.: número sem fonte).
3. **Conferir a entrega contra a lista, item por item,** e não só se "ficou bonito".
4. **Antes de entregar:**
   - Duração do vídeo igual à do áudio (o `ed.render` já imprime "OK" ou "DESSINCRONIZADO").
   - Quem fala ocupa bem o card: se a pessoa está longe na rua, use `track` (crop que segue o corpo).
   - Nenhum conteúdo do card fica embaixo da faixa de legendas.

**Recursos da referência "10 animações" já no motor (`ed.py` v2):**
- Transição com uma linha branca vertical e botão "‖" atravessando o card.
- Cronômetro regressivo no topo direito e @ no topo esquerdo.
- Marca-texto verde-limão só no número do item ativo, com o nome entrando letra por letra.
- Kicker com a localização (ex.: "COSTA E SILVA · JOINVILLE").
- Barra de dados no prédio 3D (m² · tipos · financiamento).
- Cadeado nos quadros da revelação.
- Final com a página rolando para cima e grade de 6 cards em loop.
- Rodapé "Salve o post e comente «PALAVRA»" (orgânico) ou "Toque em «Saiba mais»" (anúncio).

## Regra de corte de fala (desde 08/12/2026, após erro "piscina, academia" → "psidemia")
1. Nunca cortar por timestamp de transcrição. Cortar só **dentro de silêncios detectados no áudio** (`cuts.tight()`: `silencedetect -34dB`, pausas > 0,38 s viram ~0,23 s; a fala inteira fica).
2. Remover uma frase inteira só se ela começar e terminar em silêncio, e só com motivo (erro, repetição). Nunca remover fala útil para "encurtar".
3. QA obrigatório antes de entregar: **transcrever o vídeo FINAL** e comparar palavra a palavra com o bruto. Qualquer palavra faltando ou deformada reprova o render.
4. Dado mostrado na tela (área, preço, planta) vem do material oficial da construtora. Conferir a legenda de cada imagem: a planta 5 do Costa Park é a Suíte+1Q **opcional de 63 m²**, e não "54 m²".
5. Quando a fala cita planta, imóvel ou área comum, usar a imagem real (Drive) no card. Desenho esquemático só se não houver imagem.

## Variar o formato entre vídeos da mesma leva (desde 08/12/2026)
Nunca entregar uma leva com o mesmo esqueleto. `ed.render` tem 3 layouts (`layout=`) e 3 fechamentos (`end_style=`):
- `editorial`: vídeo em card + índice lateral + wipe de linha (referência "10 animações"). Fechamento claro com grade.
- `full`: tela cheia, barras de progresso estilo stories, selo de capítulo, cards em tela cheia com wipe, pílula de CTA. Fechamento `dark`.
- `pip`: explicador. O gráfico sobe em tela cheia, o rosto fica em bolha no canto, a linha do tempo é horizontal e a legenda vai palavra por palavra. Fechamento `lime`.
Numa leva de 3 vídeos, usar os 3. Variar também a ordem e o tipo dos cards.

## Cor: iPhone grava em HDR (desde 08/12/2026, após "eu tô verde")
- Antes de editar, sempre rodar `ffprobe ... color_transfer`. Se der `arib-std-b67` (HLG) ou `smpte2084` (PQ), converter para SDR **antes** de qualquer render, senão a pele fica verde e lavada:
  `zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0:peak=4,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=brightness=0.04:contrast=1.02:saturation=1.1`
- Gerar o proxy SDR (`fps=30`, sem áudio) e usar `src=proxy`, `asrc=original`.
- QA: comparar a média RGB da pele num crop do rosto. Verde > vermelho×0,9 indica cor errada.
- Gravação horizontal 4K → vertical: `facetrack.py` (OpenCV) gera os keyframes de crop, e `cfg['land']=(2880,1620)`.

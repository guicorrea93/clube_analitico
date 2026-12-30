# Perguntas ao Guilherme: ordem do inventário e guia (INVR, 30/12/2026)

### INVR-D1 Continentais extintas e internacionais: em que camada

- **Hoje:** a camada 1 tem só as continentais e internacionais ativas. As continentais extintas estão na camada 8 e, dentro
  dela, depois de todas as ligas extintas. Exemplos: Supercopa Sudamericana em 706 de 932, Recopa da UEFA em 1144 de 1647,
  Recopa da CAF em 643 de 912. Elas ficam atrás das 3ªs divisões e das estaduais ativas. Ao mesmo tempo, torneios bilaterais
  menores estão na camada 1, antes de todas as 1ªs divisões: Qatar-UAE Super Cup e Super Shield, Liivimaa karikas, Marianas
  Club Championship.
- **Opções:**
  - A) Fica como está.
  - B) Todas as continentais e internacionais, ativas e extintas, na camada 1. A ordem dentro dela: continental ativa,
    continental extinta, internacional ativa, internacional extinta.
  - C) Três níveis:
    - Camada 1: as continentais oficiais da confederação, primeiro as ativas e logo depois as extintas (Supercopa, Copa
      Conmebol, Mercosul, Merconorte, Copa de Oro, Recopas, Intertoto, Copa das Feiras, CAF Cup, Asian Super Cup...).
    - Logo depois da 2ª divisão (camada 4): as internacionais de zona, ativas e extintas (CECAFA, Golfo, ASEAN, Caribbean
      Cup, UNCAF, CFU, WAFU, Maghreb, Mitropa, Copa Latina, Copa Aldao, Tie Cup, Balkans).
    - Com as supercopas e as copas menores (camadas 6 e 8): os torneios bilaterais e menores (Qatar-UAE, Liivimaa, Texaco,
      Anglo-Scottish, Setanta, Atlantic Cup...).
- **Prova:** `ordem-de-importancia.csv` (os pos_conf acima); `futebol/montar_inventario.py`, camada() (linhas 248-249) e a
  chave da ordem (linha 276, que ordena pela divisao antes, com copa = 99); a Recopa da UEFA foi da UEFA de 1960 a 1999:
  https://en.wikipedia.org/wiki/UEFA_Cup_Winners%27_Cup ; Mercosul e Merconorte como antecessoras da Sul-Americana
  (COMECE-AQUI do inventário, seção 4): https://en.wikipedia.org/wiki/Copa_Mercosur
- **Recomendação:** C. Ela segue a sua regra (continental antes de nacional, e mais ainda antes de 2ª divisão) sem pôr um
  torneio de dois países na frente da Premier League.
- **Ids:** INVR-001, INVR-008.

### INVR-D2 MUNDO (intercontinentais e globais): ordem e quem coleta

- **Hoje:** o MUNDO tem 16 linhas, e nenhuma falta. A ordem é: 1 Mundial de Clubes, 2 Intercontinental da FIFA (2024-),
  3 Arab Club Champions Cup, 4 Copa Intercontinental (1960-2004), depois Interamericana, Afro-Asian, Suruga, Copa Rio...
  Nenhum dos 7 agentes do plano de coleta tem o MUNDO, e o plano não fala de continentais. O recado da Oceania põe a OFC
  Champions League como 1ª do lote e pede para "combinar com o agente 1".
- **Opções:**
  - A) Fica como está, e cada agente regional coleta as continentais da sua confederação. O MUNDO fica sem dono.
  - B) Ordem por importância no MUNDO: Mundial de Clubes, Copa Intercontinental (1960-2004), Intercontinental da FIFA,
    Copa Rio (1951-52, com o Octogonal de 1953), Interamericana, Supercopa de Campeones Intercontinentales, Suruga,
    UEFA-CONMEBOL Challenge, Iberoamericana, Afro-Asian, e depois as árabes, a Outre-Mer e a Brion. Um agente próprio
    ("continentais e mundo") coleta o MUNDO e as camadas 1 de todas as confederações. Os clubes são de todos os países,
    e os nomes têm de bater com o banco (plano 2.2).
  - C) Igual à B, mas o MUNDO e as continentais ficam com os agentes regionais: a CONMEBOL e as intercontinentais com o
    agente América do Sul, e cada confederação com o seu agente.
- **Prova:** a FIFA reconheceu em 27/10/2017 os campeões da Intercontinental como campeões mundiais:
  https://en.wikipedia.org/wiki/Intercontinental_Cup_(football) ; plano de coleta, seção 1 (só fases nacionais) e seção 3.
- **Recomendação:** B. As 1ªs divisões já estão quase todas no banco (camada 2: 219 de 224), então os nomes dos clubes já
  existem para conferir.
- **Ids:** INVR-002, INVR-012.

### INVR-D3 Copa nacional (camada 3), 1ªs divisões de outra época e 2ªs regionais

- **Hoje:**
  - A camada 3 vem antes da 4, como no plano (fase 2 antes da fase 3): isto está certo.
  - A copa principal é escolhida sozinha: a copa nacional ativa mais longa.
    - Por isso, o México ficou com a Copa Conecta (3º e 4º nível) no lugar da Copa México (1932-2019, na camada 8).
    - As Ilhas Virgens Britânicas ficaram com uma pós-temporada dos 4 primeiros, a Indonésia com uma copa da liga de 2026
      e Timor-Leste com a Taça da Liga de 2026.
    - O Peru e a Bolívia têm uma copa na camada 3, mas o plano diz "Peru e Bolívia sem copa (24/11)". As duas já são os
      pacotes per-copa-liga e bol-copa-liga.
    - A copa de cerca de 24 países, quando é extinta ou intermitente com fim em ano, cai na camada 8 (Copa de Honduras,
      Coupe de Guinée, Coupe du Bénin, Sri Lanka FA Cup...).
  - As 1ªs divisões de outra época estão na camada 8, atrás das 3ªs divisões e das estaduais ativas: são 103 linhas, como
    a Kor Royal Cup, a Perserikatan, a FAS League, as ligas do apartheid e o Championnat USFSA.
  - As 2ªs divisões em grupos regionais estão na camada 5, não na 4: Cymru North e South, as duas 2ªs da Bósnia,
    Botswana First Division North e South.
- **Opções:**
  - a) Copa principal:
    - A) automática, como hoje;
    - B) escolhida à mão, uma por país: a copa aberta da federação, mesmo extinta ou intermitente. Nenhuma para o Peru
      e a Bolívia, como diz o plano.
  - b) 1ªs divisões de outra época:
    - A) camada 8, como hoje;
    - B) logo depois da 1ª divisão do país (camada 2);
    - C) logo depois da camada 4, antes das 3ªs divisões.
  - c) 2ª divisão regional: A) camada 5, como hoje; B) camada 4.
- **Prova:** plano de coleta, seção 1, fase 2 ("copa nacional de cada federação, como a Copa do Brasil") e seção 3 (Peru e
  Bolívia); observação de `mex-nac-copa-conecta` ("para clubes do 3º e do 4º nível"); https://en.wikipedia.org/wiki/Copa_MX ;
  https://en.wikipedia.org/wiki/Cymru_North ; https://en.wikipedia.org/wiki/Perserikatan
- **Recomendação:** a) B; b) C; c) B. A copa aberta é a fase 2 do plano. Uma 1ª divisão de outra época vale mais do que uma
  3ª de hoje, mas é outra competição, sem unificação, e por isso vem depois das fases 1 a 3. O 2º nível em grupos regionais
  é a fase 3.
- **Ids:** INVR-004, INVR-005, INVR-006, INVR-007, INVR-014, INVR-016.

### INVR-D4 Linhas que travam um lote: conjuntos, sem fonte, em andamento

- **Hoje:** o guia (seção 6) manda decidir com você antes de coletar uma linha de conjunto, mas o `ordem-de-importancia.csv`
  não diz quais linhas são conjuntos. Algumas estão no começo da camada 5: Ligues Régionales de Centrafrique (CAF 198),
  Ligues Provinciales du Tchad (200), Sudan Local Leagues (239), Saint Vincent Regional Leagues (CONCACAF 140),
  Afghanistan Provincial Leagues (AFC 193). Também não há marca para as linhas sem fonte de jogos ou em andamento, como a
  KIFF Pro League (OFC 15), que está no 1º lote da Oceania.
- **Opções:**
  - A) Fica como está: o agente descobre ao pesquisar e para o lote.
  - B) Uma coluna `marca` no ordem CSV (conjunto, sem fonte, em andamento, aguarda decisão). O agente pula a linha marcada
    e completa o lote com a próxima. As marcadas vão numa lista para você decidir de uma vez.
- **Prova:** GUIA-PARA-COLETA.md, seção 6; recado-coleta-oceania.md, passo 6 (só fala de limite de fonte).
- **Recomendação:** B.
- **Ids:** INVR-011.

### INVR-D5 A ordem do inventário vale para todos os agentes?

- **Hoje:** só o recado da Oceania diz que a lista do inventário "substitui a fase 4 do plano". O plano de coleta (seção 1)
  "vale acima de qualquer ordem" e não foi mudado. O guia diz que as camadas "seguem o plano", mas o plano não tem as
  camadas 1 (continentais) e 8 (históricas). As páginas `inventario-*.html` mostram outra ordem (prioridades P1 a P7).
- **Opções:**
  - A) A lista vale só para a Oceania, e os outros seguem o plano.
  - B) Pôr no plano (seção 1) que, terminadas as fases 1 a 3, todos seguem o `ordem-de-importancia.csv` da sua
    confederação, menos o Brasil (seção 1.2), com as respostas de D1 a D4. As páginas passam a mostrar a camada e o
    `pos_conf`.
- **Prova:** docs/coleta/plano-de-coleta.md, seção 1; docs/inventario/recado-coleta-oceania.md; COMECE-AQUI do
  inventário, seção 5.4.
- **Recomendação:** B.
- **Ids:** INVR-012, INVR-013, INVR-017.

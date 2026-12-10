# Catálogo de fontes

Revisão profunda de 22/11/2026, atualizada na 4ª rodada (03/12/2026). Uma entrada por fonte, juntando o que os
revisores testaram (`revisao/rodada3/fontes_<P>.md` e `revisao/rodada4/fontes_<GRUPO>.md`) e as fontes que as coletas
usam. Amostra = jogos casados com o pacote ou o banco: "placar igual / data igual". O que a 4ª rodada acrescentou numa
entrada que já existia vem marcado "**Rodada 4:**".

Regras de uso (valem para todas):
- 1 pedido a cada 2 s, cache em `data/cache/`, tratar o 429 (esperar 30-60 s). Os revisores e coletores dividem o IP.
- Não tente contornar bloqueio.
- Fonte que copia outra não conta como segunda opinião (ex.: a Wikipédia pt cita o Bola n@ Área; muitas páginas da
  Wikipédia copiam a RSSSF).

Agentes: CB = coleta Brasil, CE = coleta Europa, CS = coleta América do Sul, CN = coleta CONCACAF, AS = coleta Ásia,
OC = coleta Oceania, AF = coleta África, BP = banco e painel (agente 1).

Ordem de preferência das coletas (plano de coleta, 2.1): site oficial da liga ou federação; RSSSF (base histórica);
ogol (data, rodada, código do clube e escudo); ESPN; Wikipédia (2ª fonte de campeão e vice, também na língua do país);
football-data e engsoccerdata. Campeão e vice precisam bater em duas fontes.

## Geral

### Transfermarkt (calendário e ficha do jogo)
- **Endereço:** calendário `https://www.transfermarkt.com.br/<liga>/gesamtspielplan/wettbewerb/<código>/saison_id/<ano>`
  (ex.: BRA1, BRA2, BRA3, BRA4, BRC, BCP1, IT1, L1, FR1, PO1, ES1, EFD1, AR1N, URU1, CLPD, COLP, TDeA/TDeC, PR1A);
  ficha `https://www.transfermarkt.com/spielbericht/index/spielbericht/<id>`. O `saison_id` é, em geral, o ano anterior.
- **Cobre (calendário: data, hora, rodada, placar, id da ficha):** Série A 1985+ (1985 parcial; 1986 sem grupos E-H);
  Série B 2005+; Série C 2009+; Série D 2010+; Copa do Brasil 1998+; Paulista 2006+; Itália todas; Alemanha 1963/64+;
  França 1948/49+ (antes errado); Portugal 1934/35+; Inglaterra 1888/89 e 1922/23-1991/92 (EFD1; 1889-1922 parcial) e
  Premier League (GB1); Espanha todas; Argentina 2010s; Uruguai 2005/06+; Chile 1990-1996, 1998-2001, 2018-2025;
  Colômbia 2000s+; Peru 2006 e 2014+; Paraguai 2015+; Equador só 2019, 2025 e 2026.
- **Cobre (ficha):** autores com minuto, árbitro, público, cartões, escalações. Até em jogos antigos (Inglaterra 1888+,
  França 1977, Alemanha 1972); no Brasil, público e árbitro só em parte das fichas antes de 2009.
- **Como baixar e custo:** calendário em lote (1 página por temporada, 120-700 KB). Ficha jogo a jogo (~117 KB):
  autores da Série A 1985-2002 ~5.600 páginas (~3 h); França ~27 mil; Portugal 1990+ ~11 mil (~6 h); Inglaterra
  1888-1960 ~14.450 (~8-9 h).
- **Amostras:** Série A 1990s 2.498 jogos: 2.493 / 2.138 (as datas diferentes são, em boa parte, erro do banco); Série A
  2010s 380 / 380 / 380. Série C 2010s placar 468/468; Série D 2010s 840/840. Alemanha 19.220 / 19.220 placares; 102
  das 116 datas diferentes ele acerta. França 27.900 jogos, 17 placares diferentes (3 erros do pacote). Portugal
  20.918 de 20.936 placares; 19.413 datas. Inglaterra 1888-1960: 15.837 jogos, 15.824 / 15.826. Chile 4.713 jogos, 24
  placares diferentes. Argentina 2018/19: 298 de 300 placares. Fichas: Brasil 29 de 30 com a soma dos autores igual ao
  placar; Inglaterra antiga 23 de 24, todas com público.
- **Serve a:** BP (datas da Série A 1985-1999 e da B 2005+; autores da A 1985-2002; árbitro e público); CB (3ª opinião
  de datas da C, D e Copa); CE (datas do Alemão e do Francês; autores e público do Inglês antigo; árbitro e público de
  Portugal); CS (3ª opinião de placar do Chile 1990-1995; árbitro e público).
- **Cuidados:** data em fuso europeu ou UTC (jogo noturno com ±1 dia; Copa 2000s com +1 em 45 de 207); pênaltis somados
  ao placar nos mata-matas (Brasil 1988 e Copa); nomes trocados ("Botafogo FC" é o de Ribeirão Preto; Portugal 1935-1937
  troca Vitória de Setúbal e Guimarães); Portugal antes de 1994/95 com a data da rodada; Série B 2003-2004 errada;
  GB1 antes de 1992 devolve a temporada atual (usar EFD1). Sempre com uma segunda fonte.
- **Rodada 4 (códigos novos do calendário `gesamtspielplan`, testados):**
  - Europa: NL1 (desde 1956/57), BE1 (completo desde ~1970), SC1 (desde 1994/95), TR1 (desde 1988/89), GR1 (desde
    1995/96), ZYP1 (desde 2005/06, slug "protathlima-cyta"), DDR (DDR-Oberliga 1949/50-1989/90; 1990/91 não carrega; em
    1952/53 troca a ordem dos turnos), TS1 (Tchéquia desde 1993/94), A1 (Áustria desde 1974/75), C1 (Suíça, completo
    desde 1938/39), DK1 (Dinamarca desde 1991, com buracos), NO1 (Noruega desde ~1986);
  - Américas: MLS1 (desde 1996; cobre 1997 e 1998, que o pacote não tem), MEXA (Liga MX, só Apertura/Invierno), CDN1 (CPL
    desde 2020), HO1A (Honduras Apertura), CRPD (Costa Rica), GU1A/GU1C, SL1A/SL1C, PN1A/PN1C, ARG2 e URU2 (só recentes);
  - Ásia: JAP1, RSK1, SA1, UAE1, IRN1 (Irã completo desde 2001/02); África: EGY1, MAR1, ALG1, TUN1, SFA1 (África do Sul
    desde 2008/09), NPFL (Nigéria desde 2014), GHPL (Gana desde 2018).
  - Não existem: COL2, ECU2, KO2, CL2, EC2; Camarões, Tanzânia, Angola, RD Congo, Sudão, Mali; Oceania (NZ1L redireciona).
    BO1A e VZ1L só devolvem a temporada atual; Clausura de Honduras e da Costa Rica sem código achado.
- **Rodada 4 (limites):** `saison_id` = ano de início nas ligas de calendário europeu e ano - 1 nas de ano civil (J1, K
  League, NPFL, CPL, MLS); temporada que não existe redireciona para a atual (conferir a data do 1º jogo). O `.com` dá a
  data no fuso europeu (jogo noturno com +1 dia); o `.us` dá a data dos EUA. Só a fase regular (sem playoffs belgas,
  escoceses depois da divisão, liguilla, mata-mata da América Central). Erros próprios: MLS 2005 com todas as datas um
  dia antes; MLS 1999 soma o shootout; El Salvador out/2012 com um mês errado; Suíça 1952/53-1958/59 repete as datas do
  ogol (mesma linhagem). A ficha do jogo marca "(uncontested)" nos jogos decididos fora de campo.
- **Rodada 4 (amostras):** Ásia 13.900 jogos, 25 diferenças (o TM certo em 17); Centro-América 2.370 de 2.378; MLS
  ~2.300 iguais; Liga MX 611/611; África do Sul, Nigéria e Gana 4.618 de 4.626; Magreb e Egito ~4.200, 99%; NL1, BE1,
  SC1 7.381 de 7.382; Turquia, Grécia e Chipre 5.520 de 5.523; DDR 1.361 de 1.364; Tchéquia 2.398 de 2.400.
- **Rodada 4 (serve a):** CE, CN, AS, AF: data (refazer o ano errado no Egito, Tunísia, Marrocos e África do Sul),
  jogos remarcados, 3ª opinião de placar, autores e cartões na ficha.

### ESPN (placar diário)
- **Endereço:** `https://site.api.espn.com/apis/site/v2/sports/soccer/<liga>/scoreboard?dates=AAAAMMDD` (ex.: ecu.1).
  Já baixada pelas coletas em `data/coleta/<slug>/espn/`.
- **Cobre:** data e hora (UTC), placar, estádio, público, gols com minuto e cartões. Argentina e Chile 2001+; Uruguai,
  Colômbia, Peru, Paraguai e Equador 2005+.
- **Como baixar e custo:** já está no disco.
- **Amostras:** Colômbia 7.968 jogos, data igual em 97%; Peru 6.418 jogos, 87 datas diferentes (quase todas finais);
  Paraguai 5.166 jogos, 5.149 placares iguais; Equador 5.145 jogos, 78 datas diferentes; Argentina e Uruguai: 73 jogos
  adiados que a ESPN tem com outra data (QU-003).
- **Serve a:** CS. Buscar: data dos mata-matas e dos jogos adiados (casar pelo par de clubes dentro da edição).
- **Cuidados:** UTC (converter para a hora local); 0-0 de preenchimento em jogos sem dados (Colômbia 2013 Fi); gol
  repetido ou sem lado; nomes fora de ordem ("Goncalves da Silva Ailton"); jogador "2" ou "22".
- **Rodada 4:** também `bol.1`, `ven.1` (2005-2025), `usa.1`, `mex.1` (2002+, com playoffs e liguilla), `hon.1`,
  `crc.1`, `gua.1`, `slv.1` (2006+), as copas da Argentina, Chile e Colômbia (~2011+) e `ksa.1` (2022/23+), todas já no
  disco das coletas. Amostras: Bolívia 4.747/4.824, Venezuela 5.842/5.887 (as diferenças são W.O. que a ESPN dá 0-0),
  Centro-América 16.016 jogos com 134 placares diferentes (o erro é da ESPN onde o transfermarkt cobre), copas 2.759
  ligados. Serve a CS e CN: datas de playoffs e liguilla (115 de 369 diferentes no `usa-1`, 96 de 465 no `mex-1`). Não
  usar para placar na América Central; casar só depois de consertar as datas do mata-mata (CRC1-009). Não tem a `cze.1`.

### RSSSF (partes que as coletas não leram)
- **Endereço:** `https://www.rsssf.org/tables<letra>/<página>.html`.
- **Cobre e onde buscar:**
  - Colômbia: `colchamp.html` coluna "Runners Up" (vice 1948-2026); "Final Table" de 1987 e 1991-1995; tabelas de
    confrontos de 1948, 1949 e 1960; seções "Relegation";
  - Chile: `chilehist.html` (RELEGATED, PROMOTED e bônus da Polla Gol, 1933-1996);
  - Peru: `peru1912.html` a `peru1921.html` (classificação de 1912-1917; participantes de 1918-1921);
  - Datas no título da fase ("First Leg [Dec 17]", "Final [Dec 18, Quito]") em todas as ligas sul-americanas;
  - Itália: `italNN.html` com a data de cada rodada e o motivo dos jogos "a tavolino";
  - Alemanha: `duitNN.html` com autores dos gols 1963/64-1998/99; `duitchamp.html` (fase final 1902/03-1962/63);
    `ddrNN.html` (DDR-Oberliga);
  - Portugal: `port00.html` a `port06.html` com os marcadores de 1999/00 a 2005/06;
  - artilheiros: `engtops`, `chiletops`, `coltops` (até 2007), `urutops`, `argtops`, `paratops`.
- **Como baixar e custo:** em lote; quase tudo já está em `data/coleta/<slug>/rsssf/`.
- **Amostras:** colchamp: vice igual à Wikipédia es em 101 de 101; chilehist: rebaixados batem com a temporada seguinte
  em todos os anos de 1958-1996; Itália: 3ª opinião em 862 datas (622 contra o pacote); tavolino 20 de 20; Alemanha:
  autores fecham com o placar em 7.678 de 9.660 jogos; datas iguais ao transfermarkt em 101 de 102; Portugal 2000/01:
  284 de 297 jogos fecham; Colômbia 1948 88 de 90, 1949 177 de 182.
- **Serve a:** CS (vices, rebaixados, datas de mata-mata, Peru antigo); CE (datas italianas, autores alemães e
  portugueses, eras antigas).
- **Cuidados:** erra às vezes (gol do Palermo em 1952/53 e 1962/63; data da rodada 7 da A2 2021); França por temporada
  não existe (404). A RSSSF Brasil é outro site (ver Brasil).
- **Rodada 4 (partes que as coletas não leram):**
  - notas depois das tabelas: "renamed", "changed name", "bought", "relocated", "withdrew", "No relegation" (África do
    Sul `zaf89`/`zaf90`/`zaf93`, Camarões `kam2014`, Gana `ghahist` com a Upper League de 1969-1970, Chipre `cypNN`);
  - "Aggregate Table"/"Tabla Anual" com "Relegated" na América Central (`cos2019`, `hond2019`, `guat2019`, `elsal2019`,
    `panama2019`): fonte dos rebaixados que faltam; "Final Table" de Trinidad 1998-1999 e a agregada de 2004-2009;
  - página da temporada contra a lista de campeões (a lista copia o 1º da fase regular: `arg2-70` x `arg2champ`; `trin82`
    separa a liga da federação da liga rival);
  - Tchéquia `tsjeAA` (datas "[Jul 28]" e "awd"); RDA `ddrAA` (4 desempates depois da tabela); Tchecoslováquia `csfr92`,
    `csfr93` (matriz); Áustria `oostNN` (datas em algumas temporadas); Suíça `zwitNN` (jogos adiados);
  - nome com número quebra o leitor de tabela ("Factory 36", "Vancouver 86ers", "York 9 FC", "1976 FC Phoenix"): trocar
    antes de ler; linha com J diferente de V+E+D é descartada pelo leitor comum e some com o clube (ASL, CSL, Fiji).
- **Rodada 4 (cuidados novos):** a RSSSF não acompanha títulos retirados (El Salvador 2020) nem decisões recentes de
  tribunal (Sudão 2026); a `tun85` não existe (404). Páginas copiadas: ver RSSSF Brasil.

### Wikipédia em inglês
- **Endereço:** páginas de temporada e de clube (ex.: `https://en.wikipedia.org/wiki/1994%E2%80%9395_S.L._Benfica_season`),
  listas (`List_of_Argentine_football_champions`, `Bola_de_Prata_(Portugal)`), biografias
  (`Albert_Shepherd_(footballer)`), regras de desempate (`class_rules`).
- **Cobre:** jogos de um clube na temporada (data, placar, marcadores, público, árbitro); artilheiros por temporada;
  listas de campeões; regra de desempate de cada temporada.
- **Como baixar e custo:** 1 página por tema (API; muitos 429 em 22/11).
- **Amostras:** Bola de Prata 87 de 92 artilheiros (4 erros dela, 1 do pacote: Seferović 2018/19); artigos do Benfica
  decidiram PT-002 e PT-004; Peru 1926-1965: 2.172 de 2.291 (copia a es).
- **Serve a:** CE (Portugal, Inglês 1905/06, desempate do Espanhol); CS (listas de campeões).
- **Cuidados:** muitas tabelas copiam a RSSSF; erra digitação (Bola de Prata 1945-1949).
- **Rodada 4 (listas que serviram):** estaduais (`Campeonato_Cearense`, `_Goiano`, `_Baiano`, `_Pernambucano`,
  `_Alagoano`, `_Paraense`, `_Mato-Grossense`, `_Amazonense`: campeão e vice); `List_of_Dutch_football_champions`
  (com artilheiros desde 1956/57), `List_of_Belgian_football_champions`, `Belgian_Pro_League_top_scorers`,
  `List_of_Scottish_football_champions` (pódio, 129/129), `List_of_Greek_football_champions`; ASL, NASL, CSL e CPL por
  temporada (corrigem os erros de soma da RSSSF), `MLS_Golden_Boot`; `Jamaica_Premier_League`,
  `List_of_Trinidad_and_Tobago_football_champions`, `SVB_Eerste_Divisie`, `Ligue_Haïtienne`, `Curaçao_Promé_Divishon`;
  `List_of_Salvadoran_football_champions`, `Liga_Panameña_de_Fútbol`; `Nigeria_Premier_Football_League`,
  `South_African_Premiership` (campeão, vice, rebaixados), `List_of_Algerian_football_champions`, `Botola`. Matrizes
  ("Module:Sports results") nas temporadas de Angola, Tanzânia, Sudão, T&T, Jamaica, Arábia, Emirados e Oceania.
- **Rodada 4 (cuidados):** a lista da PSL tem rowspan que desloca o vice (1997/98); a de Curaçao copia a RSSSF de 2011;
  a de T&T erra vices; Haiti e Curaçao só têm o campeão.

### footballdatabase.eu
- **Endereço:** `https://www.footballdatabase.eu/en/competition/overall/<id>-<nome>/<temporada>/<id>-journee_<n>`
  (cada temporada tem id próprio).
- **Cobre:** data, placar, autores com minuto, tabela, promovidos e rebaixados. Alemanha 1963/64+ (e Oberligas 1945-1963);
  França 88 temporadas.
- **Como baixar e custo:** 1 página por rodada (~10 jogos). Grátis, mas **50 páginas por dia por IP** sem conta.
- **Amostras:** Alemanha 236 de 238 em data e placar (as 2 são erro dela); França 1977/78: tabela e rebaixados batem.
- **Serve a:** CE (datas e rodadas da França nos anos 1930: 356 jogos sem data; autores antigos); CS (testar para
  Uruguai e Equador antigos, onde não há outra fonte).
- **Cuidados:** limite diário esgotou em 22/11; depois de ~40 páginas devolve "Adblocker detected" (HTTP 200, sem jogos):
  10 s entre pedidos e conferir se a página tem `/en/match/overview`. Na Alemanha repete as datas erradas da base: não é
  independente para datas.
- **Rodada 4:** não usada (limite diário dividido entre os revisores). Seria a 3ª fonte para Camarões (CMR1-004).

### ogol (ficha de jogo e calendário)
- **Endereço:** ficha `https://www.ogol.com.br/jogo/1995-04-27-vasco-nacional-am/666997`; calendário
  `https://www.ogol.com.br/edicao/liga-chilena-1977/37074/calendario?page=4`.
- **Cobre:** ficha com escalações e, em parte, autores com minuto, árbitro, estádio e público (Copa 1995: público 678);
  motivo de resultado fora de campo (Portugal).
- **Como baixar e custo:** jogo a jogo (~8 mil Série C, ~6 mil D, ~4 mil Copa; ~14 mil Portugal antes de 2006/07).
  Calendário: 50 jogos por página.
- **Amostras:** Série A: 18 fichas, placar sempre igual (autores em ~1/3 em 1980 e 1993); Portugal: 5 fichas de
  1963-1966 fecham com o pacote.
- **Serve a:** CB (autores da Copa 1990-1999 e da Série C 1994-2001); CE (marcadores de Portugal antes de 2006/07); CS
  (datas do Chile 1964, 1971, 1977, 1982); BP (autores e árbitro da Série A anos 1970).
- **Cuidados:** jogo noturno gravado no dia seguinte; o `fonte_id` do pacote nem sempre é o id da ficha (Portugal: 4 de
  9 abriram outro jogo); calendário vazio no Equador antigo e no Paraguai antes de 2005; na Itália repete as datas da base
  (não serve para conferir data).
- **Rodada 4:** os calendários que as coletas guardam (`data/cache/ogol-<slug>/` e `data/coleta/<slug>/ogol/*.json`)
  ligam código do clube, nome e ano (28.570 pares em 75 pastas; leitor `revisao/CL4/ogol_ids.py`): servem a BP e às
  coletas para achar clube duplicado (o mesmo código em dois cadastros), clubes juntados (dois códigos no mesmo cadastro)
  e escudo de outro clube. Cuidado: o ogol dá o mesmo código ao clube antigo e ao refundado (D-34). Jamaica 2008/09-2025/26
  pelos ids de edição (busca `pesquisa?search_txt=jamaica+premier+league`; 2011/12 tem os jogos que o banco não tem); às
  vezes devolve outra edição: conferir o título. Oceania: placar igual em 98-100% (nzl, tah, ncl, fij, van, cok, sam), mas
  png-1 e sol-1 2024 vêm com 0-0 de enfeite e jogos a mais. Na África copia a RSSSF (não é independente). Não tem as 2ªs
  de Colômbia, Equador e Uruguai.

### football-data.co.uk
- **Endereço:** `https://www.football-data.co.uk/mmz4281/9394/D1.csv` (1 CSV por liga e temporada).
- **Cobre:** placar e data de 1993/94 em diante; hora, árbitro e estatísticas nas recentes (Inglaterra).
- **Como baixar e custo:** em lote; as coletas já têm.
- **Amostras:** Alemanha 10.098 jogos, 0 placares diferentes, 152 datas diferentes (117 em 1993/94); Portugal: com o
  transfermarkt, desmente o ogol em 26 datas.
- **Serve a:** CE. Buscar: data quando o ogol diverge (Portugal 1995-2016).
- **Cuidados:** de 1993/94 a 1996/97 a data é a da rodada (Alemanha e França): não usar para datas antes de 1997/98.
  Não traz árbitro de França nem de Portugal; o árbitro inglês vem em 3 formatos.
- **Rodada 4:** é base das coletas Europa onde o engsoccerdata não chega (temporada nova; `SO_FD`, `COMPLETA_FD`).
  A hora é a do Reino Unido (converter). Serve também de desempate quando o ogol troca placares de ida e volta.

### engsoccerdata (usado pela coleta Europa)
- **Endereço:** cópia local em `data/cache/engsoccerdata-europa/` (projeto público no GitHub, CSV por país).
- **Cobre:** jogos (data, placar) das ligas inglesa, espanhola, italiana, alemã, francesa, holandesa, escocesa e outras,
  das temporadas antigas até ~2024/25.
- **Como baixar e custo:** em lote, já está no disco.
- **Amostras:** é a base do `fra-1` e do `ita-1`; os erros conhecidos estão no guia da coleta Europa (seção 6).
- **Serve a:** CE. Buscar: base de jogos das ligas antigas.
- **Cuidados:** França anos 1930 com clubes trocados; Itália 1946-1948 quebrada; faltam França 1937/38 e 1994/95,
  Portugal antes de 1994/95 e tudo de 2025/26 em diante.

### Arquivos do próprio projeto (escudos e calendários)
- **Endereço:** `data/escudos/ogol_auto.json`, `espn_auto.json`, `paginas_auto.json`; `painel/index.html` (ESCUDOS,
  CORES); cabeçalhos de clubes das páginas da RSSSF Brasil em `data/coleta/bra-*-1/rsssfbrasil/`.
- **Cobre:** de onde veio cada um dos 3.395 escudos; cidade de cada clube por ano nos estaduais.
- **Como baixar e custo:** nada a baixar; `revisao/CL4/escudo_fora.py`, `escudo_fora_espn.py`, `homonimos.py`.
- **Amostras:** 2.814 escudos do ogol e 368 da ESPN conferidos: 1 errado em cada (Sanjoanense; USAC e Universidad); 17
  entradas sem clube no banco. Cidades: de 18 clubes sem cidade, 4 juntados e 1 duplicado.
- **Serve a:** BP (escudo de outro clube, homônimos, entradas velhas); CB (cidade dos 485 clubes brasileiros sem cidade).

### 11v11
- **Endereço:** `https://www.11v11.com/matches/huddersfield-town-v-west-bromwich-albion-29-august-1925-63155/`
- **Cobre:** só a liga inglesa: placar, estádio e público de jogos antigos (1925: 21.975); sem autores.
- **Como baixar e custo:** jogo a jogo.
- **Amostras:** 2 de 2 datas confirmadas (1935/36, 1953/54).
- **Serve a:** CE (público e estádio do Inglês antes de 1960; alternativa ao transfermarkt).
- **Cuidados:** não tem Alemanha, França, Itália nem Colômbia (404).

## Brasil

### Bola n@ Área (bolanaarea.com)
- **Endereço:** `https://www.bolanaarea.com/brasileirao_1975.htm`, `serie_b_1985.htm`, `serie_c_1981_tab.htm`,
  `serie_d_2013_fasefinal.htm`, `copa_do_brasil_1989_tabela.htm`, `taca_brasil_1959_tab.htm` (índices `gal_*.htm`).
- **Cobre:** Série A 1971-2024 e Taça Brasil; Série B 1971-2024 (inclusive 1986, 1987 e 2000); Série C 1981-2024
  (inclusive 1987 e 2000); Série D 2009-2024; Copa 1989-2024. Por jogo: data, placar, pênaltis; em muitos anos público,
  árbitro e autores. Por edição: classificação final, artilheiros, participantes com cidade, "números do torneio".
- **Como baixar e custo:** em lote, 2 a 6 páginas por edição (~250 páginas A e B; 295 C, D e Copa). HTML
  windows-1252; leitores `revisao/QA/bna.py` e `revisao/QC/bola.py`.
- **Amostras:** Série A 1970s 1.620 jogos: 1.603 / 1.570; Série B 1990s 1.861: 1.820 / 1.252 (o banco não tem data em
  301 jogos de 1991); Série C 2000s 2.390/2.407 e 1.904/2.335; Série D 2010s 1.883/1.890 e 1.835/1.890; Copa 2010s
  1.108/1.110 e 1.063/1.110. Achou os 17 pênaltis que faltam na Série D.
- **Serve a:** BP (datas das Séries A e B 1971-1999; artilheiros da B; cidades); CB (pênaltis; datas; público e
  árbitro; autores que faltam na C, D e Copa; totais por edição).
- **Cuidados:** erra sozinha em ~10 placares da Série B e em datas (usa a da rodada: Série A 1996-1997, Série C anos
  1990-2000). Só vale com outra fonte. A Wikipédia pt copia o Bola: não são duas fontes.
- **Rodada 4 (estaduais):** `estaduais_<uf>.htm` (índice), `estaduais_<uf>_<ano>.htm` (edição) e
  `estaduais_<uf>_ranking.htm` (campeão e vice ano a ano, só AL e PA). Cobre AL 2002-2016 e 2020-2024, PA 2002-2015 e
  2021-2022, MT 2003-2015 e 2021-2022, AM 2003-2015, 2022 e 2024 (jogos com data, hora, estádio, placar; artilheiros).
  Leitor `revisao/BRC/bola.py`. Placar AL 1.582/1.599, MT 1.390/1.412, AM 988/997, PA 1.146/1.252 (diferença = ano errado do
  pacote). Cuidado: a lista do AL é anterior a 2026; AM 2009 tem o 1º turno em 2008 (erro dela).

### Futebol Nacional (futebolnacional.com.br)
- **Endereço:** resumo de cada competição com o código das edições, ex. Paulista
  `https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=A27437D2CE0894275C03A3BAEDA49F41A9C63F1F39F7FF7572315985555EFA80&state=SP&country=BR`;
  edição `controller.jsp?module=championship&code=<código>&lang=pt-br` (os códigos da `app/championship.jsp` não servem).
- **Cobre:** Paulista 1902-2026 inteiro (jogos com data, placar, fase e nota: cancelado, W.O., "ganhou os pontos");
  Série C 1998-1999 e 2007-2026; Série D 2009-2026; Copa em boa parte dos anos (1999 com a preliminar); campeão, vice e
  artilheiro de todas as edições. Árbitro e público só na parte paga.
- **Como baixar e custo:** em lote, 1 página por edição (137 do Paulista ~6 min; 91 da C, D e Copa). Às vezes volta
  vazia: esperar 30-60 s. Leitores `revisao/QS/fn_jogos.py` e `revisao/QC/fn.py`.
- **Amostras:** Paulista por década, todas acima de 99% em placar (ex.: 1980s 3.717/3.738 e 3.733/3.738); 1990s data
  2.698/2.896 (1997 com +1 dia). Série C 2010s 1.736/1.736 e 1.665/1.736; Série D 2020s 3.538/3.541.
- **Serve a:** CB. Buscar: jogos cancelados, W.O. e pontos fora de campo (Paulista); jogos que faltam; 3ª opinião de
  placar e data; preliminar da Copa 1999.
- **Cuidados:** erra datas em lote (Paulista 1978, 1990, 1997); mistura o Troféu do Interior nas edições 2007-2023; não
  diz de onde tirou cada jogo. Usar como 3ª opinião, nunca como base única.
- **Rodada 4 (estaduais, baixados por inteiro):**
  - achar um estadual: `controller.jsp?module=championshipfederationyear&state=<UF>&country=BR&lang=pt-br` (anos) ->
    `module=championshipfederationyearitems&state=<UF>&country=BR&year=<ano>&lang=pt-br` (edições) -> link "Resumo"
    (`module=summary&name=<código>&state=<UF>&country=BR`); ou `module=championshipupdates&older=Y` e
    `module=retrospect&code=<clube>`. Códigos prontos em `revisao/BRA/fn_resumo.py` (RJ, MG, RS, PR) e em
    `revisao/rodada4/fontes_BRC.md` (AL `E0ACAE26CE5936ADFE7AB2F450A493E358846ECD1D58A8685F2E3A0EA0F45B00`,
    PA `B29F63942225494AB383CBE1E0C681649248C6B1D26811774DB5AFD43B0DDCE2`,
    MT `37D214FB4927117EDF6A4CFE5E82E978D9F66173BAD3E5FAAAD6A6087CD3760A`,
    AM `2FFF41678E7D69BE6A31262557CBC85E1601B0B90AAC99048A06093A59F180DA`);
  - cobre todas as edições de 13 estaduais (CE, GO, SC, BA, PE, RJ, MG, RS, PR, AL, PA, MT, AM): campeão, vice, artilheiro;
    jogos com fase, data, placar, autores, W.O. ("WO-0") e "[Cancelado]" nas edições "Finalizado e sem pendências" (as
    "com pendências", quase todas dos anos 1980-1990 no Norte, só têm participantes). Tem jogos que o pacote não tem
    (BA 1922-1935, 1938, 1961-1963, 1969, 1970, 1991; PE 1984-1993; SC 1925-1934 e 1964-1993; GO 1945, 1995; CE 1974, 1995;
    Carioca 1912 AFRJ, 1980, 1995; Mineiro 1918-1942; Gaúcho 1962-1978, 1996; Paranaense 1924, 1955, 1980, 1996);
  - amostras: CE, GO, SC, BA, PE 40.312 de 40.726 placares (99,0%); Carioca 95%, Mineiro 93%, Gaúcho e Paranaense ~68% (a
    diferença é data que falta no banco); vices: bate com a pt nos 21 vices em que o banco erra; artilheiros 364/389 e
    273/297; Norte: placar AL 386/402, PA 354/362, MT 306/349, AM 557/561;
  - como baixar: 1 página por edição (30-250 KB), 2,5 s por pedido, sem bloqueio em ~1.000 pedidos; a página mistura
    UTF-8 e Latin-1 (`revisao/QS/fn_jogos.py` `ler()`, `revisao/BRB/fn_jogos.py` `conserta`, `revisao/BRC/fn_jogos.py`);
  - cuidados: nos anos antigos pode ter a mesma origem da RSSSF (mesmo livro); datas dos anos 2000 erram mais que o pacote
    (o ogol confirma o pacote em ~85%); GO 1947 e 1957 são do estadual amador; o Gaúcho antes de 1961 mistura regionais.
  - Serve a: CB (jogos das edições sem jogos, datas que faltam, vices, artilheiros, cancelados; D-60).

### FPF (API do site e lista oficial de campeões)
- **Endereço:** jogos `https://futebolpaulista.com.br/Handlers/Competicoes/ListarTabela.ashx?IdCampeonato=73&Ano=2019&Rodada=1&IdClube=0&IdCategoria=39`
  (A2: IdCampeonato=74); artilharia `ListarArtilharia.ashx?idCampeonato=73&IdClube=&exercicio=<ano>&idCategoria=39&pagina=0&tipoGol=`;
  campeões da A2 `Handlers/Clube/ListarCampeoes.ashx?IdCategoria=2`; campeões da A1 (Tableau)
  `https://public.tableau.com/static/images/Ca/CampeesSrieA1/Dashboard1/1.png`; súmula `http://conteudo.fpf.org.br/sumulas/2019/3973/1.pdf`.
- **Cobre:** A1 2007-2026 e A2 2008-2026: data, hora, rodada, fase e grupo, estádio, placar; artilharia oficial
  completa; súmulas (árbitro, gols, cartões) ~2016+; campeões oficiais (A2 1916-2026).
- **Como baixar e custo:** em lote, JSON: 1 pedido por rodada (~400 para 2007-2026) + 1 por ano de artilharia;
  súmulas 1 PDF por jogo (~2.200).
- **Amostras:** A1 2007-2025: 2.806 jogos, 2.805 placares iguais e 2.738 datas iguais (68 diferentes: QS-008); A2:
  180 de 180 placares, 164 datas (as 16 são erro do pacote); campeões da A2 63 de 63.
- **Serve a:** CB. Buscar: datas oficiais 2007+, fase e grupo de 2024-2025, artilheiros 2007-2026, edição de 2026,
  campeões das edições da A2 que faltam.
- **Cuidados:** "NomePopular" é o nome de hoje ("Osasco Sporting" = Oeste): casar por id do clube ou por par + data.
  Os jogos "só FPF" são o Troféu do Interior.
- **Rodada 4:** é o exemplo de "site oficial" do plano de coleta (2.1); a coleta Brasil já usa nas edições de 2026.

### CBF (súmulas em PDF)
- **Endereço:** `https://conteudo.cbf.com.br/sumulas/<ano>/<código><nº>se.pdf` (Série A 142, C 342, D 542, Copa 424);
  borderô `<código><nº>b.pdf`.
- **Cobre:** data, hora, estádio, árbitro, gols com minuto e tipo, cartões, escalações. Série C 2013-2025, D 2013 e
  2015-2025, Copa 2014-2025.
- **Como baixar e custo:** jogo a jogo (~57 KB por PDF; texto com PyMuPDF).
- **Amostras:** 9 súmulas, datas e placares iguais; resolveu o SD-011.
- **Serve a:** CB (cartões, hoje 0%; autores e árbitro 2013+; data oficial em caso de dúvida).
- **Cuidados:** 2009-2012 dão 404; o borderô (público) é imagem. O site novo da CBF pede token (ver descartadas).

### RSSSF Brasil (rsssfbrasil.com)
- **Endereço:** `https://rsssfbrasil.com/tablessz/sptops.htm`; páginas da A2 não linkadas `sp1968l2.htm`, `sp1969l2`,
  `sp1971l2`, `sp1976l2`, `sp1980l2`, `sp1984l2`.
- **Cobre:** artilheiros do Paulista 1902-2021 (com a liga); jogos da A2 de 1968-1984 (parciais).
- **Como baixar e custo:** em lote; a `sptops.htm` já está em `data/coleta/bra-sp-1/rsssfbrasil/`.
- **Amostras:** artilheiros: bate com o Futebol Nacional nas 17 edições em que a Wikipédia pt diverge.
- **Serve a:** CB (artilheiros do Paulista; A2 1967-1984); BP (Série A, se a página trouxer autores).
- **Cuidados:** em 22/11 o servidor não respondeu para o revisor das Séries A e B (tentar outro dia).
- **Rodada 4:** é a base das coletas dos estaduais (`tablesae/`, `tablesfq/`, `tablessz/`). Páginas copiadas de outro ano:
  `pa1971.htm` tem o título "Pará 1970"; `al1984.htm` repete `al1983.htm` do 2º turno em diante. Teste antes de importar:
  mais de 30% dos jogos iguais entre duas edições = página copiada. Ficou fora do ar em 02/12 e voltou no mesmo dia.
  Os vices da lista (`pacamp.htm`, `mtcamp.htm`) às vezes divergem da tabela da própria página do ano (D-56).

### Wikipédia em português
- **Endereço:** páginas de edição (ex.: `https://pt.wikipedia.org/wiki/Campeonato_Paulista_de_Futebol_de_1985_-_Segunda_Divisão`);
  `Predefinição:Campeões_do_Campeonato_Paulista_de_Futebol_-_Série_A2`; Portugal `Primeira_Divisão_de_1950–51`.
- **Cobre:** A2 1947-2026 (menos 1972, 2008, 2009): infobox (rebaixados, promovidos, artilheiro), tabelas e finais;
  predefinição com vice, 3º e 4º; Série B (datas jogo a jogo de 1990 e 1991); Portugal 1934-2026 (matriz, tabela,
  "Despromovidos", devolução dos pontos do Porto).
- **Como baixar e custo:** em lote, 1 pedido por página (`action=raw` ou API).
- **Amostras:** A2: tabelas 326 linhas iguais e 65 diferentes (nomes antigos); artilheiros 36 de 36; predefinição:
  campeões 63/63, vices 58/63 (os 5 são erro do pacote). Portugal: placares 16.072 de 16.143; campeões 92/92.
- **Serve a:** CB (rebaixados e artilheiros da A2; edições 1967-1984); BP (datas da Série B 1990-1991); CE (desempates e
  rebaixamentos fora de campo de Portugal).
- **Cuidados:** cita o Bola n@ Área (Copa 1990, 1991, 1995, 1999, 2001; Série C 1981, 1990, 1992, 1994) e a RSSSF;
  erra artilheiros do Paulista em 17 edições; tabelas de Portugal com ~45 erros de digitação.
- **Rodada 4 (estaduais):** artigos `Campeonato_Carioca_de_Futebol` (e Mineiro, Gaúcho, Paranaense, Cearense,
  Alagoano...) com campeão e vice ano a ano e notas de títulos divididos e honoríficos; artigos de edição (rebaixados na
  infobox; só algumas edições existem). Confirmou o FN nos 21 vices divergentes; mostrou que a marca "Relegation Stage" da
  RSSSF não é queda (CE 2016 e 2024, GO 2009, PE 2021). Diverge do FN no Paranaense 1924, 1926 e 1941. Também
  `Girabola` (Angola: campeão, vice, 3º e artilheiro de 1979 a 2025/26; ver África).

### FGF e imprensa (Gaúcho 1918)
- **Endereço:** https://fgf.com.br/noticia/fgf-entrega-ao-14-de-julho-trofeu-do-titulo-honorifico-do-gauchao-de-1918 ;
  UOL, 22/01/2022 (https://www.uol.com.br/esporte/futebol/ultimas-noticias/2022/01/22/como-tres-times-viraram-campeoes-gauchos-mais-de-100-anos-apos-o-titulo.htm).
- **Cobre:** posição oficial da FGF sobre os títulos honoríficos de 1918.
- **Serve a:** CB (D-27). Sites das outras federações (FERJ, FMF, FPF-PR) seriam a 3ª fonte dos vices em dúvida (Carioca
  1933 AMEA, Paranaense 1924 e 1926): não testados.

### Campeões do Futebol (campeoesdofutebol.com.br)
- **Endereço:** `https://www.campeoesdofutebol.com.br/torneio_robertao_1967.html`, `art_brasilb.html`, `art_brasil.html`.
- **Cobre:** jogos de 1937 e do Robertão 1967-1968; artilheiros das Séries A e B; públicos por clube.
- **Como baixar e custo:** em lote, 1 página por lista.
- **Amostras:** Robertão 1967 117 de 117 em placar e data; 1937 14 jogos, 13 / 11 (o erro é dela).
- **Serve a:** BP (artilheiros da Série B; 3ª opinião de 1937 e do Robertão).
- **Cuidados:** não serve sozinha para datas.
- **Rodada 4:** as páginas de estaduais (`estaduais.html`, `<estado>_historia.html`) são texto corrido, sem lista de
  campeão e vice por ano; `cearense.html` dá 404. Não serve para os estaduais.

### Jornais da época (Hemeroteca Digital, Estadão, Folha)
- **Endereço:** `https://memoria.bn.gov.br/hdb/periodico.aspx` (Jornal dos Sports, Jornal do Brasil, Diario de
  Pernambuco, Correio Paulistano...); `https://acervo.estadao.com.br/`; `https://acervo.folha.com.br/`.
- **Cobre:** o jogo do dia seguinte: placar, autores, público, renda, árbitro, desde os anos 1900-1930.
- **Como baixar e custo:** só jogo a jogo, à mão (busca com captcha e JavaScript; Estadão e Folha pedem assinatura).
- **Amostras:** nenhuma jogo a jogo; a Hemeroteca abriu para um revisor e falhou (DNS) para outro.
- **Serve a:** CB e BP, só para desempatar casos pontuais (D-13, D-14 em `decisoes-guilherme.md`).
- **Cuidados:** você decidiu (A2, 21/11) que o que só existe em jornal fica de fora. Uso só para tirar dúvida.

### Sites de clubes paulistas (SPFCpédia, Meu Timão, Palmeiras)
- **Endereço:** `https://www.saopaulofc.net/enciclopedia-clube-lista-de-jogos/`, `https://www.meutimao.com.br/estatisticas-do-corinthians-em-1930`,
  `https://www.palmeiras.com.br/derby/todos-os-jogos`.
- **Cobre:** jogos de um clube (data, estádio, em parte autores).
- **Como baixar e custo:** jogo a jogo; formato muda por site. Custo alto, cobertura parcial.
- **Amostras:** só verificado que respondem.
- **Serve a:** CB, prioridade baixa (autores da era amadora, se você quiser esse nível).

## Europa

### Wikipédia em italiano
- **Endereço:** `https://it.wikipedia.org/w/index.php?title=Serie_A_1952-1953&action=raw`; páginas de temporada de
  clube (`Associazione_Calcio_Torino_1952-1953`); `Albo_d%27oro_del_campionato_italiano_di_calcio`; Argentina
  `Primera_División_1896_(Argentina)`.
- **Cobre:** Itália 1929/30-2025/26: classificação com punições, matriz, calendário com a data de cada jogo, "a tavolino",
  spareggi, artilharia; fichas de jogo nas páginas de clube (público, árbitro, autores); campeões de 1898 em diante.
  Argentina: tabela e artilheiro de cada temporada desde 1891.
- **Como baixar e custo:** em lote (95 páginas da Itália; leitor `revisao/IT/itwiki.py`).
- **Amostras:** classificação 1.692 de 1.703 linhas; placares 28.896 jogos (33 diferenças, 7 erros do pacote); datas
  26.830 de 28.248 iguais (622 erros do pacote confirmados pela RSSSF); artilheiro 93 de 95; Albo d'oro 95 de 95;
  páginas de clube 3 de 3 casos decididos; Argentina 1896 igual à es.
- **Serve a:** CE (datas, tribunal, declassamentos, readmissões, spareggi, ordem da classifica avulsa; campeões
  1898-1929); CS (3ª opinião do amadorismo argentino).
- **Cuidados:** a matriz tem erros de célula e de coluna (1967/68); datas de julho de 2020 precisam do ano certo; na
  Argentina cita a RSSSF e a IFFHS (não independente); API com 429.

### Wikipédia em alemão
- **Endereço:** `https://de.wikipedia.org/wiki/Fußball-Bundesliga_1971/72`; `Liste_der_Torschützenkönige_der_Fußball-Bundesliga`;
  `Deutsche_Fußballmeisterschaft_1955/56`; `Liste_der_deutschen_Fußballmeister`.
- **Cobre:** Bundesliga 1963/64-2025/26: tabela (Abzug = pontos tirados; Rang2 = posição dividida), quem caiu e por quê,
  matriz, Relegation, notas de tribunal e jogos repetidos, artilheiros; fase final de 1903 a 1963.
- **Como baixar e custo:** em lote, 1 página por temporada (wikitexto; scripts `revisao/DE/dewiki.py`).
- **Amostras:** placares 17.962 de 17.962; tabelas 1.129 de 1.131 linhas (as 2 são achados); campeões 63/63;
  artilheiros 63/63; rebaixados certos nas 63.
- **Serve a:** CE (punições, tribunal, Relegation, nome curto do artilheiro; era antiga 1902-1963).
- **Rodada 4 (RDA, Tchecoslováquia, Áustria, Suíça):** temporadas da DDR-Oberliga e da liga tchecoslovaca com
  "Kreuztabelle" e punições (`DDR-Fußball-Oberliga_1975/76`, `Tschechoslowakische_Fußballmeisterschaft_1975/76`): DDR 976
  de 977 placares, Tchecoslováquia 2.287 de 2.289; `Liste_der_deutschen_Fußballmeister` (1º a 4º da RDA, 43/43) e
  artilheiros da RDA (41/42); `Österreichischer_Meister_(Fußball)` (campeão, vice, contagem por clube: Innsbruck 10, RB
  Salzburg 17) e artilheiros da Áustria desde 1911/12; artilheiros da Suíça desde 1933/34 (77/93). Artigos de clube
  para identidade (Hansa Rostock, 1. FC Frankfurt, Planitzer SC, SV Dessau 05, Chemie Leipzig). Comparador
  `revisao/EUC/de_kreuz.py`.

### Wikipédia em francês
- **Endereço:** `https://fr.wikipedia.org/wiki/Championnat_de_France_de_football_1974-1975`;
  `Meilleurs_buteurs_du_championnat_de_France_de_football`.
- **Cobre:** 88 temporadas: tabela com bônus e cor de rebaixado, grade de resultados com notas de tribunal ("tapis
  vert"), "relégué fin", barrages, regras (bônus, média de gols); artilheiros pela contagem da LFP.
- **Como baixar e custo:** em lote pela API (1 página por temporada; leitor `revisao/FR/frwiki.py`).
- **Amostras:** tabelas 1.638 de 1.666 linhas; grade 29.026 de 29.087 placares; artilheiros 76 de 88.
- **Serve a:** CE (tribunal, bônus, rebaixamentos administrativos, fusões; artilheiros e nomes usuais).
- **Cuidados:** a API dá 429 com frequência (esperar 45 s); nos anos 2010 a grade tem linhas desalinhadas (usar o
  transfermarkt ali).
- **Rodada 4:** temporadas belgas antigas (`Championnat_de_Belgique_de_football_1935-1936`, matriz citando o Belgian
  Soccer DataBase; pode ser a mesma linhagem da en); artigos de clube para identidade (`Football_Club_de_Nancy`,
  `FC_Cantonal_Neuchâtel`); palmarès das ligas da África e da Oceania (ver essas seções).

### BDFutbol (bdfutbol.com)
- **Endereço:** temporada `https://www.bdfutbol.com/es/t/t1928-29.html` (Espanha), `teng1960-61.html` (Inglaterra);
  ficha `https://www.bdfutbol.com/es/p/p.php?id=<id>`; escudos `/i/eg/<id>.png`.
- **Cobre:** Espanha 1928/29+ e Inglaterra 1960/61+: todos os jogos com data, placar, estádio e árbitro (Espanha 100%;
  Inglaterra 74-100%); ficha com autores e minuto, árbitro, escalações, cartões recentes. Sem público.
- **Como baixar e custo:** temporadas em lote (95 + 66 páginas, já em `data/cache/revisao/QE/`; leitor
  `revisao/QE/bdfutbol.py`). Fichas jogo a jogo (~890 KB): Espanha antes de 2001/02 19.668 jogos (~11 h, ~17 GB). O
  site tem serviço de dados pago: perguntar antes de baixar tanto.
- **Amostras:** Espanha 27.716 jogos: 27.714 / 27.693; Inglaterra 28.662: todos os placares, 28.640 datas (22 erros
  dele); fichas 72 de 72 com a soma dos autores igual ao placar.
- **Serve a:** CE (árbitro e estádio do Espanhol em lote; árbitro do Inglês 1960-2000; autores antigos; EN-016); BP
  (escudos de época: CD Málaga, AD Almería).
- **Cuidados:** a tabela antes de 1976 ordena por saldo (erro dele); ignora a punição do Everton 2023/24.
- **Rodada 4:** a coleta Europa usa a página de temporada (árbitro e estádio, `coleta/comum-europa/bdfutbol.py`) e as
  fichas para gols que faltavam no Inglês (`GOLS_MANUAIS`, 37 gols).

### fitbastats.com (Escócia)
- **Endereço:** tabelas `https://www.fitbastats.com/celtic/comphist_tables.php?opposition=0&from=<id>&to=<id>&competition=1&venue=0`
  (id da temporada no menu "from": 1920/21 = 85, 1997/98 = 15); resultados por clube
  `https://www.fitbastats.com/<clube>/team_results_season.php?...` (celtic, rangers, hearts, hibs, aberdeen e ~60 outros).
- **Cobre:** tabela final de todas as divisões de 1890/91 a 2025/26; data completa, mando e placar de cada jogo da liga
  (e copas) desde 1890/91.
- **Como baixar e custo:** em lote (uma página por temporada ou por clube e temporada); HTML.
- **Amostras:** tabelas 119 de 129 temporadas idênticas ao banco; ~1.000 jogos com placar igual menos 3 dúvidas.
- **Serve a:** CE. Buscar: os 674 jogos com ano "0000" e as ~20 datas erradas do `sco-1`; 3ª opinião de tabela; futuras
  2ª e 3ª divisões escocesas.
- **Cuidados:** erros próprios em 2017/18, 1970/71 (ordena pelo saldo) e 2019/20; 1901/02 e 1903/04 com tabela que não
  bate com os resultados do próprio site; St Mirren 1924/25 com datas repetidas.

### voetbalarchieven.nl e KNVB (Holanda)
- **Endereço:** https://www.voetbalarchieven.nl/overzichten/overzicht-kampioenen/ ;
  https://www.knvb.nl/competities/eredivisie/historie
- **Cobre:** campeões nacionais e regionais de 1888/89 a 2025/26 (e das 2ªs divisões desde 1957); a KNVB lista os da
  Eredivisie (1957-2025, "geen kampioen" em 2020).
- **Como baixar e custo:** uma página cada; HTML. As páginas de temporada do voetbalarchieven carregam por JavaScript.
- **Amostras:** 138 campeões iguais à Wikipédia en; KNVB igual ao banco.
- **Serve a:** CE. Buscar: títulos antigos (D-40), campeões do futuro `ned-2`, confirmação oficial.

### rsssf.no (RSSSF Norge)
- **Endereço:** http://www.rsssf.no/1975/First.html (1963-1990); http://www.rsssf.no/2025/Premier.html (1991-2025).
- **Cobre:** 1ª divisão norueguesa 1963-2025: jogos com dia e mês por rodada, tabela final, play-off de rebaixamento,
  notas de jogos decididos pela NFF. Não tem 1937/38-1961/62.
- **Como baixar e custo:** em lote (uma página por temporada); texto em `<pre>`.
- **Amostras:** 10.474 jogos: 10.458 placares e 10.199 datas iguais; 820 de 825 linhas de tabela.
- **Serve a:** CE. Buscar: jogos decididos pela NFF, datas, mando de 1971, rebaixados do play-off.
- **Cuidados:** linhas sem hífen ("Ranheim  Stabæk 4-1", 2018); nome curto nos jogos e longo na tabela.

### haslund.info (Dinamarca)
- **Endereço:** https://www.haslund.info/10_danmark/30_danmarksturneringen/1965/division_1.asp (outono-primavera:
  `1945_1946/`).
- **Cobre:** 1. division desde 1912/13: tabela final e tabela cruzada com DATA e placar de todos os jogos; marca os jogos
  dados fora de campo ("UHT").
- **Como baixar e custo:** em lote (uma página por temporada); HTML simples. A coleta achou que não dava: dá.
- **Amostras:** 8 temporadas (1945/46-1988): 731 de 733 placares (os 2 são jogos anulados pela DBU).
- **Serve a:** CE. Buscar: datas de 1945/46 a 1990 (o pacote não tem nenhuma), jogos anulados, tabelas antigas.

### 90minut.pl (Polônia)
- **Endereço:** http://www.90minut.pl/strona.php?id=archiwum_sezony -> `archsezon.php?id_sezon=N` -> `liga/0/ligaNNN.html`
  ou `liga/1/ligaNNNNN.html` (1975/76 = `liga/0/liga598.html`).
- **Cobre:** liga polonesa desde 1927 (1929 e 1949 fora do índice): placar, dia e mês, hora, público, parte dos autores,
  tabela; também 2ª divisão, copa e ligas regionais.
- **Como baixar e custo:** em lote (uma página por temporada); HTML ISO-8859-2; leitor `revisao/EUC/pol90.py`.
- **Amostras:** 2.435 de 2.444 placares em 11 temporadas (nas 9 diferenças, RSSSF e tabelas ficam com o banco); datas
  iguais desde 2006/07; antes, domingo x sábado do banco (POL1-003).
- **Serve a:** CE. Buscar: datas, hora e público de 1927 a 1962; autores; base da futura `pol-2`.
- **Cuidados:** troca o mando em 1928 e 1948.

### Wikipédias da Europa em outras línguas
- **Endereço e cobertura:**
  - nl: `Eredivisie_1991/92` (campeão, artilheiro, "Gedegradeerd");
  - el: `Πρωτάθλημα_Ελλάδας_ποδοσφαίρου_ανδρών` (pódio; ordem do play-off europeu 2007/08-2016/17), temporadas
    `Α΄_Εθνική_ποδοσφαίρου_ανδρών_AAAA-AAAA` e `Πανελλήνιο_πρωτάθλημα_...` (matriz; na era antiga data, estádio e autores
    citando jornais da Biblioteca Nacional grega); Chipre `Α΄_κατηγορία_ποδοσφαίρου_ανδρών_Κύπρου_1974-75` (sistema de
    pontos, citando a federação);
  - tr: `Türkiye_futbol_şampiyonları_listesi` (campeão, vice, 3º, artilheiro), temporadas com matriz e notas de tribunal;
  - cs: `Fotbalová_liga_Československa`, `1._česká_fotbalová_liga` (pódio, artilheiros, desempates);
  - pl: `Mistrzostwa_Polski_w_piłce_nożnej_mężczyzn` (1º a 3º e artilheiro desde 1921; nota de 1951);
  - da: `Danmarksmesterskab_(fodbold)` (pódio 1912/13-2025/26), `Topscorere_i_Danmarksturneringen_i_fodbold`;
  - no: `Eliteserien_i_fotball_for_menn`, `Tippeligaen_1996` (notas de decisão da NFF);
  - it: `Albo_d'oro_del_campionato_svizzero_di_calcio` (1º a 3º da Suíça), `Eliteserien`.
- **Como baixar e custo:** em lote pela API (`action=parse&prop=wikitext`).
- **Amostras:** Turquia pódio 97/97, matriz 1.908/1.922 (mesma linhagem da en); Grécia matrizes 1.569/1.572; Chipre
  1.079/1.079 (mesma linhagem: não prova placar); Tchecoslováquia 67/67, Tchéquia 33/33; Polônia 98/98 campeões e vices;
  Dinamarca 112/112; Suíça (it) 127 campeões, 9 vices diferentes (7 de nome).
- **Serve a:** CE. Buscar: pódio e artilheiros (2ª fonte), sistema de pontos, notas de tribunal, ordem oficial nos anos
  com grupos, datas e autores da Grécia antiga.
- **Cuidados:** muitas matrizes copiam a en ou a RSSSF; a tabela de medalhas da no mistura critérios; a it erra a Suíça
  1937/38.

## América do Sul

### Wikipédia em espanhol
- **Endereço:** páginas da liga (`Serie_A_de_Ecuador`, `Primera_División_de_Chile`, `Categoría_Primera_A`,
  `Primera_División_del_Perú`, `Primera_División_de_Paraguay`, `Primera_División_de_Uruguay`) e de cada temporada;
  anexos (`Anexo:Ascensos_y_descensos_de_la_Categoría_Primera_A`, resultados do Paraguai).
- **Cobre:** campeão, vice, 3º e 4º; rebaixados por ano; artilheiros; tabelas por fase e acumuladas, com punições;
  jogos com data (Chile ~1992+, Colômbia 2005+, Equador 2008+, Peru 1930-2008, Paraguai 2007+).
- **Como baixar e custo:** em lote, 1 página por liga ou temporada (API).
- **Amostras:** Chile campeões 109/109, vices 102/109 (os 7 são erro do pacote); Colômbia campeão e vice 101/101,
  artilheiros 73/100; Equador campeão e vice 68/68, 3º/4º 221 de 272 (51 erros do pacote), 3.030 placares iguais;
  Peru 7.736 de 8.747 placares, vices 107/109; Paraguai campeão 133/133, artilheiro 82/95.
- **Serve a:** CS. Buscar: vices e pódio; rebaixados (Ascensos y descensos); artilheiros recentes; tabela acumulada do
  Peru; datas das finais; nota da AUF sobre títulos.
- **Cuidados:** páginas antigas do Chile (1933-1961) copiam a RSSSF; API com muitos 429 em 22/11 (110 páginas do Chile
  levaram mais de 1 hora).
- **Rodada 4 (páginas novas que serviram):**
  - Bolívia: temporadas (`Liga_de_Fútbol_Profesional_Boliviano_1997`, `Primera_División_de_Bolivia_2023`; jogos de 1977,
    1995-2001 e quase todas desde 2003) e `Primera_División_de_Bolivia#Campeonatos_por_temporada` (campeão,
    "subcampeón" da FBF e 3º, 1950-2025): 217/219 placares; 93/93 campeões, 87/93 vices;
  - Venezuela: `Anexo:Historial_de_la_Primera_División_de_Venezuela` (campeão, vice, artilheiro 1921-2026) e torneios
    Apertura/Clausura 2010-2026: 106/106 campeões, 140/142 placares;
  - 2ªs divisões: `Primera_B_(Argentina)`, `Primera_B_Nacional`, temporadas argentinas (4.045 jogos, 3.908 iguais),
    `Categoría_Primera_B` (lista homologada pela Dimayor), `Serie_B_de_Ecuador#Historial`,
    `Segunda_División_Profesional_de_Uruguay` (vices);
  - copas: 110 páginas de edição das 7 copas (`Copa_Chile_2012-13`...; leitor `revisao/SAC/compara_wiki.py`);
  - clubes: Ferro, Morón, Banfield, Delfín, Liga de Cuenca, Atlético FC (identidade e palmarés);
  - Centro-América: páginas das ligas de Honduras, Costa Rica, Guatemala e El Salvador (campeão, vice e placar da final;
    rebaixado de Honduras; artilheiro da Costa Rica): Honduras 89/89, Guatemala 100 campeões e 37 vices que corrigem o
    pacote;
  - México: `Primera_División_de_México` (campeão e vice 1902-2026, 154/154) e temporadas com matriz (copia a RSSSF) e
    jogos com data da era amadora (citando o The Mexican Herald).
- **Rodada 4 (cuidados):** cita a RSSSF em parte (não é linhagem totalmente independente); Samoa (`Liga_Nacional_de_Samoa`)
  dá campeão de 2026 sem fonte (não usar).

### historiadeboca.com.ar
- **Endereço:** campanha `https://historiadeboca.com.ar/campeonato-1928/1928/1012.html`; ficha
  `https://historiadeboca.com.ar/partido/newell_s-0-boca-2-temporada-1989-90/2321/1990/36/29.html`.
- **Cobre:** todos os jogos do Boca Juniors 1905-2026 (data, rodada, placar, estádio; na ficha, árbitro, escalações e
  autores). Separa torneios anulados e desempates.
- **Como baixar e custo:** 1 página por campanha (+2 pedidos para achar o endereço); fichas jogo a jogo (~4.000).
  Scripts `revisao/QU/baixar_hdb.py` e `cmp_hdb.py`.
- **Amostras:** 1.278 jogos do Boca (1913-2025): 1.270 placares iguais; 964 datas iguais e 272 só com o ano errado (o
  erro é do banco, AR-022).
- **Serve a:** CS. Buscar: data de cada rodada nas temporadas antigas (o Boca joga todas); jogos do Boca que faltam.
- **Cuidados:** site de torcedor, de um clube só; não cobre antes de 1913.

### AUF (auf.org.uy)
- **Endereço:** `https://www.auf.org.uy/historico-temporadas/3/12/` (2025; ids 2 = 2013/14 ... 13 = 2026); tabela anual
  `https://www.auf.org.uy/url.php?id=ajaxapp&tabla_anual=1&id1=3&id2=12`.
- **Cobre:** Uruguai 2013/14-2026: todos os jogos (data, hora, estádio), Supercopa em seção própria, tabela de cada
  torneio, tabela anual oficial com punições, artilharia oficial; escudos dos clubes atuais.
- **Como baixar e custo:** em lote, 1 página por temporada (~2 MB, cp1252) + 1 pedido da tabela anual. Leitor
  `revisao/QU/auf.py`.
- **Amostras:** 3.357 jogos: 2010s 1.578/1.615 e 1.564/1.615; 2020s 1.724/1.738 e 1.523/1.738. Todas as diferenças de
  placar são W.O., tribunal ou Supercopa.
- **Serve a:** CS (tabela anual, decisões, Supercopa, datas de 2020, artilharia); BP (escudos).
- **Cuidados:** só de 2013/14 em diante; erra a contagem de pênaltis em 5 decisões (a RSSSF fecha).

### BDFA (bdfa.com.ar)
- **Endereço:** `https://www.bdfa.com.ar/argentina-campeones-primera-division.html`; resumo
  `https://www.bdfa.com.ar/resumen-campeonato-5615.html`; escudo `https://www.bdfa.com.ar/imagenes/<clube>_p.gif`.
- **Cobre:** campeões; resumo (tabela, descensos, punições, artilheiros) de 2012/13 a 2021; escudo de todos os clubes
  argentinos. Não tem a lista de jogos.
- **Como baixar e custo:** 1 página por torneio (latin-1).
- **Amostras:** 2018/19: tabela igual à RSSSF; artilheiro igual ao banco.
- **Serve a:** CS (rebaixados 2012/13-2021); BP (114 escudos que faltam).
- **Cuidados:** cobertura curta; resumo de 1931 e 2025 com erro do servidor.
- **Rodada 4:** a base de jogos responde 200 por curl, mas a estrutura por torneio ainda não foi mapeada. Seria a 3ª
  fonte dos 25 placares divergentes da `arg-2` (ARG2-012). Serve a CS.

## CONCACAF

Também servem à CONCACAF: transfermarkt e ESPN (Geral) e a Wikipédia em espanhol (México e América Central, na
seção América do Sul).

### Wikipédia en, ligas da América do Norte (ASL, NASL, CSL, CPL)
- **Endereço:** `https://en.wikipedia.org/wiki/1926%E2%80%9327_American_Soccer_League`, `1968_North_American_Soccer_League_season`,
  `1988_Canadian_Soccer_League_season`, `2019_Canadian_Premier_League_season`; `MLS_Golden_Boot`.
- **Cobre:** tabelas finais com V-E-D, gols e pontos; playoffs com data e estádio; artilharia; lista de campeões da ASL
  com vice; artilheiro oficial da MLS (só fase regular).
- **Como baixar e custo:** em lote pela API (tabelas novas no módulo "sports table").
- **Amostras:** ASL 1921/22, 1923/24, 1926/27, 1928/29, 1932/33 e CSL 1987-1992 corrigem os erros de soma da RSSSF; NASL
  1968 16/17; CPL 2019 com o York9.
- **Serve a:** CN. Buscar: linhas que a RSSSF tem com erro de soma, vice da ASL, datas dos playoffs da MLS, artilheiros
  da MLS (D-33) e da CPL.

### Listas do Caribe (Wikipédias en, fr e nl)
- **Endereço:** en `Jamaica_Premier_League` ("Finalists by Season"), `List_of_Trinidad_and_Tobago_football_champions`,
  `SVB_Eerste_Divisie`, `Ligue_Haïtienne`, `Curaçao_Promé_Divishon`; temporadas `2010–11_TT_Pro_League`,
  `2025–26_Jamaica_Premier_League`; fr `Championnat_d'Haïti_de_football`; nl `Sekshon_Pagá`, `SVB-Hoofdklasse`.
- **Cobre:** campeão e vice (Jamaica, T&T, Suriname até 1975/76); 3º e 4º da Jamaica; artilheiro de T&T; matriz da fase
  de liga e caixas do mata-mata (data, estádio, árbitro, autores); Haiti e Curaçao só o campeão.
- **Como baixar e custo:** em lote (API); `revisao/CCC/matriz_wiki.py` e `fbox_wiki.py`.
- **Amostras:** Jamaica 52/52; T&T 110/112 campeões, vices 25/31 (erros dela); Suriname 82/83; Haiti 49/51; matrizes de
  T&T e Jamaica 85-99%.
- **Serve a:** CN. Buscar: vices de T&T de 1908 a 1998, 3º e 4º da Jamaica, Clôture 2025/26 do Haiti (D-30), datas do
  mata-mata para corrigir o ano.
- **Cuidados:** a lista de Curaçao copia a RSSSF de 2011; a nl de Curaçao conta outra coisa antes de 1975; Haiti 1996
  (fr e en: Racing Gonaïves) sem fonte (D-42); sem páginas com resultados para Haiti, Curaçao e Suriname recentes.

### El Gráfico (El Salvador)
- **Endereço:** https://www.elgrafico.com/futbol/FESFUT-ya-no-reconoce-al-Once-Deportivo-como-campeon-y-congela-el-descenso-y-ascenso-20200429-0024.html
  (citado pela Wikipédia en; não aberto pelo revisor).
- **Cobre:** a retirada do título do Clausura 2020 pela FESFUT.
- **Serve a:** CN (D-43).

## Ásia

### J.League Data Site e portal da K League (usados pela coleta Ásia)
- **Endereço:** J.League Data Site (lista de jogos por ano, página de cada jogo, tabelas oficiais de cada turno e a
  anual); portal.kleague.com (calendário até 2012, lista oficial 2013+ `getScheduleList.do`, boletim de cada jogo,
  `teamRank.do` 2003-2025) e a API do site oficial (`matchInfo.do`).
- **Cobre:** placar por tempo, pênaltis, autores com minuto, cartões, árbitro, público; tabela oficial.
- **Como baixar e custo:** jogo a jogo (J1: 9.759 páginas em ~4 h com 8 filas; K League ~85 boletins por minuto com 8-12
  filas). Cache em `data/cache/jleague-asia/` e `data/cache/kleague-asia/`; scripts no guia da coleta Ásia.
- **Serve a:** AS. É o exemplo de "site oficial" do plano de coleta (2.1).

### Wikipédias da Ásia (ja, ko, ar, fa, en)
- **Endereço:** ja `1980年のJSL`, `1993年のJリーグ`, `J1リーグ` (`index.php?title=...&action=raw`); ko `K리그1`,
  `1997년_K리그의_경기_결과`; ar `الدوري_السعودي_الممتاز_1994–95`, `الدوري_الإماراتي_للمحترفين`; fa
  `لیگ_برتر_خلیج_فارس`; en `2018–19_Saudi_Pro_League`, `2022–23_UAE_Pro_League`, `Paykan_F.C.`.
- **Cobre:** ja: tabela final de cada JSL (citando o livro oficial), tabela anual oficial, artilheiros; ko: campeão e
  vice oficiais, jogos com data e autores 1983-2012+; ar: campeões sauditas desde 1957, finais do "Golden Box"
  1993/94-2006/07 (data, autores, público), lista dos Emirados; fa: pódio da Pro League e jogos não disputados; en:
  matrizes e identidade de clubes.
- **Como baixar e custo:** em lote (uma página por temporada; wikitexto).
- **Amostras:** JSL 25/27 tabelas; ko 43/43 e 510/510 jogos; Arábia 69/69 campeões; Emirados 53/53 (pela tabela de
  títulos; a lista troca 1992/93 e 1994/95).
- **Serve a:** AS. Buscar: tabelas da JSL, autores e nomes de estrangeiros da K League, finais sauditas, jogos fora de
  campo no Irã.
- **Cuidados:** a tabela "대회" da K리그1 lista o 1º da fase de liga, não o campeão; a lista árabe dos Emirados troca anos.

### Emirates 24|7 (jornal)
- **Endereço:** https://www.emirates247.com/sports/local/the-disciplinary-committee-decides-to-lose-al-nasr-0-3-to-al-wasl-2023-02-22-1.702184
- **Cobre:** decisões disciplinares da UAE Pro League.
- **Como baixar e custo:** jogo a jogo (busca). **Amostra:** 1 de 1.
- **Serve a:** AS. Buscar: jogos dados fora de campo nos Emirados.

## Oceania

### Wikipédia fr e en (Oceania)
- **Endereço:** fr `Championnat_de_Nouvelle-Zélande_de_football` (idem Polynésie française, Nouvelle-Calédonie, Fidji,
  Papouasie-Nouvelle-Guinée, Salomon, Vanuatu, îles Cook, Samoa); en `2014_Papua_New_Guinea_National_Soccer_League`,
  `2024_Solomon_Islands_S-League`, `Lae_City_F.C.`, `Tauranga_City_AFC`, `Takapuna_AFC`.
- **Cobre:** fr: campeão de todas as edições (NZ com vice e placar da final; NC finais 1997-2005; PNG vices). en: tabela
  quase sempre, matriz nas recentes, replays e abandonos; identidade de clubes.
- **Como baixar e custo:** em lote (1 página por país ou temporada; API).
- **Amostras:** NZ 55/55 campeões e vices, 442/449 linhas de tabela; Fiji 50/50; PNG 18/18; PNG 2014 achou o replay que
  falta.
- **Serve a:** OC. Buscar: 3ª opinião de campeão; replays e abandonos.
- **Cuidados:** a fr cita a RSSSF (não é independente) e diverge em Vanuatu 2018 e Cook 1993/1997 (segue o ogol; decisões
  mantidas).

## África

### Wikipédia fr (Norte da África e palmarès)
- **Endereço:** temporadas `Championnat_d'Algérie_de_football_1974-1975` (idem Maroc, Tunisie, Égypte); listas
  `Championnat_du_Maroc_de_football`, `Bilan_par_année_du_championnat_d'Algérie_de_football`; palmarès de RD Congo
  (e Coupe du Congo), Mali, Sudão, Angola, Tanzânia, Gana, Camarões, África do Sul.
- **Cobre:** tabela final de 286 temporadas do Magreb e do Egito; tabela de confrontos (placar sem data) em 63 da
  Argélia, 32 do Marrocos, 48 da Tunísia (inclui as 8 sem jogos no pacote) e 7 do Egito; campeão de todas as ligas; vice
  do Marrocos, da Argélia e da RD Congo 1958-1997; artilheiros do Egito e da LINAFOOT.
- **Como baixar e custo:** em lote, API (`action=query&prop=revisions&rvslots=main`, 50 títulos por pedido; 6 pedidos
  para as 4 ligas). Scripts `revisao/AFA/baixar_temporadas_fr.py`, `comparar_tabelas_fr.py`, `matrizes_fr.py`.
- **Amostras:** confrontos Argélia 14.175/15.235 células, Marrocos 6.157/6.394, Tunísia 1.635/1.638; campeões 100% desde as
  independências; RD Congo 60/60, Angola 48/48, Gana 65/65, Camarões 66/66.
- **Serve a:** AF. Buscar: jogos da Tunísia sem jogos (TUN1-002), rodadas copiadas da Argélia, tabelas do Marrocos (D-61);
  2ª fonte de campeão e vice.
- **Cuidados:** parte copia a RSSSF (Marrocos 1956-1968, Egito) e parte não diz a fonte; a tabela sul-africana de
  1978-1995 tem os cabeçalhos trocados; Sudão diverge e ainda dá o Al-Merreikh em 2026; temporadas de Camarões, Nigéria,
  Gana, Mali e RD Congo sem jogos.

### Wikipédias pt, en e ar (África subsaariana)
- **Endereço:** pt `Girabola` ("Títulos por edição"); en matrizes `2016_Girabola`, `AAAA–AA_Tanzanian_Premier_League`,
  `AAAA_Sudan_Premier_League`; en `Nigeria_Premier_Football_League`, `South_African_Premiership`, artigos de clube
  (`Highlands_Park_F.C._(1959)`, `(1990)`, `Free_State_Stars_F.C.`); ar `الدوري_السوداني_الممتاز`.
- **Cobre:** Angola campeão, vice, 3º e artilheiro 1979-2025/26; placar de temporadas com matriz (Angola 2003, 2008,
  2012, 2016, 2021/22; Tanzânia 2022/23; Sudão 2009, 2015); campeões e artilheiros da Nigéria; campeão, vice e rebaixados
  da PSL 1996/97-2025/26; linhagem de franquias sul-africanas; contagem local do Sudão.
- **Como baixar e custo:** em lote (API); `revisao/AFC/wiki_matriz.py`.
- **Amostras:** Girabola 48/48 campeões, 46/46 vices; matrizes Angola 1.076/1.084, Tanzânia 240/240, Sudão 248/250; NPFL
  55/55 (mostrou 1985, 1995 e 1998); PSL 30/30 campeões e rebaixados.
- **Serve a:** AF. Buscar: artilheiros de Angola, 3º lugar, nomes de época (Benfica de Nova Lisboa = Mambroa), identidade
  de clubes sul-africanos.
- **Cuidados:** a ar do Sudão diverge da RSSSF e das outras Wikipédias (D-44); a sw da Tanzânia copia listas de um ano
  para o outro.

### Imprensa africana e FIFA+
- **Endereço:** https://africasoccer.com/?p=655441 (Sudão 2026, CAS); Goal árabe (07/10/2018: 27º título do Al-Hilal);
  https://www.plus.fifa.com/en/showcase/b77003a0-2dd0-4000-880d-dcf126217b34 (Stade Malien, 24º título).
- **Cobre:** decisões recentes de tribunal e contagem oficial de títulos.
- **Como baixar e custo:** página a página; a FIFA+ deu 503 (só o resultado de busca).
- **Serve a:** AF (D-28, D-44, D-45). Buscar: contagem oficial para testar escopos.

## Novas da 5ª rodada (10/12/2026)

Detalhes completos (endereço, cobertura, amostra, cuidados) em `revisao/rodada5/fontes_HUN1.md` e `fontes_PAR2.md`.

### magyarfutball.hu (Hungria)
- https://www.magyarfutball.hu/hu/bajnoki-vegeredmeny/<id> (tabela final; lista por temporada em /hu/tabellak/szezon/<aaaa-aaaa>).
- Tabela final oficial de 1901 a 2025/26 com notas (punições, fusões, vagas vendidas) e a fonte da época. Bateu campeão e
  vice nas 124 temporadas. Recusou a conexão depois de ~250 páginas: espaçar 5 s.

### transfermarkt UNG1 e PAR2
- UNG1 (`/nemzeti-bajnoksag/gesamtspielplan/wettbewerb/UNG1/saison_id/<ano>`): datas de 1980/81 a 2025/26 (10.268 jogos
  casados; 46 placares diferentes, quase todos erro dele). PAR2: só 2025 e 2026.

### Soccerway, feed da página de resultados (Paraguai 2ª divisão)
- https://int.soccerway.com/paraguay/division-intermedia-<ano>/results/ : 2010-2024, 2º turno, placar, data e rodada no
  feed embutido (formato Flashscore; leitor em `revisao/PAR2/sw_ler.py`). 1.613 de 1.644 placares iguais ao pacote.

### Wikipédia húngara (temporadas)
- API `action=parse&prop=wikitext` da página da temporada: matriz, tabela, artilharia. 1.596 de 1.614 jogos iguais;
  resolve placares em que a matriz da en não fecha.

### Outras achadas na reconferência (3ª fonte)
- O Povo (jornal, Ceará), 15/05/2021: Icasa 3x2 Caucaia (BRACE1-005).
- Wikipédia en "1996–97 Saudi Premier League": jogos finais com autores e árbitros (KSA1-007).
- Wikipédia en "FC Basel season" (do Basler Fussballarchiv): datas suíças de 1952-1958 (SUI1-004).
- StatsCrew: artilharia boliviana (BOL1-012).
- soccerassociation.com (Nova Zelândia): confirmou as 937 datas regionais 2022-2025 da coleta Oceania.

## A testar outro dia

- footballdatabase.eu para Uruguai e Equador antigos (quando o limite diário voltar).
- dechalaca.com (Peru): respondeu, sem amostra; pode desempatar placares antigos (PE-017).
- Gallica (jornais franceses L'Auto e L'Équipe): sugerida para as dúvidas FR-017 e FR-005; não testada.
- foradejogo.net (Portugal, fonte dos artigos de clube da Wikipédia en): não respondeu em 22/11.
- API do Futebol Interior (`wp-json/api/miniscore_get_gamelist`, Séries A e B 2006-2026): não testada; baixa prioridade.
- Belgian Soccer DataBase (`https://www.bsdb.be/kalenders`): calendários, público e árbitros belgas; o site novo pede
  login e o endereço antigo dá 404. Fonte das datas belgas antes de 1960/61, se você quiser criar conta.
- austriasoccer.at: responde, mas os links antigos caíram em 2022; navegar pelo menu (Áustria antes de 1955).
- Delpher (jornais holandeses: Amigoe di Curaçao, De West, De Ware Tijd): sugerido pela coleta CONCACAF para os jogos de
  Curaçao e do Suriname até 1999; não testado (jogo a jogo, à mão).
- kawarji.com (base tunisiana citada pela fr): responde, conteúdo por JavaScript; fonte primária da Tunísia 1955-1987.
- linafoot.net (palmarès oficial da RD Congo): baixado em `data/cache/revisao/AFC/`, não lido.
- canpl.ca (tabelas, jogos e artilharia da CPL desde 2019): não testado a fundo.
- ultimatenzsoccer.com (talvez datas da NZ 1970-1995): a capa responde, o índice das ligas antigas não foi achado.
- oceaniafootball.com: responde; só notícias da OFC; baixa prioridade.
- historiadelfutbolboliviano.com: 3ª fonte sugerida para o vice boliviano de 1963 (D-55 b); não testada.
- Sites da FERJ, FMF e FPF-PR (listas oficiais de campeões): 3ª fonte dos vices em dúvida; não testados.
- Bola n@ Área, ranking de artilheiros do Carioca (citado pela pt): não testado.
- campeoesdofutebol.com.br, lista de vices por estado: só achadas páginas de texto corrido.

## Testadas e descartadas

- Soccerway: endereços antigos levam à página inicial (site novo em JavaScript).
- Futebol Interior (HTML): não traz os jogos (só por API).
- Futpédia (Globo): não respondeu.
- Site novo da CBF (`cbf.com.br/futebol-brasileiro/tabelas/...`): monta as tabelas por API que pede token.
- ligue1.com: só a temporada atual (ignora o parâmetro `season`).
- ligaportugal.pt, anfp.cl, liga1.pe, ligapro.ec, apf.org.py: só a temporada atual ou nada histórico.
- afa.com.ar: só notícias. dfb.de: montado no navegador. legaseriea.it: redireciona.
- statto.com: só a Premier League de 1992/93 a 2016/17. myfootballfacts.com: sem jogos antigos.
- englandfootballonline.com, solofutbol.cl, historiayfutbol.com, historiadelfutbolargentino.com,
  estadisticasfutbol.com.ar, museodelfutbol.uy, enciclopediadelcalcio.it, footballfacts.ru: não abriram.
- iffhs.com: página vazia. golgolgol.net (arquivo da web): veio vazio.
- padreydecano.com, nacional.uy, decano.com: sem base de jogos.
- RSSSF França por temporada (`fran34.html`): não existe (404).
- Transfermarkt Equador (EC1N): só 2019, 2025 e 2026. ogol Equador antigo e Paraguai antes de 2005: calendário vazio.
- Rodada 4:
  - mackolik.com: o endereço antigo do arquivo de temporadas leva a outra competição;
  - transfermarkt sem a liga (ver a entrada do transfermarkt) ou só com a temporada atual (Bolívia, Venezuela);
    temporadas antigas quase vazias (Turquia antes de 1988, Grécia antes de 1995, Chipre antes de 2005);
  - eu-football.info: resposta vazia por curl; csfotbal.cz: tempo esgotado;
  - soccerway (int.soccerway.com) e globalsportsarchive: página genérica; besoccer e kooora: erro; lfp.dz: sem resposta;
    ftf.org.tn: só notícias;
  - Wikipédia sw (Tanzânia): listas copiadas de um ano para o outro; Wikipédia es de Samoa: campeão sem fonte;
  - Wikipédia fr, artigos de temporada de Camarões, Nigéria, Gana, Mali e RD Congo: só tabela;
  - RSSSF `tun85`: 404 (a fr cita essa página);
  - Futebol Nacional `module=federationdetails`: não lista as competições;
  - Wikipédia en, temporadas da Bolívia: só a tabela final (a coleta já usa).

## Bloqueadas (403)

worldfootball.net, weltfussball.de, livefutbol.com, fbref.com, kicker.de, fussballdaten.de, zerozero.pt;
desde 03/12: fussballoesterreich.at, fotball.no, frmf.ma. A lista de competições da América do Norte no transfermarkt
(`/wettbewerbe/nordamerika`) também deu 403/404.

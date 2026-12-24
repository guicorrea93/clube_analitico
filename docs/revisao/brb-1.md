# Revisão: Campeonato Barbadiano (`brb-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo BRB1. São 28 achados com o prefixo `BRB1`: 6 altos, 6 médios e 11 baixos
abertos, e 5 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão"); o pacote
original é o 8f665af3 (22/12). **A brb-1 não está no banco local nem no site**
(https://clubeanalitico.pages.dev/dados/brb-1.js devolve a página inicial). Nada desta revisão está no ar.

**Resumo.**
- **Campeões certos** nas 66 edições com título, e 2020 sem campeão. A Wikipedia en só difere em 1959-1968, onde segue uma
  lista antiga; as páginas da RSSSF de cada ano (Barbados Advocate) dão o pacote.
- **Jogos certos:** de 2006 a 2026, 1.743 dos 1.783 placares batem com o ogol, que a coleta tinha baixado só para os escudos.
- **Seis altos, todos em edições antigas ou com tabela de formato raro:**
  - 2001 sem tabela (vice e rebaixado faltando);
  - 1999 com o rebaixado Clarke's Hill faltando e o vice tirado da tabela de abril;
  - 1951 com o vice trocado;
  - 1964 sem a tabela;
  - 2007 com o Haggatt Hall rebaixado, mas readmitido.

## Pacote (números da ficha)
- **Os números da ficha conferem com os CSVs:** 67 edições (38 sem jogos), 2.250 jogos (2.228 com placar), 7.662 gols
  (1.752 com autor), 51 clubes, 52 rebaixados e 2 artilheiros.
- **Autores:** em nenhum jogo eles somam mais que o placar (`revisao/BRB1/clubes_e_gols.py`, saída `.txt`).
- **Teste de carga** (`coleta/comum-concacaf/testar_carga.py brb-1`, numa cópia do banco no SCRATCH, já apagada):
  - deu "67 edições, 2250 jogos, 51 clubes novos -> OK" e 0 clubes fora da classificação;
  - houve 25 linhas de tabela não lidas. Quase todas são de divisões de baixo, mas 2018 (Rendezvous, BRB1-009) é da 1ª;
  - a 2001 escapa da conferência por estar marcada como "incompleta" (BRB1-001).
- **Varredura de tela adaptada ao pacote** (`revisao/BRB1/varredura_pacote.py`, cópia do VIN1; saída no SCRATCH
  `RC6/BRB1/varredura.txt`):
  - não há clube contra ele mesmo nem clube com 2 jogos no mesmo dia;
  - "na classificação sem jogar" aparece nas edições só com o campeão ou só com a tabela: esperado;
  - "pontos fora de ordem":
    - 2016 (BRB1-010);
    - 2018 (BRB1-009);
    - 2019, que é a D-02 (BRB1-028);
  - "mesmo mando repetido":
    - páginas sem mando em 1950-2004;
    - 2018 (BRB1-020);
    - a final de 2019, em 3 jogos.
- **Regressão 56be6d25 x 8f665af3** (BRB1-027, `nao-e-erro`):
  - mudaram só 2 linhas de `partidas.csv`, as notas de 2016-0090 e 2025-0020, que ficaram completas;
  - não há nenhum jogo com "data entre": os intervalos "[May 19,20]" e "[Apr 24,25]" das páginas são das copas;
  - nenhum rebaixado apareceu nem sumiu;
  - o intervalo de 2024 está noutro formato ("[date unknown, but played between Feb 22 and Mar 12]") e ficou sem a
    observação (BRB1-014).

## A. Edições e títulos
- **Edições:** as 67 são os 66 títulos da lista da RSSSF (`barbchamp.html`, de 1937/38 a 2026) e mais 2020, abandonado
  (escopo A aprovado em 22/12). 2020 está sem campeão, sem vice e sem pódio, como manda a D-31.
- **Campeões** (BRB1-024, `nao-e-erro`):
  - **Wikipedia en** (Barbados Premier League): 57 de 66 iguais.
    - Não tem 1937/38 e 1938/39.
    - Diverge em 1959-1968: dá "No tournament" em 1959, 1961 e 1968, New South Wales em 1962 e 1964, e Everton em 1963
      e 1965.
    - Nesses anos valem as páginas da RSSSF de cada ano (barb59 a barb68, de Neil Morrison, 2024, com "Source: Barbados
      Advocate"). Elas dão o que está no pacote. Exemplo: 1964 é "Division 1, reportedly: 1.Notre Dame 29 [champion]".
  - **ogol:** a tabela feita só com os jogos do ogol dá o mesmo campeão em 16 de 16 edições (2006-2017 e 2023-2026)
    (`revisao/BRB1/ogol_tabelas.py`, saída `.txt`).
  - **Nation News:** 2012, 2013, 2015, 2016, 2017, 2019 e 2023.
  - **Barbados Today:** 2024, 2025 e 2026.
  - **Wikipedia en das temporadas:** 2010, 2011 e 2014-2020.
  - **Sem 2ª fonte:** de 1937/38 a 2005 o campeão só tem a lista da RSSSF e a cópia dela na Wikipedia.
- **Vices:** o pacote tem 30 vices.
  - Têm 2ª fonte e batem os 18 de 2006-2019 e 2023-2026:
    - o ogol;
    - a Wikipedia das temporadas;
    - a Nation: o BDF em 2016, o Weymouth Wales em 2019 e o Ellerton em 2023;
    - o Barbados Today: o UWI em 2024, o Brittons Hill em 2025 e o Kickstart Rush em 2026, com 36 pontos.
  - 1950, 1952, 1961, 1966, 1967, 2000 e 2002-2005 só a RSSSF tem.
  - **BRB1-004** (alto): em 1951 o vice é o Notre Dame. Há empate em 10 pontos, e a página desempata pelo goal average. O
    pacote reordenou pelo saldo e pôs o Carlton.
  - **BRB1-003** (alto, decisão BRB1-D1): em 1999 o vice Pride of Gall Hill vem da tabela de meados de abril. O "Top of
    table" depois de 16/05 dá Youth Milan 2º e Paradise 3º.
  - **BRB1-001** (alto): 2001 não tem vice nem classificação.
    - A "Final Table" da página tem colunas com os pênaltis ("13 2/ 0 1": vitória, empate ganho nos pênaltis, empate
      perdido, derrota), e o leitor não a lê.
    - O vice é o Youth Milan (41), e o Pinelands fica abaixo da linha de rebaixamento.
    - O pacote tem os 72 jogos, o turno e o returno completos.
  - **BRB1-005** (alto): 1964 tem só o campeão. A tabela "reportedly" (só pontos) dá o vice Everton (28) e o Pickwick
    Rovers "[relegated]".
- **BRB1-018** (baixa): 1961, 1964, 1966 e 1967 aparecem como "mata-mata", mas são ligas. A final de 2019 é "melhor de 3"
  e está como "ida_volta".

## B. Classificação, rebaixados e D-02
- **Tabelas da RSSSF contra uma 2ª fonte:**
  - Wikipedia en das temporadas 2010, 2011, 2014, 2015, 2016, 2017, 2018, 2018-19 e 2020: V/E/D, gols e ordem iguais.
    A exceção é 2016 (BRB1-010). Na 2014 a Wikipedia copia os números do Brittons Hill no Pride of Gall Hill;
  - ogol, pela tabela feita com os jogos: 1º e 2º iguais em 15 de 16 edições. Em 2026 faltam ao ogol 3 jogos.
- **Rebaixados.** Os 52 marcados foram conferidos com o texto de cada página:
  - 51 estão certos;
  - **BRB1-006** (alto): o Haggatt Hall de 2007 foi readmitido em 16/02/2008 (barb07 e barb08) e jogou a 1ª de 2008;
  - **BRB1-002** (alto): falta o Clarke's Hill de 1999 ("Relegated: Mike's Trading (Clarke's Hill) and World of Nature
    Empire.", em linha à parte). É o defeito comum de "Relegated" fora da tabela;
  - também faltam o Pinelands de 2001 (BRB1-001) e o Pickwick Rovers de 1964 (BRB1-005);
  - **BRB1-022** (baixa): em 2003 o Brittons Hill e o Benfica somem da 1ª, mas a página não diz que caíram. Sem fonte,
    fica como está;
  - os rebaixados de 2010, 2011 e 2014-2019 batem também com a Wikipedia. Em 2017 a Wikipedia marca o Waterford Compton
    pelo modelo de tabela, mas ele escapou na repescagem e jogou 2018;
  - nenhum rebaixado marcado joga a 1ª no ano seguinte, fora o Haggatt Hall (BRB1-006).
- **Acesso:** não se aplica, porque é a 1ª divisão.
- **D-02** (BRB1-028, `nao-e-erro`):
  - 2003, 2018 e 2019 têm o campeão e o vice da final, o vencedor da disputa do 3º lugar em 3º e o resto pela campanha;
  - as repescagens de 2018 e 2019 ficam fora (plano 2.2);
  - em 2019, o "3º UWI com 39 pontos acima do 4º Empire com 49" é a D-02.
- **Pontos:**
  - **BRB1-009** (médio): em 2018 falta a punição de 12 pontos do Rendezvous. A linha "-5 [-12]" não é lida;
  - **BRB1-016** (baixa): os ajustes de 1966, 2003 (Ivy Rovers) e 2005 (Oxley) são chamados de "punição", mas a página não
    explica. A tabela de 1966 é "reportedly".
- **BRB1-010** (médio): em 2016 a ordem da página põe o Brittons Hill (20 pontos) acima do Notre Dame (21). A Wikipedia e os
  jogos dão o Notre Dame em 6º.
- **BRB1-019** (baixa): a explicação de 2019 está errada. O Weymouth Wales x Empire de 07/05 não é jogo a mais: a tabela
  final o conta, e o que diverge é a tabela do começo da página.
- **BRB1-021** (baixa): em 2020 a "Table at abandonment" não foi lida. A ordem calculada é a mesma da página e da
  Wikipedia.

## C. Jogos e datas
- **Fonte nova: o ogol, do cache da coleta** (`data/cache/ogol-brb-1/`, 19 edições de 2006 a 2026). O script é
  `revisao/BRB1/comparar_ogol.py`, com as saídas `.txt` e `_detalhe.txt` (BRB1-025, `nao-e-erro`):
  - 1.783 jogos casados por temporada e par de clubes;
  - **1.743 placares iguais (97,8%)**;
  - as 40 diferenças são 0-0 provisórios do ogol em 2024 e 2025, mandos trocados e o jogo refeito de 2009. Nas edições em
    que a tabela da RSSSF fecha com os jogos, o pacote é coerente com a página;
  - **datas iguais com ±1 dia: 1.679**. O ogol põe o dia anterior em 2006-2012.
- **Amostra por década:**

  | Década | Jogos no pacote | Conferidos com o ogol | Comentário |
  |---|---|---|---|
  | anos 1950 | 75 | 0 | não há 2ª fonte |
  | anos 1990 | 18 | 0 | não há 2ª fonte |
  | anos 2000 | 766 | 400 (2006-2009) | 394 placares iguais |
  | anos 2010 | 946 | 944 | 936 placares iguais |
  | anos 2020 | 445 | 439 | 413 placares iguais; os 0-0 provisórios do ogol |

  De 2000 a 2005 o ogol não tem jogos.
- **BRB1-007** (médio): em 2019, 36 jogos de out-dez/2018 estão com o ano 2019, porque a edição começa em 2019 no
  `edicoes.py`. O ogol dá os mesmos 36 jogos com a data 365 dias antes.
- **BRB1-008** (médio): em 2011, 3 jogos herdam a data do cabeçalho anterior. Os cabeçalhos "[Mar 15 (postponed on Mar 6
  ...)]" não são lidos. O ogol confirma as datas certas.
- **BRB1-012** (médio):
  - o "Paradise drw Notre Dame [Notre Dame on pen]" de 2000 ficou fora (o "drw");
  - 3 empates decididos nos pênaltis ("[on pen]") viraram W.O. "vitória sem placar".
- **BRB1-014** (baixa):
  - 12 datas com "?" (1999, 2000, 2003 e 2004) ficaram sem data e sem observação;
  - os 2 jogos de 2024 com o intervalo noutro formato não têm a observação.
- **Outros baixos:**
  - **BRB1-015:** o "awd" de 2000 está sem vencedor;
  - **BRB1-017:** rodadas herdadas em 2004 (57 jogos com rodada 4), 2003 e 2000;
  - **BRB1-020:** o Weymouth Wales 6-1 Silver Sands aparece duas vezes com o mesmo mando em 2018. O ogol dá o 2º jogo no
    campo do Silver Sands;
  - **BRB1-023:** os "Inferred Results" de 2004 estão sem observação no jogo. "Ellerton (or Eden Stars?)" fica como está,
    porque os outros jogos não desfazem a dúvida.
- **O que a coleta pediu para olhar (item 7):**
  - 2004: BRB1-023 e BRB1-014;
  - 2019: BRB1-019, porque não é jogo a mais;
  - "College" = Harrison College e Rovers separado: BRB1-026.

## D. Gols e artilheiros
- **BRB1-011** (médio): os 2 artilheiros do pacote vêm da contagem de autores (defeito comum):
  - 2002: Ryan Lucas, com 4 gols. A página dá Kenroy Skinner, com 7;
  - 2011: Armando Lashley, com 12. A RSSSF dá 12 e a Wikipedia 13.
  - Pela D-75 os dois saem.
  - A lista de artilheiros da Wikipedia en está vandalizada em 1999-2009: os nomes foram trocados, ficaram só os gols e os
    clubes. Por isso nenhuma temporada tem 2 fontes para o nome.
- **BRB1-013** (baixa): 51 jogos têm autores na página e nenhum gol no `gols.csv`. As causas:
  - o "own goal" derruba o jogo inteiro;
  - o formato "Nome N" de 2001;
  - o minuto escrito como placar.

  Há ainda uma nota misturada aos autores (2008-0096) e um "one scorer not known" como jogador.

## E. Clubes
- **Homônimos** (BRB1-026, `nao-e-erro`, `revisao/BRB1/homonimos_pacotes.py`, saída `.txt`):
  - os 51 nomes foram conferidos contra o banco inteiro e contra os `clubes.csv` de todos os pacotes. Nenhum nome é igual;
  - levam "(Barbados)" os homônimos Benfica (POR e SKN), Carlton (NZL), Cosmos (PAN e SMR), Empire (ATG e DMA), Everton
    (ENG), Paradise (GUY), Rangers (SCO, NZL, VAN e RSA) e Rovers (NZL e VIR);
  - não colidem com nada:
    - o University of the West Indies, porque a bah-1 já usa "(Bahamas)";
    - o Cable & Wireless, porque a cay-1 usa "(Ilhas Cayman)";
    - o Notre Dame SC, porque o do banco é o "Notre Dame" de Trinidad.
- **Outros nomes:**
  - O "Barbados U-21" é a seleção sub-21 ("Admitted: National U-21" em 2000). É um clube à parte, e o banco não tem
    seleções.
  - O banco não tem competições caribenhas de clubes, então os clubes de Barbados não se ligam a outros cadastros.
- **Identidades:**
  - Weymouth Wales = New South Wales = Pan-Am Wales: é o que a RSSSF e a Wikipedia dizem.
  - "College" de 1966 = Harrison College.
  - O Rovers de 1937/38 (Kensington) ficou separado do Pickwick Rovers:
    - o Pickwick é o clube de Kensington Oval;
    - mas não há prova de continuidade (caso Pas Hamedan).
- **Escudos e bandeira:** ficam para a carga (banco-painel). O país BRB ainda não está no banco.

## F. Painel
- Não se aplica, porque a brb-1 não está no site.

## Perguntas ao Guilherme
1. **BRB1-D1:** o vice de 1999 é o Youth Milan, pelo "Top of table" mais recente da página, ou a edição fica sem vice?
   Recomendação: A (Youth Milan); BRB1-003.

Detalhes, opções e provas estão nas entregas do grupo BRB1 (achados e decisões) e em `revisao/BRB1/`.

## Fontes
- **RSSSF (base da coleta):** https://www.rsssf.org/tablesb/barbchamp.html e barb<ano>.html. As páginas estão em
  `data/coleta/brb-1/rsssf/`.
- **ogol (fonte nova para os jogos):** do cache da coleta, `data/cache/ogol-brb-1/<id>.json` (https://www.ogol.com.br/jogo/...).
- **Wikipedia en** (cache em `data/cache/revisao/BRB1/wiki_*.txt`):
  - https://en.wikipedia.org/wiki/Barbados_Premier_League ;
  - 2010_ e 2011_Barbados_Premier_Division ;
  - 2014_, 2015_ e 2016_Barbados_Premier_Division ;
  - 2017_, 2018_, 2018%E2%80%9319_ e 2020_Barbados_Premier_League.
- **Nation News** (cache em `data/cache/revisao/BRB1/nation_*.html`; o texto sai por `revisao/BRB1/artigo.py`):
  - https://nationnews.com/2012/06/12/wales-title/ ;
  - https://nationnews.com/2016/06/21/blackbirds-flying-high/ ;
  - https://nationnews.com/2017/05/23/wales-premier-league-champs/ ;
  - https://nationnews.com/?p=10725 ("Glory to BDFSP", 27/05/2019) ;
  - https://nationnews.com/?p=291386 ("Wales celebrate Premier League title", 08/08/2023).
  - Pela busca vi também os de 2013 e 2015 (https://nationnews.com/2015/07/25/bdf-still-champions/).
  - A busca do próprio site só traz artigos recentes.
- **Barbados Today:**
  - https://barbadostoday.bb/2026/05/29/wales-crowned-premier-league-champs-for-fifth-straight-year/ (2026: Kickstart
    Rush 2º com 36, Brittons Hill 3º com 35) ;
  - https://barbadostoday.bb/2026/05/26/wales-claim-fifth-straight-premier-league-title/ (o Brittons Hill foi o vice de
    2025) ;
  - https://barbadostoday.bb/2025/02/18/wales-dominate-uwi-to-top-standings/ (só pela busca: Wales e UWI foram os dois
    primeiros de 2024).
- **BFA (barbadosfa.com):**
  - responde, mas só tem a temporada atual (`/premier-league/` e `/table/premier-league-2026/`) e notícias desde 2026;
  - não serve para o histórico. As páginas antigas (barbadosfa.com/news/?page=blogdisplay) caem na página inicial.
- **Testadas sem uso:** soccerway (a página do arquivo é montada por JavaScript).

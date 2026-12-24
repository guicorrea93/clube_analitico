# Revisão: Campeonato Dominiquense (`dma-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo DMA1. São 18 achados com o prefixo `DMA1`: 1 alto, 5 médios, 6 baixos
abertos e 6 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão"). O pacote
original é o 970f7a5d (22/12). **A dma-1 não está no banco local** (`db/futebol.db` não tem a competição) **nem no site**
(https://clubeanalitico.pages.dev/dados/dma-1.js devolve a página inicial). Nada desta revisão está no ar.

**Resumo.** Os títulos e os jogos estão certos:
- os 59 campeões (e o co-campeão de 1985) batem com a Wikipédia en, que copia a RSSSF. Em 29 edições há fonte
  independente: o ogol em 27 e a imprensa local em 7 (Dominica News Online e The Sun). Nenhuma diverge;
- dos 470 placares que o ogol tem (2012/13 a 2025), 468 são iguais ao pacote. A imprensa confere 22 jogos e duas tabelas
  de meio de campeonato, todos iguais;
- não há clube homônimo de outro país, e o teste de carga passa.

Os problemas estão em quatro pontos:
- **rebaixados.** Faltam três que a página escreve: 1986 (Celtic United), 2006/07 (ACS Zebians) e 2007/08 (Kensbro)
  (**DMA1-001**, alto). É o defeito comum VIN1-002/CUB1-002, numa forma que 56be6d25 não cobre;
- **código comum de sempre.** Os 4 "drw" ficam fora (DMA1-002). O artilheiro de 2004/05 sai da contagem de 1 gol
  (DMA1-003). Um intervalo de datas e três datas "?" estão sem observação (DMA1-007). Há uma rodada herdada (DMA1-008);
- **classificações montadas com tabela do meio**, quando a página dá o topo da tabela final: 2005/06, 2006/07 e 2009/10
  (DMA1-006). Em 2005/06, na tela, o vice tem mais pontos que o campeão;
- **duas perguntas ao Guilherme.** Uma é a identidade do Kubuli All Stars em 1987-88 e 2009/10 (DMA1-D1). A outra é um
  possível título de 2010/11 do Bombers, que só o The Sun dá (DMA1-D2).

## Pacote, banco e site
- Os números da ficha conferem com os CSVs: 62 edições (21 sem jogos), 1.343 jogos (1.303 com placar), 50 clubes, 1 gol com
  autor, 18 rebaixados em 14 edições e 1 artilheiro. Saídas em `revisao/DMA1/`.
- **Teste de carga** (`coleta/comum-concacaf/testar_carga.py dma-1`, numa cópia do banco no scratchpad, apagada no fim):
  "62 edições, 1343 jogos, 50 clubes novos -> OK", com 0 clubes fora da classificação. O país DMA (Dominica, CONCACAF) entra.
  1985 fica com o Kensborough United campeão, o Harlem United em `edicao_co_campeao` e sem vice.
- **Regressão 56be6d25 x 970f7a5d** (`revisao/DMA1/regressao.py`, saída `.txt`; **DMA1-014**, `nao-e-erro`):
  - só o `partidas.csv` mudou: 10 jogos perderam a data por intervalo (1988: 3, "[Aug 5-7]"; 2006/07: 7);
  - nenhum jogo entrou ou saiu, e nenhum rebaixado apareceu ou sumiu;
  - os 10 intervalos estão certos. Em 9 jogos há a observação "data entre ... (a página dá só o intervalo)". Falta no 10º,
    um "lt" (**DMA1-007**).
- **Varredura de tela** adaptada ao pacote (`revisao/DMA1/varredura_pacote.py`, cópia do VIN1; saída `varredura.txt`). Não
  achou clube contra ele mesmo, jogo repetido na data, clube com 2 jogos no dia, data fora dos anos da edição nem campeão
  fora do 1º. Os avisos:
  - 82 pares com "mesmo mando repetido": a RSSSF não dá o mando real (**DMA1-011**);
  - 1987 com `num_clubes` 1 (**DMA1-012**);
  - "pontos fora de ordem" em 2001/02: é a D-02, `nao-e-erro`;
  - edições só com o campeão, o topo ou jogos soltos: esperado.
- **Outra mão nesta pasta.** Outro revisor ("revisor cc") gravou em `revisao/DMA1/` os arquivos `baixar.py`, `txt.py`,
  `clubes_e_gols.py`, `varredura_pacote.py`, `cc_*.py` e `wiki.py`, e também em `SCRATCH/RC6/DMA1/` (`cc_*.txt`). Os meus são
  `dma_*.py`, `regressao.py` e as saídas `.txt` deles, além de `varredura.txt` (feita com a cópia do VIN1, que tem o mesmo
  código).

## A. Edições e títulos
- As 62 edições são os 59 títulos da lista da RSSSF (`domichamp.html`) e mais 1975, 2017/18 e 2021, abandonados (escopo A
  de 22/12). Os rótulos seguem a página: 2001/02 é o "2002" da lista, 2009/10 o "2010", e 2020 é a página 2019/20.
- **Datas no ano certo:** nenhuma data cai fora dos anos da edição. As 17 vezes em que a data volta na ordem da página são
  jogos adiados (`revisao/DMA1/dma_datas_ordem.py`). O ogol rotula as temporadas pelo ano em que elas terminam, como a lista
  ("1968/69" = 1969, "2008/09" = a "2009" do pacote).
- **Campeões** (**DMA1-013**, `nao-e-erro`):
  - Wikipédia en (Dominica Premier League): 62 de 62 iguais, mas ela copia a RSSSF;
  - fonte independente em 29 edições, todas iguais;
  - ogol (campeão da página de cada edição, baixada pela revisão; `revisao/DMA1/dma_ogol_campeoes.py`), 27 edições: 1969,
    1973, 1974, 1981, 1983, 1989, 1991, 1992, 1994, 1995, 1999, 2000, 2001, 2003/04 a 2007/08, 2009, 2009/10, 2013/14,
    2015/16, 2016/17, 2018/19, 2020, 2023 e 2025;
  - imprensa: DNO em 2011/12, 2012/13, 2015/16 e 2018/19 (o South East "last won in 2007", o que confirma 2006/07); The Sun
    em 2016, 2017 e 2020, e 2021 "called off";
  - sem 2ª fonte independente (30): 1958 a 1968, 1970 a 1972, 1976 a 1979, 1985 a 1988, 1993, 1996 a 1998, 2001/02, 2002/03,
    2014/15, 2024 e 2026;
  - 1985 dividido (D-07) e 1975, 2017/18 e 2021 sem vice e sem pódio (D-31): certo.
- Duas coisas da imprensa e da contagem não mudam o pacote:
  - o The Sun (2021) chama o Dublanc de "2017 and 2018 champions", e a DNO (2019) diz que ele ganhou "in 2018". Nenhuma fonte
    dá campeão de 2017/18, abandonado pelo furacão Maria, e a Nation Cup 2018 foi do Mahaut;
  - a contagem da RSSSF e da Wikipédia dá 4 títulos ao Spartans e ao South East, mas a lista ano a ano dá 3. O pacote segue
    a lista.
- **Vices com 2ª fonte:**
  - 2011/12 e 2020: Bath Estate (DNO; em 2020, 35 a 34 pontos);
  - 2015/16, 2016/17 e 2018/19: Wikipédia en, que em 2018/19 cita a DFA, e DNO.
- **DMA1-004** (media, decisão DMA1-D2): o The Sun chama o Northern Concrete & Steel Bombers de "2010-2011 champions"
  (11/03/2013) e de "former champions" (28/01/2013). A RSSSF não tem liga nacional em 2010/11. Recomendação: A, fica de fora
  até haver 2ª fonte.
- **DMA1-012** (baixa): `num_clubes` 1 em 1987, quando a tabela tem 8 clubes. O rótulo da fonte do vice está errado em 1998,
  1999, 2000 e 2006/07.

## B. Classificação, rebaixados e D-02
- **Tabelas contra a 2ª fonte:**
  - 2015/16: 7 de 8 linhas iguais à Wikipédia en. Ela dá 20-33 ao South East, e o pacote 20-23, como a página. Só o 20-23
    fecha a soma dos gols (200 a 200);
  - 2016/17: a da RSSSF é igual ao pacote. A da Wikipédia mexe em linhas (Middleham com 18 jogos);
  - 2018/19: 10 de 10 iguais à da Wikipédia, que cita a DFA;
  - 2020: a tabela da DNO depois do 1º turno (07/08/2020) bate nos 10 clubes;
  - 2012/13: a do The Sun de 11/03/2013 bate em pontos e jogos dos 9 (`revisao/DMA1/dma_tabela_data.py`).
- **DMA1-001** (alto): faltam 3 rebaixados que a página escreve:
  - 1986: "Relegated: Celtic United";
  - 2006/07: "8.ACS Zebbians 14 ... Relegated", linha com o número de jogos e sem pontos;
  - 2007/08: "Relegated: RIC Kensbro".

  O leitor comum só marca quem já está na classificação.
- Os outros 18 rebaixados conferem (**DMA1-018**, `nao-e-erro`):
  - 2018/19 e 2020: o 9º perdeu a repescagem (Middleham 0-5 WE United; Mahaut 2-3 L.A. Stars);
  - os 9º que ganharam (2023 e 2024) ficam sem marca, e o de 2026 ainda não tem resultado;
  - a DNO confirma 2012/13 e 2020;
  - a Wikipédia de 2016/17 erra o Wacky Rollers, que joga 2017/18.
- **DMA1-006** (media): 2005/06, 2006/07 e 2009/10 usam a tabela do meio quando a página dá o topo da tabela final:
  - em 2005/06, Harlem United 21 pontos e Bombers 24, em vez de 29 e 28;
  - o vice de 2006/07 está sem os 14 jogos e os 29 pontos;
  - 2009/10 tem o 2º e o 3º da tabela de outubro.
- **DMA1-010** (baixa): 1968 tem só o campeão, mas o Combermere (L.I.A.T.) jogou o único jogo, numa liga de 2 clubes.
- **D-02 e D-74:** 2001/02 tem o playoff final (6) e depois os outros 4 dos grupos, por pontos, sem somar as fases: certo.
  As outras edições são de fase única.
- **Casos do recado** (item 7): 1974 "awd" sem vencedor, fora das somas; 1977 Harlem Rovers "presumably annulled", mas
  contado; 1979 jogo repetido, descartado. Os três seguem a página e as tabelas dela: certo.

## C. Jogos
- **Fonte nova: o ogol**, do cache da coleta (6 edições; `revisao/DMA1/dma_comparar_ogol.py`, saída `.txt`; **DMA1-017**,
  `nao-e-erro`):
  - 468 de 470 placares iguais:
    - 2012/13: 71/72;
    - 2018/19: 78 de 78 com placar;
    - 2020: 90/90;
    - 2023: 50/50;
    - 2024: 89/90;
    - 2025: 90/90;
  - datas: iguais ou com 1 dia de diferença em quase todos; em 2020 o ogol dá o domingo da rodada;
  - as 2 diferenças de placar:
    - South East 2-1 Dublanc (11/11/2012; ogol 1-2): o The Sun dá o Dublanc com 27 pontos, como o pacote;
    - Bath Estate 2-2 Mahaut (27/09/2024; ogol 3-3): sem 3ª fonte; fica a RSSSF;
  - erros do ogol:
    - põe 0-0 nos "drw" e no jogo de 2019 que não foi jogado;
    - põe 1-0 nos "bt";
    - em 2023 chama o South East de "Mahaut Soca" (10 jogos). O escudo do Mahaut deve ser conferido pelo cadastro do ogol.
- **Imprensa:** 22 jogos de 2011/12, 2012/13, 2015/16, 2018/19 e 2020, todos com placar e data iguais.
- **Por década:**
  - anos 1960 (126 jogos), 1970 (147), 1980 (37), 1990 (2) e 2000 (74): sem 2ª fonte. O ogol não tem jogos antes de 2012/13,
    e a imprensa online começa em 2007;
  - anos 2010 (440): 169 conferidos (158 do ogol, 11 da imprensa);
  - anos 2020 (517): 321 conferidos (310 do ogol, 11 da imprensa).
- **DMA1-002** (media): os 4 "drw" ficam fora (1965, 2016/17 e 2 em 2018/19). É o código comum ATG1-006/VIN1-008.
- **"bt/lt":** 22 gravados como W.O., todos com a observação "sem placar conhecido". Pelo roteiro, sem achado novo.
- **DMA1-007** (baixa): o "lt" de 17-18/02/2007 está sem data e sem a observação do intervalo. Os 3 "bt" de 2018/19 com
  "[Sep 16?]" etc. estão sem data e sem observação. O ogol dá as datas.
- **DMA1-008** (baixa): rodada 7 herdada em 6 jogos de 2007.
- **DMA1-009** (baixa): Harlem x WE United de 2026 tem dois registros (abd e awd), o que dá 91 jogos de 90.
- **DMA1-011** (baixa): o mando é nominal. O ogol troca 23 mandos de 2012/13, e a DNO põe o Bath Estate 5-1 Pointe Michel
  em Poree.

## D. Artilheiros
- **DMA1-003** (media): o único artilheiro do pacote (2004/05, Kelly Peters, 1 gol) é a contagem do único jogo
  (LCA1-003/VIN1-007).
- Nenhuma temporada tem duas fontes (D-75):
  - RSSSF: 1986 (Earl White, 10) e 2001/02 (Edgar Peltier, 10);
  - Wikipédia en: 2023 (Laville, 21), 2024 (Travist Joseph, 28) e 2025 (Laville, 22).
- Autores de gols: só 1 gol com autor, e nenhum passa do placar.

## E. Clubes
- **Homônimos** (`revisao/DMA1/dma_homonimos.py`, saída `.txt`; **DMA1-015**, `nao-e-erro`): os 50 nomes foram comparados
  com os 10.392 clubes do banco e as 21.687 linhas dos outros pacotes. Nenhuma chave é igual:
  - Arsenal, Empire, Shamrock, Blackburns e Portsmouth levam "(Dominica)";
  - os parecidos de outras ilhas têm sufixo (Arsenal (Aruba), (Guadalupe) e (Guiana); Empire (Barbados); Shamrock
    (Granada); Exodus FC (Libéria));
  - não há outro Harlem, Saints SC, Spartans SC, South East FC nem Pointe Michel;
  - o teste de carga confirma: "50 clubes novos".
- **Identidades** (**DMA1-016**, `nao-e-erro`). Ficam separados por falta de prova, certo pela D-29 a e pelo caso Pas
  Hamedan:
  - Guinness Stars x Blue Stars (o Blue Stars foi fundado em 1997);
  - JD Rocks x Black Rocks;
  - Superwoods United x Dublanc FC;
  - o "Portsmouth" de 1978 x o Portsmouth Bombers (Bombers FC fundado em 10/07/1993).

  O RC Grand Bazaar Dublanc é o Dublanc Strikers, com prova: é o campeão de 2004/05 na página e "Dublanc Strikers SC" na
  lista.
- **DMA1-005** (media, decisão DMA1-D1): o Kubuli All Stars junta o "Bottlers Saint Joseph" de 1987-88 e o "Starrin and
  Sons St. Joseph" de 2009/10 só pelo nome da vila:
  - a favor: a RSSSF tem um só "Saint Joseph FC" (1978);
  - contra: o The Sun lista "St. Joseph" e "All Stars" como times diferentes;
  - recomendação: A, deixar junto, com observação.
- **Escudos:** não há banco nem site para conferir. O ogol tem 19 nomes da liga, e um cadastro dele está errado em 2023
  (DMA1-017).

## F. Painel
- Não se aplica: a dma-1 não está no banco nem no site. Pela regra de 16/12, ela só entra depois do alto (DMA1-001).

## Perguntas ao Guilherme
1. **DMA1-D1:** o "Bottlers Saint Joseph" (1987-88) e o "Starrin and Sons St. Joseph" (2009/10) são o Kubuli All Stars?
   (rec.: A, juntos com observação; DMA1-005)
2. **DMA1-D2:** houve título nacional em 2010/11 (Northern Concrete & Steel Bombers, só pelo The Sun)? (rec.: A, fica de
   fora até haver 2ª fonte; DMA1-004)

Detalhes, opções e provas: `SCRATCH/RC6/decisoes_DMA1.md` e `SCRATCH/RC6/achados_DMA1.csv`.

## Fontes
- RSSSF (base da coleta), páginas em `data/coleta/dma-1/rsssf/`: https://www.rsssf.org/tablesd/domichamp.html e
  domiAA/domiAAAA.html. A revisão baixou também `domifound.html` (fundação dos clubes) e `domicuphist.html` (copas), em
  `data/cache/revisao/DMA1/`.
- Wikipédia en (cache `data/cache/revisao/DMA1/wiki_*.json`): https://en.wikipedia.org/wiki/Dominica_Premier_League ;
  2015–16, 2016–17, 2017–18 e 2018–19_Dominica_Premier_League. A 2014–15 não existe, e a 2020 não foi baixada (429
  da API). As versões fr, es e de não foram lidas: os títulos que tentei não existiam, e os certos ("Championnat de Dominique
  de football", "Campeonato de fútbol de Dominica", "DFA Premier League") só apareceram depois, nos links de idioma. Ficam
  para a próxima rodada, mas tendem a copiar a RSSSF.
- ogol: as páginas das 46 edições baixadas pela revisão (https://www.ogol.com.br/edicao/-/<id>, cache
  `ogol_ed_*.html`) e os calendários do cache da coleta (`data/cache/ogol-dma-1/*.json`).
- Dominica News Online (cache `dno_*.html`):
  - https://dominicanewsonline.com/news/homepage/news/sports/harlem-united-wins-premiere-division-title/ (27/02/2012);
  - .../sports/bath-estate-defeats-pointe-michel-in-lime-premier-league/ (26/11/2012);
  - .../sports/bath-estate-wins-dfa-premier-division/ (25/02/2013);
  - .../sports/dublanc-fc-new-champ-of-dfa-flow-premier-league/ (22/02/2016);
  - .../sports/south-east-captures-premier-division-football-championship/ (07/05/2019);
  - .../sagicor-south-east-fc-continues-to-lead-dfa-premier-league-points-standing/ (07/08/2020);
  - .../south-east-fc-in-search-of-back-to-back-dfa-premier-league-championships-this-weekend/ (01/10/2020);
  - .../sagicor-south-east-fc-win-again/ (06/10/2020).
- The Sun (cache `sun_*.html`):
  - http://sundominica.com/articles/harlem-primed-for-2013-campaign-145/ (28/01/2013);
  - http://sundominica.com/articles/premier-league-179/ (11/03/2013);
  - http://sundominica.com/articles/football-makes-upbeat-start-491/ (início de 2013/14);
  - http://sundominica.com/articles/sports-in-review-nothing-to-shout-about-in-2016-4048/;
  - http://sundominica.com/articles/sport-in-the-year-of-the-coronavirus-pandemic-6031/ (2020);
  - http://sundominica.com/articles/6582/ (2021);
  - https://sundominica.com/articles/sen-joes-basketball-score-sheet-4899.
- Sem uso: Dominica Vibes (dominicavibes.dm não respondeu: tempo esgotado) e Emo News e DFA (a busca não trouxe páginas de
  campeonato). O site dominicafootball.com aparece na Wikipédia como fonte de 2018/19.

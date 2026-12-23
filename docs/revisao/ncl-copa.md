# Revisão: Coupe de Calédonie (`ncl-copa`)

Data: 23/12/2026 (1ª revisão, RC6). Revisor: grupo NCLC. Pacote do commit d31a6580 (23/12, "Coleta Oceania: pontas pequenas":
a data da final de 1988, sobre 426942c3). Achados `NCLC`: 7 baixos abertos e 1 `nao-e-erro`.

**Resumo.** Os títulos e os jogos estão certos:
- as 67 finais de 1954 a 2022 batem, uma a uma, com a Wikipédia de, que a coleta não usou: campeão, vice, placar e as finais
  repetidas de 1961, 1967, 1968 e 1976;
- os 16 jogos de 2008/09 batem com o artigo da de, com data e placar;
- a varredura não achou chaveamento quebrado nem classificação fora da D-02;
- nos dois pontos que a coleta pediu para olhar, ela tinha razão. A data de 1988 (16/10) é a da RSSSF newcal88, e não achei 2ª
  fonte. O OC Hmeleck da copa é o de Nouméa (NCLC-008).

Os problemas são de detalhe:
- **clubes.** A Croix Bleue está em Nouméa; quatro fontes dizem Ponérihouen (NCLC-002). O "Wetr" de 2009 está num clube na copa e
  noutro na ncl-2 (NCLC-007);
- **textos e datas.** A nota de 1991 troca o vice pelo campeão (NCLC-001). A final de 2010 ficou sem data, e a imprensa local dá
  14/08/2010 (NCLC-003);
- **W.O. que não houve.** 17 vitórias sem placar estão como W.O. (NCLC-004);
- **classificação.** As 44 edições só com a final não têm classificação (NCLC-005).

**A competição não está no site.** O banco local é de 16/12 e ainda não tem a data de 1988 (já pedida ao agente 1).

## Pacote, banco e site
- O pacote bate com a ficha: 71 edições, 549 jogos (454 com data), 2.242 gols, 112 clubes e 517 linhas de classificação. 2021 está
  sem campeão, sem vice e sem classificação (D-31).
- Pacote x banco (`revisao/FIJC/pacote_banco.py ncl-copa`): iguais em edições, campeões e vices, e em 548 de 549 jogos. O que falta
  é só a data da final de 1988 (16/10), que entrou em 23/12. O banco precisa da recarga que a coleta já pediu.
- Site: `dados/ncl-copa.js` devolve a página inicial. Nada está no ar.
- Varredura de copa (`revisao/FIJC/varredura_copa.py ncl-copa ncl-1`; SCRATCH/RC6/NCLC/varredura.txt): nenhum vencedor fora da fase
  seguinte e nenhum perdedor que segue. Os 4 avisos de "sem vencedor" e de "soma x classificação" são do script: pênaltis "placar
  desconhecido" em 2013 e o texto "dada ao Magenta" em 1999.
- Datas x cabeçalhos da RSSSF (`revisao/TAHC/datas_cabecalho.py ncl-copa`): 442 iguais.
  - Cabeçalhos com intervalo ou "?" ("[Sep 4,5]", "[Apr 19-21?]", "[Jun ?]") deixaram o jogo sem data, e é o certo. O "[Sep 3?]"
    de 2000 tem "data aproximada".
  - As 2 diferenças são o jogo repetido de 2009 (07/03), certo pela Wikipédia de.
  - 2010: o "[Aug 21]" é da liga; a final está sem data (NCLC-003).

## A. Edições e títulos
- Finais x Wikipédia de "Coupe de Nouvelle-Calédonie de football", de 1954 a 2022 (`revisao/NCLC/comparar_wiki.py`;
  SCRATCH/RC6/NCLC/comparar_wiki.txt):
  - **campeões e vices:** 67 de 67 iguais, com os nomes de época (ASLN Nouméa = AS Magenta; Ile des Pins = AS Kunié; ASLN Thio =
    Thio Sport, que a es chama de "sucedido por AS Thio Sports");
  - **placares:** iguais. A única diferença é 1982, nos pênaltis: a de dá 4:1, e a nl e a RSSSF dão 3-0, como o pacote;
  - **2023, 2025 e 2026:** batem com a Wikipédia nl, com a RSSSF e com o pacote.
- 1956: o vice é a "Seleção de Ouvéa". A de ("Auswahlmannschaft Ouvéa"), a nl ("Ouvéa-XI") e a LNC ("une sélection d'Ouvéa")
  confirmam.
- 1964: fica a final da lista com a dúvida na observação. Foi decisão do escopo de 16/12; as três Wikipédias dão a mesma final.
- 1988: a final Wé-Luécilla 1-0 CA Saint-Louis bate com a de e a nl. A data (16/10/1988, um domingo) só a newcal88 dá. O jogo cita
  "lista de finais" como fonte (**NCLC-006**).
- 1991: a observação diz "o campeão aparece como AS Magenta Le Nickel". É o vice: JS Baco 3-1 AS Magenta Le Nickel, na RSSSF, na de
  e na nl (**NCLC-001**).
- 2010: a final não tem data. A LNC dá o sábado 14/08/2010 (**NCLC-003**).

## C. Jogos
- 2008/09 x Wikipédia de "Coupe de Calédonie 2009": 16 de 16 jogos iguais em data, placar e pênaltis. Inclui o abandono de Baco x
  Thio Sport em 14/02, com a repetição em 07/03, e a final de 30/05, 3-3 e 2-4 nos pênaltis.
- **NCLC-004:** 17 "bt"/"lt" gravados como W.O., entre eles as 4 quartas e as 2 semifinais de 2011. Há também o awd sem placar de
  2003/04 (Gélima x Poum). É o defeito CIV1-014 / LCA1-007.
- **NCLC-008** (`nao-e-erro`): na RSSSF newcal2022, o jogo de Lifou do OC Hmeleck está na linha 333, nas eliminatórias, fora do
  trecho da copa. Os jogos da copa dizem "OC Hmeleck Nouméa".

## B. Classificação
- As edições com a fase nacional seguem a D-02 e fecham com os jogos.
- **NCLC-005:** de 1954 a 1998, as 44 edições só com a final não têm nenhuma linha. A fij-copa e a própria edição de 2010 dão 2.

## E. Clubes
- Os 55 clubes da ncl-1 têm o mesmo nome e cidade. Dos 57 só da copa, 39 estão na ncl-2 com o mesmo nome e a mesma cidade; 18 não estão em liga nenhuma.
- **NCLC-002:** a Croix Bleue é de Ponérihouen, segundo a RSSSF, a de, a nl, a es e a LNC de 12/08/2010 ("la Croix Bleue de
  Ponérihouen"). Ela está em Nouméa, que é a cidade que a ncl-1 deu sem fonte.
- **NCLC-007:** o "ES Wetr" de 2008/09 foi para o AS Wetr de Lifou. A ncl-2 põe os "AS Wetr" de 2009-2010 no AS Wet do Sul, que a
  RSSSF newcal08 chama de "AS Wet [aka AS Wetr]". As duas copas precisam usar a mesma regra.
- As outras separações (AC Thio x Thio Sport, CS x JS Traput, US Yaté x UAC Yaté, US x USL Gélima, FC Auteuil-Dumbéa) e as junções
  (Magenta Le Nickel = Magenta, CSM, ES Maré = ES Maréenne) não têm fonte que as ligue ou separe. Ficam como estão (caso Pas
  Hamedan); "SC Thuahaïck" (copa) e "FC Thuahaïck" (ncl-2) também.

## O que não deu para conferir
- 2ª fonte para as datas das finais anteriores a 1999 e para os jogos da fase nacional além de 2008/09. A de só tem os artigos de
  2009 e 2010; a LNC tem notícia jogo a jogo, mas sem lista.
- A cidade de vários clubes só da copa.

## Perguntas ao Guilherme
- Nenhuma.

Fontes: https://de.wikipedia.org/wiki/Coupe_de_Nouvelle-Cal%C3%A9donie_de_football ;
https://nl.wikipedia.org/wiki/Beker_van_Nieuw-Caledoni%C3%AB ; https://de.wikipedia.org/wiki/Coupe_de_Cal%C3%A9donie_2009 ;
https://www.rsssf.org/tablesn/newcalcuphist.html ; https://www.rsssf.org/tablesn/newcal88.html ;
https://www.rsssf.org/tablesn/newcal08.html ;
http://web.archive.org/web/20100818041828/http://www.lnc.nc/sports/football/229211-la-legende-de-la-coupe.html (cache em
`data/cache/revisao/NCLC/lnc_legende.html`).

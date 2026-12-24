# Revisão: Campeonato Bermudense (`ber-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo BER1. São 31 achados com o prefixo `BER1`: 3 altos, 9 médios, 13 baixos abertos e
6 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão"), que só mexeu em
`partidas.csv`; o pacote original é ef539371 (22/12). **A ber-1 não está no banco local nem no site**:
https://clubeanalitico.pages.dev/dados/ber-1.js devolve a página inicial, e o país BER não existe no banco. Nada desta revisão
está no ar. O teste de carga (24/12, banco de teste apagado depois) dá "63 edições, 2323 jogos, 34 clubes novos -> OK".

**Resumo.** Os títulos e os placares estão certos:
- os 62 campeões batem com a Wikipédia en, e 2020/21 está sem campeão, vice e pódio (D-31);
- 1.578 dos 1.618 jogos que o ogol tem (2006/07 a 2025/26) têm o mesmo placar. A coleta tinha baixado o ogol só para os escudos;
- as tabelas da Wikipédia en de 2010/11 a 2020/21 batem em 108 de 111 linhas.

Os problemas estão em cinco pontos:
- **rebaixados.** O PHC Zebras está rebaixado em 2006/07 por uma linha da Commercial League (**BER1-001**, alto). Faltam 6
  rebaixados, em 1995/96, 1997/98 e 1998/99 (**BER1-002**, **BER1-003**, altos). O Southampton Rangers de 1999/00 caiu e ficou
  (**BER1-004**);
- **jogos que somem.** Faltam os 9 jogos em casa do "Saint David's" em 2010/11 (**BER1-005**). Os 7 empates "drw" ficam fora.
  Em 1974/75 há 2 jogos repetidos;
- **clubes.** O vice de 1969/70 ficou vazio (**BER1-006**). Há duas identidades para o Guilherme decidir: West End Rovers e
  Somerset Trojans, Devonshire Recreation Club e Devonshire Cougars;
- **números.** Faltam 8 artilheiros que têm duas fontes. Erros de digitação da página viraram "punição" (2007/08: -2 para o
  campeão);
- **pequenos defeitos de código comum.** São datas (intervalo que cruza o mês, cabeçalho só com o mês, "not played on"),
  notas cortadas na coluna da direita, formato "mata-mata" em ligas e a tabela "at abandonment" não lida.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 63 edições (29 sem jogos), 2.323 jogos (2.303 com placar), 8.229 gols, 1.008 com
  autor, 34 clubes, 67 rebaixados em 34 edições, 0 artilheiros e 0 cartões. Em nenhum jogo os autores somam mais que o placar.
- Varredura de tela adaptada ao pacote (`revisao/BER1/varredura_pacote.py`, cópia do LCA1; saída `varredura.txt`). Não achou
  clube contra ele mesmo, clube com 2 jogos no mesmo dia nem campeão fora do 1º lugar. Os avisos:
  - 31 de "na classificação sem jogar" e 24 de "num_clubes": são as edições só com a tabela ou só com campeão e vice;
  - 1997/98 "jogou e não está na classificação": a classificação tem só 2 linhas (**BER1-003**);
  - 45 de "mesmo mando repetido": é o mando nominal da página. As exceções são 1974/75 (**BER1-009**) e 1995/96, com o Eagles 2
    vezes na rodada 14 (**BER1-018**).
- Rodadas: em nenhuma rodada um clube joga duas vezes, fora os abandonados com replay e o BER1-018. Em 2013/14 há "Round 31" e
  "Roud 18" (**BER1-017**).

## A. Edições e títulos
- As 63 edições são os 62 títulos da liga unificada da lista da RSSSF (`bermchamp.html`) e mais 2020/21, abandonado (escopo A).
  Os rótulos (1963/64 a 2025/26) estão certos.
- **Campeões** (`revisao/BER1/campeoes_wiki.py`): 62 de 62 iguais à lista "Champions" da Wikipédia en (Bermudian Premier
  Division), e 2020/21 "Season abandoned" (**BER1-024**, `nao-e-erro`). A Royal Gazette confirma 2005/06, 2006/07, 2016/17 e
  2025/26.
- **Vices**, com 2ª fonte:
  - soma dos jogos do ogol: 18 das 20 temporadas de 2006/07 a 2025/26. Em 2007/08 a diferença vem da tabela (BER1-008), e em
    2012/13 o ogol tem 0-0 provisórios;
  - Wikipédia en: as tabelas de 2010/11 a 2019/20;
  - Royal Gazette: 2005/06 (Somerset Trojans, 29/09/2006), 2016/17 (PHC empatado em pontos) e 2025/26 (Devonshire Colts).

  Antes de 2005/06 só a lista da RSSSF tem os vices. Não achei 2ª fonte para eles: a Biblioteca Nacional de Bermudas
  (bnl.contentdm.oclc.org) responde 403, e o arquivo da Royal Gazette na internet começa em meados dos anos 2000.
- **BER1-006** (media): o vice de 1969/70 está vazio. A lista dá "St George's Cricket Club", que é o St. George's Colts (Wikipédia
  en: "St. George's Cricket Club/St. George's Colts"; a coleta já lê assim o "St George's" de 1970/71 a 1973/74).
- **BER1-020** (baixa): o vice de 1990/91 é "Hamilton International (?)" na lista, e a dúvida não foi para o pacote.
- **BER1-019** (baixa): 7 ligas sem jogos estão com o formato "mata-mata", porque `all()` de uma lista vazia é verdadeiro. As 22
  edições só com a lista estão como "só a tabela final".
- 2020/21: está sem campeão, sem vice e sem pódio (D-31, certo). A tabela "Table at abandonment" da página não foi lida
  (**BER1-021**, baixa), mas a classificação calculada é igual a ela.

## B. Classificação e rebaixados
- **Tabelas contra a Wikipédia en** (`revisao/BER1/wiki_tabelas.py`, 2010/11 a 2020/21): 108 de 111 linhas iguais em posição,
  V/E/D e gols. Em 2015/16 há 2 diferenças de 1 gol, e o ogol confirma o pacote. 1 linha não deu para ler.
- **Rebaixados** (`revisao/BER1/sobe_desce.py`: quem sai e quem entra de um ano para o outro, e todas as frases de
  "relegated/promoted" da página). Dos 67, 65 batem com a "Relegated" da página, e nenhum deles joga a 1ª no ano seguinte
  (**BER1-028**, `nao-e-erro`). Os problemas:
  - **BER1-001** (alto), 2006/07. O PHC Zebras (6º) está "rebaixado" pela linha "9.PHC ... Relegated" da Commercial League (3º
    nível, berm07 l.846). A Royal Gazette de 15/03/2007 dá "the two relegated clubs": Paget e St. David's. O PHC é o campeão de
    2007/08. A causa é do código comum: `rebaixados_do_ano` varre o resto da página até o título da 2ª divisão, e em Bermudas a
    2ª divisão se chama "First Division". É o mesmo defeito que a coleta tapou à mão no 2000/01 (Devonshire Colts, que está
    certo);
  - **BER1-002** (alto). Em 1995/96, o Somerset Trojans e o Somerset Eagles estão abaixo da linha de corte. No ano seguinte o
    Trojans é promovido da 2ª ("Promoted: Hotels International and Somerset Trojans"). Em 1998/99, o Devonshire Cougars e o
    Hamilton Parish jogam a First Division de 1999/00 (berm00 l.209 e 214; bermlowchamp);
  - **BER1-003** (alto), 1997/98. A nota da página diz "won by Vasco Volcanoes ahead of Hornets and Blazers; relegated: Hotels
    International and PHC Zebras". A classificação só tem o campeão e o vice;
  - **BER1-004** (media), 1999/00. O Southampton Rangers caiu e ficou: "Vasco later pulled out for 2000/01, giving Southampton
    Rangers a place". É o caso do "reprieved" (RC5-108).
- Estão certos:
  - as repescagens ganhas de 2000/01 (Somerset Trojans) e de 2008/09 (Devonshire Colts), sem a marca;
  - 2018/19, com o BAA "Withdrew" e o "Somerset Trojans escaped relegation";
  - 2019/20, com um rebaixado só;
  - 2025/26, com o YMSC "reprieved";
  - o "Relegated" do Devonshire Colts da 2ª divisão em 2000/01, desfeito pela coleta.
- **D-02 e D-74**: não se aplicam. Todas as edições com jogos são de fase única, e não há fases a mais nem desempates.
- **BER1-008** (media): os ajustes de pontos de 2007/08 (PHC -2, North Village +2), 1966/67, 1970/71, 1973/74 e 1995/96 são erros
  de digitação da página, e o pacote os mostra como "punição/bônus". Em 2007/08 os jogos dão 9-3-2 e 8-5-1, que são os pontos
  publicados. A única punição real é a de 1998/99 (Somerset Trojans, -7).
- **BER1-010** (baixa): em 1974/75, o CONSERTA_TEXTO apagou da tabela números certos (YMSC, PHC, BAA, e os gols de Hotels e
  Trojans).

## C. Jogos e datas
- **Fonte nova: o ogol**, do cache da coleta (`revisao/BER1/comparar_ogol.py`, saída `.txt`; **BER1-025**, `nao-e-erro`):
  - 1.618 jogos casados (2006/07 a 2025/26), 1.578 placares iguais;
  - das 39 diferenças, 15 são 0-0 provisórios do ogol, 4 são artefatos do 2010/11 e 2 são as voltas de 2024/25 trocadas no ogol;
  - as outras 18 estão em edições cuja tabela publicada fecha com os jogos do pacote;
  - datas: 1.096 no mesmo dia, 481 a 1 dia, 26 de 2 a 7 dias e 15 a mais (jogos adiados).
- **Amostra por década:**
  - anos 1960 (17 jogos), 1970 (39), 1990 (268) e 2000/01 a 2005/06 (cerca de 330): não há fonte independente. O ogol não tem
    jogos antes de 2006/07, a Biblioteca Nacional responde 403, e a Royal Gazette na internet não cobre a época. Conferi a
    coerência com as tabelas e as rodadas;
  - anos 2000: 257 jogos casados com o ogol (2006/07 a 2009/10), 250 placares iguais;
  - anos 2010: 891 casados, 862 iguais;
  - anos 2020: 470 casados (2021/22 a 2025/26), 466 iguais e 1 abandonado.
- **BER1-005** (media), 2010/11. A página tem os 90 jogos, e o pacote tem 81 e a nota "jogos incompletos". Os 9 que faltam são
  os do "Saint David's" como mandante. O leitor comum descarta o jogo quando o mandante termina em "'s", e o conserto local da
  ber-1 aceita "St", mas não "Saint". O ogol e a tabela da Wikipédia confirmam os 9.
- **BER1-009** (media), 1974/75. O PHC x YMSC está duas vezes (as linhas do PHC e as do YMSC), e o YMSC x Cougars aparece duas
  vezes no lugar do YMSC x Colts.
- **BER1-011** (media): 7 empates "drw" ficaram fora, em 1999/00, 2000/01 e 2001/02. É o ATG1-006/VIN1-008.
- **Os "bt/lt"** estão como "wo", com a observação "vitória do X sem placar conhecido" (como pede o LCA1-007). Não abri achado.
- **Efeitos do 56be6d25** (`revisao/BER1/diff_56be6d25.py`; **BER1-026**, `nao-e-erro`):
  - só `partidas.csv` mudou: 88 jogos em 4 edições perderam a data (1996/97 34, 1997/98 34, 2000/01 4, 2001/02 16);
  - 87 ganharam "data entre ... (a página dá só o intervalo)", e o intervalo confere com o cabeçalho em 87 de 87;
  - o 88º, um "lt", ficou sem a nota (**BER1-016**);
  - nenhum rebaixado apareceu nem sumiu com a regra de frase negada.
- **Datas** (`revisao/BER1/datas_cabecalho.py`; **BER1-029**, `nao-e-erro`): nenhum jogo com o ano fora da temporada. Os jogos
  de agosto a dezembro estão no 1º ano, e os de janeiro a julho no 2º. As datas que fogem disso são estas:
  - **BER1-015**: o intervalo "[Feb 28-Mar 2]" de 1996/97 ficou com 28/02 (RC5-159);
  - **BER1-030**: "[Oct]" e "[Feb]" em 2001/02, só com o mês, deram a data herdada a 2 jogos;
  - **BER1-014**: a rodada 18 de 2019/20 está em 22/03/2020, e a página diz "not played on Mar 22" (foi dada 0-0 em 27/05).
- **BER1-031** (baixa): a nota que continua na coluna da direita das linhas de baixo foi cortada em 10 jogos, e o resto dela
  foi para a observação de 8 outros jogos (GUY1-003/VIN1-010, numa forma nova).

## D. Artilheiros e autores
- **BER1-007** (media): há 8 edições com o artilheiro igual na RSSSF e na Wikipédia en (D-75), e o `artilheiros.csv` está vazio.
  São 1974/75, 1976/77, 2002/03, 2003/04, 2005/06, 2007/08, 2008/09 e 2010/11. As edições 1999/00, 2004/05 e 2006/07 não
  conferem.
- **BER1-022** (baixa): um autor tem lixo no nome ("Shannon Burgess ?pen", 2003/04). Os outros 1.007 estão limpos.

## E. Clubes
- **Homônimos** (`revisao/BER1/homonimos.py`; **BER1-027**, `nao-e-erro`):
  - nenhum dos 34 nomes de exibição existe no banco nem em outro pacote. O carregador junta por nome e país;
  - os nomes da fonte iguais a clubes de fora (Vasco, Southampton, Colts, Cougars, Casuals, Dandy, Police, Robin Hood, Saint
    George's, St George) não se misturam;
  - "Vasco da Gama (Bermudas)" já leva o país.
- **Nomes curtos** (`revisao/BER1/nomes_curtos.py`): estão certos.
  - "Colts" sozinho só aparece em edições sem o St. George's Colts, ou com ele escrito por extenso (2001/02);
  - "Rangers" só aparece em edições sem o Ireland Rangers;
  - "Devonshire", em 1995/96, é o Colts. O Cougars só sobe para 1996/97.
- **BER1-012** (media, decisão BER1-D1): o West End Rovers fundiu-se com o Somerset Colts em 1964 e virou o Somerset Cricket Club
  (Trojans). Isso está na Wikipédia en e na RSSSF (bermfound).
- **BER1-013** (media, decisão BER1-D2): o Devonshire Recreation Club é o clube do Devonshire Cougars. Isso está na Wikipédia en
  ("Devonshire Recreation Club Inc") e na Royal Gazette ("Devonshire Recreation Club's Cougars").
- **BER1-020** (baixa): o `clubes.csv` dá "wikipedia" como fonte de dois clubes que vêm da lista da RSSSF (é o VIN1-013).
- **BER1-023** (baixa, banco-painel): não há bandeira BER, e os escudos não estão no banco. Já foi pedido no recado.

## F. Painel
- Não se aplica: a ber-1 não está no banco nem no site.

## Perguntas ao Guilherme
1. **BER1-D1:** o West End Rovers de 1963/64 passa a ser o Somerset Trojans (fusão de 1964, que ficou com a vaga e com a história
   do Rovers)? Recomendação: A; BER1-012.
2. **BER1-D2:** o Devonshire Recreation Club (1964/65 e o vice de 1978/79) é o Devonshire Cougars? Recomendação: A; BER1-013.

Detalhes, opções e provas estão nas entregas do grupo BER1: `achados_BER1.csv` e `decisoes_BER1.md`, no SCRATCH/RC6, e em
`revisao/BER1/`.

## Fontes
- RSSSF (base da coleta), nas páginas da coleta em `data/coleta/ber-1/rsssf/`:
  https://www.rsssf.org/tablesb/bermchamp.html e berm<ano>.html. Páginas novas, baixadas pela revisão:
  https://www.rsssf.org/tablesb/bermlowchamp.html e https://www.rsssf.org/tablesb/bermfound.html.
- Wikipédia en (cache em `data/cache/revisao/BER1/`):
  - https://en.wikipedia.org/wiki/Bermudian_Premier_Division (campeões e artilheiros);
  - as páginas de temporada de 2010-11 a 2020-21;
  - Somerset_Trojans, St._George's_Colts, Devonshire_Cougars, PHC_Zebras, Vasco_Mariners, Bermuda_First_Division.
- Royal Gazette:
  - https://www.royalgazette.com/?p=39238 (29/09/2006: 2005/06);
  - https://www.royalgazette.com/?p=159479 (15/03/2007: 2006/07);
  - https://royalgazette.com/other/sport/article/20110204/relegation-reality-sets-in-for-lightbournes-zebras (2008/09);
  - a busca da Royal Gazette e a Bernews (https://bernews.com/2026/04/dandy-town-crowned-league-champions) para 2016/17 e
    2025/26.
- ogol, do cache da coleta (`data/cache/ogol-ber-1/<id>.json`, 19 temporadas de 2006/07 a 2025/26).
- Não deram: a Biblioteca Nacional de Bermudas (bnl.contentdm.oclc.org, 403) e o national-football-teams (não tem jogos).
- Pistas: um 2º revisor começou a ber-1 ao mesmo tempo e deixou pistas em SCRATCH/RC6/BER1/pistas_do_outro_revisor.md e
  `revisao/BER1/cc_*.py`. Conferi todas: as de 2001/02 ("[Oct]"/"[Feb]") e das notas cortadas viraram o BER1-030 e o BER1-031,
  e as outras já estavam nos meus achados.

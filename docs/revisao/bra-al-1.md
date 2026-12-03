# Revisão: Campeonato Alagoano (`bra-al-1`)

Revisão da 4ª rodada (grupo BRC), 03/12/2026. Ids `BRAL1-001` a `BRAL1-009` e `BRC-001` em `achados_BRC.csv` (o
agente principal junta no `achados.csv`).

**Resumo.** Campeões das 105 edições certos (1953 dividido, 1918-1926 da Liga). Três erros altos, todos no ar:
**1984 é quase toda cópia de 1983** (os 2º e 3º turnos da página da RSSSF repetem 1983), **2009 tem 14-15 jogos em
dobro** (ano 2008 digitado na RSSSF) e **2008 conta os 10 jogos anulados do Penedense** (expulso). Datas: 242 de 1.599
jogos de 2002-2024 divergem da Bola n@ Área.

## O que foi conferido

Pacote x banco x painel: 105 edições e 4.029 jogos iguais nos três; o arquivo do site (`dados/bra-al-1.js`) é igual ao
local. O painel mostra 3.985 jogos: os 42 sem placar ficam de fora (pendência conhecida, `BRC-001`), mais 2 "Desempate"
de 1938 fora da tabela (certo, plano 2.2).

## A. Edições e títulos

- **Campeões:** 105 de 105 certos. Conferidos contra o Futebol Nacional (resumo da FAF, 95 edições de 1927 a 2026),
  Wikipédia en e Bola n@ Área (campeões ano a ano). 1918-1926 só existem na lista da FAF e na Wikipédia pt (títulos
  reconhecidos pela CBF em 2026): ok. 1953 dividido ASA/Ferroviário: o Futebol Nacional também dá "ASA, Ferroviário
  (dividido)".
- **Vices:** 101 edições com vice. Batem com pelo menos duas fontes, menos 1957 (ASA na Wikipédia pt e en; CRB no
  Futebol Nacional; Ferroviário na Bola) e 1944 (Santa Cruz x CRB): `BRAL1-007`, baixa.
- **Edições:** a lista bate com a FAF (sem 1931, 1932, 1934 e 1943).
- **1984:** `BRAL1-001` (alta). A página `al1984.htm` da RSSSF só tem o 1º turno próprio; do 2º turno em diante repete
  `al1983.htm`. No pacote, 36 de 36 jogos do 2º turno, 36 de 36 do 3º, 11 de 17 da fase final e a final de 1984 são iguais
  aos de 1983 (dia, mês, clubes e placar). O campeão (CSA, pela lista) está certo, mas a tabela e os jogos não.

## B. Classificação

- Conferida pela varredura (todas as edições) e pela amostra do Futebol Nacional/Bola.
- `BRAL1-003` (alta): 2008 conta os 10 jogos do Penedense, que a FAF anulou (expulsão; nota [1] da página da RSSSF).
- `BRAL1-004` (média): 2022 tem os pênaltis da semifinal (CSA 2x4 CRB) como jogo, a disputa do 3º lugar como
  "Semifinal" e a seletiva da Copa do Brasil como "Fase final" (com o Murici no lugar do Cruzeiro-AL no 3x0 de 02/05).
- Pontos por vitória: 2 até 1994, 3 desde 1995. Sem punições no pacote.

## C. Jogos

- **Amostra:** Futebol Nacional 402 jogos (1927, 1938, 1947, 1973, 1977, 2006, 2015, 2022, 2024): placar 386 certos,
  data 314. Bola n@ Área 1.599 jogos (2002-2016 e 2020-2024, todas as edições do site): placar 1.582, data 1.357.
  Por década (jogos das duas fontes, aproximado): 1920s 19, 1930s 31, 1940s 33, 1970s 189, 2000s ~840, 2010s ~720,
  2020s ~200. Sem amostra: 1950s e 1960s (só 2 jogos no pacote) e 1980s-1990s (o FN tem essas edições "com pendências",
  sem jogos; a Bola começa em 2002). Os placares que não batem de
  1973 vêm do pacote sem datas (o casamento pega o turno errado); não viraram achado.
- `BRAL1-002` (alta): 2009 em dobro (lista em `revisao/BRC/duplos_lista.csv`).
- `BRAL1-005` (média): datas. Clube com 2 jogos no mesmo dia em 1997, 1999, 2001, 2003, 2006 (60 jogos-clube), 2013,
  2015 e 2022; rodadas da RSSSF com a data trocada (2006, rodada 6 em 01/02; FN e Bola: 29/01); um jogo de 2013 com a
  data 2023-03-09.
- `BRAL1-006` (média): 5 W.O. com placar 3-0, contra a D-15.
- `BRAL1-009` (baixa): falta um jogo da final de 1947 (28/03/1948, Alexandria 3x1 Barroso, no FN).
- 1972 e 1973 não têm data (a página não traz): limite da fonte; o Futebol Nacional tem as datas de 1973.

## D. Artilheiros

87 edições contra o Futebol Nacional: 76 batem. Diferenças em `BRAL1-008` (1954, 1960, 1973, 1975, 2012, 2016). Em 1954
o artilheiro (Piolho, CSA) é de um clube que não joga a final, único jogo do pacote.

## E. Clubes e escudos

- 52 clubes; nenhum nome repetido no banco nem em outro país; UF certa. CSA, CRB, ASA, CSE, Coruripe, Murici,
  Capelense, Corinthians-AL, São Domingos, Sporting FC e Batalhense têm o mesmo cadastro das Séries A-D e da Copa.
- "Capela" (1995-2004) e "Capelense-AL" (1980-1988, 2009) separados: o Futebol Nacional também separa (Clube Sportivo
  Capelense x Capela Esporte Clube). Ok.
- Escudos: 29 de 52 têm; folha de contato olhada inteira (`SCRATCH/BRC/folha_bra-al-1.png`): nenhum errado. Os 23 sem
  escudo são clubes antigos (Barroso, Nordeste, Uruguai, Eleven Nacional...).

## F. Painel (site)

Telas vistas: Classificação e Jogos de 2022 (confirmam o `BRAL1-004`). A varredura (`revisao/BRC/varredura.py`) não achou
fase em inglês nem clube contra ele mesmo; o "pódio x final" de 2009 é certo (o ASA ganhou os dois turnos; vice
Corinthians-AL pelos pontos, como FN e Wikipédia).

## Recado da coleta (item 7)

- Tabelas divergentes de 1996-1997: as datas de 1997 têm o mesmo problema do `BRAL1-005` (24 jogos-clube no mesmo dia).
- Pódio das edições sem jogos: conferido (seção A).

## Perguntas ao Guilherme

- **D-BRC-04:** 1957, vice ASA (como está), CRB ou Ferroviário? Recomendo manter o ASA com nota.
- **D-BRC-05:** 1984: tirar os jogos copiados de 1983 (recomendado) ou deixar a edição sem jogos?
- **D-BRC-03:** W.O. com 3-0 na tabela publicada: a D-15 vale também para os estaduais? (recomendo sim)

## Fontes

- Futebol Nacional, resumo de Alagoas: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=E0ACAE26CE5936ADFE7AB2F450A493E358846ECD1D58A8685F2E3A0EA0F45B00&state=AL&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_al.htm (edições `estaduais_al_<ano>.htm`; campeões `estaduais_al_ranking.htm`)
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Alagoano
- RSSSF Brasil: https://www.rsssfbrasil.com/tablesae/al1983.htm, al1984.htm, al2008.htm, al2009.htm
- Scripts: `revisao/BRC/` (`base.py`, `compara_podio.py`, `podio_fontes.py`, `fn_jogos.py`, `bola.py`, `fn_comparar.py`,
  `duplos2.py`, `datas_ano.py`, `vice_forcado.py`, `artilheiros.py`, `varredura.py`)

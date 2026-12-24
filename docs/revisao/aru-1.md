# Revisão: Campeonato Arubano (`aru-1`)

Data: 24/12/2026 (1ª revisão). Grupo ARU1. Pacote revisado: `56be6d25` ("Coleta CONCACAF: pendências da revisão", 23/12).
**Não está no banco local nem no site** (https://clubeanalitico.pages.dev/dados/aru-1.js devolve a página inicial; não há
`painel/dados/aru-1.js`). Nada desta revisão está no ar.

**Resumo.** Os 64 campeões de 1960 a 2025/26 batem com a Wikipédia en e fr; as tabelas que a Wikipédia en tem batem com os
jogos. O problema grande são os **rebaixados da repescagem**: faltam 6 em 4 edições (**ARU1-001**, alto). Há ainda a
classificação de 2002 com um "ajuste" de +24 inventado (**ARU1-002**) e três nomes que colidem com clubes de outros países pela
D-35 (**ARU1-003**: Riverplate, Sportboys, Pan Am). 6 achados: 1 alto, 2 médios, 2 baixos abertos e 1 `nao-e-erro`.

## Pacote
- 89 edições, 2.481 jogos (2.414 com placar), 49 clubes, 802 gols com autor, 0 artilheiros, 540 linhas de classificação: os
  números da ficha. Gols com autor nunca passam do placar; autores sem lixo (`revisao/ARU1/resumo_pacote.txt`).
- Teste de carga numa cópia do banco (`coleta/comum/testar_carga.py`): `aru-1: 89 edições, 2481 jogos, 49 clubes novos -> OK`.
- Regressão: o `56be6d25` mudou só 13 jogos (datas com intervalo viraram "data entre ...", decisão do Guilherme). Nada piorou.
- Varredura no pacote (`revisao/ARU1/varredura_pacote.py`, cópia do LCA1; saída `revisao/ARU1/varredura.txt`). Os avisos são
  os esperados pelo recado (edições só com o campeão ou a tabela, desistentes com jogos anulados, finais de 1985 e 2012/13), mais:
  - 2002: "pontos acima do máximo" no Estrella e no Caravel (**ARU1-002**);
  - 2000: a final está em março de 2001, fora dos anos da edição (**ARU1-005**);
  - "pontos fora de ordem" em 1976, 1977, 1981, 1993, 1994, 2011/12, 2013/14 e 2023/24: é a D-02 (fase alcançada), certo.

## A. Edições e títulos
- **Campeões** (**ARU1-006**, `nao-e-erro`): Wikipédia en (lista de 1960 a 2025–26) e fr, 64 de 64 iguais. 2020/21 fica fora: a
  en conta o Torneo AVB 2021 (Nacional) como título, mas a fonte dela é a aruba2021, que diz "not an official championship", e
  a pap diz "campeonato no oficial".
- 1930/31 a 1959 (Escudo Rodger, 24 títulos): só a RSSSF. A Wikipédia pap tem outra lista de anos do R.C.A., sem fonte. Não
  deu para conferir; o caminho seria o Amigoe di Curaçao no Delpher.
- Vices: só a RSSSF. Nas edições com tabela o vice é o 2º (a varredura não acusa vice fora do 2º).
- Sem campeão: 1933/34, 1944 e 2019/20, sem vice e sem pódio (D-31), certo.
- **ARU1-005** (baixa): a edição 2000 deve ter `ano_fim` 2001 (aruba00: "champions 2000 (2000/01)").

## B. Classificação e rebaixados
- Tabelas da Wikipédia en contra os jogos do pacote (`revisao/ARU1/wiki_tabelas.py`, saída `.txt`): 2016/17 9 de 10 (o Jong
  Aruba, com os jogos anulados como a página) e a fase final 4 de 4; 2021/22 fase final 4 de 4; 2022/23 8 de 10 na 1ª fase (um
  gol no Nacional x Santa Fe, em que o pacote segue a página, 5-2) e as fases seguintes 10 de 10; 2024/25 10 de 10 e 5 de 6.
- **ARU1-001** (alto): faltam rebaixados que perderam a repescagem com a 2ª divisão:
  - 2009/10 Brazil Juniors e Sportboys ("were both relegated", aruba2010);
  - 2011/12 Independiente Caravel ("playoff in which SV Independiente Caravel were relegated");
  - 2013/14 Caiquetio (só Bubali e FC San Nicolas ficaram);
  - 2022/23 SC United e Independiente Porto Caravel (Silver League; Wikipédia en e pap).
  A conferir: 2003/04 Riverplate e 2005/06 Sportboys e Estudiantes (saem da liga, a página não diz). Pista em
  `revisao/ARU1/ausentes.txt`.
- **ARU1-002** (médio): em 2002 a tabela da fase semifinal da página repete os pontos da fase regular; o pacote somou a
  diferença como "punição/bônus".
- **ARU1-004** (baixa): 1953/54 San Nicolas Juniors com ajuste -5 (a página: -10); o motivo dos ajustes não vai para a observação.
- Pontos: 488 linhas completas, todas com V×pv + E + ajuste = pontos (`revisao/ARU1/pontos.py`).

## C. Jogos
- Não há 2ª fonte de jogos: o ogol só tem a 2026/27, e a coleta não usou o ogol. As tabelas da Wikipédia (bloco B) conferem as
  campanhas de 2016/17, 2021/22, 2022/23 e 2024/25 (cerca de 300 jogos), com 1 gol de diferença.
- Datas: as de intervalo ficaram sem data com a nota (decisão do Guilherme); os "bt/lt" seguem como W.O. com a observação
  (LCA1-007, à espera do agente 1).

## D. Artilheiros
- Nenhum no pacote. A Wikipédia en tem 9 temporadas e a RSSSF 3 (2002 sem número, 2004/05 sem número, 2005/06 com 9 gols). Só
  2005/06 tem as duas iguais (Frederick Gomez, RCA, 9), mas a en parece copiar a RSSSF: pela D-75 a coleta fez certo em não pôr.

## E. Clubes
- Contra o banco e os outros pacotes (`revisao/ARU1/homonimos.py`, saída `.txt`): os homônimos de Curaçao (Hollandia, Jong
  Holland, Republiek, Trappers...) já levam "(Aruba)". **ARU1-003** (médio): Riverplate = River Plate (ARG), Sportboys = Sport
  Boys (PER) e Pan Am = Panam (smn-1) pela D-35.
- Identidades sem fonte nova (Lasalle = La Salle, os dois Arsenal, os San Nicolas, Independiente Porto Caravel): ficam como a
  coleta fez.
- País novo ARU (Aruba, CONCACAF) no `paises.csv`; sem bandeira em `painel/bandeiras/` (agente 1).

## F. Painel
- Não se aplica: a liga não está no site.

## Perguntas ao Guilherme
- Nenhuma (os rebaixados têm prova).

## Fontes
- RSSSF (base da coleta), páginas em `data/coleta/aru-1/rsssf/`: https://www.rsssf.org/tablesa/arubachamp.html,
  aruba02, aruba00, aruba51, aruba53, aruba2010, aruba2012, aruba2014, aruba2017, aruba2021, aruba2023, aruba2025.
- Wikipédia (cache em `data/cache/revisao/ARU1/`): https://en.wikipedia.org/wiki/Aruban_Division_di_Honor ; páginas en de
  2016–17, 2020–21, 2021–22, 2022–23 e 2024–25; https://fr.wikipedia.org/wiki/Championnat_d%27Aruba_de_football ;
  https://pap.wikipedia.org/wiki/Division_di_Honor_(Aruba) ; https://nl.wikipedia.org/wiki/Arubaanse_Division_Honor (sem lista).
- Scripts do grupo (um só, com o slug como argumento): `revisao/ARU1/` (baixar, resumo_pacote, varredura_pacote, homonimos,
  pontos, ausentes, wiki_tabelas, comparar_ogol, gera_csv).

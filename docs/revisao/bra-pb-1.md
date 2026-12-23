# Revisão: Campeonato Paraibano (`bra-pb-1`)

1ª revisão, 23/12/2026 (roteiro RC6 dos estaduais). Pacote revisado: `c4e0bcbf` (Coleta Brasil: Campeonato Paraibano). Ids
`BRPB1-001` a `BRPB1-012` em `achados_BRPB1.csv`; decisão `BRPB1-D1` em `decisoes_BRPB1.md` (no SCRATCH da revisão).

**Resumo.** Campeões das 104 edições certos (1975 dividido entre Treze, Campinense e Botafogo, como a RSSSF e o FN).
Dois altos: **vice de 1932 é o Internacional** (a página publica a tabela; o pacote calcula com 12 dos 37 jogos, porque os
**61 jogos com resultado e sem placar de 1931-1958 ficaram de fora**) e **11 W.O. de 1936-1937 com o vencedor trocado**
(leitor comum de "WO-1"/"1-WO"; a tabela de 1937 fica errada). Dez vices divergem das listas fora da coleta
(decisão). Placares: 99,1% iguais ao Futebol Nacional e 98,6% à Bola n@ Área; as datas do ogol passam por cima das da
RSSSF, como no Potiguar (2007).

## Onde está

- **Banco local** (`db/futebol.db`): sim, 104 edições e 7.779 jogos. Pacote = banco nos jogos (0 diferenças), nos
  campeões, vices e co-campeões (1975: Treze campeão, Campinense e Botafogo-PB em `edicao_co_campeao`) e na
  classificação (o banco tem, a mais, as 6 linhas de pódio das edições sem jogos) (`revisao/BRPB1/pacote_banco.txt`).
- **Site:** não. https://clubeanalitico.pages.dev/dados/bra-pb-1.js devolve a página inicial, e não há
  `painel/dados/bra-pb-1.js` local (fora da LIBERADAS até a 1ª revisão). Nenhum alto no ar.
- **testar_carga:** OK (104 edições, 7.779 jogos, 0 clubes novos; avisos: 4 clubes sem cidade, 2 confrontos com dois jogos
  no mesmo dia). Banco de teste apagado.

## A. Edições e títulos

- **Campeões:** 104 edições contra Bola n@ Área, campeoesdofutebol e Wikipédia en (`podio.py`, `revisao/BRPB1/podio.txt`):
  104 certos (o "1975" que aparece na saída é só a leitura da lista do CdF, que escreve "(*)").
- **Vices:** 97 edições com vice. `BRPB1-001` (alta): 1932. `BRPB1-003` (média, decisão `BRPB1-D1`): 1936, 1937, 1943,
  1944, 1950, 1953, 1958, 1976, 1989 e 2001. As outras diferenças da saída são da Wikipédia en, que não tem coluna de vice
  até 1950.
- **Edições:** 1919-2026 sem 1922 (decisão do Guilherme, Pytaguares), 1930, 1951, 1985 e 2027. As 6 edições só com pódio
  (1920, 1921, 1924-1927): o FN não tem jogos delas (só 1 em 1926), sem buraco pela D-60. As listas fora da coleta começam
  em 1908 (Liga Parahybana): fora do escopo aprovado, não é achado.

## B. Classificação

- Varredura do pacote (`varredura_pacote.py`, saída `revisao/BRPB1/varredura.txt`): nada de fase em inglês, clube contra
  ele mesmo ou posição repetida. "Pódio x final" em 1937: a "Final" Sport x Felipeia é o desempate do 2º lugar ("Second
  place tiebreak playoff"; o Botafogo foi campeão na liga): o vice está certo; o nome da fase podia ser "Desempate".
- `BRPB1-011` (alta): **11 W.O. com o vencedor trocado em 1936 e 1937.** Nas páginas, "X WO-1 Y" e "X 1-WO Y" marcam com
  "WO" quem entregou os pontos ("[Pitaguares gave away the points to Sol Levante]", na própria observação do pacote), e o
  leitor comum (`coleta/comum/rsssf.py`) lê como "WO-0". 1937: o Pitaguares "ganha" 5 W.O. e fica em 6º com 11 pts (a
  página: 7º com 1 pt; Palmeiras 6º); o Botafogo aparece 10-2-0 (a página: 8-2-2). 1936: é por isso que o Pitaguares
  aparece 2º na tabela calculada (o motivo do `VICE_PELA_WIKI` de 1936); com o conserto, o Palmeiras é 2º também na
  tabela.
- `BRPB1-002` (média): 1931-1935 com tabelas de poucos jogos (1934: Cabo Branco campeão com 2 J e 3 pts; a página publica
  6 J e 10 pts), porque os jogos com resultado sem placar não entram.
- Ordem D-02 (`d02.py`): 84 edições com fases; 19 fogem da "fase alcançada" simples, todas de turnos com final própria
  ou com a classificação geral publicada pela RSSSF (2013): sem achado.
- Pontos por vitória: 2 até 1994, 3 desde 1995.

## C. Jogos

- **Amostra:** Futebol Nacional, 54 edições de 1919 a 2023 (`fn_jogos.py`): 2.259 jogos, 2.255 casados, **placar 2.238
  (99,1%)**, data 2.181 (96,5%; 23 anos já têm datas do FN, então a data só vale como prova fora deles). Por década:
  1910s 3, 1920s 25, 1930s 60, 1940s 22, 1950s 52, 1960s 112, 1970s 360, 1980s 100, 1990s 443, 2000s 343, 2010s 688,
  2020s 51. Bola n@ Área, 2002-2015 e 2021-2022: 1.381 jogos, **placar 1.361 (98,6%)**. Diferença de placar no mesmo dia:
  7 no FN e 11 na Bola (`dif_reais_*.txt`).
- `BRPB1-004` (média): datas do ogol por cima das da RSSSF (2007: 5 jogos em 18/02; FN e RSSSF 25/02; mais 13 em 2002,
  2004, 2013, 2014, 2016, 2017 a conferir).
- `BRPB1-005` (média): placares contra duas fontes (2008, 2003) e contra uma (2010, 1999, 2011, 2014).
- `BRPB1-006` (média): 1929, Vasco x Palmeiras três vezes (pendência conhecida).
- `BRPB1-007` (baixa): 1986, 10 casos de clube com 2 jogos no mesmo dia (pendência conhecida, sem fonte).
- `BRPB1-009` (baixa): 2002, jogo ligado a um jogo do ogol de 2022.
- 1933 e 1937: os W.O. depois do abandono num dia só são da página e do FN (pendência da coleta): a data não é erro do
  pacote; o vencedor dos de 1937 é (`BRPB1-011`).
- Datas "fora dos anos da edição" (1938-1979, 157): temporadas que terminam no ano seguinte; conferidas por amostra
  (1959, 1962, 1965): certas.

## D. Artilheiros

60 edições, todas da lista da RSSSF (`pbtops.htm`); o FN confirma o nome em 52 (mais 5 de grafia: Ireno/Irênio,
Vamberto/Wamberto, Nei/Ney). Diferentes: 1938, 1965 e 2003 (`BRPB1-008`, baixa, D-75).

## E. Clubes e escudos

- 76 clubes, nomes únicos no banco e nos outros pacotes (`clubes_cruzados.py`; `BRPB1-010`, não é erro): Botafogo-PB x
  Botafogo (Cajazeiras); Auto Esporte (João Pessoa) x Auto Esporte-PI no banco; Santa Cruz, Internacional e América de
  João Pessoa (1920-1930) à parte dos de Santa Rita e Caaporã; dois Nacionais (Patos, Cabedelo); dois Atléticos
  (Cajazeiras, Sousa). Os grandes (Botafogo-PB, Treze, Campinense, Auto Esporte, Sousa, Atlético-PB, Nacional-PB) com o
  mesmo cadastro das Séries A-D e da Copa do Brasil.
- "Vencedor" (1932-1933) é clube de verdade ("VENCEDOR Sport Club" na lista da página), não leitura errada.
- Sem cidade: Comerciários, Grêmio-PB, Íbis-PB e Royal-PB (como o recado).
- Escudos: a liga não está no site; não conferidos.

## F. Painel (site)

Não está no site nem em `painel/dados/`: nada a ver nas telas. Mas o texto da competição, que o painel mostra, está errado
no pacote e no banco: `BRPB1-012` (média), a observação de `competicao.json` é a do Potiguar ("1ª divisão do Rio Grande do
Norte ... título dividido em 1925 (Alecrim e ABC)"), copiada em `coleta/bra-pb-1/pacote.py`.

## Recado da coleta (item 7)

- Tabelas que não batem (142): 1931-1935 são o `BRPB1-002`; 1982, 1983, 1988 e 1994 são de fases de turno e não foram
  abertas uma a uma.
- 33 casos de clube com 2 jogos no mesmo dia: 1986 (10, `BRPB1-007`), 1933 e 1937 (W.O. num dia só, da fonte), 1929
  (`BRPB1-006`), 2004 (3, semifinais no dia da última rodada, data do ogol, `BRPB1-004`).
- 2001 sem vice: na decisão `BRPB1-D1` (Bola e CdF dão o Atlético, finalista do 2º turno).

## Perguntas ao Guilherme

- **BRPB1-D1:** vices de 1936-1958, 1976, 1989 e 2001, onde a Bola n@ Área e o campeoesdofutebol divergem. Recomendo manter
  1936-1958 e mudar 1976 (Desportiva Borborema), 1989 (Nacional de Patos) e 2001 (Atlético-PB).

## Parecer (o que consertar no código comum antes de seguir)

Os mesmos três defeitos do Potiguar (ver `bra-rn-1.md`): o W.O. "WO-1"/"1-WO" lido ao contrário em `coleta/comum/rsssf.py`,
a data do ogol por cima da da RSSSF em `juntar_ogol` e o casamento RSSSF x ogol com até 40 dias e placar diferente. Aqui
há ainda o jogo com resultado sem placar ("[X won]", "[Tie]") que o leitor descarta. O Mineiro já trata os dois casos de
W.O. e de "placar desconhecido" (`coleta/bra-mg-1/rsssf_mg1.py` e `importar.py`): o conserto é levar isso para o código
comum, para todos os estaduais copiados do Baiano.

## Fontes

- RSSSF Brasil: https://rsssfbrasil.com/tablesfq/pb1932.htm, pb1934.htm, pb1935.htm, pb1950.htm, pb1953.htm, pb1976.htm,
  pb1989.htm, pb1999.htm (as páginas baixadas pela coleta, lidas para entender os achados).
- Futebol Nacional, resumo da PB: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=F6AD7532D377921E524FCC8786E0A72F3C0853CC420C73267E4486246D182666&state=PB&country=BR
  (edições em `revisao/BRPB1/fn_jogos.json`).
- Bola n@ Área: https://www.bolanaarea.com/estaduais_pb.htm (edições `estaduais_pb_<ano>.htm`; almanaque `estaduais_pb_ranking.htm`).
- campeoesdofutebol: https://www.campeoesdofutebol.com.br/paraiba.html.
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Paraibano.
- Scripts: os de `revisao/BRRN1/` com o slug `bra-pb-1` (saídas em `revisao/BRPB1/`); cache em `data/cache/revisao/BRPB1/`.

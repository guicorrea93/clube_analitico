# Revisão: Campeonato Brasiliense (`bra-df-1`)

1ª revisão, 23/12/2026. Pacote do commit `97a67fcc` (`git log --oneline -1 -- data/coleta/bra-df-1/pacote`). Ids
`BRDF1-001` a `BRDF1-016` em `achados_BRDF1.csv`; decisão `BRDF1-D1` em `decisoes_BRDF1.md`.

**Resumo.** Campeões das 71 edições certos (com os três amadores de 1964-1966) e vices certos fora das decisões já tomadas.
Dois erros altos no pacote: **11 jogos de W.O. somem** (fichas de 1970-1975 "X WO x 0 Y" e "Gama won Planaltina" de 1988;
a classificação de 1973 fica errada) e **1974 sem as punições da federação** (pontos revertidos: a tabela oficial dá outro
2º a 7º). Médios: jogo da fase final de 2006 apagado como repetido, um placar de 2012, pênaltis entre parênteses perdidos,
1989 sem a pontuação dos pênaltis e fases trocadas em 1982, 1984 e 1988.

## O que foi conferido

- **Banco e site:** o Brasiliense não está no `db/futebol.db` nem no site (`dados/bra-df-1.js` devolve a página inicial).
  Revisão só do pacote: 71 edições, 4.090 jogos, 75 clubes, 3.879 gols com autor.
- **testar_carga:** OK (71 edições, 4.090 jogos, 50 clubes novos; aviso de 6 clubes sem cidade). Banco de teste apagado.
- **Varredura** (`revisao/BRDF1/varredura_pacote.py`, cópia da `revisao/LCA1/`): nenhuma fase em inglês, clube contra ele
  mesmo, jogo repetido na mesma data, posição repetida ou campeão fora do 1º; nenhum clube com 2 jogos no mesmo dia.
  "Data fora dos anos" em 1960, 1962, 1970, 1973 e 1975 (`BRDF1-014`); "pontos fora de ordem" só onde a fase alcançada
  manda (D-02).

## A. Edições e títulos

- **Fontes novas** (a coleta usou RSSSF, Wikipédia pt e o resumo do Futebol Nacional): Bola n@ Área (almanaque) e Campeões
  do Futebol (lista do DF). Campeão: 71 de 71 certos (as diferenças do CdF são os amadores de 1964-1966, que ele não marca,
  e "Coemge" em 1969). Vice: 65 sem divergência; 1960 (vice dividido) e 1976 (Grêmio Brasiliense) a Bola e o CdF dão o
  Guará, mas são decisões de 22/12 e as duas listas repetem a Wikipédia: não reabro. 2007 "Esportivo Guará" = Botafogo-DF.
- **Antes de 1976 e amadores:** 1959-1975 são edições da mesma competição, como a lista da RSSSF e a numeração da
  Wikipédia ("Início Amador" é só seção); 1964, 1965 e 1966 têm a edição "Amador" só com o pódio (Guanabara, Pederneiras,
  Guanabara; vices Dínamo, Guanabara, Vila Matias), como o escopo. Ok.
- `BRDF1-014` (baixa): `ano_fim` das edições que acabam no ano seguinte.

## B. Classificação

- `BRDF1-001` (alta): W.O. que somem; 1973 dá Jaguar em 6º (14 p), a tabela oficial da página o põe em 4º (18 p).
- `BRDF1-002` (alta): 1974 sem os pontos revertidos pela federação (Pioneira 20, Jaguar 16, CEUB 9... na página; o pacote dá
  Taguatinga 15 e Relações Exteriores em 7º).
- `BRDF1-003` (média): 1976, jogos do CEUB anulados e pontos dados aos adversários; o pacote só põe o CEUB no fim.
- `BRDF1-007` (média): 1989, turnos com 3 pontos por vitória e empates decididos nos pênaltis (2 e 1 ponto).
- Ordem pela D-02: conferida em todas as edições calculadas (`ordem_d02.py`); não há eliminados de mata-mata fora da ordem
  da campanha (o RC5-014 não aparece aqui). Rebaixados: 40, todos das marcas "Relegated" das páginas (1997-2024).
- `BRDF1-013` (baixa): `tabelas_publicadas.csv` repete tabelas em 20 temporadas, o que explica parte das 48 divergentes.

## C. Jogos

- **Amostra:** Bola n@ Área 1.088 jogos casados (2002-2016, 2021, 2022): placar 1.077, data 1.027 (as diferenças de data são
  quase todas de 1 dia). Futebol Nacional 704 jogos (1960, 1963, 1967, 1970, 1973, 1976, 1979, 1982, 1999, 2005, 2010):
  placar 704, data 688. Por década: 1960s 129, 1970s 254, 1980s 83, 1990s 96, 2000s ~520, 2010s ~590, 2020s 120. Sem amostra
  de jogos: 1950s (1959 já vem do FN) e 1983-1998 fora de 1999 (FN sem jogos).
- `BRDF1-004` (média): 2006, Ceilândia 1-2 Luziânia da fase final (05/03) apagado: a data do ogol levou o jogo para 12/02,
  o dia do jogo da 1ª fase com o mesmo placar, e o `sem_repetidos` o tirou (mesmo defeito do RC5-002 a 004).
- `BRDF1-005` (média): 2012 Luziânia 3-1 Brasiliense (FN, ogol e Bola; o pacote tem 3-0 da RSSSF).
- `BRDF1-006` (média): pênaltis "(pen. 4-3)" de 1987 e "(pen. 4-5)" de 2012 perdidos.
- `BRDF1-008` (média): fases de 1982 (2º e 3º turnos e a final como "1º Turno ..."), 1984 (playoffs dentro dos turnos; fase
  final como "4º Turno - Fase final") e 1988 (semifinal e final do campeonato como "2º Turno").
- `BRDF1-010` (baixa): as 4 datas de 1997 que a coleta deu como faltando estão na linha do título da página.
- 2001 "AD Guará" (do ogol) e 2015 Ceilândia 3-0 Paracatu (ogol x W.O. do FN): pendências da coleta, sem fonte nova.
- Outras diferenças com a Bola (2004 Gama 4-2 Bandeirante, 2006 Unaí 1-2 Gama, 2011 Formosa 2-1 Gama, 2012 Dom Pedro 1-2
  Ceilândia): o FN confirma o pacote em 2011 e 2012; 2004 e 2006 sem 3ª fonte (FN sem jogos). Não viraram achado.

## D. Artilheiros

63 edições: 62 conferem com o FN ou a Bola. `BRDF1-011` (baixa): 1967 Luizinho 9 (RSSSF) x Cid 10 (FN). `BRDF1-012`
(baixa): autores com " -" no fim e "Wanner/OG" como gol normal (1971, 1976, 1979, 1981).

## E. Clubes

- 75 clubes, nomes únicos, mesmos nomes e cidades das Séries B a D, da Copa e do Goiano (Luziânia) onde já existem.
- **Brasília:** um só "Brasília" (Brasília FC, 1975), o mesmo do banco (clube 43, Séries A a D e Copa) e dos pacotes da
  Copa e das Séries C e D: o RC5-089 não se repete aqui (`BRDF1-016`, não é erro). "Brasília (T)" de 1959 à parte. Ok.
- **Gama, Brasiliense, Ceilândia, Sobradinho:** mesmos cadastros do banco. Sobradinho de 1975 (Campineira) = o de hoje; o
  de 1961 à parte ("Sobradinho EC (Sobradinho)"); Grêmio Brasiliense (1959-1978) à parte do Brasiliense FC. Ok.
- `BRDF1-015` (não é erro): Ceilandense e "Atlético Ceilandense" são o mesmo clube (Wikipédia), pendência da coleta.
- `BRDF1-009` (média, decisão): Dom Pedro e Real Brasília, o mesmo clube renomeado segundo a Wikipédia.
- Escudos: fora do escopo (o pacote não está no banco).

## F. Painel

Não está no banco nem no site: nada a ver na tela. Os achados acima ficam no pacote.

## Recado da coleta (item 7)

- Tabelas divergentes (48): 1982, 1984 e 1989 são as fases trocadas (`BRDF1-008`) e a pontuação de 1989 (`BRDF1-007`);
  1973 são os W.O. (`BRDF1-001`); 1974 e 1976 as punições (`BRDF1-002`, `BRDF1-003`); 2012 são as taças e o 3-1
  (`BRDF1-005`); o resto, as tabelas repetidas (`BRDF1-013`).
- Fases de 1975-1981: conferidas por amostra (1975, 1976, 1979): ok; a final de 1975 tem 4 jogos (a página também).

## Perguntas ao Guilherme

- **BRDF1-D1:** Dom Pedro (1996-2012) e Real Brasília (2017-2026) são o mesmo clube? Recomendo A (um clube só, D-29 a).

## Fontes

- RSSSF Brasil: https://www.rsssfbrasil.com/tablesae/df1973.htm, df1974.htm, df1976.htm, df1982.htm, df1984.htm, df1987.htm,
  df1988.htm, df1989.htm, df1997.htm, df2006.htm, df2012.htm (cópias da coleta em `data/coleta/bra-df-1/rsssfbrasil/`)
- Futebol Nacional, resumo do DF: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=FF88639175B9D71CA5BA0FEB60F78214D3D4EF4A0D3FD13CACE493CACD2EF205&state=DF&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_df.htm e estaduais_df_ranking.htm
- Campeões do Futebol: https://www.campeoesdofutebol.com.br/brasilia.html
- Wikipédia pt: https://pt.wikipedia.org/wiki/Real_Bras%C3%ADlia_Futebol_Clube, Sociedade_Esportiva_Ceilandense
- Scripts (comuns aos quatro estaduais, com o slug como argumento): `revisao/BRDF1/` (`baixar.py`, `fn_resumo.py`,
  `listas.py`, `compara_podio.py`, `bola.py`, `fn_jogos.py`, `compara_jogos.py`, `varredura_pacote.py`, `duplos.py`,
  `penaltis_wo.py`, `data_no_titulo.py`, `ordem_d02.py`, `artilheiros.py`, `clubes.py`, `procura.py`, `txt.py`,
  `gera_csv.py`); saídas em `revisao/BRDF1/` (`compara_podio.txt`, `bola_comparar.txt`, `fn_comparar.txt`, `varredura.txt`).

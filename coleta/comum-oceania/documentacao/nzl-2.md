# Ligas Regionais da Nova Zelândia (`nzl-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/nzl-2/pacote/`, do código `coleta/nzl-2/` e do relatório `docs/coleta/nzl-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 57, de 1970 a 2026; 0 sem jogos.
- **Jogos:** 20670 (20636 com placar); **gols:** 74060; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 241; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 9 edições; **tabelas publicadas guardadas para conferência:** 2396 linhas.
- **No banco:** ainda não; **último commit do pacote:** cb2070ad.
- **Observação da competição:** 2º nível da Nova Zelândia, que nunca teve 2ª divisão nacional: as ligas regionais em paralelo, que aqui são os grupos de uma edição por ano: abaixo da National Soccer League (1970-1992) e da fase regional da Superclub (1993-1995), a Northern, a Central e a Southern League; ao lado da liga nacional de verão (1996-1998, 2004-2020), as ligas regionais de inverno; abaixo da liga nacional de inverno (1999-2003), as ligas das federações; de 2021 em diante, as ligas logo abaixo das ligas regionais que são a 1ª fase da National League (NRFL Championship, Capital e Central Federation League ou Central League 2, Canterbury, Football South e Nelson). O campeão da edição é o vencedor do playoff de acesso entre os campeões regionais (1970-1975 e 2000-2002); nos outros anos não houve decisão nacional e a edição fica sem campeão, com o campeão de cada liga no 1º lugar do grupo. Jogos e tabelas do Ultimate NZ Soccer; os playoffs e as tabelas de Canterbury e Nelson (2023-2025), da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam
em paralelo as ligas das três regiões (Northern, Central e Southern League). Grava o pacote em data/coleta/nzl-2/pacote/
e o relatório em docs/coleta/nzl-2.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por temporada, com as ligas
regionais como grupos da 1ª fase; campeão só onde houve decisão nacional (o playoff de acesso de 1970 a 1975), e nos
outros anos a edição fica sem campeão (D-31), com o campeão de cada liga no 1º lugar do grupo e na observação. Em
partes, um commit cada: parte 1 = 1970-1992 (as 3 ligas, enquanto houve a National Soccer League); parte 2 = 1993-2003;
parte 3 = 2004-2020; parte 4 = 2021-2026 (escopo das partes 2 a 4 aprovado em 22/12/2026: a recomendação mandada ao
Guilherme). Uma edição por ano civil em todas; os times B dos clubes da 1ª divisão do mesmo inverno à parte
(clubes_nzl2.py).

Parte 1 (1970-1992):
- a divisão de cima de cada liga regional: Northern League (Premier League em 1970, Div One de 1971 a 1983 e Premier de
  1984 em diante), Central League (Div One até 1991, Premier em 1992) e Southern League (Div One; zonas Norte e Sul em
  1974 e de 1980 a 1986, com final de ida e volta ou playoff de 4 entre elas);
- Northern League 1983: classificatória de 14 em turno único, depois os 6 primeiros em turno e returno (grupo A, que dá
  o título) e os outros 8 em turno único, com os jogos da classificatória entre eles somados (grupo B): a matriz do B
  repete o jogo da classificatória, e é por ela que se sabe o mando desses jogos;
- o playoff de acesso à National Soccer League (1970-1975): os campeões regionais e, de 1971 em diante, o último da NSL,
  pela RSSSF (nz70 a nz75); o vencedor é o campeão da edição. De 1976 em diante os campeões subiam direto ou por playoff
  sem os jogos na fonte (1983-1985, 1991): a edição fica sem campeão, com o que se sabe na observação;
- fontes: Ultimate NZ Soccer (ultimatenzsoccer.com, de Jeremy Ruane: matriz de resultados e tabela de cada liga e ano,
  as notas de rodapé, as finais da Southern League e o quadro de honra de cada liga) e RSSSF (os playoffs nacionais);
- clubes: os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py); o "Courier Rangers" da Northern League é o
  clube de Auckland (Otahuhu), não o Christchurch Rangers (que jogava a Southern League no mesmo ano); quando a matriz e
  a tabela dão nomes diferentes ao mesmo time, vale o da tabela ("Whangarei" x "Whangarei City", 1972-1973).

Parte 2 (1993-2003):
- 1993-1995: a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo
  abaixo: Northern e Central League Premier e Southern League Div One (zonas Norte e Sul, com o playoff de acesso de ida
  e volta entre elas, que dá o campeão da Southern League);
- 1996-1998: a liga nacional era de verão (Summer Soccer League); as mesmas ligas de inverno, à parte (a Southern League
  com a Premier em 1997-1998, e a Mainland Premier League, do mesmo nível, em 1998); 1999: abaixo da North e da South
  Island Soccer League, as mesmas ligas (a Southern League só com as zonas) e a Mainland;
- 2000-2003: as cinco ligas das federações (Northern Premier, Capital Premier = Federação 5, Central Federation League =
  Federação 4, Mainland Premier = Federação 6, Football South Premier = Federação 7); as finais de zona (Central: 2000-2002;
  Sul: 2000) e a série de acesso à liga nacional pela RSSSF (nz00 a nz02, com data e estádio): o vencedor da série, que
  vem das ligas regionais, é o campeão da edição (2000 Caversham, que depois perdeu o jogo de acesso com o Metro, último
  da liga nacional; 2001 North Shore United; 2002 Caversham); 2003 sem acesso (a liga nacional acabou).
Parte 3 (2004-2020): a liga nacional era a de franquias, de verão, sem acesso: Northern League (Premier), Central League
  (de novo em 2005; em 2004 a Capital e a Central Federation League), Mainland e Football South Premier League, sem
  campeão; a Northern de 2009 com o título no playoff dos 4 primeiros (Northern_playoffs); a Northern de 2010 em duas
  fases (classificação de 18 e os 8 primeiros, com os jogos somados: a página da 2ª fase repete os da 1ª); 2018-2019 com
  a 2ª metade no Sul (Southern League com os primeiros da Mainland e da Football South, e as ligas dos outros); 2020
  encurtado pela COVID-19 (a Northern sem título). Fora: o quadrangular de 2004 por vagas na Central League de 2005 e a
  South Island Football Championship (2008-2017).
Parte 4 (2021-2026), pela regra da nzl-1 (as ligas regionais são a 1ª fase da National League): a Div One da Northern
  (NRFL Championship), a Capital e a Central Federation League (2021-2024; de 2025 em diante a Central League 2 no lugar
  delas), a Mainland Premier League (2021, com a 2ª fase dos que não foram para a Southern League), a Canterbury Premier
  League e a Nelson Premiership (2023-2025, só a tabela da RSSSF) e a Football South Premier League. Acesso às ligas
  regionais só na observação. Fora: Canterbury e Nelson de 2022 e 2026 (sem tabela na fonte).

Uso: python coleta/nzl-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (37; motivo no relatório, na edição): 1970, 1971, 1973, 1974, 1976, 1978, 1979, 1980, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1993, 1995, 1996, 1998, 1999, 2001, 2002, 2003, 2005, 2008, 2010, 2013, 2014, 2017, 2018, 2019, 2020, 2022, 2023, 2025.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 10 | 1619 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 4173 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 4159 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 4584 | 36% | 0% | 36% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 3754 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 2381 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970: 28 clubes
- 1971: 31 clubes
- 1972: 30 clubes
- 1973: 32 clubes
- 1974: 37 clubes
- 1975: 31 clubes
- 1976 a 1979: 30 clubes
- 1980: 41 clubes
- 1981: 44 clubes
- 1982 a 1983: 46 clubes
- 1984: 42 clubes
- 1985 a 1986: 44 clubes
- 1987: 34 clubes
- 1988 a 1990: 36 clubes
- 1991 a 1992: 34 clubes
- 1993 a 1994: 45 clubes
- 1995: 42 clubes
- 1996: 44 clubes
- 1997: 34 clubes
- 1998: 39 clubes
- 1999: 50 clubes
- 2000: 55 clubes
- 2001 a 2002: 54 clubes
- 2003: 51 clubes
- 2004: 54 clubes
- 2005: 42 clubes
- 2006: 44 clubes
- 2007: 42 clubes
- 2008: 41 clubes
- 2009: 39 clubes
- 2010: 46 clubes
- 2011: 38 clubes
- 2012: 37 clubes
- 2013: 38 clubes
- 2014: 36 clubes
- 2015: 37 clubes
- 2016: 38 clubes
- 2017 a 2018: 39 clubes
- 2019: 40 clubes
- 2020: 39 clubes
- 2021: 49 clubes
- 2022: 40 clubes
- 2023: 53 clubes
- 2024: 59 clubes
- 2025: 49 clubes
- 2026: 31 clubes

**Pontos por vitória:**

- 1970 a 1983: 2
- 1984 a 2026: 3

**Nome oficial:**

- 1970 a 2026: Ligas regionais <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970: ligas regionais (Northern 8, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes)
- 1971: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes)
- 1972: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (ida e volta e desempate)
- 1973: ligas regionais (Northern 11, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes)
- 1974: ligas regionais (Northern 10, Central 10, Southern Norte 8, Southern Sul 8 clubes) + playoff da Southern League (4 clubes) + playoff de acesso à NSL (3 clubes)
- 1975: ligas regionais (Northern 10, Central 10, Southern 10 clubes) + playoff de acesso à NSL (3 clubes)
- 1976 a 1979: ligas regionais (Northern 10, Central 10, Southern 10 clubes)
- 1980: ligas regionais (Northern 11, Central 10, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1981: ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1982: ligas regionais (Northern 12, Central 12, Southern Norte 12, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1983: ligas regionais (Northern 14, Central 12, Southern Norte 10, Southern Sul 10 clubes) + 2ª fase da Northern League (grupos A e B) + final da Southern League (ida e volta)
- 1984: ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10 clubes) + playoff da Southern League (4 clubes)
- 1985 a 1986: ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes) + final da Southern League (ida e volta)
- 1987: ligas regionais (Northern 14, Central 12, Southern 8 clubes)
- 1988 a 1990: ligas regionais (Northern 14, Central 12, Southern 10 clubes)
- 1991 a 1992: ligas regionais (Northern 12, Central 12, Southern 10 clubes)
- 1993 a 1994: ligas regionais (Northern 12, Central 13, Southern Norte 10, Southern Sul 10 clubes) + playoff de acesso da Southern League (ida e volta)
- 1995: ligas regionais (Northern 12, Central 12, Southern Norte 8, Southern Sul 10 clubes) + playoff de acesso da Southern League (ida e volta)
- 1996: ligas regionais (Northern 12, Central 12, Southern Norte 10, Southern Sul 10 clubes)
- 1997: ligas regionais (Northern 12, Central 12, Southern 10 clubes)
- 1998: ligas regionais (Northern 12, Central 12, Southern 7, Mainland 8 clubes)
- 1999: ligas regionais (Northern 10, Central 12, Southern Norte 10, Southern Sul 10, Mainland 8 clubes)
- 2000: ligas regionais (Northern 12, Capital 11, Central Federation 10, Mainland 11, Football South 10 clubes) + finais de zona + série de acesso (3 clubes) + jogo com o último da liga nacional
- 2001: ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 12, Football South 10 clubes) + finais de zona + série de acesso (3 clubes)
- 2002: ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 12, Football South 9 clubes) + finais de zona + série de acesso (3 clubes)
- 2003: ligas regionais (Northern 12, Capital 10, Central Federation 10, Mainland 10, Football South 9 clubes)
- 2004: ligas regionais (Northern 14, Capital 10, Central Federation 10, Mainland 10, Football South 10 clubes)
- 2005: ligas regionais (Northern 12, Central 10, Mainland 10, Football South 10 clubes)
- 2006: ligas regionais (Northern 12, Central 10, Mainland 10, Football South 12 clubes)
- 2007: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 12 clubes)
- 2008: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 11 clubes)
- 2009: ligas regionais (Northern 10, Central 10, Mainland 8, Football South 11 clubes) + playoff do título da Northern League (4 clubes)
- 2010: ligas regionais (Northern 18, Central 10, Mainland 8, Football South 10 clubes) + 2ª fase da Northern League (8 clubes)
- 2011: ligas regionais (Northern 10, Central 10, Mainland 8, Football South 10 clubes)
- 2012: ligas regionais (Northern 10, Central 10, Mainland 8, Football South 9 clubes)
- 2013: ligas regionais (Northern 10, Central 10, Mainland 8, Football South 10 clubes)
- 2014: ligas regionais (Northern 10, Central 10, Mainland 8, Football South 8 clubes)
- 2015: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 7 clubes)
- 2016: ligas regionais (Northern 13, Central 10, Mainland 8, Football South 7 clubes)
- 2017: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes)
- 2018: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes) + 2ª fase no Sul (Southern 8, Mainland: qualificação 3, Football South Championship 6 clubes)
- 2019: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 10 clubes) + 2ª fase no Sul (Southern 8, Football South Championship 7 clubes)
- 2020: ligas regionais (Northern 12, Central 10, Mainland 8, Football South 9 clubes)
- 2021: ligas regionais (NRFL Championship 11, Capital 10, Central Federation 9, Mainland 8, Football South 8 clubes) + 2ª fase no Sul (Mainland: 2ª fase 6, Football South Championship 5 clubes)
- 2022: ligas regionais (NRFL Championship 12, Capital 10, Central Federation 8, Football South 10 clubes)
- 2023: jogos incompletos: ligas regionais (NRFL Championship 12, Capital 10, Central Federation 5, Football South 10, Canterbury 8, Nelson 8 clubes)
- 2024: jogos incompletos: ligas regionais (NRFL Championship 12, Capital 10, Central Federation 9, Football South 10, Canterbury 10, Nelson 8 clubes)
- 2025: jogos incompletos: ligas regionais (NRFL Championship 12, Central 2 10, Football South 9, Canterbury 11, Nelson 7 clubes)
- 2026: ligas regionais (NRFL Championship 12, Central 2 10, Football South 9 clubes)

**Fases e grupos de cada edição com mais de uma fase:**

- 1970: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1971: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1972: Ligas regionais (grupos, 3 grupos); Playoff de acesso (mata_mata, ida_volta)
- 1973: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1974: Ligas regionais (grupos, 4 grupos); Southern League: decisão (grupos, 1 grupos); Playoff de acesso (liga)
- 1975: Ligas regionais (grupos, 3 grupos); Playoff de acesso (liga)
- 1980: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1981: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1982: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1983: Ligas regionais (grupos, 4 grupos); Northern League: 2ª fase (grupos, 2 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1984: Ligas regionais (grupos, 4 grupos); Southern League: decisão (grupos, 1 grupos)
- 1985: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1986: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1993: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1994: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 1995: Ligas regionais (grupos, 4 grupos); Southern League: decisão (mata_mata, ida_volta)
- 2000: Ligas regionais (grupos, 5 grupos); Finais de zona (mata_mata, ida_volta); Playoff de acesso (liga); Playoff de acesso: jogo com o último da liga nacional (mata_mata, jogo_unico)
- 2001: Ligas regionais (grupos, 5 grupos); Finais de zona (mata_mata, ida_volta); Playoff de acesso (liga)
- 2002: Ligas regionais (grupos, 5 grupos); Finais de zona (mata_mata, ida_volta); Playoff de acesso (liga)
- 2009: Ligas regionais (grupos, 4 grupos); Northern League: playoff do título (mata_mata, jogo_unico)
- 2010: Ligas regionais (grupos, 4 grupos); Northern League: 2ª fase (grupos, 1 grupos)
- 2018: Ligas regionais (grupos, 4 grupos); Ligas regionais: 2ª fase (grupos, 3 grupos)
- 2019: Ligas regionais (grupos, 4 grupos); Ligas regionais: 2ª fase (grupos, 2 grupos)
- 2021: Ligas regionais (grupos, 5 grupos); Ligas regionais: 2ª fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 9 edições

**Observações das edições:**

- 1970: campeões regionais: Northern League Mount Albert, Central League Waterside, Southern League Christchurch Technical; o playoff de acesso foi entre os três campeões regionais; o da Southern League foi o Caversham, 2º, no lugar do campeão; a RSSSF chama o Mount Albert de "Mt Albert-Ponsonby" (a fusão com o Ponsonby, feita para a NSL de 1971)
- 1971: campeões regionais: Northern League Takapuna, Central League Waterside, Southern League New Brighton; o último da NSL (Western Suburbs) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159); o New Brighton subiu
- 1972: campeões regionais: Northern League Hamilton AFC, Central League Wellington United, Southern League Invercargill City; a RSSSF tem só o playoff entre o Hamilton (Northern) e o Wellington Diamond United (Central), com o jogo-desempate em Wanganui; o campeão da Southern League (Invercargill City) não aparece nele
- 1973: campeões regionais: Northern League North Shore United, Central League Waterside, Southern League Christchurch Rangers; o último da NSL (Caversham) jogou o playoff de acesso com os três campeões regionais e caiu; ele fica fora da classificação da edição (D-159)
- 1974: campeões regionais: Northern League Eden, Central League Porirua United, Southern League Caversham; o campeão da Southern League saiu de um playoff entre os dois primeiros de cada zona; o último da NSL (Wellington Diamond United) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159)
- 1975: campeões regionais: Northern League Manurewa, Central League Wellington United, Southern League Christchurch Rangers; o último da NSL (Wellington City) jogou o playoff de acesso e caiu; ele fica fora da classificação da edição (D-159)
- 1976: campeões regionais: Northern League Hamilton AFC, Central League Nelson United, Southern League Dunedin City; sem playoff: os três campeões regionais (Hamilton, Nelson United e Dunedin City) subiram direto para a NSL de 1977, que passou a 12 clubes (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1977: campeões regionais: Northern League Courier Rangers, Central League Waterside, Southern League Woolston; subiram para a NSL de 1978: Courier Rangers, Waterside e Woolston WMC (RSSSF nz78); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1978: campeões regionais: Northern League Manurewa, Central League Manawatu United, Southern League Dunedin City; subiram para a NSL de 1979: Manurewa, Manawatu United e Dunedin City (RSSSF nz79); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1979: campeões regionais: Northern League Hamilton AFC, Central League Gisborne City, Southern League Christchurch Rangers; subiram para a NSL de 1980: Hamilton, Gisborne City e Christchurch Rangers (RSSSF nz80); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1980: campeões regionais: Northern League Takapuna, Central League Miramar Rangers, Southern League Woolston; subiram para a NSL de 1981: Takapuna City, Miramar Rangers e Woolston WMC (RSSSF nz81); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1981: campeões regionais: Northern League East Coast Bays, Central League Napier City Rovers, Southern League Invercargill Thistle; subiram para a NSL de 1982: East Coast Bays, Napier City Rovers e Invercargill Thistle (os novos da NSL de 1982); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1982: campeões regionais: Northern League Papatoetoe, Central League Nelson United, Southern League Dunedin Technical; subiram para a NSL de 1983: Papatoetoe, Nelson United e Dunedin Technical (os novos da NSL de 1983); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1983: campeões regionais: Northern League Auckland University, Central League Stop Out, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte: a Auckland University subiu; Stop Out e Christchurch Rangers não (RSSSF); 2 pontos por vitória, salvo Southern League Norte, Southern League Sul (3); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1984: campeões regionais: Northern League Hamilton AFC, Central League Stop Out, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte: Stop Out e Christchurch Rangers não subiram (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1985: campeões regionais: Northern League Takapuna, Central League Manawatu United, Southern League Christchurch Rangers; houve playoff de acesso, sem os jogos na fonte, ganho pela University, último da NSL, que ficou nela; Takapuna e Christchurch Rangers não subiram (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1986: campeões regionais: Northern League Mount Maunganui, Central League Napier City Rovers, Southern League Caversham; o Mount Maunganui (Northern) e o Napier City Rovers (Central) subiram para a NSL de 1987, que passou a 14 clubes, com o Hutt Valley United, time de vários clubes (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1987: campeões regionais: Northern League Waikato United, Central League Waterside, Southern League Dunedin City B; o Waikato United subiu para a NSL de 1988, no lugar do Dunedin City (RSSSF nz87 e nz88); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1988: campeões regionais: Northern League Takapuna, Central League Waterside Karori, Southern League Christchurch United B; subiram para a NSL de 1989: Waitakere City e Waterside Karori (RSSSF nz88); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1989: campeões regionais: Northern League Mount Roskill, Central League New Plymouth Rangers, Southern League Burndale United; o New Plymouth Rangers (então New Plymouth Old Boys; o nome de hoje desde 1993, D-160), campeão da Central League, subiu para a NSL de 1990 (RSSSF nz89: "Promoted - New Plymouth Old Boys"); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1990: campeões regionais: Northern League Mt Albert-Ponsonby, Central League Petone, Southern League Burndale United; o Nelson United subiu para a NSL de 1991 (RSSSF nz90); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1991: campeões regionais: Northern League Papatoetoe, Central League Wellington Olympic, Southern League Dunedin City; o Papatoetoe (Northern) subiu depois de um playoff, sem o placar na fonte, contra o Wellington Olympic (Central); o Dunedin City (Southern) não jogou, pelo custo das viagens (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1992: campeões regionais: Northern League Oratia United, Central League Wanganui East Athletic, Southern League Roslyn-Wakari; a NSL acabou: as ligas regionais de 1993 viraram a 1ª fase da Superclub Competition (nzl-1); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1993: campeões regionais: Northern League Ellerslie, Central League Manawatu United, Southern League Cashmere Wanderers; a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela (Northern e Central League Premier, Southern League Div One Norte e Sul); o campeão de cada uma subia para a fase regional da Superclub; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari B, 1º do Sul, não podia subir); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1994: campeões regionais: Northern League Mount Maunganui, Central League Tawa, Southern League New Brighton; a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela; na Southern League, playoff de acesso entre as zonas (o Roslyn Wakari, 1º do Sul, não jogou); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1995: campeões regionais: Northern League Melville United, Central League Wainuiomata, Southern League Caversham; a fase regional da Superclub Competition (nzl-1) era a 1ª divisão de cada região; aqui, a divisão logo abaixo dela; na Southern League, playoff de acesso entre os campeões das zonas; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1996: campeões regionais: Northern League Lynn-Avon United, Central League Western Suburbs, Southern League Norte Northern Hearts, Southern League Sul Mosgiel; a liga nacional virou um torneio de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, jogadas à parte, com os clubes da liga nacional entre eles, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1997: campeões regionais: Northern League Mount Wellington, Central League Miramar Rangers, Southern League Dunedin Technical; a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; a Southern League ganhou a Premier acima das duas zonas da Div One; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1998: campeões regionais: Northern League Metro FC, Central League Western Suburbs, Southern League Dunedin Technical, Mainland Premier League Christchurch United; a liga nacional era de verão (Summer Soccer League, nzl-1); as ligas regionais de inverno, à parte, ficam aqui; os clubes de Christchurch de cima (Christchurch United, Rangers, Halswell) deixaram a Southern League pela Mainland Premier League, do mesmo nível que a Southern League Premier; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 1999: campeões regionais: Northern League Tauranga City, Central League Island Bay United, Southern League Norte Christchurch Technical B, Southern League Sul Dunedin Technical B, Mainland Premier League Halswell United; a liga nacional voltou ao inverno, em duas ligas (North e South Island Soccer League, nzl-1); aqui, as ligas regionais logo abaixo delas (a Southern League sem a Premier, só as zonas da Div One, ao lado da Mainland); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2000: campeões regionais: Northern League Tauranga City, Capital Premier League Western Suburbs, Central Federation League Manawatu AFC B, Mainland Premier League Halswell United, Football South Premier League Caversham; abaixo da liga nacional, cinco ligas das federações (Northern, Capital e Central Federation Premier, Mainland e Football South, a "South of the South League" da RSSSF); finais de zona e série de acesso entre os três campeões de zona pela RSSSF: o Caversham venceu a série (campeão da edição), mas perdeu o jogo de acesso para o Metro, último da liga nacional, que ficou; o Tauranga City subiu no lugar do Nelson Suburbs, que desistiu (o Caversham recorreu à arbitragem)
- 2001: campeões regionais: Northern League North Shore United, Capital Premier League Wellington United, Central Federation League Napier City Rovers B, Mainland Premier League Halswell United, Football South Premier League Caversham; abaixo da liga nacional, as cinco ligas das federações; finais de zona e série de acesso pela RSSSF; o Halswell United (Mainland) desistiu da final da zona Sul e o Caversham foi direto à série; o North Shore United venceu a série e subiu
- 2002: campeões regionais: Northern League Glenfield Rovers, Capital Premier League Western Suburbs, Central Federation League Napier City Rovers B, Mainland Premier League Ferrymead Bays, Football South Premier League Caversham; abaixo da liga nacional, as cinco ligas das federações; na zona Sul o Caversham foi direto à série (os clubes de Christchurch já estavam na liga nacional pelo Canterbury United, entidade da cidade); o Caversham venceu a série com o último da liga nacional (Waitakere City, que caiu) e subiu
- 2003: campeões regionais: Northern League Glenfield Rovers, Capital Premier League Lower Hutt City, Central Federation League Manawatu AFC B, Mainland Premier League Nomads United, Football South Premier League Roslyn-Wakari; abaixo da liga nacional, as cinco ligas das federações; não houve acesso: a liga nacional acabou e os clubes dela voltaram às ligas regionais em 2004 (RSSSF); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2004: campeões regionais: Northern League Central United, Capital Premier League Miramar Rangers, Central Federation League Napier City Rovers, Mainland Premier League Nelson Suburbs, Football South Premier League Caversham; não houve liga nacional no inverno: os clubes dela voltaram às ligas regionais, e a liga de franquias (NZFC, nzl-1) começou em outubro; a decisão entre os campeões regionais (New Zealand Club Championship) foi cancelada (RSSSF); os 5º e 6º da Capital e da Central Federation League jogaram um quadrangular por duas vagas na Central League de 2005 (Wellington United e Manawatu), que fica de fora; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2005: campeões regionais: Northern League Bay Olympic, Central League Western Suburbs, Mainland Premier League Nelson Suburbs, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2006: campeões regionais: Northern League Bay Olympic, Central League Miramar Rangers, Mainland Premier League Ferrymead Bays, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2007: campeões regionais: Northern League Central United, Central League Western Suburbs, Mainland Premier League Nomads United, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2008: campeões regionais: Northern League Central United, Central League Miramar Rangers, Mainland Premier League Nelson Suburbs, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2009: campeões regionais: Northern League Melville United, Central League Western Suburbs, Mainland Premier League Woolston Technical, Football South Premier League Caversham; o título da Northern League foi decidido num playoff dos 4 primeiros, ganho pelo Melville United (2º da liga), como no quadro de honra; o Lynn-Avon United foi o 1º da liga; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2010: campeões regionais: Northern League East Coast Bays, Central League Wellington Olympic, Mainland Premier League Woolston Technical, Football South Premier League Caversham; a Northern League em duas fases: classificação de 18 em turno único e os 8 primeiros na Premier, com os jogos da classificação somados (os outros 10 foram para a Div One A e B); a página da 2ª fase repete os jogos da classificação; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2011: campeões regionais: Northern League Bay Olympic, Central League Miramar Rangers, Mainland Premier League Ferrymead Bays, Football South Premier League Dunedin Technical; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2012: campeões regionais: Northern League Bay Olympic, Central League Napier City Rovers, Mainland Premier League Ferrymead Bays, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2013: campeões regionais: Northern League East Coast Bays, Central League Miramar Rangers, Mainland Premier League Cashmere Technical, Football South Premier League Dunedin Technical; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2014: campeões regionais: Northern League Glenfield Rovers, Central League Miramar Rangers, Mainland Premier League Cashmere Technical, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2015: campeões regionais: Northern League Eastern Suburbs, Central League Napier City Rovers, Mainland Premier League Cashmere Technical, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2016: campeões regionais: Northern League Central United, Central League Wellington Olympic, Mainland Premier League Cashmere Technical, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2017: campeões regionais: Northern League Onehunga Sports, Central League Western Suburbs, Mainland Premier League Ferrymead Bays, Football South Premier League Caversham; a liga nacional era a de franquias, de verão (nzl-1); as ligas regionais de inverno (Northern League, Central League e as Premier League da Mainland e da Football South), sem acesso a ela, ficam aqui como o 2º nível; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2018: campeões regionais: Northern League Onehunga Sports, Central League Napier City Rovers, Mainland Premier League Cashmere Technical, Football South Premier League Dunedin Technical, Southern League Cashmere Technical, Mainland Premier League: qualificação FC Twenty 11, Football South Championship Roslyn-Wakari; Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South jogaram a Southern League (2ª fase), e os outros, a qualificação da Mainland e o Championship da Football South; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2019: campeões regionais: Northern League North Shore United, Central League Western Suburbs, Mainland Premier League Cashmere Technical, Football South Premier League Mosgiel, Southern League Nelson Suburbs, Football South Championship Green Island; Mainland e Football South Premier League como 1ª metade; os 5 primeiros da Mainland e os 3 da Football South jogaram a Southern League (2ª fase), e os outros da Football South, o Championship; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2020: campeões regionais: Northern League sem título (1º: Auckland United), Central League Miramar Rangers, Mainland Premier League Cashmere Technical, Football South Premier League Green Island; temporada encurtada pela COVID-19: a Northern League parou depois de 8 rodadas, sem título ("Season discontinued due to Coronavirus. No titles awarded", Ultimate NZ Soccer); as outras ligas terminaram, com menos rodadas; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2021: campeões regionais: NRFL Championship Waiheke United, Capital Premier League Lower Hutt City B, Central Federation League Havelock North Wanderers, Mainland Premier League Cashmere Technical, Football South Premier League Dunedin City Royals, Mainland Premier League: 2ª fase Ferrymead Bays, Football South Championship Mosgiel; a liga nacional (National League) passou a ter as ligas regionais como 1ª fase: a Northern e a Central League ficam na nzl-1 e aqui entram a Div One da Northern (NRFL Championship) e as ligas das federações; no Sul, a Mainland e a Football South Premier League foram a classificação para a Southern League (os 5 primeiros da Mainland e os 3 da Football South), que fica de fora, e os outros jogaram uma 2ª fase; a fase nacional de 2021 foi cancelada (COVID-19); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2022: campeões regionais: NRFL Championship West Coast Rangers, Capital Premier League Stop Out, Central Federation League Whanganui Athletic, Football South Premier League Dunedin City Royals B; as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; a Canterbury Premier League (Federação 6) fica de fora, sem tabela nem jogos na fonte (a Wikipédia, "Mainland Premier League", dá só o campeão: FC Twenty 11), e a Nelson Premiership também; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2023: campeões regionais: NRFL Championship Tauranga City, Capital Premier League Wellington Olympic B, Central Federation League Marist Palmerston North, Football South Premier League Mosgiel, Canterbury Premier League University of Canterbury, Nelson Premiership Nelson United; as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; os campeões da Capital e da Central Federation League e os da Canterbury, da Football South e da Nelson jogavam playoffs de acesso à Central e à Southern League (só na observação); acesso (RSSSF): Island Bay United (Capital) 4-0 e 3-0 Marist Palmerston North (Central Federation); na Southern League, FC Nelson 3-2 e 0-3 Universities e Roslyn-Wakari 2-2 e 0-0 Universities (pênaltis): subiu o Universities (Canterbury); o Mosgiel, 1º da Football South, recusou o playoff; só a tabela final: Canterbury Premier League, Nelson Premiership; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2024: campeões regionais: NRFL Championship Fencibles United, Capital Premier League Wellington Olympic B, Central Federation League Palmerston North United, Football South Premier League Mosgiel, Canterbury Premier League Waimakariri United, Nelson Premiership Blenheim Rangers; as ligas regionais (Northern, Central e Southern League) são a 1ª fase da liga nacional (nzl-1); aqui, as ligas logo abaixo delas; Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso à Central e à Southern League só na observação; acesso (RSSSF): Palmerston North United (Central Federation) 0-2 e 0-2 Upper Hutt City (Capital); na Southern League, Waimakariri United 2-3 e 4-3 FC Nelson (pênaltis) e Wanaka 5-1 e 4-3 Waimakariri United: subiu o Wanaka (Football South); o Mosgiel, 1º da Football South, recusou o playoff; só a tabela final: Canterbury Premier League, Nelson Premiership; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2025: campeões regionais: NRFL Championship Manukau United, Central League 2 FC Western, Football South Premier League Northern AFC, Canterbury Premier League Christchurch United B, Nelson Premiership Nelson United; a Central League ganhou a 2ª divisão (Central League 2), que fica aqui no lugar da Capital e da Central Federation League (que caíram para o 3º nível); Canterbury e Nelson só com a tabela da RSSSF; playoffs de acesso só na observação; acesso (RSSSF): o 1º da Central League 2 (FC Western) subiu direto; na Southern League, Halswell United 3-1 e 2-3 FC Nelson e Halswell United 1-4 e 0-3 Northern: subiu o Northern (Football South); só a tabela final: Canterbury Premier League, Nelson Premiership; sem campeão: não houve decisão nacional entre os campeões regionais (D-31)
- 2026: campeões regionais: NRFL Championship Northern Rovers, Central League 2 Taradale, Football South Premier League Northern Hearts; a Canterbury Premier League e a Nelson Premiership de 2026 ficam de fora (sem tabela nem jogos: o Ultimate NZ Soccer não tem as páginas e a RSSSF vai até 2025; a Wikipédia, "Mainland Premier League", dá só o campeão da Canterbury: Nomads United B); sem campeão: não houve decisão nacional entre os campeões regionais (D-31)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Caversham: 3
- Wellington United: 2
- North Shore United: 2
- Mount Albert: 1
- New Brighton: 1
- Sem campeão: 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | Mount Albert | Caversham |
| 1971 | New Brighton | Takapuna |
| 1972 | Wellington United | Hamilton AFC |
| 1973 | North Shore United | Christchurch Rangers |
| 1974 | Caversham | Porirua United |
| 1975 | Wellington United | Christchurch Rangers |
| 1976 | — | — |
| 1977 | — | — |
| 1978 | — | — |
| 1979 | — | — |
| 1980 | — | — |
| 1981 | — | — |
| 1982 | — | — |
| 1983 | — | — |
| 1984 | — | — |
| 1985 | — | — |
| 1986 | — | — |
| 1987 | — | — |
| 1988 | — | — |
| 1989 | — | — |
| 1990 | — | — |
| 1991 | — | — |
| 1992 | — | — |
| 1993 | — | — |
| 1994 | — | — |
| 1995 | — | — |
| 1996 | — | — |
| 1997 | — | — |
| 1998 | — | — |
| 1999 | — | — |
| 2000 | Caversham | Tauranga City |
| 2001 | North Shore United | Wellington United |
| 2002 | Caversham | Western Suburbs |
| 2003 | — | — |
| 2004 | — | — |
| 2005 | — | — |
| 2006 | — | — |
| 2007 | — | — |
| 2008 | — | — |
| 2009 | — | — |
| 2010 | — | — |
| 2011 | — | — |
| 2012 | — | — |
| 2013 | — | — |
| 2014 | — | — |
| 2015 | — | — |
| 2016 | — | — |
| 2017 | — | — |
| 2018 | — | — |
| 2019 | — | — |
| 2020 | — | — |
| 2021 | — | — |
| 2022 | — | — |
| 2023 | — | — |
| 2024 | — | — |
| 2025 | — | — |
| 2026 | — | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nzl-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/nzl-2/clubes_nzl2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira
um clube, com os nomes da nzl-copa e da nzl-1 (coleta/nzl-copa/clubes_copa.py, que já cobre o Ultimate NZ Soccer de 1965
em diante; o nome que nenhuma regra resolve vira um clube automático, limpo).

Decisões:
- times reserva: o clube que joga a 1ª divisão (nzl-1) na mesma temporada de inverno tem nas ligas regionais o time B,
  um clube à parte ("Dunedin City B", "Christchurch United B", "Wellington United B", "Miramar Rangers B"...): o Ultimate
  NZ Soccer escreve só o nome do clube; a RSSSF escreve o "B" ou "2nds" (conferido em todos os casos, nz80 a nz92, e de
  novo em 1993, 2000-2003 e 2023-2025). Vale nos anos em que a liga nacional e as regionais eram jogadas no mesmo
  inverno: 1970-1995, 1999-2003 e 2021-2026 (TOPO). Em 1996-1998 e 2004-2020 a liga nacional era de verão e os clubes
  dela jogavam as regionais com o time principal (a RSSSF de 1996-1998 dá os nomes sem "B"). Em 2021 (sem a nzl-1) e
  2026 (ainda não coletada na nzl-1) os clubes de cima saem das páginas do Ultimate NZ Soccer da Northern, da Central e
  da Southern League; a Southern League de 2021 não conta, porque os clubes dela jogaram antes, com o time principal, a
  Mainland e a Football South Premier League, que eram a fase de classificação para ela. O último da liga nacional que
  joga o playoff de acesso (1971, 1973-1975, 2002) é o time principal;
- a RSSSF escreve "X B", "X 2nds", "X C" (o 3º time: "Wellington Phoenix C", "Nelson Suburbs C"): o mesmo sufixo sobre o
  nome do clube;
- "Courier Rangers" (Northern League, 1970-1981) é o clube de Auckland (Otahuhu; "Courier Rangers [aka Otahuhu
  Courier]" na RSSSF de 1979), não o Christchurch Rangers, que jogava a Southern League nos mesmos anos;
- "Wellington D.U." da RSSSF = Wellington United (o Wellington Diamond United, como na nzl-1);
- o "Mt Albert-Ponsonby" do playoff de 1970 na RSSSF é o Mount Albert, campeão da Northern League de 1970 (a fusão com o
  Ponsonby é da NSL de 1971); de 1973 em diante o Mt Albert-Ponsonby é o clube da fusão;
- erros de digitação: "Manukau CIty" = Manukau City; "Gtants Braes" (tabela da Football South de 2006) = Grants Braes;
- abreviações e nomes curtos da RSSSF e do Ultimate NZ Soccer de 1993 em diante (FIXOS): "Glenfield Rov" = Glenfield
  Rovers; "Havelock North" = Havelock North Wanderers; "Universities" (Canterbury, RSSSF de 2023) = University of
  Canterbury, que sobe para a Southern League em 2024; "Univ.-Mt. Wellington" (2003-2005) = Mount Wellington, como na
  nzl-1 e na nzl-copa ("Uni - Mt Wellington"); "Southland Spirit" (2001-2011) = Southland United, que trocou de nome
  em 2001 e voltou a ele depois (RSSSF de 2000: "Renamed Southland Spirit before the start of the 2001 season");
- "FC Nelson" (Nelson Premiership, RSSSF de 2023-2025) é um clube à parte, não o Nelson Suburbs: a mesma tabela tem os
  dois ("FC Nelson", "FC Nelson B", "Nelson Suburbs B", "Nelson Suburbs C"), como na nzl-copa (corrigida em 23/12/2026);
  pela D-165 (23/12/2026) ele continua o Nelson United (fusão de 2011), com o nome da nzl-1; o New Plymouth Old Boys é o
  New Plymouth Rangers (D-160); Naenae Old Boys = Naenae, Gisborne City Marist = Gisborne City, Rangers AFC Blenheim =
  Blenheim Rangers, os nomes da nzl-copa (NZL2-009);
- "Manawatu" da Central Federation League de 2004 = Manawatu AFC (o clube da liga nacional de 2000-2003, "Manawatu
  AFC (n)" na RSSSF), não a franquia YoungHeart Manawatu (liga de franquias de 2004/05);
- "Tauranga City United" (2000-2017) = Tauranga City, pela regra da nzl-1 (corrigido em 23/12/2026: antes 2000 ficava à
  parte); Woolston Working Mens Club / WMC = Woolston; Christchurch City de 2000-2001 = o da nzl-1 (no 2º nível, o B);
  Queenstown = Queenstown Rovers; Red Sox de 1998-2004 = Red Sox Riverside (as regras da nzl-1 e da nzl-copa);
- o 3º time do Wellington Phoenix (Capital Premier League, 2023-2024; o 2º, "Wellington Phoenix Reserves", joga a
  Central League na nzl-1) é "Wellington Phoenix C", como na RSSSF.

Uso: clube(nome, ano, fonte) -> nome de exibição; fonte "unzs" (ligas regionais), "rsssf" (playoff nacional e tabelas
da RSSSF) ou "honra" (quadro de honra, só para conferir: não entra em nomes_fonte).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- As 4 partes (1970-2026): as ligas regionais e das federações como grupos de uma edição por ano; campeão só onde houve playoff nacional com os jogos na fonte (1970-1975, 2000-2002); os outros anos sem campeão (D-31).
- Sem os jogos: Central League 1978-1979, Southern League 1970-1979 (salvo o playoff de 1974), a zona Sul de 1984, Canterbury e Nelson 2023-2025 (só a tabela); fora Canterbury e Nelson de 2022 e 2026 (só o campeão, na observação); o playoff de acesso de 1983-1985 e 1991 (sem os jogos na fonte).
- 2000: campeão o Caversham, vencedor da série entre os campeões de zona, que depois perdeu o jogo de acesso para o Metro (último da liga nacional): confirmado pelo Guilherme em 23/12.
- Achados para decidir (não mexidos): a nzl-copa junta FC Nelson e Nelson Suburbs; "Woolston Working Mens Club" (nzl-2) x "Woolston" (nzl-1, nzl-copa); Queenstown x Queenstown Rovers, Red Sox x Red Sox Riverside x Red Sox Manawatu, Tauranga City United x Tauranga City, separados como na nzl-copa.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/nzl-2.md`):

- NZL2-001 (media) C placar / B classificação (playoff de acesso) — 1971: RSSSF nz71 ("Promotion play-offs (1971)"): a própria tabela da RSSSF não fecha com os jogos dela; New Brighton subiu (Wikipédia en "1972 New Zealand National Soccer League", seção Promotion and relegation). A diferença é
- NZL2-002 (baixa) C placar (playoff de acesso) — 1974: RSSSF nz74 ("Promotion play-offs (1974)"): a tabela só fecha se esse jogo foi Caversham 1-0 Porirua; o resultado da série não muda (Caversham 1º; Wikipédia en "1975 New Zealand National Soccer League") | SUGESTÃO: observ
- NZL2-003 (baixa) B tabela publicada (erro de digitação da fonte) — 1983, 1985, 1991, 1995, 2001, 2003, 2008, 2017, 2023: A RSSSF (tabela) e os jogos do pacote concordam no valor certo: Green Island GP 30, East Coast Bays GC 26, Western GC 28, Tararua GP 73, Mosgiel GC 54, Roslyn-Wakari 12 derrotas, Northern Rovers/Onehunga-Mangere 14 e Met
- NZL2-004 (baixa) C datas (data herdada do cabeçalho) — 2001: RSSSF nz01 põe os 3 jogos sob um só "[Aug 31]"; a Wikipédia en ("2002 New Zealand National Soccer League") diz "played at Newtown Park, Wellington during August and September 2001": não foram no mesmo dia | SUGESTÃO: obs
- NZL2-005 (baixa) D autores dos gols (fonte não aproveitada) — 2000, 2001, 2002: A RSSSF dos playoffs que a coleta já usa traz os autores das finais de zona e da série de acesso (nz01: "North Shore Utd 2-0 Caversham [Steve Cullinan 16, Paul Seaman 44]"; o mesmo em nz00 e nz02), cerca de 20 jogos | SU
- NZL2-006 (baixa) C datas e rodadas (fonte nova) — 2000-2005: A RSSSF nz00 a nz05 (já em data/coleta/nzl-1/rsssf/) traz as ligas das federações rodada a rodada, com data: casei 1.342 jogos com a matriz do pacote (mesmo ano, grupo, mandante e visitante), 1.288 com o mesmo placar, to
- NZL2-007 (media) E identidade (nzl-copa x nzl-2) — 1987 (nzl-2); 1986-1987 (nzl-copa): Wikipédia en "Waikato United FC": "founded 1986 (as AFC Waikato) ... In 1988 the name was changed to Waikato United"; RSSSF nz87: o Waikato United entrou na NSL de 1988 no lugar do Dunedin City. A Wikipédia en "Northern 
- NZL2-008 (media) E identidade (nzl-1 x nzl-2 x nzl-copa) — 1989-1992: RSSSF nz89: "Promoted - New Plymouth Old Boys"; Wikipédia en "New Plymouth Rangers": "Founded as New Plymouth Old Boys in 1940 ... in 1989 won the Central League Division One and promotion to the 1990 National League ...
- NZL2-009 (media) E identidade (nomes diferentes dos da nzl-copa) — 1970-1974, 1979, 1996, 2004, 2023-2025: Regra comum: clube com outro nome continua o mesmo clube; o painel junta pelo nome, e o mesmo clube aparece com dois nomes (nzl-2 x nzl-copa) | SUGESTÃO: nas 3 certas, o nome da nzl-copa (Naenae, Gisborne City, Blenheim 
- NZL2-010 (baixa) A observação (acessos à NSL que faltam) — 1977-1982, 1987-1990: RSSSF, linha "Promoted -" da página do ano seguinte: nz78 "Courier Rangers, Waterside (Wgtn), Woolston WMC"; nz79 "Manurewa, Manawatu United, Dunedin City"; nz80 "Hamilton, Gisborne City, Rangers (Chch)"; nz81 "Takapuna 
- NZL2-011 (media) A campeão (decisão sem registro) — 2000: RSSSF nz00 e Wikipédia en "2001 New Zealand National Soccer League" (série e jogo Metro 3-2 Caversham conferidos, 4/4 jogos iguais); a confirmação está só em docs/coleta/pedidos-oceania.md e no COMECE-AQUI da coleta, não
- NZL2-012 (media) A vice (clube da 1ª divisão) — 1973, 1974, 1975 (e 3º em 1971 e 2002): O playoff era entre os campeões regionais e o último da 1ª divisão (RSSSF nz73-nz75; Wikipédia en das temporadas 1974-1976); o plano de coleta (2.2) deixa fora da tabela a promoção contra outra divisão; decisão da coleta

## 10. Arquivos e comandos

Código em `coleta/nzl-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar_unzs.py` | Baixa as páginas das ligas regionais (o 2º nível) do Ultimate New Zealand Soccer (ultimatenzsoccer.com, de Jeremy |
| `clubes_nzl2.py` | Identidade dos clubes das ligas regionais da Nova Zelândia (nzl-2): cada grafia do Ultimate NZ Soccer e da RSSSF vira |
| `datas_rsssf.py` | Data e rodada da RSSSF nos jogos das ligas regionais de 2000 a 2005 (revisão de 23/12/2026, NZL2-006). |
| `importar.py` | Ligas regionais da Nova Zelândia, o 2º nível (nzl-2): não houve 2ª divisão nacional; abaixo da liga nacional jogavam |
| `unzs.py` | Leitor das páginas de ano das ligas regionais do Ultimate New Zealand Soccer (data/coleta/nzl-2/unzs/<Região>_<ano>.htm, |

- Fontes baixadas: `data/coleta/nzl-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/nzl-2/pacote/`; relatório: `docs/coleta/nzl-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nzl-2/baixar_unzs.py
python coleta/nzl-2/importar.py
python coleta/nzl-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py nzl-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```


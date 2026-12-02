# Coleta América do Sul — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o que não deu para coletar e as pendências.

Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-sulamerica/COMECE-AQUI.md`. Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-sulamerica.md`. Achados da revisão: `docs/revisao/achados.csv` (`quem_corrige` = `coleta-sulamerica`).

| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | Commit | Achados abertos | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Campeonato Argentino | 197 (1891–2026 Apertura) | 1 | 43726 | 37019 | 41343 | 173 | 142 / 51 | sim | e12a31c3 | 41 | [arg-1](arg-1.md) |
| Campeonato Uruguaio | 126 (1900–2025) | 45 | 12456 | 19085 | 9481 | 84 | 59 / 22 | sim | c887a7d4 | 21 | [uru-1](uru-1.md) |
| Campeonato Chileno | 109 (1933–2025) | 0 | 22586 | 21264 | 26607 | 53 | 76 / 32 | sim | a0222fa9 | 26 | [chi-1](chi-1.md) |
| Campeonato Colombiano | 101 (1948–2025 Finalización) | 6 | 23418 | 22905 | 40526 | 42 | 51 / 41 | sim | fd64e74e | 22 | [col-1](col-1.md) |
| Campeonato Paraguaio | 134 (1906–2026 Apertura) | 76 | 7823 | 15853 | 14271 | 50 | 45 / 5 | sim | c887a7d4 | 24 | [par-1](par-1.md) |
| Campeonato Peruano | 109 (1912–2025) | 18 | 17318 | 23573 | 21067 | 167 | 52 / 38 | sim | c887a7d4 | 22 | [per-1](per-1.md) |
| Campeonato Equatoriano | 68 (1957–2025) | 0 | 14175 | 9900 | 15883 | 63 | 48 / 20 | sim | c887a7d4 | 18 | [ecu-1](ecu-1.md) |
| Campeonato Boliviano | 94 (1950–2025) | 22 | 8563 | 21225 | 4996 | 77 | 42 / 10 | sim | c887a7d4 | 0 | [bol-1](bol-1.md) |
| Campeonato Venezuelano | 106 (1921–2025) | 25 | 13580 | 6816 | 6744 | 108 | 48 / 23 | sim | 331278b9 | 0 | [ven-1](ven-1.md) |
| Segunda Divisão Argentina | 142 (1899–2025) | 28 | 38503 | 23849 | 41134 | 204 | 42 / 64 | sim | c8fef51f | 0 | [arg-2](arg-2.md) |

## Pendências de todas as competições

- **arg-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): campeão e pódio (AR-001 a AR-016, QU-001), datas (AR-022, QU-002, AR-024), fases (AR-025, AR-026), jogos (AR-018, AR-034: o 1926 Amateurs passou de 43 para 325 jogos), artilheiros (AR-027 a AR-030), clubes (AR-031, AR-032, AR-033) e o Apertura 2026 (AR-043).
- **arg-1:** Abertos fechados em 24/11: AR-020 (1929 pelas tabelas dos grupos, com os W.O.; Nacional de 1908 no fim; 1965 explicado), AR-021 (rebaixados pela Wikipédia em espanhol, rebaixados_es.py: 128 marcas novas) e QU-003 (25 jogos adiados casados com a ESPN pela data dela).
- **arg-1:** Ainda aberto: QU-005 (datas de jogos do Boca de 1945, 1954, 1977 e 1989/90 diferentes do historiadeboca: falta 3ª fonte; a Wikipédia em espanhol não traz as datas desses anos). Para a revisão: em 1912 Asociación os jogos de Alumni, Estudiantes, Gimnasia de Buenos Aires e Porteño (que saíram da liga) contam no pacote, mas não na tabela.
- **arg-1:** Decisão do Guilherme pedida pela revisão e já respondida: 1891 só Saint Andrew's (D-07 b; o pacote já era assim).
- **uru-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): classificação pela tabela anual de 1994 em diante, pódio pela lista da AUF, Supercopa fora, títulos da FUF e de 1926 sem campeão (D-09), clubes da FUF à parte (D-25 f), 2020 no ano certo, artilheiros (AUF 2013/14-2025; es 1900-1931).
- **chi-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): coluna de bônus das tabelas de 1979-1983, 1988 e 1989, vice pela lista oficial, tabela publicada como classificação em 14 edições, desempates, liguillas pré-Libertadores fora, 2020 no ano certo, placares de 1990-1995, clubes (D-25 a e b) e artilheiros.
- **chi-1:** Abertos fechados em 24/11: CH-006 (1984, 1969 e 1970: a ordem da fase final de pontos vem antes da soma do ano, D-02 A; 1946 e 1951 ficam com a tabela acumulada, como a chilehist), CH-014 (1986: adversários da última rodada), CH-017 (gol da ESPN sem lado; 'Gabriel 2Vargas'), CH-022 (grupos herdados; 5º lugar do Provincial de 1968), CH-023 (1969: datas do ogol da fase final fora dos outros jogos; par repetido sem data só casa com placar igual) e CH-028 (calendário do ogol de 1964, 1971, 1977 e 1982 completo: 918 jogos ganharam data).
- **chi-1:** Sem fonte: o ogol não tem jogos de 1952 a 1957 (calendários vazios na origem); 1986, Everton x Rangers com 2 gols a menos que a tabela da chilehist (explicado no relatório).
- **col-1:** 1987 e 1991-1995 sem jogos: nenhuma fonte pública tem (só tabela final e campeão).
- **col-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): vice pela colchamp, ordem por fase alcançada (D-02 A), tabelas finais de 1987 e 1991-1995 só com a Primera A, rebaixados pela es, 1964 sem jogos repetidos, Finalización e quadrangulares como fase de pontos, finais do Apertura em nível 0, datas de 1957 e 1971, artilheiros de 1971, 1977 e 1978.
- **col-1:** Abertos fechados em 24/11: CO-004 (3ª e 4ª voltas de 1955-1963 pela Wikipédia: 1955, 1958, 1960, 1961 e 1963 completos; 1959 com 261 de 264), CO-006 (1989 com as listas 'Fecha N', 242 jogos; hexagonal de 1976 completo), CO-009 (final de 2025 com {{fecha}} e a ESPN certa), CO-012 (grupos dos quadrangulares pelas tabelas; 1ª fase sem grupo), CO-013 (1957: octogonal cancelado, hexagonais A e B, desempate do grupo A, final dos hexagonais), CO-015 (1948 e 1949 pela tabela de confrontos da RSSSF), CO-016 (bônus da fase final na observação), CO-017 (artilheiros de 2008 em diante pela Wikipédia em espanhol), CO-018, CO-020 (data no título da rodada: 976 jogos) e as chaves 'wiki:' do CORRIGE, que nunca valeram (finais do Apertura de 1974-1982).
- **col-1:** Ainda abertos: CO-006 (1986 e 1988: a Wikipédia não tem os jogos que faltam), CO-004 (1966: 350 de 364), CO-015 (placares de 2001-2018 que só uma 3ª fonte decide) e CO-022 (esperados() e diagnóstico do relatório).
- **par-1:** 76 edições sem jogos (1906-1959, 1968-1980, 1982-1995 sem fonte pública): campeão, vice e tabela parcial quando há.
- **par-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): campeão e vice da lista sempre em 1º e 2º (vice da es nos anos de vice duplo, D-22 a), tabelas parciais inteiras, 1982-1995 sem tabela de uma fase só, pré-temporada de 1962-1966 e copas de 2000, 2004 e 2005 fora, clubes (D-25 c e d), ESPN (gol sem lado, jogador '2', estádio sem patrocinador) e o Apertura 2026 (D-01).
- **par-1:** Abertos fechados em 24/11: PY-008 (1996-2007: fases do Apertura e do Clausura com o nome do torneio, 'Final do Apertura'; 1981: 1º turno, triangular de desempate e final do ano), PY-012 (rebaixados pelas notas das páginas da RSSSF, explicacoes.REBAIXADOS: 55 marcas novas), PY-018 (artilheiros de 2011 em diante pela Wikipédia em espanhol, goleadores_es.py), PY-019 (números da paratops mantidos, divergências explicadas) e PY-031 (textos da ficha).
- **par-1:** Rebaixados sem fonte: 2008 (a página não traz a tabela de promedios) e os anos antes de 1981.
- **per-1:** 1912-1921 (Liga Peruana): pela D-06 (A), as edições ficam com a ordem e os participantes das páginas peru1912-1921 (sem jogos, salvo os poucos de 1912 que não entram).
- **per-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): tabela do ano inteiro como classificação (1970-1979, 1998, 2000, 2009, 2012, 2020 pós-TAS, 2021 com o TAS; soma em 2001, 2004, 2005), final de 2021, Jorge Chávez N°1 x do Callao, rebaixado só com 'Relegated', finais do Torneo de Verano, datas de 1990.
- **per-1:** Abertos fechados em 23/11: PE-010 (final nacional de 1990 como 'Final', em 3/2/1991; a do Regional II à parte), PE-012 (1988: liguilla final como 'Fase final' e o jogo do título como 'Final'), PE-014 (rebaixados pela Wikipédia em espanhol, rebaixados_es.py: 100 clubes em 48 edições), PE-015 (1996: Sáenz e Czornomaz com 20), PE-017 (placares: fica a RSSSF, explicado ano a ano; Cienciano 1-1 Universitario de 2004 contado), PE-022 (Deportivo Bancos em Pucallpa).
- **per-1:** Rebaixados de 1984 a 1991 (Regionais): só os que estão na classificação e saem do campeonato; a maior parte dos clubes regionais desses anos não está na classificação (jogos incompletos).
- **ecu-1:** ESPN sem lances de 2014 a 2020: gols com minuto e cartões desses anos só jogo a jogo (outra fonte).
- **ecu-1:** Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): classificação com a soma de todos os jogos e a ordem da última fase de liga (D-02 A), disputa de 3º/4º lugar, rebaixados pela es (EC-004, EC-005), fases de 1963, 1966, 1997 e 1999, jogos repetidos de 1984, 1986 e 1994, W.O. de 1965 e de 2025 (D-20 c), datas.
- **ecu-1:** Abertos fechados em 23/11: EC-013 (gol da ESPN sem lado não entra) e EC-014 (artilheiro de 1988 com 19 gols, pela página do ano; 1996 e 1999 confirmados pelo El Universo).
- **bol-1:** Pedido do agente 1 (22/11, para quando o Guilherme mandar revisar): a classificação final de 1960, 1976, 1990, 1993 e 1994 deve trazer todos os clubes com jogos (eliminados com a posição da fase em que caíram), como no bra-sp-2.
- **bol-1:** 22 edições sem jogos (1952, 1954-1959 com o 1957 Mixto, 1961, 1963-1965, 1967, 1969, 1970, 1972-1975, 1980, 1981, 1984): nenhuma fonte pública tem; o nacional de 1960-1964 não tem nem tabela (só campeão e vice). Fonte que resolveria: jornais da época ou um almanaque boliviano (ex.: historiadelfutbolboliviano.com, de Carlos Mesa).
- **bol-1:** Jogos incompletos em 1951, 1960, 1966, 1968, 1971, 1976, 1978, 1979, 1982, 1983, 1985-1994: só as fases finais (ou jogos sem a divisão em fases, em 1990-1991). A tabela de confrontos parcial de 1992 ('Partial results', com células vazias) não foi lida: precisaria de leitura por coluna.
- **bol-1:** Vice de 1961, 1963, 1964 e 1968: RSSSF e Wikipédia em inglês divergem; ficou o da RSSSF (decisão do agente, explicada no relatório). Conferir numa terceira fonte.
- **bol-1:** Nomes que dependem do ano, a conferir: 'Universitario' sozinho de 1971 a 1994 = Universitario de Potosí; 'Litoral' de 1992 (a tabela da RSSSF diz [Oruro]) = Litoral de La Paz.
- **ven-1:** No banco numa versão anterior às correções de 23-24/11 e à decisão C1; recarga pedida ao agente 1 em 24/11.
- **ven-1:** Decisão C1 do Guilherme (24/11/2026), depois de pesquisa: o Atlético Zulia (1996/97 e 1997/98, campeão de 1997/98) é o Unicol de Lagunillas renomeado (páginas da RSSSF de 1995/96 e 1996/97, Wikipédia em espanhol, ForoVinotinto); a nota da lista de campeões da RSSSF que o dava como Universidad de Los Andes não se sustenta.
- **ven-1:** Era amadora (1921-1956): só 1940, 1955 e 1956 têm todos os jogos; 7 anos sem página (1922, 1924, 1931, 1938, 1939, 1949, 1950) e 26 com jogos parciais ou só a classificação. Fonte que resolveria: jornais de Caracas da época (El Universal, La Esfera) ou o livro de Eliézer Pérez, autor das páginas da RSSSF.
- **ven-1:** 1993/94 e 1994/95: a Copa Venezuela (Apertura de 1993/94) e o Torneo Iniciación (1994/95) só têm tabelas; 8 jogos da liga de 1993/94 sem placar e 5 'drw' (empate sem placar) em 1994/95.
- **ven-1:** Jogos que nenhuma fonte tem: Lara x Zamora (1992/93), Caroní x Zulia (Clausura 2011), Mineros x Zamora e Carabobo x Aragua (Apertura 2011); a tabela final dá o resultado de cada um (explicado no relatório).
- **ven-1:** Vice de 1966 e 1975: RSSSF e Wikipédia em inglês divergem; ficou o da RSSSF.
- **ven-1:** Artilheiros de 1974 e depois de 2007/08 só pela Wikipédia em inglês (a lista da RSSSF não tem).
- **arg-2:** Coletada em 25/11 e 02/12/2026 (fase 3 do plano único, 1ª 2ª divisão pelo ranking FIFA). Ainda não está no banco.
- **arg-2:** Decisão a confirmar com o Guilherme: 1970 (a RSSSF dá o título ao Deportivo Morón, 1º da fase regular; a Wikipédia em inglês, ao Ferro Carril Oeste, que ganhou o grupo final e subiu). Ficou o da RSSSF.
- **arg-2:** 1906: a RSSSF dá o título aos reservas do Estudiantes (Buenos Aires); a Wikipédia, ao Estudiantes. Ficou o da RSSSF.
- **arg-2:** 28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, 1906-1916, Asociación de 1921-1926 e Amateurs de 1919) e 3 só com a tabela (Amateurs de 1920 a 1922). Pré-1927 com jogos só parciais (tabelas e finais). Fonte que resolveria: jornais da época.
- **arg-2:** Divergências que ficam: quase todas de 1 gol ou de um jogo que falta na página (explicadas edição a edição no relatório); sem 3ª fonte antes de 2008 (a ESPN de 2007 só tem os jogos agendados).

## Próximas competições

- 2ªs divisões, na ordem do guia geral, só quando o Guilherme pedir. Como fazer: `COMECE-AQUI.md`, seção 4.

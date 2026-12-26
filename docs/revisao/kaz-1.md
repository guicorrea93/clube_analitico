# Revisão: Campeonato Cazaque (`kaz-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo KAZ1. Achados com prefixo `KAZ1` (24: 6 altos, 10 médios, 5 baixos, 3
`nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"); a kaz-1 não está no banco local nem no
site (https://clubeanalitico.pages.dev/dados/kaz-1.js devolve a página inicial). Teste de carga numa cópia do banco: "35 edições, 7958
jogos, 41 clubes novos -> OK" (banco de teste apagado).

**Resumo.** Os 35 campeões, vices e 3º batem com a Wikipédia ru (1992-2025) e com o transfermarkt (2026). Os erros estão nos
rebaixados (quatro saídas da liga tratadas como queda e um rebaixado que falta, por um cadastro que junta dois times), em dois
desempates de posição e em números que uma fonte nova resolve: o transfermarkt (jogo a jogo, com data, desde 1992) fecha as matrizes
de 1996, 1999 e 2006 e tem as datas que faltam de 1994 a 2006; a matriz da Wikipédia ru resolve o Aktobe x Astana de 2011.

## Pacote (números da ficha)
- 35 edições, 7.958 jogos (4.955 com data, 5.342 com rodada), 20.140 gols (5.347 com autor), 41 clubes, 0 artilheiros: conferem com os
  CSVs do pacote.
- Varredura de tela adaptada ao pacote (`revisao/KAZ1/varredura_pacote.py`, saída `revisao/KAZ1/varredura.txt`): sem clube contra ele
  mesmo, jogo repetido, 2 jogos no mesmo dia, data fora da temporada, campeão fora do 1º, posição repetida ou pontos que não fecham com
  V/E/D. Avisos: "mesmo mando repetido" em 2017-2019 (três turnos, normal), "pontos fora de ordem" entre o 6º e o 7º das temporadas com
  grupos finais (normal) e em 2008 (Vostok excluído, último), "na classificação sem jogar" o Batyr (2000) e o Ertis (2020), de propósito.
- Autores dos gols: nenhum nome com lixo, nenhum jogo com mais autores que gols.
- Clubes contra o banco e os outros pacotes (`revisao/KAZ1/identidade.py`, saída `identidade.txt`): só o "Altai" colide, com o "Al-Tai"
  da Arábia Saudita (**KAZ1-015**). O Kairat tem a mesma chave na urs-1 (continuidade certa, com os nomes Kairat Alma-Ata / Kayrat).

## A. Edições e títulos
- 35 edições = os 35 títulos "as independent championship" da RSSSF (escopo A). Campeão, vice e 3º iguais aos da Wikipédia ru
  ("Призёры по годам", 34 de 34 de 1992 a 2025) e ao transfermarkt em 2026 (Ordabasy 68, Kairat 65, Astana 54) (**KAZ1-022**,
  `nao-e-erro`). Jogos de ouro de 1997, 2000 e 2008 na fase "Desempate": certos.

## B. Classificação e rebaixados
- Amostra: as 35 tabelas contra a Wikipédia ru (29 casadas, `revisao/KAZ1/ruwiki_tabelas.txt`) e contra o transfermarkt (30,
  `comparar_tm_tabelas.txt`; o TM ordena os empatados só pelo saldo e não tem as 2ªs fases), e a ordem contra a tabela da RSSSF guardada
  no pacote (`ordem_fontes.py`). As fases (D-74: 1992 e 1993 pelos grupos finais; 2002, 2010, 2011 e 2013-2016 com os pontos levados,
  inteiros ou pela metade) batem com a ru em posições e pontos.
- **KAZ1-001** (alta) 2021: Aktobe 6º e Shakhter 7º (RSSSF, ru e TM); o pacote os inverte. **KAZ1-002** (alta) 2004: Ordabasy 13º e
  Zhetysu 14º (RSSSF e ru).
- **KAZ1-003** (alta) 2022: o Taraz não caiu, desistiu de 2023 por motivo financeiro (ru; a RSSSF só marca Turan e Akzhayik).
  **KAZ1-004** (alta) 1992: o Kyzylzhar (Metallist, 19º) saiu por falta de dinheiro, fora da zona (RSSSF e ru).
- **KAZ1-005** (alta) 1999: o 16º e último, o Akmola de Stepnogorsk, caiu, mas o pacote o junta ao Okzhetpes de Kokshetau, que subiu da
  1ª liga no mesmo ano (pergunta KAZ1-D1). **KAZ1-006** (alta) 1996: Caspiy (4º), Zhetysu (9º) e Tobol (11º) "withdrew or were
  relegated" (RSSSF): saída da liga, não queda (pergunta KAZ1-D2).
- **KAZ1-008** (media) 2006 Ekibastuz e **KAZ1-010** (media) 2002 Kyzylzhar e Okzhetpes: números da soma dos jogos onde a regra da ficha
  manda os publicados (as três tabelas concordam). **KAZ1-011** (media) 2007: o -3 do Zhenis só existe na Wikipédia en (RSSSF, ru e TM:
  41). **KAZ1-012** (media) 2011: falta o -3 do Vostok (ru e RSSSF: 14). **KAZ1-016** (baixa) 2014: gols do W.O. Aktobe x Kairat.
- **KAZ1-020** (baixa) 1993: o Kokshetau (Okzhetpes) jogou 8 rodadas e desistiu, com os resultados anulados (ru); falta no fim da
  tabela, como o Batyr de 2000 e o Ertis de 2020.
- Conferido e certo (**KAZ1-023**, `nao-e-erro`): as escolhas da coleta pela RSSSF em 2012 (Akzhayik -3) e 2013 (punição no Irtysh, não
  no Ordabasy), confirmadas pela ru; as punições de 2009; o Vostok de 2009 "relegated" (RSSSF), embora a ru diga "excluído". Os outros
  rebaixados de 1993 a 2026 batem com as seções "Изменения" da ru (quem saiu e por quê), inclusive as 18 saídas do NAO_REBAIXADOS
  conferidas e o 2023 (Aksu 14º, rebaixado; Maktaaral sem licença).
- Onde a coleta pediu para olhar: 2011 (resolvido, **KAZ1-009**), 1999 e 2006 (resolvidos, **KAZ1-007**), 2022 (**KAZ1-003**), 1992-1993
  Kokshetau/Azhar (o Azhar de 1993 é o Zenit de 1992; o Kokshetau jogou 1993 e desistiu, **KAZ1-020**), 2012-2013 (certos).

## C. Jogos e datas
- Transfermarkt (fonte nova; `revisao/KAZ1/comparar_tm.py`, saída `comparar_tm.txt`): 6.683 jogos casados de 1994 a 2026, 15 placares
  diferentes, 88 mandos invertidos em 1994-1996 (o mesmo placar do outro lado; a matriz en e a da RSSSF concordam: fica o pacote);
  datas de 4.653 jogos nas duas fontes: 4.612 iguais, 18 com 1 dia, 23 diferentes (explicados abaixo).
- **KAZ1-007** (media) 11 placares da matriz de 1996, 1999 e 2006 que o TM corrige; com eles as tabelas publicadas fecham inteiras
  (`testa_tm.txt`). **KAZ1-009** (media) 2011 Aktobe 1-1 Astana (matriz ru), como as três tabelas.
- **KAZ1-013** (media) 2009: a regra "2 fontes contra 1" trocou os placares de dois pares entre as datas do ogol, quando o erro do ogol
  era o mando (o mesmo defeito do CRO1-005). **KAZ1-014** (media) 16 datas do ogol em jogos adiados ou antecipados (2007, 2009, 2016,
  2019, 2025), que a RSSSF e o TM dão iguais.
- **KAZ1-017** (baixa) o TM tem a data de cerca de 2.300 jogos sem data no pacote (1994 a 2006 e a 1ª fase de 1992-1993); onde as duas
  têm data de 2000 a 2006, 1.065 de 1.069 iguais. Fecha o "limite de fonte" das datas da ficha (seções 8 e 9).
- Amostra por década contra o TM: 1990s 1.391 jogos de 1994-1999, 2000s 2.370, 2010s 1.688, 2020s 1.234 (**KAZ1-024**, `nao-e-erro`).
- W.O. (`awd`, 77 com o 3-0 e o vencedor) e o jogo anulado (`n/p`, 2008) coerentes com as tabelas; pênaltis só no jogo de ouro de 2008.

## D. Artilheiros
- O pacote não tem artilheiros. **KAZ1-018** (baixa): a Wikipédia ru tem o artilheiro e os gols de cada ano (1992-2025) e as páginas en
  de temporada também: as duas fontes que a D-75 pede.

## E. Clubes
- Linhagens conferidas pelos nomes de cada fonte e pelos links da ru: Astana (Lokomotiv 2009-2010) à parte do Zhenis (FK Astana de
  1964, campeão de 2000, 2001 e 2006, como manda a ru: "не путать с ФК Астана, созданным в 2009"), CSKA Kairat com o CSKA de 1992 (a ru
  diz "5 сезонов спустя"), Kyzylzhar (Metallist, Access, Esil Bogatyr), Irtysh (Traktor, Ansat), Taraz (Fosfor), Tobol (Khimik):
  certos.
- **KAZ1-005** / KAZ1-D1: o cadastro Okzhetpes junta o time de Shortandy/Stepnogorsk (1997-1999). **KAZ1-021** (media) / KAZ1-D3: o
  Elimai de 2024-2026 é outro artigo na ru (clube de 2022). **KAZ1-015** (media): "Altai" x "Al-Tai" (D-35). **KAZ1-019** (baixa) nomes
  de época perdidos (Aktobe-Lento, Kaisar-Hurricane, Ekibastuzets-NK, Kairat-Almaty KTZh, Batyr 2000, Ertis 2020) e nomes de época
  iguais ao de outro clube (Astana, Khimik, Metallist).
- Escudos: não conferidos (o pacote não tem; virão do ogol, desde 2007).

## F. Painel
- Não se aplica (a kaz-1 não está no banco nem no site).

## Perguntas ao Guilherme
1. **KAZ1-D1** Avtomobilist (Shortandy, 1997), Khimik (1998) e Akmola (Stepnogorsk, 1999) num cadastro à parte do Okzhetpes, com o 1999
   rebaixado (rec.), ou como está?
2. **KAZ1-D2** 1996: Caspiy (4º), Zhetysu (9º) e Tobol (11º) sem "rebaixado", com "saiu da liga" (rec.), ou como está?
3. **KAZ1-D3** Elimai (2024-2026) à parte do Yelimay/Spartak Semey, como refundação (rec.), ou como está?

Detalhes, opções e provas: `decisoes_KAZ1.md` e `achados_KAZ1.csv` da rodada (scratchpad RC6), scripts em `revisao/KAZ1/`.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу (prêmios e artilheiros) e
  https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу_<ano> (tabela, matriz, "Изменения")
- transfermarkt: https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/KAS1/saison_id/<ano-1> e .../tabelle/...
- RSSSF (páginas da coleta, baixadas): https://www.rsssf.org/tablesk/kaz92.html a kaz2026.html
- Cache: `data/cache/revisao/KAZ1/`

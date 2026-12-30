# Campeonato Singapuriano (`sgp-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/sgp-1/pacote/`, do código `coleta/sgp-1/` e do relatório `docs/coleta/sgp-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 51, de 1975 a 2025/26; 20 sem jogos.
- **Jogos:** 4197 (4197 com placar); **gols:** 13707; **gols com autor:** 10737 (78%); **cartões:** 0.
- **Clubes:** 45; **artilheiros:** 18 edições com artilheiro (18 linhas, com empates).
- **Classificação final:** 45 edições; **tabelas publicadas guardadas para conferência:** 480 linhas.
- **No banco:** ainda não; **último commit do pacote:** eb0ca76e.
- **Observação da competição:** liga nacional desde 1975: National Football League Division One (1975-1987), FAS Premier League (1988-1995, semiprofissional), S.League (1996-2017, profissional) e Singapore Premier League (desde 2018); a liga da FAS de 1904 a 1974 não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 51. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975 a 2025/26, as 51 edições da contagem "since 1975" da lista de campeões da RSSSF): a National Football League Division One (1975 a 1987, amadora), a FAS Premier League (1988 a 1995, semiprofissional) e a S.League, hoje Singapore Premier League (1996 a 2025/26, profissional). Campeão: a lista da RSSSF (`singchamp.html`), menos 1995: o Geylang International (2º da tabela), e não a seleção de Singapura (as Singapore Lions, 1ª da tabela, que não podiam ser campeãs pelo regulamento), decisão do Guilherme de 23/12/2026. Vice: a tabela; nos anos sem a tabela, a Wikipédia (1975 a 1981). Títulos: Geylang International 12, Warriors 12, Tampines Rovers 8, Lion City Sailors 6, Albirex Niigata (S) 6, Tanjong Pagar United 2, DPMM 2, Farrer Park United 1, Perth Kangaroos 1, Étoile FC 1.

**Fontes:** RSSSF (`data/coleta/sgp-1/rsssf/`, pasta `tabless/`: uma página por temporada, de autores diferentes; os autores dos gols de 1996 e de 2002 a 2009, cheios de 2002 a 2005 e em 2008); ogol (competição "liga-singapura", jogos de 2008 em diante, `data/coleta/sgp-1/ogol/` e `data/cache/ogol-sgp-1/`); Wikipédia em inglês (os artigos da liga, das temporadas de 1996 em diante, com a tabela e, em parte, a matriz de resultados, e os dos clubes, em `data/coleta/sgp-1/wikipedia/`); fórum GIFFA (giffas.proboards.com, as tabelas que ele reconstrói com o Straits Times; transcritas em `data/coleta/sgp-1/giffa/tabelas.json`, só as que fecham entram); transfermarkt (páginas de rodada, `coleta/sgp-1/tm_rodadas.py`, `data/coleta/sgp-1/transfermarkt/`: os autores dos gols da temporada 2006 em diante, o público, a conferência dos placares e das datas de 2011).

**Clubes:** 45. Nome sem o patrocinador, o último da 1ª divisão. Identidade pela regra D-29 a, pelos artigos dos clubes e pela lista de campeões da RSSSF (motivos no `coleta/sgp-1/clubes_sgp.py`): Warriors = Singapore Armed Forces = SAFSA; Geylang International = Geylang United; Lion City Sailors = Home United = Police = Police SA (a lista de campeões da RSSSF conta o título de 1985 do Police SA à parte, mas a lista de datas de fundação dela e a Wikipédia ligam os dois; confirmado em 26/12/2026); Tanjong Pagar United = Tiong Bahru United = Tiong Bahru CSC; Balestier Khalsa = Balestier Central = Balestier United (a fusão de 2002/03 com o Clementi Khalsa ficou com a história do Balestier); Hougang United = Sengkang Punggol = Sengkang Marine = Marine Castle United (o Paya Lebar Punggol, que se fundiu a ele em 2006, é outro); Gombak United = Redhill Rangers; Jurong FC = Jurong Town; a seleção de 1995 (Singapore Lions) = Singapore FA, o time da federação na liga da Malásia; separados: Sembawang Rangers (fusão de 1996) ≠ Gibraltar Crescent. Os convidados de fora com o país deles: Albirex Niigata (S) JPN, Étoile FC FRA, Super Reds KOR, Sinchi, Liaoning Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN, DPMM BRU, Harimau Muda A e B MAS, Perth Kangaroos e Darwin Cubs AUS.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (o DPMM em 2009 e em 2020) ficam de fora. 2003: o empate decidido nos pênaltis (2 pontos ao vencedor, 1 ao perdedor), com os pênaltis no jogo e o ponto a mais em `ajuste_pontos`. Correções com prova em `coleta/sgp-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1996, o campeão e o vice pela final e os outros pela soma das duas séries; 2013 e 2014, as tabelas finais dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1980 e na FAS Premier League; 3 de 1981 a 1987 e desde 1996). Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, de uma fonte só (os nomes da RSSSF e do transfermarkt não se casam; de 2010 em diante, os do transfermarkt são os da Wikipédia onde ela os dá).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 29.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (22): 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 2003.
- **Edições com menos jogos que o esperado:** 1994 (18 de 90), 2003 (197 de 198).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 445 | 86% | 0% | 82% | 0% | 0% | 13% | 12% | 0.0 |
| 2000s | 10 | 1721 | 100% | 0% | 100% | 0% | 0% | 50% | 74% | 0.0 |
| 2010s | 10 | 1443 | 100% | 14% | 86% | 0% | 0% | 40% | 96% | 0.0 |
| 2020s | 6 | 588 | 100% | 0% | 100% | 0% | 0% | 6% | 99% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1975:  clubes
- 1976: 10 clubes
- 1977 a 1978:  clubes
- 1979: 10 clubes
- 1980 a 1981:  clubes
- 1982 a 1987: 10 clubes
- 1988: 8 clubes
- 1989: 7 clubes
- 1990:  clubes
- 1991 a 1993: 8 clubes
- 1994: 10 clubes
- 1995 a 1996: 8 clubes
- 1997: 9 clubes
- 1998: 11 clubes
- 1999 a 2003: 12 clubes
- 2004 a 2005: 10 clubes
- 2006: 11 clubes
- 2007 a 2008: 12 clubes
- 2009: 11 clubes
- 2010 a 2011: 12 clubes
- 2012: 13 clubes
- 2013 a 2014: 12 clubes
- 2015: 10 clubes
- 2016 a 2019: 9 clubes
- 2020 a 2022: 8 clubes
- 2023 a 2024/25: 9 clubes
- 2025/26: 8 clubes

**Pontos por vitória:**

- 1975: 
- 1976: 2
- 1977 a 1978: 
- 1979: 2
- 1980 a 1981: 
- 1982 a 1987: 3
- 1988 a 1989: 2
- 1990: 
- 1991 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1975 a 1987: National Football League Division One <ano>
- 1988 a 1995: FAS Premier League <ano>
- 1996 a 2017: S.League <ano>
- 2018 a 2025/26: Singapore Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1975: pontos corridos (sem a tabela: só o campeão)
- 1976: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1977 a 1978: pontos corridos (sem a tabela: só o campeão)
- 1979: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1980 a 1981: pontos corridos (sem a tabela: só o campeão)
- 1982 a 1986: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1987: turno único, 10 clubes (a tabela da primeira fase, sem os jogos), e mata-mata dos 8 primeiros
- 1988: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1989: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 1990: pontos corridos (sem a tabela: só o campeão)
- 1991 a 1993: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1994: pontos corridos, 10 clubes (jogos incompletos)
- 1995: pontos corridos, 9 clubes (a tabela dos 8 que terminaram, sem os jogos: o Darwin Cubs desistiu)
- 1996: duas séries em pontos corridos (8 clubes, ida e volta em cada uma; Tiger Beer Series e Pioneer Series) e final entre os vencedores das séries
- 1997: pontos corridos, 9 clubes
- 1998: pontos corridos, 11 clubes
- 1999 a 2002: pontos corridos, 12 clubes
- 2003: pontos corridos, 12 clubes (jogos incompletos)
- 2004 a 2005: pontos corridos, 10 clubes
- 2006: pontos corridos, 11 clubes
- 2007 a 2008: pontos corridos, 12 clubes
- 2009: pontos corridos, 11 clubes
- 2010 a 2011: pontos corridos, 12 clubes
- 2012: pontos corridos, 13 clubes
- 2013 a 2014: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos em turno único (título, 6 clubes; rebaixamento, 6) com os pontos da primeira
- 2015: pontos corridos, 10 clubes
- 2016 a 2019: pontos corridos, 9 clubes
- 2020 a 2022: pontos corridos, 8 clubes
- 2023 a 2024/25: pontos corridos, 9 clubes
- 2025/26: pontos corridos, 8 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1996: Primeira série (liga); Segunda série (liga); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2014: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 40 edições
- GIFFA: 5 edições

**Observações das edições:**

- 1975: a primeira temporada da National Football League (a FAS reorganizou os 118 clubes da liga em três divisões, "NB: in 1975 the Football League was revamped from 118 clubs to 30"); a RSSSF tem só a tabela depois da 3ª rodada e 7 jogos, e o campeão; o vice pela Wikipédia; vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 13/04/1976)
- 1976: a RSSSF não tem a página da temporada: o campeão pela lista da RSSSF e a tabela final pelo fórum GIFFA (giffas.proboards.com/post/96543, a fonte da Wikipédia; fecha: 75 vitórias e 75 derrotas, 431 gols pró e contra, 2 pontos por vitória), com o vice da Wikipédia (Farrer Park United) em 2º; sem os jogos; vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o GIFFA e o Straits Times de 15/03/1977)
- 1977: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 12/08/1977)
- 1978: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o New Nation de 06/09/1978 e o Straits Times de 02/01/1979)
- 1980: só o campeão e o vice: a página sing80 da RSSSF dá como campeão da Division 1 o Singapore Air-Transport Workers Union (vice SAFSA), que a lista da RSSSF põe em 1974, e a sing74 dá o Tampines Rovers (vice SAFSA), que a lista põe em 1980: as duas páginas parecem trocadas; ficam a lista e a Wikipédia (Straits Times de 18/08/1980, "Rovers are NFL champions again"); vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 18/08/1980, "Rovers are NFL champions again") e pela página sing74 da RSSSF (ver a observação da temporada)
- 1981: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); a NFL passou a dar 3 pontos por vitória (Wikipédia, Straits Times de 25/03/1981); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 05/11/1981, "Police's loss is F.Park's gain")
- 1984: a RSSSF dá entre colchetes, como de outra fonte ([Sim 85]), outros gols para o Farrer Park United (37-16), o Tiong Bahru (24-19) e o Jubilee SA (12-35); ficam os da tabela
- 1985: a RSSSF anota "total goal difference -5" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela, com os 28 pontos do SAFSA (ver CONSERTA_TEXTO)
- 1987: a liga foi em turno único e os 8 primeiros foram ao mata-mata, com a final Tiong Bahru 2-1 Tampines Rovers (Wikipédia, com o Straits Times de 26/03/1987); a RSSSF tem uma "Table in June" de 3 rodadas, que não é a da liga, e a lista da Wikipédia dá o Police SA de vice, contra o texto do próprio artigo: o vice é o Tampines Rovers, perdedor da final (decisão do Guilherme, D-286, 30/12/2026), em 2º na classificação. A classificação é a tabela da primeira fase (os 9 jogos de cada clube, Straits Times de 24/02/1987) pelo fórum GIFFA (giffas.proboards.com/post/96678; fecha: 33 vitórias e 33 derrotas, 123 gols pró e contra, 3 pontos por vitória), com o Tiong Bahru (o Tanjong Pagar United) em 1º e o Tampines Rovers em 2º (o vice); sem os jogos do mata-mata; vice: decisão do Guilherme (D-286, 30/12/2026): o perdedor da final do mata-mata que decidiu o título (Tiong Bahru 2-1 Tampines Rovers, Straits Times de 26/03/1987, pela Wikipédia en "Singapore Football League"); a lista da Wikipédia dá o Police SA, 2º da primeira fase
- 1988: a primeira FAS Premier League (semiprofissional, 8 clubes); a página da RSSSF (sing88) só tem a copa (Presidents Cup 1987/88): o campeão pela lista da RSSSF e a tabela final pelo fórum GIFFA (giffas.proboards.com/post/96545, "The final Premier League table", a fonte da Wikipédia en; fecha: 44 vitórias e 44 derrotas, 142 gols pró e contra, 2 pontos por vitória), com o vice Balestier Khalsa (Balestier United) e o Tampines Rovers rebaixado (decisão do Guilherme, D-286, 30/12/2026); sem os jogos; vice: decisão do Guilherme (D-286, 30/12/2026): o 2º da tabela final do fórum GIFFA (giffas.proboards.com/post/96545, "The final Premier League table"; Balestier United, o Balestier Khalsa), a mesma da lista da Wikipédia en, que cita o GIFFA
- 1990: a RSSSF não tem a página da temporada: o campeão pela lista da RSSSF e o vice (Jurong FC) pela tabela do fórum GIFFA (decisão do Guilherme, D-286, 30/12/2026); a tabela do GIFFA não entra (não fecha: o SAFSA com 3-5-7 em 14 jogos); vice: decisão do Guilherme (D-286, 30/12/2026): o 2º da tabela do Straits Times de 31/03/1990 no fórum GIFFA (giffas.proboards.com/post/96569; Jurong Town, 22 pontos, atrás do Geylang International no saldo de gols), como a lista da Wikipédia en e o artigo do Jurong FC na en ("finished second in the Premier League with goal difference to Geylang United"); a tabela não entra (o SAFSA com 3-5-7 em 14 jogos: não fecha)
- 1992: a soma dos saldos da tabela da RSSSF dá -10: o Gibraltar Crescent e o Police SA têm os mesmos gols (21-45), e o Tyrwhitt Soccerites e o Redhill Rangers também (15-33), o que sugere linhas copiadas; sem outra fonte, ficam os números da tabela
- 1993: a RSSSF dá só os dois primeiros ("Top Final Table"); a tabela final é a do Straits Times de 27/12/1993 pelo fórum GIFFA (giffas.proboards.com/post/96608; fecha: 49 vitórias e 49 derrotas, 204 gols pró e contra, 2 pontos por vitória), com os mesmos dois primeiros; sem os jogos; vice: a RSSSF dá só os dois primeiros ("Top Final Table": Geylang International, Tiong Bahru), como a tabela do Straits Times de 27/12/1993 no fórum GIFFA
- 1994: a RSSSF tem a tabela e só os 18 jogos do Perth Kangaroos ("Results Perth Kangaroos"); o Perth Kangaroos e o Darwin Cubs eram convidados da Austrália; a RSSSF anota "total goal difference +6" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela
- 1995: 9 participantes; a RSSSF dá só os três primeiros (Singapore Lions, Geylang International, Tiong Bahru) e a lista dos outros (Police, SAFSA, Tampines Rovers, Balestier United, Gibraltar Crescent e Darwin Cubs, que desistiu perto do fim); a seleção de Singapura jogou como Singapore Lions, fora da disputa do título ("not entitled to the league's prize"), e terminou em 1º; o campeão foi o Geylang International, 2º colocado (Wikipédia, "FAS Premier League"); a lista da RSSSF dá o título às Singapore Lions. A tabela é a do Straits Times de 30/09/1995 pelo fórum GIFFA (giffas.proboards.com/post/96633): os 8 que terminaram com os 14 jogos (fecha: 43 vitórias e 43 derrotas, 187 gols pró e contra, 3 pontos por vitória; o post diz "três jogos por fazer", mas todos têm os 14 e o Straits Times do dia seguinte dá a liga como encerrada), na mesma ordem da RSSSF; o Darwin Cubs, que desistiu em agosto, fora da tabela; sem os jogos; campeão: decisão do Guilherme (23/12/2026): a lista da RSSSF dá o título às Singapore Lions (a seleção de Singapura, 1ª da tabela), mas a seleção não podia ser campeã pelo regulamento ("not entitled to the league's prize if they won the league") e o título ficou com o Geylang International, 2º colocado (Wikipédia, "FAS Premier League", com o Straits Times de 11/03 e 02/10/1995); vice: a seleção de Singapura ("Singapore Lions"), 1ª da tabela da RSSSF e fora da disputa do título: fica em 2º, atrás do campeão; o 2º com direito ao título foi o Tiong Bahru (o Tanjong Pagar United), 3º da tabela
- 1996: a primeira S.League, profissional; classificação: o campeão e o vice pela final; do 3º em diante, a soma das duas séries (a RSSSF e a Wikipédia não dão uma tabela geral); os números são os das duas séries, sem a final
- 2001: a tabela da Wikipédia dá ao Woodlands Wellington 27 jogos (3-5-19, 40-64); a da RSSSF, 33 (5-9-19, 40-64), que fecha com os jogos
- 2003: empate decidido nos pênaltis (só em 2003): 2 pontos ao vencedor e 1 ao perdedor (RSSSF: "draws won on penalties yield 2 points"); o ponto a mais de cada disputa ganha fica em ajuste_pontos; o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado ("p-p", 13/08) e a RSSSF não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar; em 26/12/2026 sem fonte: o transfermarkt só tem a 1ª rodada de 2003, a Wikipédia não tem a matriz e o NewspaperSG barra a leitura automática); autores dos gols de 0 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2002; 0 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2004: autores dos gols de 0 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2003; 135 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2005: os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos), como a da Wikipédia; o transfermarkt (26/12/2026) dá 3-3: fica 3-3 (explicacoes.PLACAR_CORRIGE), e os jogos fecham a tabela; Lion City Sailors x Balestier Khalsa (2005-05-31): 3-3; a lista da RSSSF dá 3-2 (com 5 autores: Peres De Oliveira, Indra Sahdan Daud e Egmar Goncalves - Azhar Jamil e Kengne Ludovick); o transfermarkt (rodada 12, 31/05/2005) dá 3-3, e a tabela da RSSSF e a da Wikipédia contam o 3-3 (pendência de fonte de 26/12/2026): fica 3-3, sem os autores (falta um gol do Balestier); Sinchi: -3 pontos (RSSSF: "3 points deducted for gross misconduct"); autores dos gols de 0 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2004; 135 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2006: autores dos gols de 51 jogos e público de 52 pelo transfermarkt (páginas de rodada, saison_id 2005; 165 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2007: Woodlands Wellington: -6 pontos (RSSSF: "6 points deducted for abandoning match on Sep 5" (o Woodlands Wellington x Tampines Rovers, dado 0-2)); autores dos gols de 1 jogos e público de 1 pelo transfermarkt (páginas de rodada, saison_id 2006; 198 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2008: o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 0 jogos e público de 1 pelo transfermarkt (páginas de rodada, saison_id 2007; 198 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2009: o DPMM foi excluído depois que a FIFA suspendeu o Brunei (30/09/2009) e os jogos dele foram anulados (RSSSF: "excluded; all matches annulled"; campanha até a exclusão: 28 jogos, 14-8-6, 43-35, 50 pontos): fica fora da tabela; o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 114 jogos e público de 123 pelo transfermarkt (páginas de rodada, saison_id 2008; 165 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2010: o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Young Lions: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)); Beijing Guoan Talent: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)); autores dos gols de 180 jogos e público de 196 pelo transfermarkt (páginas de rodada, saison_id 2009; 198 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2011: a RSSSF só tem a tabela: os 198 jogos são do ogol e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da Wikipédia tem só dois dos três turnos; as datas do ogol (que às vezes grava o dia seguinte nos jogos da noite) conferidas com o transfermarkt em 26/12/2026: as 198 iguais; jogos pelo ogol (a RSSSF só tem a tabela), conferidos com a tabela da RSSSF; Étoile FC: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Hougang United)); Hougang United: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Étoile FC)); datas conferidas com o transfermarkt (pendência de fonte de 26/12/2026): 198 dos 198 jogos com a mesma data nas duas fontes; autores dos gols de 192 jogos e público de 198 pelo transfermarkt (páginas de rodada, saison_id 2010; 198 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2012: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 142 jogos e público de 93 pelo transfermarkt (páginas de rodada, saison_id 2011; 156 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2013: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; autores dos gols de 118 jogos e público de 8 pelo transfermarkt (páginas de rodada, saison_id 2012; 132 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2014: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; Tanjong Pagar United x Hougang United: data 2014-02-27 (transfermarkt (id 2437872) e ogol (jogo 3345337); a RSSSF dá 2014-02-26); autores dos gols de 128 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2013; 132 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 126 jogos e público de 2 pelo transfermarkt (páginas de rodada, saison_id 2014; 135 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2016: a tabela da Wikipédia dá ao Hougang United 35 gols pró; a da RSSSF, 33, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 104 jogos e público de 2 pelo transfermarkt (páginas de rodada, saison_id 2015; 108 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2017: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 103 jogos e público de 75 pelo transfermarkt (páginas de rodada, saison_id 2016; 108 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2018: o ogol dá Warriors 0-3 DPMM (15/09) e Balestier Khalsa 2-2 DPMM (29/09); a RSSSF, 1-2 e 0-0, que fecham a tabela dela e a da Wikipédia: fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 105 jogos e público de 2 pelo transfermarkt (páginas de rodada, saison_id 2017; 108 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Geylang International x Tampines Rovers: data 2019-08-14 (transfermarkt (id 3236083) e ogol (jogo 6485430); a página da RSSSF repete o cabeçalho "[Aug 13]"; a RSSSF dá 2019-08-13); Lion City Sailors x Balestier Khalsa: data 2019-08-14 (transfermarkt (id 3236082) e ogol (jogo 6485431); a página da RSSSF repete o cabeçalho "[Aug 13]"; a RSSSF dá 2019-08-13); autores dos gols de 103 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2018; 108 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2020: turno e returno com 8 clubes (a pandemia de covid-19); o DPMM desistiu em 26/10/2020 e o único jogo dele foi anulado (RSSSF: "withdrew on Oct 26; result annulled"): fica fora da tabela; a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31); o transfermarkt dá outro placar em 3 jogos da 11ª rodada (17/11/2020): Albirex Niigata (S) 0-2 Balestier Khalsa, Hougang United 3-0 Lion City Sailors e Young Lions 1-0 Tampines Rovers; ficam os da RSSSF (2-0, 1-3 e 1-3), iguais aos do ogol e da matriz da Wikipédia, e esses jogos ficam sem os autores do transfermarkt; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 51 jogos e público de 5 pelo transfermarkt (páginas de rodada, saison_id 2019; 53 placares iguais, 3 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2021: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 82 jogos e público de 14 pelo transfermarkt (páginas de rodada, saison_id 2020; 84 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Geylang International x Balestier Khalsa: data 2022-08-21 (transfermarkt (id 3739402) e ogol (jogo 8524748); a página da RSSSF repete o cabeçalho "[Aug 20]"; a RSSSF dá 2022-08-20); autores dos gols de 110 jogos e público de 10 pelo transfermarkt (páginas de rodada, saison_id 2021; 112 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2023: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Geylang International x Balestier Khalsa: data 2023-08-12 (transfermarkt (id 4016190) e ogol (jogo 9234996); a RSSSF dá 2023-08-11); autores dos gols de 108 jogos e público de 3 pelo transfermarkt (páginas de rodada, saison_id 2022; 108 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2024/25: temporada de transição para o calendário de agosto a maio (10/05/2024 a 25/05/2025), em quatro turnos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 140 jogos e público de 1 pelo transfermarkt (páginas de rodada, saison_id 2024; 144 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)
- 2025/26: o ogol repete o Albirex Niigata (S) 3-0 Young Lions de 16/05 e não tem o Albirex Niigata (S) 1-0 Young Lions de 04/05 (a RSSSF tem os dois, e a tabela dela e a da Wikipédia fecham com eles); o Hougang United 2-0 Young Lions de 30/01 foi dado 0-3 por escalação irregular (Gloire Amanda; a RSSSF, "awarded 0-3", e a Wikipédia); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 81 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2025; 84 placares iguais, 0 diferentes; pendência de fonte de 26/12/2026: só nos jogos com os gols somando o placar)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Geylang International: 12
- Warriors: 12
- Tampines Rovers: 8
- Lion City Sailors: 6
- Albirex Niigata (S): 6
- Tanjong Pagar United: 2
- DPMM: 2
- Farrer Park United: 1
- Perth Kangaroos: 1
- Étoile FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1975 | Geylang International | Warriors |
| 1976 | Geylang International | Farrer Park United |
| 1977 | Geylang International | Toa Payoh United |
| 1978 | Warriors | Tampines Rovers |
| 1979 | Tampines Rovers | Geylang International |
| 1980 | Tampines Rovers | Warriors |
| 1981 | Warriors | Farrer Park United |
| 1982 | Farrer Park United | Lion City Sailors |
| 1983 | Tanjong Pagar United | Toa Payoh United |
| 1984 | Tampines Rovers | Farrer Park United |
| 1985 | Lion City Sailors | Farrer Park United |
| 1986 | Warriors | Tanjong Pagar United |
| 1987 | Tanjong Pagar United | Tampines Rovers |
| 1988 | Geylang International | Balestier Khalsa |
| 1989 | Geylang International | Jurong FC |
| 1990 | Geylang International | Jurong FC |
| 1991 | Geylang International | Tanjong Pagar United |
| 1992 | Geylang International | Tanjong Pagar United |
| 1993 | Geylang International | Tanjong Pagar United |
| 1994 | Perth Kangaroos | Darwin Cubs |
| 1995 | Geylang International | Singapore FA |
| 1996 | Geylang International | Warriors |
| 1997 | Warriors | Tanjong Pagar United |
| 1998 | Warriors | Tanjong Pagar United |
| 1999 | Lion City Sailors | Warriors |
| 2000 | Warriors | Tanjong Pagar United |
| 2001 | Geylang International | Warriors |
| 2002 | Warriors | Lion City Sailors |
| 2003 | Lion City Sailors | Geylang International |
| 2004 | Tampines Rovers | Lion City Sailors |
| 2005 | Tampines Rovers | Warriors |
| 2006 | Warriors | Tampines Rovers |
| 2007 | Warriors | Lion City Sailors |
| 2008 | Warriors | Super Reds |
| 2009 | Warriors | Tampines Rovers |
| 2010 | Étoile FC | Tampines Rovers |
| 2011 | Tampines Rovers | Lion City Sailors |
| 2012 | Tampines Rovers | DPMM |
| 2013 | Tampines Rovers | Lion City Sailors |
| 2014 | Warriors | DPMM |
| 2015 | DPMM | Tampines Rovers |
| 2016 | Albirex Niigata (S) | Tampines Rovers |
| 2017 | Albirex Niigata (S) | Tampines Rovers |
| 2018 | Albirex Niigata (S) | Lion City Sailors |
| 2019 | DPMM | Tampines Rovers |
| 2020 | Albirex Niigata (S) | Tampines Rovers |
| 2021 | Lion City Sailors | Albirex Niigata (S) |
| 2022 | Albirex Niigata (S) | Lion City Sailors |
| 2023 | Albirex Niigata (S) | Lion City Sailors |
| 2024/25 | Lion City Sailors | Tampines Rovers |
| 2025/26 | Lion City Sailors | Tampines Rovers |

**Rebaixados marcados na classificação:** 16 em 9 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jurong FC (2), Cairnhill (2), Jubilee SA (2), Jalan Besar (1), Ponggol (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2003: Lion City Sailors +2
- 2003: Geylang International +3
- 2003: Warriors +2
- 2003: Tampines Rovers +3
- 2003: Woodlands Wellington +4
- 2003: Jurong FC +7
- 2003: Sinchi +6
- 2003: Hougang United +8
- 2003: Sembawang Rangers +5
- 2003: Tanjong Pagar United +2
- 2003: Balestier Khalsa +2
- 2003: Young Lions +1
- 2005: Sinchi -3
- 2007: Woodlands Wellington -6
- 2010: Young Lions -5
- 2010: Beijing Guoan Talent -5
- 2011: Étoile FC -5
- 2011: Hougang United -5

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sgp-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **1985 · 1:** «3.Singapore Armed Forces SA 18   9  1  8  25-25  38» → «3.Singapore Armed Forces SA 18   9  1  8  25-25  28»: o SAFSA com 38 pontos em 9 vitórias e 1 empate (3 pontos por vitória desde 1981): são 28 (9 x 3 + 1), o que também o deixa entre o 2º (38) e o 4º (27), como está na tabela
- **1994 · 1:** «{Jun ?]» → «[date ?]»: a data do Jurong Town 0-3 Perth Kangaroos ("{Jun ?]", com chave) não era lida e o jogo ficava com a data do anterior (11/06), com o Perth em dois jogos no dia: fica sem a data (junho de 1994)
- **2001 · 1:** «Clementi Khalsa        0-0 Tampines Rovers         
[May 25]» → «Clementi Khalsa        0-0 Tampines Rovers         
[date ?]»: a 22ª rodada (de 08 a 10/08) traz o Gombak United 0-3 Home United e o Geylang United 2-1 Jurong em "[May 25]", o dia dos jogos dos quatro na 11ª rodada (Home United 2-0 Gombak United e Jurong 3-2 Geylang United): a data está errada e os dois ficam sem a data (agosto de 2001)
- **2005 · 1:** «[May 19}» → «[May 19]»: a data do Tampines Rovers 1-0 Young Lions e do Home United 0-1 SAFFC (11ª rodada, "[May 19}", com chave) não era lida e os dois ficavam com a data do jogo anterior (18/05); o transfermarkt também dá 19/05 (ids 1150666 e 1150667; SGP1-006, 30/12/2026)
- **2004 · 1:** «Masrezwan Masturi 87
[Aug 25]» → «Masrezwan Masturi 87]
[Aug 25]»: o colchete dos autores do Tanjong Pagar United 3-3 Woodlands Wellington (24/08) não fecha e engolia a data da linha de baixo
- **2010 · 1:** «Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88';
[Sep 8]                                            result stood; both clubs 
Tampines Rovers        1-2 Etoile                  5 points deducted]» → «Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88'; result stood; both clubs 5 points deducted]
[Sep 8]
Tampines Rovers        1-2 Etoile»: a nota do Young Lions 1-1 Beijing Guoan (abandonado aos 88 minutos, "result stood", 5 pontos a menos aos dois) vem partida em três linhas, ao lado da data e do jogo seguintes: o jogo ficava de fora como abandonado

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 16)

- **2020:** a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31)
- **2005:** os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos), como a da Wikipédia; o transfermarkt (26/12/2026) dá 3-3: fica 3-3 (explicacoes.PLACAR_CORRIGE), e os jogos fecham a tabela
- **2003:** o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado ("p-p", 13/08) e a RSSSF não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar; em 26/12/2026 sem fonte: o transfermarkt só tem a 1ª rodada de 2003, a Wikipédia não tem a matriz e o NewspaperSG barra a leitura automática)
- **2008:** o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia
- **2009:** o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF
- **2010:** o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia
- **2011:** a RSSSF só tem a tabela: os 198 jogos são do ogol e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da Wikipédia tem só dois dos três turnos; as datas do ogol (que às vezes grava o dia seguinte nos jogos da noite) conferidas com o transfermarkt em 26/12/2026: as 198 iguais
- **2020/transfermarkt:** o transfermarkt dá outro placar em 3 jogos da 11ª rodada (17/11/2020): Albirex Niigata (S) 0-2 Balestier Khalsa, Hougang United 3-0 Lion City Sailors e Young Lions 1-0 Tampines Rovers; ficam os da RSSSF (2-0, 1-3 e 1-3), iguais aos do ogol e da matriz da Wikipédia, e esses jogos ficam sem os autores do transfermarkt
- **2018:** o ogol dá Warriors 0-3 DPMM (15/09) e Balestier Khalsa 2-2 DPMM (29/09); a RSSSF, 1-2 e 0-0, que fecham a tabela dela e a da Wikipédia: fica a RSSSF
- **2025/26:** o ogol repete o Albirex Niigata (S) 3-0 Young Lions de 16/05 e não tem o Albirex Niigata (S) 1-0 Young Lions de 04/05 (a RSSSF tem os dois, e a tabela dela e a da Wikipédia fecham com eles); o Hougang United 2-0 Young Lions de 30/01 foi dado 0-3 por escalação irregular (Gloire Amanda; a RSSSF, "awarded 0-3", e a Wikipédia)
- **2001:** a tabela da Wikipédia dá ao Woodlands Wellington 27 jogos (3-5-19, 40-64); a da RSSSF, 33 (5-9-19, 40-64), que fecha com os jogos
- **2016:** a tabela da Wikipédia dá ao Hougang United 35 gols pró; a da RSSSF, 33, que fecha com os jogos
- **1984:** a RSSSF dá entre colchetes, como de outra fonte ([Sim 85]), outros gols para o Farrer Park United (37-16), o Tiong Bahru (24-19) e o Jubilee SA (12-35); ficam os da tabela
- **1985:** a RSSSF anota "total goal difference -5" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela, com os 28 pontos do SAFSA (ver CONSERTA_TEXTO)
- **1992:** a soma dos saldos da tabela da RSSSF dá -10: o Gibraltar Crescent e o Police SA têm os mesmos gols (21-45), e o Tyrwhitt Soccerites e o Redhill Rangers também (15-33), o que sugere linhas copiadas; sem outra fonte, ficam os números da tabela
- **1994:** a RSSSF anota "total goal difference +6" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 1)

- **2020 · Tanjong Pagar United · Geylang International:** [gm = 0, gv = 3, campo = (0, 1), data = 2020-11-04] a RSSSF dá o placar de campo (0-1) sem marcar o jogo dado; a matriz da Wikipédia dá 0-3, com a nota da liga "Tanjong Pagar United sanctioned for infringement of substitution regulations" (spl.sg/tanjong-pagar-sanctioned-geylang-3-0-awarded), e a tabela da Wikipédia conta o 0-3 (Geylang 18-22, Tanjong Pagar 14-33); a da RSSSF, o 0-1 (16-22 e 14-31)

### Identidade dos clubes

Regras em `coleta/sgp-1/clubes_sgp.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Singapura: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador ("BG Tampines Rovers" -> Tampines Rovers), o último que ele usou
na 1ª divisão. Os clubes do Brunei e da Malásia que já estão no banco ficam com o nome de lá (DPMM, Harimau Muda A,
Singapore FA). O Albirex Niigata (S) fica com esse nome, o de todas as temporadas do escopo, embora o clube tenha virado
"FC Jurong" (Albirex Jurong) a partir de 2026/27, fora do escopo (como o Bình Dương no vie-1); o Jurong FC (1975-2003)
é outro clube.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/sgp-1/wikipedia/clubes/, consulta de 23/12/2026), pela lista
de campeões da RSSSF (rsssf/singchamp.html) e pelas notas das páginas da RSSSF:
- troca de nome, o mesmo clube:
  - Warriors = Singapore Armed Forces (FC) (1996-2012) = SAFSA, a Singapore Armed Forces Sports Association (1975-1995):
    o artigo ("founded 1975 as SAFSA"; os títulos de 1978, 1981 e 1986 contados como dele) e a RSSSF ("Warriors
    (includes Singapore Armed Forces)", 14 títulos); trocou de nome em 20/01/2013; saiu da liga depois de 2019;
  - Geylang International = Geylang Internationals (1975) = Geylang United (1996-2012), que voltou ao nome antigo em
    2013 (o artigo; a RSSSF: "Geylang United (includes Geylang International)");
  - Lion City Sailors = Home United (1997-2019) = Police (1996) = Police SA, a Police Sports Association (1982-1995):
    o artigo ("Founded in 1945 as the Police Sports Association, the side was renamed Police FC ahead of the inaugural
    1996 S.League"; o título de 1985 contado como dele); a RSSSF diz "Police were renamed Home United for 1997" e o
    clube foi comprado pela Sea em 14/02/2020 e trocou o nome (parte 3 da regra: o mesmo clube). A dúvida: a lista
    da RSSSF conta o título de 1985 à parte ("Police SA") e o artigo da NFL diz que a Police SA amadora "remained after
    the professional club, Home United, was formed" (há uma Police SA na SFL de hoje). Confirmado em 26/12/2026 (ver
    abaixo);
  - Tanjong Pagar United = Tiong Bahru United (1996-1997) = Tiong Bahru CSC (1982-1995): o artigo ("founded 1974 as
    Tiong Bahru Constituency Sports Club", os títulos de 1983 e 1987 contados como dele) e a RSSSF ("Tiong Bahru United
    changed name to Tanjong Pagar United", "[aka Tiong Bahru]");
  - Balestier Khalsa = Balestier Central (1996-2002) = Balestier United (1989-1995): o artigo ("1975 as Balestier United
    Recreation Club, 1996 as Balestier Central, 2002 as Balestier Khalsa"); a fusão de 2002/03 com o Clementi Khalsa
    ficou com a história do Balestier (parte 4 da regra): o Clementi Khalsa (1999-2002) é outro clube;
  - Hougang United = Sengkang Punggol (2006-2010) = Sengkang Marine (2002-2003) = Marine Castle United (1999-2001;
    "Marine Club" na RSSSF de 1998): o artigo ("founded 1988 as Marine Castle United"; "Sengkang Marine merged with
    Paya Lebar-Punggol to form Sengkang Punggol", e o clube conta a história do Marine Castle): o Paya Lebar Punggol
    (2005) é outro clube;
  - Gombak United = Redhill Rangers (1992): o artigo ("founded 1960 as Redhill Rangers FC, 1998 as Gombak United");
  - Jurong FC = Jurong Town (1989-1994): o artigo ("founded as Jurong Town in 1975, renamed Jurong FC in 1997");
  - Woodlands Wellington = Wellington (o artigo; só da 1ª divisão desde 1996);
  - Super Reds = Korean Super Reds (a RSSSF: "renamed Super Reds FC on Aug 14, 2007"); Sinchi = Sinchi TV (2004);
    Young Lions = Young Lions U-23 (2003); Kaki Bukit SC = Kaki Bukit; Cairnhill = Cairnhill FC; Toa Payoh United =
    Toa Payoh (1985); Tyrwhitt Soccerites = Tyrwhitt (o atual Singapore Xin Hua Sports Club);
  - a seleção de Singapura de 1995 ("Singapore Lions", "i.e. Singapore national team") é o Singapore FA da coleta da
    Malásia (o mesmo time representativo da federação; o artigo "Singapore Lions" redireciona para o "Singapore FA");
- confirmação de 26/12/2026 (pendência de fonte; a pesquisa de 24/12 está em data/cache/ident-sgp-1/), sem mudança:
  a lista de datas de fundação da RSSSF (rsssf.org/tabless/singfound.html, Hans Schöggl, 19/03/2025; cópia em
  data/cache/ident-sgp-1/rsssf_singfound.html) põe os três na linha dos clubes atuais: "1945 Lion City Sailors (Bishan)
  [founded as Police FC; called Home United 1996-2020]" (1945 é o ano da Police Sports Association), "1975 Tanjong
  Pagar United FC [founded as Tiong Bahru Constituency SC]" e "1898 Balestier Khalsa FC [founded as Fathul Karib, 1975
  ---> Balestier United RC, 1996 ---> Balestier Central FC, 2002 merged with Clementi Khalsa FC]". A tabela de títulos
  da lista da Wikipédia ("List of Singapore's football leagues winners") conta igual: "Police SA / Home United / Lion
  City Sailors FC" com o título de 1985, "Tiong Bahru CSC / Tiong Bahru United / Tanjong Pagar United" com 1983 e 1987
  e "Fathul Karib / Balestier United (Balestier Khalsa)". Os clubes amadores que ficaram com os nomes antigos depois de
  1996 (Police SA, Tiong Bahru, Balestier United, nas notas da Wikipédia) são outros clubes, das divisões de baixo;
- separados: Sembawang Rangers (1996, "formed as merger between two NFL sides, Gibraltar Crescent and Sembawang Sports
  Club", fundado em 1996) ≠ Gibraltar Crescent (1991-1995) ≠ Sembawang SC (1982); Farrer Park United ≠ Farrer Park
  Dynamos; Changi CSC ≠ Changi United.
- das tabelas do fórum GIFFA (26/12/2026; extras.giffa_tabela): "Changi Constituency" = Changi CSC (CSC = Constituency
  Sports Club); "Ponggol Constituency" (1976) = Ponggol; Queenstown United, Jalan Besar e Pioneer Arsenal, clubes
  novos (só nas tabelas de 1976 e 1987).

País: o do clube; os convidados de fora entram com o país deles, como a RSSSF e os artigos os tratam ("Etoile FC
('France')", "a South Korean professional football club based in Yishun, Singapore", "a professional association
football club from China based in Taman Jurong", "satellite team of Japanese club Albirex Niigata"): Albirex Niigata
(S) JPN; Étoile FC FRA; Super Reds KOR; Sinchi, Liaoning Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN;
DPMM BRU; Harimau Muda A e B (as seleções de base da Malásia, com estádio na Malásia) MAS; Perth Kangaroos e Darwin
Cubs AUS. O Sporting Afrique (2006, jogadores de quatro países africanos) fica com SGP.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga da FAS de 1904 a 1974 (a singhist.html; os clubes eram regimentos britânicos e associações sem ligação com os de hoje), as copas (President Cup, FA Cup, Singapore Cup, League Cup, Pools Cup, Charity/Community Shield), as divisões de baixo (NFL/SFL, Prime League, Island Wide League) e a 2026/27 (em andamento).
- **Edições sem jogos:** 20 (1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1995).
- **Edições sem jogos** (20): 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1995.
- **Décadas com menos da metade dos gols com autor:** 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 1975, 1977, 1978, 1980, 1981, 1988 e 1990 seguem só com o campeão (e o vice, quando há). Há tabelas do GIFFA para esses anos (em data/coleta/sgp-1/giffa/tabelas.json), mas não fecham. 1975: GP 419 x GC 425. 1977: 23 empates, V 79 x D 78, um clube com os pontos errados. 1978: GP 351 x GC 345. 1980: GP 334 x GC 330. 1981: a tabela não é a final. 1990: o SAFSA com 15 jogos em 14, V 46 x D 47. 1988 fecha, mas traz um vice novo (espera o Guilherme). O Straits Times no NewspaperSG resolveria; ele barra a leitura automática.
- 2003: o Singapore Armed Forces x Tampines Rovers adiado ("p-p", 13/08) não tem placar na RSSSF (pela tabela, 1-3). O transfermarkt só tem a 1ª rodada de 2003 e a Wikipédia não tem a matriz. O Straits Times de agosto a outubro de 2003 (NewspaperSG, que barra a leitura automática) resolveria.
- Faltam autores em: 2007 (271 de 619; o transfermarkt da saison 2006 não tem o 'Course of play'); 2013 e 2014 na 2ª fase (o transfermarkt só tem a fase regular); 1996 a 2001 (o transfermarkt não tem; a RSSSF só tem parte de 1999); 2003 e 2004, onde faltam 12 gols cada. Sem cartões: o transfermarkt só mostra os vermelhos. Os boletins da spl.sg (Web Archive) dariam os cartões e o resto.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sgp-1.md`):

- SGP1-001 (alta) B rebaixados — 1991: RSSSF sing91: "7.Gilbraltar Crescent ... Relegation Playoff / 8.Jurong Town ... Relegation Playoff", depois "Promotion/Relegation Playoff: ... Promoted: Redhill Rangers / Relegated: Jurong Town" | SUGESTÃO: Jurong FC reb
- SGP1-002 (alta) B rebaixados — 1999: RSSSF sing99: "12.Marine Castle United ... Relegated" e logo abaixo "Marine Castle United's relegation apparently annulled."; o clube está na 1ª divisão de 2000 (os mesmos 12 clubes; a S.League não teve rebaixamento) | S
- SGP1-003 (media) B rebaixados — 1976; 1979; 1985; 1992; 1994: As tabelas da RSSSF desses anos não marcam (só 1982-1984 e 1986). Pistas: 1985 a Wikipédia en ("Singapore Football League", Division 2) dá Changi Constituency e Ayer Rajah Wanderers em 1º e 2º da 2ª divisão de 1985, os d
- SGP1-004 (alta) A vices — 1987: Wikipédia en ("Singapore Football League", com o Straits Times de 03/01/1987 e 26/03/1987, "Tiong Bahru rule in rugged final"): os 8 primeiros foram a um mata-mata "to determine the champions", e o Tiong Bahru ganhou a f
- SGP1-005 (alta) A vices — 1988; 1990: GIFFA post 96545 ("The final Premier League table", 1988): Balestier United 2º, fecha (V 44 = D 44, GP 142 = GC 142); post 96569 (1990, "as published in the Straits Times on 31/03/1990"): Jurong Town 2º com 22 pontos, 5 
- SGP1-006 (media) C datas — 2005; 2014; 2019; 2022; 2023: transfermarkt (rodadas guardadas pela coleta; ids 2437872, 3236083, 3236082, 3739402, 4016190) e ogol (jogos 3345337, 6485430, 6485431, 8524748, 9234996) dão o dia seguinte: 27/02/2014, 14/08/2019, 21/08/2022, 12/08/2023
- SGP1-007 (baixa) D artilheiros — 2002; 2003: Wikipédia en: 2002 "goalscorer = Mirko Grabovac (36 - all domestic competitions)"; 2003 "Top scorers": Peres de Oliveira 37, Aleksandar Đurić 32, Egmar Goncalves 29, Indra Sahdan 26 (a soma dá 30, 27, 24, 20; a en parece
- SGP1-008 (baixa) A edições — 1988: A RSSSF tem a página sing88.html, só com a Presidents Cup 1987/88 (nenhuma tabela da liga) | SUGESTÃO: "a página da RSSSF (sing88) só tem a copa"; fonte: https://www.rsssf.org/tabless/sing88.html; mexer em: coleta/sgp-1/

## 10. Arquivos e comandos

Código em `coleta/sgp-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol o calendário de cada edição da liga de Singapura ("liga-singapura", id 516; a edição 2026/27 é a |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Singapura para data/coleta/sgp-1/rsssf/: a lista de campeões (singchamp.html), |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/sgp-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga de Singapura pela lista da RSSSF (data/coleta/sgp-1/rsssf/singchamp.html), de 1975 |
| `clubes_sgp.py` | Identidade dos clubes da liga de Singapura: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) |
| `explicacoes.py` | Correções e casos especiais da liga de Singapura, com a prova de cada um. |
| `extras.py` | Pendências de fonte de 26/12/2026: o que entra no pacote das fontes novas, sempre conferido com o placar do pacote |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Singapura, já com o nome de exibição dos clubes (clubes_sgp.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Singapuriano (sgp-1) em data/coleta/sgp-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Singapura (data/coleta/sgp-1/rsssf/, pasta tabless/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga de Singapura em fases, pela página da RSSSF (mecanismo copiado do coleta/vie-1/parte2.py): |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/sgp-1.md) a partir do pacote e de data/coleta/sgp-1/conferencia_detalhe.json. |
| `tm_rodadas.py` | Autores dos gols, datas e público pelas páginas de rodada ("spieltag") do transfermarkt (pendências de fonte, |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/sgp-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-sgp-1/`.
- Pacote: `data/coleta/sgp-1/pacote/`; relatório: `docs/coleta/sgp-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sgp-1/baixar_ogol.py
python coleta/sgp-1/baixar_rsssf.py
python coleta/sgp-1/baixar_wikipedia.py
python coleta/sgp-1/importar.py
python coleta/sgp-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py sgp-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


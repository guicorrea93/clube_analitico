# Campeonato Singapuriano (`sgp-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/sgp-1/pacote/`, do código `coleta/sgp-1/` e do relatório `docs/coleta/sgp-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 51, de 1975 a 2025/26; 20 sem jogos.
- **Jogos:** 4197 (4197 com placar); **gols:** 13706; **gols com autor:** 3812 (28%); **cartões:** 0.
- **Clubes:** 42; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 42 edições; **tabelas publicadas guardadas para conferência:** 441 linhas.
- **No banco:** ainda não; **último commit do pacote:** bccd8faa.
- **Observação da competição:** liga nacional desde 1975: National Football League Division One (1975-1987), FAS Premier League (1988-1995, semiprofissional), S.League (1996-2017, profissional) e Singapore Premier League (desde 2018); a liga da FAS de 1904 a 1974 não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 51. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975 a 2025/26, as 51 edições da contagem "since 1975" da lista de campeões da RSSSF): a National Football League Division One (1975 a 1987, amadora), a FAS Premier League (1988 a 1995, semiprofissional) e a S.League, hoje Singapore Premier League (1996 a 2025/26, profissional). Campeão: a lista da RSSSF (`singchamp.html`), menos 1995: o Geylang International (2º da tabela), e não a seleção de Singapura (as Singapore Lions, 1ª da tabela, que não podiam ser campeãs pelo regulamento), decisão do Guilherme de 23/12/2026. Vice: a tabela; nos anos sem a tabela, a Wikipédia (1975 a 1981). Títulos: Geylang International 12, Warriors 12, Tampines Rovers 8, Lion City Sailors 6, Albirex Niigata (S) 6, Tanjong Pagar United 2, DPMM 2, Farrer Park United 1, Perth Kangaroos 1, Étoile FC 1.

**Fontes:** RSSSF (`data/coleta/sgp-1/rsssf/`, pasta `tabless/`: uma página por temporada, de autores diferentes; os autores dos gols de 1996 e de 2002 a 2009, cheios de 2002 a 2005 e em 2008); ogol (competição "liga-singapura", jogos de 2008 em diante, `data/coleta/sgp-1/ogol/` e `data/cache/ogol-sgp-1/`); Wikipédia em inglês (os artigos da liga, das temporadas de 1996 em diante, com a tabela e, em parte, a matriz de resultados, e os dos clubes, em `data/coleta/sgp-1/wikipedia/`).

**Clubes:** 42. Nome sem o patrocinador, o último da 1ª divisão. Identidade pela regra D-29 a, pelos artigos dos clubes e pela lista de campeões da RSSSF (motivos no `coleta/sgp-1/clubes_sgp.py`): Warriors = Singapore Armed Forces = SAFSA; Geylang International = Geylang United; Lion City Sailors = Home United = Police = Police SA (a confirmar: a RSSSF conta o título de 1985 do Police SA à parte); Tanjong Pagar United = Tiong Bahru United = Tiong Bahru CSC; Balestier Khalsa = Balestier Central = Balestier United (a fusão de 2002/03 com o Clementi Khalsa ficou com a história do Balestier); Hougang United = Sengkang Punggol = Sengkang Marine = Marine Castle United (o Paya Lebar Punggol, que se fundiu a ele em 2006, é outro); Gombak United = Redhill Rangers; Jurong FC = Jurong Town; a seleção de 1995 (Singapore Lions) = Singapore FA, o time da federação na liga da Malásia; separados: Sembawang Rangers (fusão de 1996) ≠ Gibraltar Crescent. Os convidados de fora com o país deles: Albirex Niigata (S) JPN, Étoile FC FRA, Super Reds KOR, Sinchi, Liaoning Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN, DPMM BRU, Harimau Muda A e B MAS, Perth Kangaroos e Darwin Cubs AUS.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (o DPMM em 2009 e em 2020) ficam de fora. 2003: o empate decidido nos pênaltis (2 pontos ao vencedor, 1 ao perdedor), com os pênaltis no jogo e o ponto a mais em `ajuste_pontos`. Correções com prova em `coleta/sgp-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1996, o campeão e o vice pela final e os outros pela soma das duas séries; 2013 e 2014, as tabelas finais dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1980 e na FAS Premier League; 3 de 1981 a 1987 e desde 1996). Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 28.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2005.
- **Edições sem tabela para conferir** (22): 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 2003.
- **Edições com menos jogos que o esperado:** 1994 (18 de 90), 2003 (197 de 198).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 445 | 86% | 0% | 82% | 0% | 0% | 13% | 12% | 0.0 |
| 2000s | 10 | 1721 | 100% | 0% | 100% | 0% | 0% | 40% | 65% | 0.0 |
| 2010s | 10 | 1443 | 100% | 14% | 86% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 588 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1975 a 1978:  clubes
- 1979: 10 clubes
- 1980 a 1981:  clubes
- 1982 a 1986: 10 clubes
- 1987 a 1988:  clubes
- 1989: 7 clubes
- 1990:  clubes
- 1991 a 1992: 8 clubes
- 1993: 2 clubes
- 1994: 10 clubes
- 1995: 3 clubes
- 1996: 8 clubes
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

- 1975 a 1978: 
- 1979: 2
- 1980 a 1981: 
- 1982 a 1986: 3
- 1987 a 1988: 
- 1989: 2
- 1990: 
- 1991 a 1992: 2
- 1993: 
- 1994: 2
- 1995: 
- 1996 a 2025/26: 3

**Nome oficial:**

- 1975 a 1987: National Football League Division One <ano>
- 1988 a 1995: FAS Premier League <ano>
- 1996 a 2017: S.League <ano>
- 2018 a 2025/26: Singapore Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1975 a 1978: pontos corridos (sem a tabela: só o campeão)
- 1979: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1980 a 1981: pontos corridos (sem a tabela: só o campeão)
- 1982 a 1986: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1987 a 1988: pontos corridos (sem a tabela: só o campeão)
- 1989: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 1990: pontos corridos (sem a tabela: só o campeão)
- 1991 a 1992: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1993: pontos corridos (só os 2 primeiros, sem os números)
- 1994: pontos corridos, 10 clubes (jogos incompletos)
- 1995: pontos corridos, 9 clubes (só os 3 primeiros, sem os números)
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

- RSSSF: 42 edições

**Observações das edições:**

- 1975: a primeira temporada da National Football League (a FAS reorganizou os 118 clubes da liga em três divisões, "NB: in 1975 the Football League was revamped from 118 clubs to 30"); a RSSSF tem só a tabela depois da 3ª rodada e 7 jogos, e o campeão; o vice pela Wikipédia; vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 13/04/1976)
- 1976: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o GIFFA e o Straits Times de 15/03/1977)
- 1977: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 12/08/1977)
- 1978: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o New Nation de 06/09/1978 e o Straits Times de 02/01/1979)
- 1980: só o campeão e o vice: a página sing80 da RSSSF dá como campeão da Division 1 o Singapore Air-Transport Workers Union (vice SAFSA), que a lista da RSSSF põe em 1974, e a sing74 dá o Tampines Rovers (vice SAFSA), que a lista põe em 1980: as duas páginas parecem trocadas; ficam a lista e a Wikipédia (Straits Times de 18/08/1980, "Rovers are NFL champions again"); vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 18/08/1980, "Rovers are NFL champions again") e pela página sing74 da RSSSF (ver a observação da temporada)
- 1981: a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); a NFL passou a dar 3 pontos por vitória (Wikipédia, Straits Times de 25/03/1981); vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 05/11/1981, "Police's loss is F.Park's gain")
- 1984: a RSSSF dá entre colchetes, como de outra fonte ([Sim 85]), outros gols para o Farrer Park United (37-16), o Tiong Bahru (24-19) e o Jubilee SA (12-35); ficam os da tabela
- 1985: a RSSSF anota "total goal difference -5" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela, com os 28 pontos do SAFSA (ver CONSERTA_TEXTO)
- 1987: só o campeão: a liga foi em turno único e os 8 primeiros foram ao mata-mata, com a final Tiong Bahru 2-1 Tampines Rovers (Wikipédia, com o Straits Times de 26/03/1987); a RSSSF tem uma "Table in June" de 3 rodadas, que não é a da liga, e a lista da Wikipédia dá o Police SA de vice, contra o texto do próprio artigo: sem vice
- 1988: a primeira FAS Premier League (semiprofissional, 8 clubes); a RSSSF não tem a página da temporada: só o campeão
- 1990: a RSSSF não tem a página da temporada: só o campeão
- 1992: a soma dos saldos da tabela da RSSSF dá -10: o Gibraltar Crescent e o Police SA têm os mesmos gols (21-45), e o Tyrwhitt Soccerites e o Redhill Rangers também (15-33), o que sugere linhas copiadas; sem outra fonte, ficam os números da tabela
- 1993: a RSSSF dá só os dois primeiros ("Top Final Table"); vice: a RSSSF dá só os dois primeiros ("Top Final Table": Geylang International, Tiong Bahru)
- 1994: a RSSSF tem a tabela e só os 18 jogos do Perth Kangaroos ("Results Perth Kangaroos"); o Perth Kangaroos e o Darwin Cubs eram convidados da Austrália; a RSSSF anota "total goal difference +6" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela
- 1995: 9 participantes; a RSSSF dá só os três primeiros (Singapore Lions, Geylang International, Tiong Bahru) e a lista dos outros (Police, SAFSA, Tampines Rovers, Balestier United, Gibraltar Crescent e Darwin Cubs, que desistiu perto do fim); a seleção de Singapura jogou como Singapore Lions, fora da disputa do título ("not entitled to the league's prize"), e terminou em 1º; o campeão foi o Geylang International, 2º colocado (Wikipédia, "FAS Premier League"); a lista da RSSSF dá o título às Singapore Lions; campeão: decisão do Guilherme (23/12/2026): a lista da RSSSF dá o título às Singapore Lions (a seleção de Singapura, 1ª da tabela), mas a seleção não podia ser campeã pelo regulamento ("not entitled to the league's prize if they won the league") e o título ficou com o Geylang International, 2º colocado (Wikipédia, "FAS Premier League", com o Straits Times de 11/03 e 02/10/1995); vice: a seleção de Singapura ("Singapore Lions"), 1ª da tabela da RSSSF e fora da disputa do título: fica em 2º, atrás do campeão; o 2º com direito ao título foi o Tiong Bahru (o Tanjong Pagar United), 3º da tabela
- 1996: a primeira S.League, profissional; classificação: o campeão e o vice pela final; do 3º em diante, a soma das duas séries (a RSSSF e a Wikipédia não dão uma tabela geral); os números são os das duas séries, sem a final
- 2001: a tabela da Wikipédia dá ao Woodlands Wellington 27 jogos (3-5-19, 40-64); a da RSSSF, 33 (5-9-19, 40-64), que fecha com os jogos
- 2003: empate decidido nos pênaltis (só em 2003): 2 pontos ao vencedor e 1 ao perdedor (RSSSF: "draws won on penalties yield 2 points"); o ponto a mais de cada disputa ganha fica em ajuste_pontos; o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado ("p-p", 13/08) e a RSSSF não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar)
- 2005: os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos); a tabela da Wikipédia é igual à da RSSSF; sem outra fonte (o ogol não tem os jogos de 2005), ficam o jogo e a tabela da RSSSF; Sinchi: -3 pontos (RSSSF: "3 points deducted for gross misconduct")
- 2007: Woodlands Wellington: -6 pontos (RSSSF: "6 points deducted for abandoning match on Sep 5" (o Woodlands Wellington x Tampines Rovers, dado 0-2))
- 2008: o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2009: o DPMM foi excluído depois que a FIFA suspendeu o Brunei (30/09/2009) e os jogos dele foram anulados (RSSSF: "excluded; all matches annulled"; campanha até a exclusão: 28 jogos, 14-8-6, 43-35, 50 pontos): fica fora da tabela; o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010: o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Young Lions: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)); Beijing Guoan Talent: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos))
- 2011: a RSSSF só tem a tabela: os 198 jogos são do ogol (as datas do ogol, que às vezes grava o dia seguinte nos jogos da noite) e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da Wikipédia tem só dois dos três turnos; jogos pelo ogol (a RSSSF só tem a tabela), conferidos com a tabela da RSSSF; Étoile FC: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Hougang United)); Hougang United: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Étoile FC))
- 2012: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2013: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2014: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2016: a tabela da Wikipédia dá ao Hougang United 35 gols pró; a da RSSSF, 33, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: o ogol dá Warriors 0-3 DPMM (15/09) e Balestier Khalsa 2-2 DPMM (29/09); a RSSSF, 1-2 e 0-0, que fecham a tabela dela e a da Wikipédia: fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: turno e returno com 8 clubes (a pandemia de covid-19); o DPMM desistiu em 26/10/2020 e o único jogo dele foi anulado (RSSSF: "withdrew on Oct 26; result annulled"): fica fora da tabela; a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024/25: temporada de transição para o calendário de agosto a maio (10/05/2024 a 25/05/2025), em quatro turnos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: o ogol repete o Albirex Niigata (S) 3-0 Young Lions de 16/05 e não tem o Albirex Niigata (S) 1-0 Young Lions de 04/05 (a RSSSF tem os dois, e a tabela dela e a da Wikipédia fecham com eles); o Hougang United 2-0 Young Lions de 30/01 foi dado 0-3 por escalação irregular (Gloire Amanda; a RSSSF, "awarded 0-3", e a Wikipédia); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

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
| 1987 | Tanjong Pagar United | — |
| 1988 | Geylang International | — |
| 1989 | Geylang International | Jurong FC |
| 1990 | Geylang International | — |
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

**Rebaixados marcados na classificação:** 9 em 5 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jubilee SA (2), Sembawang SC (1), Cairnhill (1), Kaki Bukit SC (1), Changi CSC (1).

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

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **1985 · 1:** «3.Singapore Armed Forces SA 18   9  1  8  25-25  38» → «3.Singapore Armed Forces SA 18   9  1  8  25-25  28»: o SAFSA com 38 pontos em 9 vitórias e 1 empate (3 pontos por vitória desde 1981): são 28 (9 x 3 + 1), o que também o deixa entre o 2º (38) e o 4º (27), como está na tabela
- **1994 · 1:** «{Jun ?]» → «[date ?]»: a data do Jurong Town 0-3 Perth Kangaroos ("{Jun ?]", com chave) não era lida e o jogo ficava com a data do anterior (11/06), com o Perth em dois jogos no dia: fica sem a data (junho de 1994)
- **2001 · 1:** «Clementi Khalsa        0-0 Tampines Rovers         
[May 25]» → «Clementi Khalsa        0-0 Tampines Rovers         
[date ?]»: a 22ª rodada (de 08 a 10/08) traz o Gombak United 0-3 Home United e o Geylang United 2-1 Jurong em "[May 25]", o dia dos jogos dos quatro na 11ª rodada (Home United 2-0 Gombak United e Jurong 3-2 Geylang United): a data está errada e os dois ficam sem a data (agosto de 2001)
- **2004 · 1:** «Masrezwan Masturi 87
[Aug 25]» → «Masrezwan Masturi 87]
[Aug 25]»: o colchete dos autores do Tanjong Pagar United 3-3 Woodlands Wellington (24/08) não fecha e engolia a data da linha de baixo
- **2010 · 1:** «Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88';
[Sep 8]                                            result stood; both clubs 
Tampines Rovers        1-2 Etoile                  5 points deducted]» → «Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88'; result stood; both clubs 5 points deducted]
[Sep 8]
Tampines Rovers        1-2 Etoile»: a nota do Young Lions 1-1 Beijing Guoan (abandonado aos 88 minutos, "result stood", 5 pontos a menos aos dois) vem partida em três linhas, ao lado da data e do jogo seguintes: o jogo ficava de fora como abandonado

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 15)

- **2020:** a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31)
- **2005:** os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos); a tabela da Wikipédia é igual à da RSSSF; sem outra fonte (o ogol não tem os jogos de 2005), ficam o jogo e a tabela da RSSSF
- **2003:** o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado ("p-p", 13/08) e a RSSSF não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar)
- **2008:** o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia
- **2009:** o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF
- **2010:** o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia
- **2011:** a RSSSF só tem a tabela: os 198 jogos são do ogol (as datas do ogol, que às vezes grava o dia seguinte nos jogos da noite) e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da Wikipédia tem só dois dos três turnos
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
    clube foi comprado pela Sea em 14/02/2020 e trocou o nome (parte 3 da regra: o mesmo clube). A confirmar: a lista
    da RSSSF conta o título de 1985 à parte ("Police SA") e o artigo da NFL diz que a Police SA amadora "remained after
    the professional club, Home United, was formed" (há uma Police SA na SFL de hoje);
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
- separados: Sembawang Rangers (1996, "formed as merger between two NFL sides, Gibraltar Crescent and Sembawang Sports
  Club", fundado em 1996) ≠ Gibraltar Crescent (1991-1995) ≠ Sembawang SC (1982); Farrer Park United ≠ Farrer Park
  Dynamos; Changi CSC ≠ Changi United.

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
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 1975 a 1978, 1980, 1981, 1987, 1988 e 1990 ficaram só com o campeão (e o vice da Wikipédia de 1975 a 1981), e 1993 e 1995 só com os primeiros colocados; as tabelas finais estão no Straits Times (NewspaperSG, eresources.nlb.gov.sg), citado pela Wikipédia, e no fórum GIFFA.
- 2003: o Singapore Armed Forces x Tampines Rovers adiado ("p-p", 13/08) não tem placar na RSSSF (pela tabela, 1-3); 2005: o Home United 3-2 Balestier Khalsa (31/05) é 3-3 nas tabelas da RSSSF e da Wikipédia; o Straits Times da época resolveria os dois.
- Autores dos gols só de 2002 a 2009 (cheios em 2002 a 2005 e em 2008) e na final de 1996; sem cartões; os autores de 2010 em diante estariam nos boletins do site da liga (spl.sg) ou no Soccerway/transfermarkt.
- 2011 com as datas do ogol (a RSSSF não tem os jogos), que às vezes grava o dia seguinte nos jogos da noite; o transfermarkt (comum-asia/transfermarkt.py) daria as datas certas.
- Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Lion City Sailors (Home United, Police FC) x Police SA (campeão de 1985); Tanjong Pagar United (Tiong Bahru United) x Tiong Bahru CSC (campeão de 1983 e 1987); Balestier Khalsa (Balestier Central) x Balestier United (1989-1995).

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
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Singapura, já com o nome de exibição dos clubes (clubes_sgp.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Singapuriano (sgp-1) em data/coleta/sgp-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Singapura (data/coleta/sgp-1/rsssf/, pasta tabless/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga de Singapura em fases, pela página da RSSSF (mecanismo copiado do coleta/vie-1/parte2.py): |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/sgp-1.md) a partir do pacote e de data/coleta/sgp-1/conferencia_detalhe.json. |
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


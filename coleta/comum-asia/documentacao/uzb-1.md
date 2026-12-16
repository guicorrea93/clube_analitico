# Campeonato Uzbeque (`uzb-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/uzb-1/pacote/`, do código `coleta/uzb-1/` e do relatório `docs/coleta/uzb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1992 a 2026; 0 sem jogos.
- **Jogos:** 7813 (7806 com placar); **gols:** 22360; **gols com autor:** 10030 (45%); **cartões:** 0.
- **Clubes:** 41; **artilheiros:** 11 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 551 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Oliy Liga (1992-2017) e Super Liga (2018 em diante); desde a independência (o campeonato da república soviética, de 1926 a 1991, não entra)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35, de 1992 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026): Oliy Liga (1992-2017) e Super Liga (2018 em diante), desde a independência. Pontos corridos em turno e returno; 2018 com uma segunda fase em dois grupos (título e rebaixamento). Campeão: a lista da RSSSF (`oezchamp.html`); vice: o 2º da tabela. 1992: título dividido entre Pakhtakor e Neftchi (51 pontos cada): o Pakhtakor (1º da tabela, pelo saldo) em campeão, o Neftchi em co-campeão e o vice vazio (D-07). Títulos: Pakhtakor 16, Neftchi Fergana 6, Bunyodkor 5, Lokomotiv Tashkent 3, Dustlik 2, Navbahor Namangan 1, MHSK 1, Nasaf 1.

**Fontes:** RSSSF (`data/coleta/uzb-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oez92.html` a `oez09.html` e `oez2010.html` em diante, de 2022 em diante em UTF-16; a lista de campeões, a de trocas de nome `oez-names.html` e a de datas de fundação `oezfound.html`; jogos de todas as temporadas menos 2011 e 2012, com autores dos gols e público em muitas); ogol (competição "liga-usbequistao", jogos de 2008 em diante: `data/coleta/uzb-1/ogol/` e `data/cache/ogol-uzb-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em várias, a matriz de resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`).

**Clubes:** 41, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK". Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no `coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand = Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. = Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011) e o Kokand 1912 (revivido em 2012) são dois clubes (refundação). A confirmar: o Guliston de 2000, Kimyogar Chirchiq = Chirchiq FK, Kimyogar Olmaliq ≠ OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0; "+:-" sem placar também fica 3-0); em 2017 os jogos do Obod depois da desistência ("awarded 0-0 loss") ficam sem placar, com o vencedor na observação; jogo abandonado sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de 2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Correções com prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 2018, a dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3 de 1995 em diante). Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1995, 2005, 2011, 2012.
- **Edições sem tabela para conferir** (5): 1996, 1997, 1999, 2000, 2001.
- **Edições com menos jogos que o esperado:** 1996 (237 de 240), 1997 (242 de 306), 1999 (239 de 240), 2000 (370 de 380), 2001 (295 de 306).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 1950 | 96% | 0% | 100% | 0% | 0% | 38% | 42% | 0.0 |
| 2000s | 10 | 2469 | 93% | 10% | 100% | 0% | 0% | 50% | 68% | 0.0 |
| 2010s | 10 | 2004 | 100% | 80% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 1390 | 100% | 87% | 100% | 0% | 0% | 67% | 67% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 17 clubes
- 1993 a 1996: 16 clubes
- 1997: 18 clubes
- 1998 a 1999: 16 clubes
- 2000: 20 clubes
- 2001: 18 clubes
- 2002 a 2003: 16 clubes
- 2004 a 2005: 14 clubes
- 2006 a 2009: 16 clubes
- 2010 a 2014: 14 clubes
- 2015 a 2017: 16 clubes
- 2018: 12 clubes
- 2019 a 2024: 14 clubes
- 2025 a 2026: 16 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2017: Oliy Liga <ano>
- 2018 a 2026: Super Liga <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1992: pontos corridos, 17 clubes
- 1993 a 1995: pontos corridos, 16 clubes
- 1996: pontos corridos, 16 clubes (jogos incompletos)
- 1997: pontos corridos, 18 clubes (jogos incompletos)
- 1998: pontos corridos, 16 clubes
- 1999: pontos corridos, 16 clubes (jogos incompletos)
- 2000: pontos corridos, 20 clubes (jogos incompletos)
- 2001: pontos corridos, 18 clubes (jogos incompletos)
- 2002 a 2003: pontos corridos, 16 clubes
- 2004 a 2005: pontos corridos, 14 clubes
- 2006 a 2009: pontos corridos, 16 clubes
- 2010 a 2014: pontos corridos, 14 clubes
- 2015 a 2017: pontos corridos, 16 clubes
- 2018: primeira fase em pontos corridos (12 clubes) e segunda fase em dois grupos de 6 (título e rebaixamento)
- 2019 a 2024: pontos corridos, 14 clubes
- 2025 a 2026: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2018: Liga (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições

**Observações das edições:**

- 1992: título dividido entre Pakhtakor e Neftchi Farg'ona, os dois com 51 pontos (RSSSF: "Champions" nos dois; sem jogo extra); o Pakhtakor fica em campeão por ser o 1º da tabela da RSSSF (saldo de gols) e o Neftchi em co-campeão (D-07); a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (10 jogos dados)
- 1994: a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (1 jogo dado, Orol 3-0 Guliston)
- 1995: a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) tem a mesma data do Neftchi 3-1 Politotdel (28/10, rodada 24), como na RSSSF; os jogos com "[?]" na página ficam sem data
- 1996: a RSSSF não tem 3 jogos (Neftchi x Kosonsoy, MHSK x Neftchi e Andijon x Navbahor)
- 1997: a RSSSF não tem as rodadas 1 a 7 (a página começa na rodada 8) e o ogol não tem os jogos: faltam 63 jogos
- 1999: a RSSSF não tem o Yangiyer x Metallurg
- 2000: a RSSSF não tem 10 jogos ("other matches still to be played" na rodada 32 e "Zarafshon lt. Traktor", derrota sem placar)
- 2001: a RSSSF não tem 11 jogos (adiados, "ppd", sem o jogo depois, e "Traktor ??? Sugdiyona"); 4 pares têm o mesmo mando duas vezes, e o Academia (rodada 33) e o Neftchi (rodada 34) têm dois jogos cada um na mesma rodada, com a data dela (um deles é jogo adiado); "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0
- 2004: Bukhara: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Surkhon Termez: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2005: a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (sem outra fonte com os jogos; fica a lista de jogos)
- 2009: Bunyodkor x Metallurg Bekabad: placar da RSSSF (o ogol dá 3-1); Shurtan Guzar x Lokomotiv Tashkent: placar da RSSSF (o ogol dá 2-2); Neftchi Fergana x Navbahor Namangan: placar da RSSSF (o ogol dá 1-0); Shurtan Guzar x Mash'al Mubarek: placar da RSSSF (o ogol dá 1-1); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010: 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2011: a tabela da RSSSF dá 1 gol a mais ao Bunyodkor e 1 a menos ao Qizilqum que os jogos do ogol e a matriz de resultados da Wikipédia (Qizilqum 1-3 Bunyodkor e Bunyodkor 3-1 Qizilqum nas duas): ficam os jogos; Metallurg Bekabad x Bunyodkor: placar da Wikipédia (o ogol dá 3-1); Neftchi Fergana x Dinamo Samarqand: placar da Wikipédia (o ogol dá 0-0); Andijon x Neftchi Fergana: placar da Wikipédia (o ogol dá 2-1); Bunyodkor x Metallurg Bekabad: placar da Wikipédia (o ogol dá 1-2)
- 2012: a tabela da RSSSF dá 1 gol a mais ao Buxoro contra o Andijon que os jogos do ogol e a matriz da Wikipédia (Andijon 1-2 Buxoro e Buxoro 1-0 Andijon nas duas): ficam os jogos
- 2013: Metallurg Bekabad x Qizilqum: placar da RSSSF (o ogol dá 2-0); Sogdiana Jizzakh x Dinamo Samarqand: placar da RSSSF (o ogol dá 4-2)
- 2015: 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2016: Shurtan Guzar: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2017: Metallurg Bekabad x Lokomotiv Tashkent (2017-06-30): corrigido: o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma; Shurtan Guzar x Nasaf (2017-11-09): corrigido: o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma; 7 jogo(s) sem placar no ogol entraram pela RSSSF; Lokomotiv Tashkent x Qizilqum: placar da RSSSF (o ogol dá 5-0); Dinamo Samarqand x Mash'al Mubarek: placar da RSSSF (o ogol dá 0-1); Lokomotiv Tashkent x Bunyodkor: placar da RSSSF (o ogol dá 1-0); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2018: primeira fase em turno e returno (12 clubes, 22 rodadas) e segunda fase em dois grupos de 6 (título e rebaixamento), em turno e returno, com os jogos da primeira fase entre os 6 contando na tabela do grupo; a classificação é a das tabelas finais dos grupos (RSSSF); OKMK x Nasaf: placar da RSSSF (o ogol dá 2-1); 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2019: Bunyodkor x Bukhara (2019-04-26): corrigido: o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma; Kokand 1912 x Lokomotiv Tashkent (2019-05-02): corrigido: o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma; Kokand 1912 x Nasaf: placar da RSSSF (o ogol dá 0-2); Pakhtakor x Andijon: placar da RSSSF (o ogol dá 5-0); Nasaf x Kokand 1912: placar da RSSSF (o ogol dá 1-0); Bunyodkor x Bukhara: placar da RSSSF (o ogol dá 2-1); Andijon x Qizilqum: placar da RSSSF (o ogol dá 0-0); 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2020: 68 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2024: 1 jogo(s) sem placar no ogol entraram pela RSSSF
- 2025: 3 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2026: 1 jogo(s) sem placar no ogol entraram pela RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Pakhtakor: 16
- Neftchi Fergana: 6
- Bunyodkor: 5
- Lokomotiv Tashkent: 3
- Dustlik: 2
- Navbahor Namangan: 1
- MHSK: 1
- Nasaf: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1992 | Pakhtakor | — |
| 1993 | Neftchi Fergana | Pakhtakor |
| 1994 | Neftchi Fergana | Bukhara |
| 1995 | Neftchi Fergana | MHSK |
| 1996 | Navbahor Namangan | Neftchi Fergana |
| 1997 | MHSK | Neftchi Fergana |
| 1998 | Pakhtakor | Neftchi Fergana |
| 1999 | Dustlik | Neftchi Fergana |
| 2000 | Dustlik | Neftchi Fergana |
| 2001 | Neftchi Fergana | Pakhtakor |
| 2002 | Pakhtakor | Neftchi Fergana |
| 2003 | Pakhtakor | Neftchi Fergana |
| 2004 | Pakhtakor | Neftchi Fergana |
| 2005 | Pakhtakor | Mash'al Mubarek |
| 2006 | Pakhtakor | Neftchi Fergana |
| 2007 | Pakhtakor | Bunyodkor |
| 2008 | Bunyodkor | Pakhtakor |
| 2009 | Bunyodkor | Pakhtakor |
| 2010 | Bunyodkor | Pakhtakor |
| 2011 | Bunyodkor | Nasaf |
| 2012 | Pakhtakor | Bunyodkor |
| 2013 | Bunyodkor | Lokomotiv Tashkent |
| 2014 | Pakhtakor | Lokomotiv Tashkent |
| 2015 | Pakhtakor | Lokomotiv Tashkent |
| 2016 | Lokomotiv Tashkent | Bunyodkor |
| 2017 | Lokomotiv Tashkent | Nasaf |
| 2018 | Lokomotiv Tashkent | Pakhtakor |
| 2019 | Pakhtakor | Lokomotiv Tashkent |
| 2020 | Pakhtakor | Nasaf |
| 2021 | Pakhtakor | Sogdiana Jizzakh |
| 2022 | Pakhtakor | Navbahor Namangan |
| 2023 | Pakhtakor | Nasaf |
| 2024 | Nasaf | OKMK |
| 2025 | Neftchi Fergana | Pakhtakor |
| 2026 | Neftchi Fergana | Pakhtakor |

**Rebaixados marcados na classificação:** 59 em 32 edições (só onde a tabela publicada marca a queda); quem mais caiu: Dinamo Samarqand (7), Sogdiana Jizzakh (5), Guliston (4), Andijon (4), Shurtan Guzar (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Bukhara -3
- 2004: Surkhon Termez -3
- 2016: Shurtan Guzar -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uzb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2001 · 1:** «Zarafshon       0.2     Pakhtakor» → «Zarafshon       0-2     Pakhtakor»: a RSSSF (oez01, rodada 17) escreve o placar com ponto ("0.2"); com 0-2 a tabela da RSSSF fecha para os dois clubes

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 10)

- **1992:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (10 jogos dados)
- **1994:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (1 jogo dado, Orol 3-0 Guliston)
- **1995:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) tem a mesma data do Neftchi 3-1 Politotdel (28/10, rodada 24), como na RSSSF; os jogos com "[?]" na página ficam sem data
- **1996:** a RSSSF não tem 3 jogos (Neftchi x Kosonsoy, MHSK x Neftchi e Andijon x Navbahor)
- **1999:** a RSSSF não tem o Yangiyer x Metallurg
- **2000:** a RSSSF não tem 10 jogos ("other matches still to be played" na rodada 32 e "Zarafshon lt. Traktor", derrota sem placar)
- **2001:** a RSSSF não tem 11 jogos (adiados, "ppd", sem o jogo depois, e "Traktor ??? Sugdiyona"); 4 pares têm o mesmo mando duas vezes, e o Academia (rodada 33) e o Neftchi (rodada 34) têm dois jogos cada um na mesma rodada, com a data dela (um deles é jogo adiado); "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0
- **2005:** a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (sem outra fonte com os jogos; fica a lista de jogos)
- **2011:** a tabela da RSSSF dá 1 gol a mais ao Bunyodkor e 1 a menos ao Qizilqum que os jogos do ogol e a matriz de resultados da Wikipédia (Qizilqum 1-3 Bunyodkor e Bunyodkor 3-1 Qizilqum nas duas): ficam os jogos
- **2012:** a tabela da RSSSF dá 1 gol a mais ao Buxoro contra o Andijon que os jogos do ogol e a matriz da Wikipédia (Andijon 1-2 Buxoro e Buxoro 1-0 Andijon nas duas): ficam os jogos

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 4)

- **2017 · 2017-06-30 · Metallurg Bekabad · Lokomotiv Tashkent:** [mandante = Lokomotiv Tashkent, visitante = Metallurg Bekabad, gm = 3, gv = 1] o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma
- **2017 · 2017-11-09 · Shurtan Guzar · Nasaf:** [mandante = Nasaf, visitante = Shurtan Guzar, gm = 3, gv = 0] o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma
- **2019 · 2019-04-26 · Bunyodkor · Bukhara:** [mandante = Bukhara, visitante = Bunyodkor] o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma
- **2019 · 2019-05-02 · Kokand 1912 · Lokomotiv Tashkent:** [mandante = Lokomotiv Tashkent, visitante = Kokand 1912] o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma

### Identidade dos clubes

Regras em `coleta/uzb-1/clubes_uzb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga uzbeque: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "FC" e
sem "FK". As grafias variam muito entre as fontes e as épocas (Paxtakor, Pakhtakor; Farg'ona, Fergana; Novbakhor,
Navbahor, Nawbahor; So'g'diyona, Sogdiana, Sugdiyona), e de 2023 em diante a RSSSF põe a cidade entre parênteses.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube; a fusão só continua um clube
quando o novo fica com a história dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/uzb-1/wikipedia/clubes/, consulta de 16/12/2026) e pelas listas da RSSSF de trocas de nome
(rsssf/oez-names.html) e de datas de fundação (rsssf/oezfound.html):
- troca de nome, o mesmo clube: Buxoro = Nurafshon (1989-1997); Andijon = Navro'z; Dinamo Samarqand = Maroqand (1992)
  = Dinamo (1993-1997) = Afrosiyob (1997) = FK Samarqand (1998-2000) = Samarqand-Dinamo (2000-2008); Do'stlik =
  Politotdel (1993-1995); Surxon = A.S.K. (1994-1996) = "Surxon-2011" da RSSSF (2019-2021; o artigo da Wikipédia é um
  só, de 1968 em diante); Xorazm = Dinamo Urganch (1993-1996); Kosonsoy = Kosonsoychi = Kushon (1993); Guliston =
  Shifokor (até 1994); Orol Nukus = Aral = Turon Nukus (2000-2001); Qizilqum = Progress; Metallurg Bekobod; Bunyodkor
  = Quruvchi (2005-2008, trocou de nome no meio de 2008); OKMK = AGMK = O.T.M.K. = Olmaliq FK (2009-2017); Angren =
  Semurg' (2000-2001); Shahrixon = Shahrixonchi; Kimyogar Chirchiq = Chirchiq FK (1992-1995; fundado como Khimik
  Chirchik, 1962);
- o "Paxtakor-79" de 1992 não é o Pakhtakor: é o time do exército (SKA Tashkent), que virou fazenda do Pakhtakor em
  1992 e jogou como MHSK de 1993 a 1998 (Wikipédia "MHSK Tashkent" e RSSSF: "M.X.S.K Toshkent 1992- PAXTAKOR-79");
- refundação, outro clube: o Kokand (Temiryo'lchi Qo'qon de 1992 a 2001, Qo'qon de 2002 a 2008, Bunyodkor-Kokand
  de 2009 a 2011), que "em 2010-2011 deixou de existir", e o Kokand 1912, "revivido" em 2012 (Wikipédia "FC Kokand
  1912", o mesmo artigo para os dois);
- separados: Kimyogar Olmaliq (1992) ≠ OKMK (fundado em 2004, segundo a Wikipédia; a RSSSF de 2007 dá "Olmaliq FK
  1992- KIMYOGAR Olmaliq", antes da troca de nome do O.T.M.K. em 2009); Zarafshon Navoiy (1965) ≠ Qizilqum
  (Zarafshon, hoje em Navoiy); Yangiyer ≠ Guliston; Turon Yaypan (2017) ≠ Orol Nukus ("Turon" de 2000 e 2001);
  Uz-Dong-Joo ≠ Andijon;
- a confirmar: o "FK Guliston" de 2000 (a RSSSF de 1999 diz que o Yangiyer "mudou para Guliston e trocou de nome"; o
  artigo da Wikipédia do Guliston conta o 2000 como temporada dele, e é o que fica); Kimyogar Chirchiq = Chirchiq FK
  (mesma cidade, a RSSSF só tem o Qimyogar Chirchiq na lista de fundação); Kimyogar Olmaliq ≠ OKMK.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato da república soviética (1926 a 1991; os clubes grandes jogavam o campeonato da URSS), a copa, a supercopa, a 2ª e a 3ª divisão (Pro Liga, Birinchi Liga) e a repescagem contra a 2ª divisão.
- **Edições sem jogos:** 0 (). **Jogos que faltam:** 1997 (as rodadas 1 a 7, 63 jogos e mais 1), 1996 (3), 1999 (1), 2000 (10) e 2001 (11), que nenhuma fonte acessível tem.
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Jogos que faltam: 1997 (a RSSSF começa na rodada 8: 64 jogos), 1996 (3), 1999 (1), 2000 (10) e 2001 (11; adiados sem o jogo depois); o ogol só tem jogos de 2008 em diante. Fonte que resolveria: o arquivo da PFL (pfl.uz), o Sport-Express ou o football.uz.
- 2001: 4 pares com o mesmo mando duas vezes e dois jogos do Academia (rodada 33) e do Neftchi (rodada 34) na mesma rodada, como na RSSSF; 1995: o Nurafshon 0-3 Neftchi dado com a data de outro jogo do Neftchi. Tabelas da RSSSF com 1 gol de diferença dos jogos em 2005, 2011 e 2012 (listadas em cada edição).
- Identidade a confirmar: o Guliston de 2000 (a RSSSF diz que o Yangiyer mudou para Guliston e trocou de nome; fica com o Guliston, como no artigo dele); Kimyogar Chirchiq = Chirchiq FK (1992-1995); Kimyogar Olmaliq (1992) separado do OKMK; o Kokand (até 2011) separado do Kokand 1912 (revivido em 2012; refundação, D-29 a).
- Autores dos gols só nos jogos da RSSSF que os têm (quase nenhum de 2010 a 2021); sem cartões e estádio. Fonte que resolveria: o site da PFL (pfl.uz) ou o FBref.

## 10. Arquivos e comandos

Código em `coleta/uzb-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga uzbeque no ogol ("liga-usbequistao") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga uzbeque para data/coleta/uzb-1/rsssf/: a lista de campeões (oezchamp.html) e uma |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/uzb-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga uzbeque pela lista da RSSSF (data/coleta/uzb-1/rsssf/oezchamp.html, parte "since |
| `clubes_uzb.py` | Identidade dos clubes da liga uzbeque: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga uzbeque, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga uzbeque, já com o nome de exibição dos clubes (clubes_uzb.py). A temporada é o |
| `importar.py` | Monta o pacote do Campeonato Uzbeque (uzb-1) em data/coleta/uzb-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga uzbeque (data/coleta/uzb-1/rsssf/oezNN.html até 2009 e oezNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/uzb-1.md) a partir do pacote e de data/coleta/uzb-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/uzb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-uzb-1/`.
- Pacote: `data/coleta/uzb-1/pacote/`; relatório: `docs/coleta/uzb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uzb-1/baixar_ogol.py
python coleta/uzb-1/baixar_rsssf.py
python coleta/uzb-1/baixar_wikipedia.py
python coleta/uzb-1/importar.py
python coleta/uzb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py uzb-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


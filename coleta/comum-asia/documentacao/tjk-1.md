# Campeonato Tajique (`tjk-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tjk-1/pacote/`, do código `coleta/tjk-1/` e do relatório `docs/coleta/tjk-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1992 a 2026; 5 sem jogos.
- **Jogos:** 2960 (2941 com placar); **gols:** 8925; **gols com autor:** 2641 (30%); **cartões:** 1939.
- **Clubes:** 57; **artilheiros:** 27 edições com artilheiro (28 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 417 linhas.
- **No banco:** sim; **último commit do pacote:** d1b9e423.
- **Observação da competição:** Higher League (Ligai Olii Tojikiston), a liga nacional desde a independência, em 1992; o campeonato da RSS Tajique (1937 a 1991), uma liga regional sem os clubes das divisões soviéticas, não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da Higher League desde a independência, da lista de campeões da RSSSF, `tajichamp.html`). Decisões do Guilherme: 1995 com o Pamir Dushanbe campeão (1º da tabela, como a lista da RSSSF e a Wikipédia; a página da temporada marca o Sitora, 3º); 2022 e 2023 com a fase regular e os grupos do título e do rebaixamento na mesma edição (campeão = 1º do grupo do título), pelo `parte2.py`; 2000 (o Umed fora de concurso no lugar do Saddam Sarband), 2009 e 2013 (os resultados do Spitamen e do Pandzhsher anulados) pela tabela final da RSSSF, com os jogos anulados fora e nota. Campeão: a lista da RSSSF; o vice, da tabela. Títulos: Istiqlol 15, Regar-TadAZ 7, Vakhsh Bokhtar 3, Varzob Dushanbe 3, Pamir Dushanbe 2, Sitora Dushanbe 2, Ravshan Kulob 2, Dinamo Dushanbe 1.

**Fontes:** RSSSF (`data/coleta/tjk-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1996 só a tabela; de 1997 a 2003 e em 2006 a tabela e parte dos jogos; 2004 e 2005 com os jogos todos, 2004 sem as datas; de 2007 em diante os jogos com a data, menos 2011, só com a tabela; autores em parte de 2000, 2004, 2005, 2007 e 2008 e quase todos em 2022, 2025 e 2026); transfermarkt (súmulas de 2020, 2021, 2023 e 2024, com os gols e os cartões; `data/coleta/tjk-1/transfermarkt/`); ogol (competição "liga-tajiquistao", jogos de 2011 em diante; `data/coleta/tjk-1/ogol/` e `data/cache/ogol-tjk-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em 2009, 2012 e de 2014 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/tjk-1/wikipedia/`).

**Clubes:** 57, todos do Tajiquistão. Nome na grafia inglesa da Wikipédia, sem patrocinador, com a cidade quando o nome sozinho é genérico ou já existe (Pakhtakor Proletarsk, Dinamo Dushanbe, CSKA Dushanbe, Zarafshon Panjakent). Identidade pela regra D-29 a, pelos artigos dos clubes, pelas notas de troca de nome da RSSSF e pelas tabelas da Wikipédia (motivos no `coleta/tjk-1/clubes_tjk.py`): Vakhsh Bokhtar = Stroitel = Nuri Vakhsh = Khatlon (2018 a 2023); FK Khujand = Khodjent = Mekhnat Hojent; Ravshan Kulob = Ansol = Olimp-Ansol; Hosilot Farkhor = Khosilot Parkhar = SKA Hatlon Farhor; Panjsher Balkh = SKA-Panjsher = Pyanjsher Kolkhozabad; Varzob = BDA; Parvoz = Aviator; Barkchi Hisor = Energetik Dushanbe = Barki Tajik; CSKA Pamir Dushanbe = SKA Pamir = CSKA/SSKA/KMVA Pomir = KMVA; Hulbuk Vose = Khulbuk = Ranjbar Vose (1993 a 1999); Istaravshan = Istravshan Ura-Tyube = FK Uroteppa (1992 a 2013); Saykhun Chkalovsk = Saikhun Khodjent (1992, em Khujand), Parvoz (Chkalovsk em 2003) e Barkchi Hisor (Dushanbe até 2017), com a cidade de cada época na observação. Refundações, outro clube (decisão do Guilherme de 24/12/2026, com a nota nos dois): Istaravshan (2017), que voltou depois da falência de 2013, e Hulbuk (2005), reativado depois da dissolução de 1999. Separados: o Pamir Dushanbe de 1992 a 1995 (campeão em 1992 e 1995; dissolvido em 1996, e o CSKA Pamir foi recriado em 1997: refundação, outro clube; a Wikipédia dá os 2 títulos ao CSKA Pamir; confirmado separado em 24/12/2026); o CSKA Dushanbe (SKA Dushanbe) ≠ CSKA Pamir; Daleron-Uroteppa ≠ Istaravshan; Lokomotiv Dushanbe (1999, 2000) ≠ Lokomotiv-Pamir (2020); Dushanbe-83 ≠ Eskhata Khujand; Oriyono ≠ Dinamo Dushanbe.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a derrota dada aos dois (1999, 2004 e 2012) fica sem placar e conta derrota para os dois; os resultados sem placar da RSSSF ("bt.", "lt.", "drw"; 1998, 1999, 2004 e 2006) entram com o vencedor (`vit_m`, `vit_v`) ou o empate (`emp`), sem os gols, e ficam no fim da temporada. Jogos: a RSSSF quando tem todos (fecha a tabela final); o ogol em 2011, a temporada em que a RSSSF só tem a tabela. Correções com prova em `coleta/tjk-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 2022 e 2023, os grupos do título e do rebaixamento (com os pontos das duas fases). Pontos por vitória tirados da tabela (2 até 1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte e corrigido por prova (`explicacoes.REBAIXAMENTO`: 1995 Shukhrat sem a marca; 2009 Guardia e 2025 Hulbuk com ela; 1999 Lokomotiv e Vakhsh e 2008 CSKA Pamir com a marca, rebaixados no campo que ficaram pela saída de outros, D-319; as saídas de 1998, 2003 e 2008 que não são queda no campo, com a nota). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor e a temporada tem todos os jogos, só quando a lista da RSSSF ou a da Wikipédia confere (D-75); nas outras, a lista quando duas fontes batem no nome e nos gols (RSSSF, Wikipédia en, Wikipédia ru; as duas Wikipédias contam como duas, D-312; `explicacoes.ARTILHEIRO`). Grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR`: no mesmo clube e temporada, e entre temporadas seguidas no mesmo clube, D-313, com a grafia do transfermarkt). Autores dos gols e cartões de 2020, 2021, 2023 e 2024 pelas súmulas do transfermarkt (`fontes.sumulas_tm`; as de 2017 a 2019 vêm sem os lances), casadas pelo par e pelo placar.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2004, 2011.
- **Edições sem tabela para conferir** (13): 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2006.
- **Edições com menos jogos que o esperado:** 1997 (22 de 156), 1998 (44 de 132), 1999 (80 de 132), 2000 (75 de 162), 2001 (5 de 90), 2002 (11 de 132), 2003 (32 de 240), 2006 (28 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 146 | 28% | 0% | 93% | 0% | 0% | 0% | 2% | 0.0 |
| 2000s | 10 | 841 | 56% | 0% | 69% | 0% | 0% | 6% | 17% | 0.0 |
| 2010s | 10 | 1132 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 841 | 100% | 0% | 100% | 0% | 0% | 25% | 98% | 2.3 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 12 clubes
- 1993 a 1994: 16 clubes
- 1995: 15 clubes
- 1996: 16 clubes
- 1997: 13 clubes
- 1998 a 1999: 12 clubes
- 2000 a 2001: 10 clubes
- 2002: 12 clubes
- 2003: 16 clubes
- 2004 a 2005: 10 clubes
- 2006: 12 clubes
- 2007 a 2008: 11 clubes
- 2009: 10 clubes
- 2010: 9 clubes
- 2011: 11 clubes
- 2012: 13 clubes
- 2013 a 2016: 10 clubes
- 2017 a 2019: 8 clubes
- 2020 a 2023: 10 clubes
- 2024 a 2026: 12 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2026: Ligai Olii <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1992: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1993 a 1994: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1995: pontos corridos, 15 clubes (sem jogos: só a tabela final)
- 1996: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1997: pontos corridos, 13 clubes (jogos incompletos)
- 1998 a 1999: pontos corridos, 12 clubes (jogos incompletos)
- 2000 a 2001: pontos corridos, 10 clubes (jogos incompletos)
- 2002: pontos corridos, 12 clubes (jogos incompletos)
- 2003: pontos corridos, 16 clubes (jogos incompletos)
- 2004 a 2005: pontos corridos, 10 clubes
- 2006: pontos corridos, 12 clubes (jogos incompletos)
- 2007 a 2008: pontos corridos, 11 clubes
- 2009: pontos corridos, 10 clubes
- 2010: pontos corridos, 9 clubes
- 2011: pontos corridos, 11 clubes
- 2012: pontos corridos, 13 clubes
- 2013 a 2016: pontos corridos, 10 clubes
- 2017 a 2019: pontos corridos, 8 clubes
- 2020 a 2021: pontos corridos, 10 clubes
- 2022 a 2023: fase regular em turno e returno (10 clubes), fase final em dois grupos (título, 5 clubes; rebaixamento, 5) em turno único, com os pontos da fase regular
- 2024 a 2026: pontos corridos, 12 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2022: Fase regular (liga); Fase final (grupos, 2 grupos)
- 2023: Fase regular (liga); Fase final (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições

**Observações das edições:**

- 1992: o Khosilot Parkhar (o Hosilot Farkhor) e o Ravshan Kulyab (o Ravshan Kulob) desistiram no meio do campeonato, por razões políticas, depois de 10 jogos (RSSSF: "withdrew because of political reasons"; a guerra civil adiou o campeonato de outono e primavera planejado para 1992/93); a RSSSF só tem a tabela final
- 1993: a RSSSF só tem a tabela final; a tabela da RSSSF dá 30 jogos ao Khulbuk Vose (o Hulbuk Vose), mas 7-6-15 somam 28, e a soma da tabela tem 2 vitórias a mais que derrotas (205 e 203): faltam 2 derrotas do Khulbuk, provavelmente dois jogos dados aos adversários; a Wikipédia dá 28 jogos com os mesmos números; fica a tabela da RSSSF como está
- 1994: dois pontos por vitória (RSSSF: "two points for win that year"); a RSSSF só tem a tabela final
- 1995: campeão: o Pamir Dushanbe (1º, 67 pontos), como a lista de campeões da RSSSF, a Wikipédia (o artigo da temporada e a lista de campeões) e a tabela; a página da temporada da RSSSF (taji95) põe "(champion)" no Sitora Dushanbe, que foi 3º (decisão do Guilherme de 23/12/2026); a RSSSF só tem a tabela final
- 1996: o Pamir Dushanbe deixou de existir (RSSSF: "does not exist anymore, all players moved to Uzbekistan"); o Dinamo Dushanbe, campeão, era um clube novo ("a completely new club based on the Department of the Interior"); a RSSSF só tem a tabela final
- 1997: o Pofanda (o Bofanda Dushanbe) e o Bokhtar Pyanj (o Bokhtar Panj) desistiram no 2º turno e tiveram todos os jogos dados aos adversários (RSSSF: "had all their matches awarded against them (including the head-to-head game)"); a RSSSF só tem 5 rodadas soltas
- 1998: o Bakhtiyer Pyanj (o Bokhtar Panj) foi desclassificado depois da 14ª rodada, por não pagar a taxa de inscrição (RSSSF); a RSSSF só tem parte dos jogos ("Only some results available"); o Khujand "bt" Vakhsh dos jogos adiados entra com o vencedor e sem os gols (regra comum de 02/01/2027)
- 1999: a RSSSF só tem parte dos jogos ("Known results"); os 10 resultados sem placar das 14ª e 15ª rodadas ("bt.", "lt.") entram com o vencedor e sem os gols (regra comum de 02/01/2027); 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2000: o Saddam Sarband foi retirado no fim do 2º turno, por não pagar uma multa, e o Umed Dushanbe entrou no lugar dele, fora de concurso ("hors-concours"), só nos 3º e 4º turnos (RSSSF: "Umed Dushanbe were admitted instead, though they play hors-concours"); a tabela final é a da RSSSF (decisão do Guilherme de 23/12/2026), com o Umed em 18 jogos e sem os do Saddam; a RSSSF só tem parte dos jogos ("Known results", das rodadas 19 a 36)
- 2001: o Ravshan Kolob (o Ravshan Kulob) e o Lokomotiv Dushanbe desistiram antes do campeonato, por problemas financeiros, e foram trocados pelo Bofanda Dushanbe e pelo Poisk Dushanbe (RSSSF); a RSSSF só tem a 8ª rodada
- 2002: a RSSSF só tem as rodadas 16 e 17
- 2003: a RSSSF só tem as rodadas 1 a 4
- 2004: o Safarbek Karimov Gozimalik (o Khuja Karim Gozimalik) desistiu depois da 22ª rodada, e os jogos seguintes dele foram dados aos adversários; o FK Uroteppa (o Istaravshan) foi excluído depois da 31ª rodada, por faltar a dois jogos; o Aviator (o Parvoz) mudou de Chkalovsk para Bobojon Ghafurov no começo da temporada (RSSSF); a RSSSF tem os jogos por rodada, sem as datas, e 4 resultados sem placar, que entram com o resultado e sem os gols (regra comum de 02/01/2027; 16ª rodada: Aviator "drw" Vahsh; 32ª: Regar-TadAZ "bt." Hujand, CSKA "bt." Aviator, Danghara "lt." Vahsh; a tabela fecha nos jogos, vitórias, empates e derrotas); na 36ª, Uroteppa x Safarbek Karimov foi dado como derrota aos dois ("Awarded 0-3 against both"), sem placar; a tabela da RSSSF conta o Uroteppa x Safarbek Karimov da 36ª rodada (derrota dada aos dois, "Awarded 0-3 against both") com 3 gols contra cada um; o jogo fica sem placar (D-229), e a tabela dos jogos dá 3 gols contra a menos ao Istaravshan (62 x 65) e ao Khuja Karim Gozimalik (176 x 179); fica a tabela da RSSSF; 5 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 5 sem data
- 2005: o BDA Dushanbe (o Varzob) e o FK Uroteppa (o Istaravshan) desistiram antes do campeonato (RSSSF)
- 2006: a RSSSF só tem parte dos jogos; o Regar-TadAZ "bt" CSKA de dezembro ("[Dec ?]") entra com o vencedor, sem os gols e sem a data (regra comum de 02/01/2027); 3 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 3 sem data; 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2007: o Hosilot Danghara desistiu antes do campeonato (RSSSF: "withdrew before start of championship"); 11 clubes, cada um com uma rodada de folga; 44 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 44 sem data; 20 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2008: o Hima Dushanbe desistiu antes da temporada; o CSKA Pamir e o Saroykamar desistiram em novembro, e os jogos restantes deles foram dados 0-3 contra eles (RSSSF); 3 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 3 sem data; 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2009: o Spitamen Navkat desistiu depois do 1º turno, e os jogos restantes dele foram dados 0-3 contra ele (RSSSF: "all remaining matches are awarded 0-3 against them")
- 2010: 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2011: a RSSSF só tem a tabela: os jogos são os do ogol (quatro turnos, 40 rodadas); o ogol põe dois jogos do mesmo clube no mesmo dia em três casos (CSKA Pamir em 26/5, Shodmon em 28/5 e em 13/11): datas erradas do ogol, sem outra fonte para corrigir; os jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 3 clubes: Barkchi Hisor (o Energetik) 79-63 nos jogos e 78-64 na tabela; Khayr Vahdat 16-3-21 e 59-63 x 17-3-20 e 61-59; CSKA Pamir 17-4-19 e 68-68 x 16-4-20 e 65-69; a busca dos placares mostra que a tabela fecha com o CSKA Pamir 3-0 Khayr de 19/10 como 0-1 e mais um jogo do Khayr com o Energetik trocado (três combinações possíveis), mas não há outra fonte com os jogos (a RSSSF só tem a tabela, a Wikipédia não tem a matriz): ficam os placares do ogol
- 2012: um jogo foi dado como derrota aos dois clubes (RSSSF: "2 more losses than wins as one match was awarded a 0-0 loss to both clubs"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2013: o Pandzhsher (o Panjsher Balkh) desistiu, e todos os resultados dele foram anulados (RSSSF: "withdrew; all results annulled"): os jogos anulados ficam fora da tabela e do pacote (decisão do Guilherme de 23/12/2026); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2014: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015: a matriz da Wikipédia dá Daleron-Uroteppa 0-3 Khayr Vahdat (a RSSSF e o ogol, 3-0) e Khayr Vahdat 3-0 Barkchi Hisor (a RSSSF, 1-0); fica a RSSSF, que fecha a tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2016: a matriz da Wikipédia dá Khayr Vahdat 0-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2017: a tabela da Wikipédia dá ao Hosilot Farkhor 17-55 (a RSSSF, 16-52, que fecha com os jogos); o ogol dá Istiqlol 5-4 CSKA Pamir em 25/11 (a RSSSF e a matriz da Wikipédia, 2-0): fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: o Vakhsh passou a se chamar Khatlon, quando a cidade de Qurghonteppa passou a se chamar Bokhtar; o Barki (o Barkchi) mudou de Dushanbe para Hisor (RSSSF); o ogol dá o outro mando, com o placar espelhado, em 5 jogos (Istiqlol x Regar-TadAZ em 1/4, Istiqlol x Kuktosh em 4/4, Vakhsh x Istiqlol em 19/8, Istiqlol x CSKA Pamir e Kuktosh x Regar-TadAZ em 7/11); a lista da RSSSF e as matrizes da Wikipédia (3 turnos, em duas matrizes) têm os mesmos jogos de cada mando, menos um (a matriz dá Istiqlol 3-1 Vakhsh; a RSSSF, Vakhsh 0-1 Istiqlol): fica a RSSSF, que fecha a tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: a RSSSF e o ogol dão os três jogos entre Istiqlol e Vakhsh (Khatlon) na casa do Istiqlol (3-1, 5-0 e 2-2); a matriz da Wikipédia põe o 2-2 na casa do Vakhsh: fica a RSSSF, com o ogol; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: o ogol tem 7 placares diferentes da RSSSF, quase todos trocados entre os jogos do mesmo par (Istiqlol 7-0 Dushanbe-83 em 8/4 e Dushanbe-83 1-2 Istiqlol em 4/10 no ogol estão nas datas trocadas); fica a RSSSF, que fecha a tabela e bate com a matriz da Wikipédia nos 90 jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols e cartões das súmulas do transfermarkt em 87 de 90 jogos (263 gols, 321 cartões); 3 jogo(s) sem súmula que feche com o placar
- 2021: temporada em três turnos (27 rodadas); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols e cartões das súmulas do transfermarkt em 134 de 135 jogos (362 gols, 626 cartões); 1 jogo(s) sem súmula que feche com o placar
- 2022: a tabela da fase regular da Wikipédia dá ao Ravshan Kulob 19-16 (a RSSSF, 20-17) e ao Ravshan Zafarobod 20-35 (a RSSSF, 19-34); a matriz dá Ravshan Kulob 3-0 Regar-TadAZ (a RSSSF, 2-0, com os dois autores); fica a RSSSF, que fecha as tabelas; classificação: o grupo do título (1º ao 5º) e o do rebaixamento (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2023: classificação: o grupo do título (1º ao 5º) e o do rebaixamento (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; autores dos gols e cartões das súmulas do transfermarkt em 107 de 110 jogos (262 gols, 439 cartões); 3 jogo(s) sem súmula que feche com o placar
- 2024: o Khatlon voltou ao nome Vakhsh (RSSSF: "Xatlon reverted to their former name Vahsh"); a tabela da Wikipédia dá ao Istiqlol 59-11 (a RSSSF, 62-11) e ao Eskhata 34-31 (a RSSSF, 34-34), e a matriz dá CSKA Pamir 5-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF, que fecha a tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); autores dos gols e cartões das súmulas do transfermarkt em 132 de 132 jogos (339 gols, 553 cartões)
- 2025: a matriz da Wikipédia dá Regar-TadAZ 2-1 FK Khujand (a RSSSF e o ogol, 1-0, com o autor do gol); fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2026: a Wikipédia põe o Ravshan Kulob em 6º, o Vakhsh em 7º e o Barkchi em 8º (os três com 30 pontos); a RSSSF os ordena pelo confronto direto (Vakhsh 7, Barkchi 5, Ravshan 4 pontos entre eles): fica a ordem da RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Istiqlol: 15
- Regar-TadAZ: 7
- Vakhsh Bokhtar: 3
- Varzob Dushanbe: 3
- Pamir Dushanbe: 2
- Sitora Dushanbe: 2
- Ravshan Kulob: 2
- Dinamo Dushanbe: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1992 | Pamir Dushanbe | Regar-TadAZ |
| 1993 | Sitora Dushanbe | Pamir Dushanbe |
| 1994 | Sitora Dushanbe | Pamir Dushanbe |
| 1995 | Pamir Dushanbe | Istaravshan |
| 1996 | Dinamo Dushanbe | Sitora Dushanbe |
| 1997 | Vakhsh Bokhtar | Hulbuk Vose |
| 1998 | Varzob Dushanbe | FK Khujand |
| 1999 | Varzob Dushanbe | Khuja Karim Gozimalik |
| 2000 | Varzob Dushanbe | Regar-TadAZ |
| 2001 | Regar-TadAZ | Panjsher Balkh |
| 2002 | Regar-TadAZ | FK Khujand |
| 2003 | Regar-TadAZ | FK Khujand |
| 2004 | Regar-TadAZ | Vakhsh Bokhtar |
| 2005 | Vakhsh Bokhtar | Regar-TadAZ |
| 2006 | Regar-TadAZ | Hima Dushanbe |
| 2007 | Regar-TadAZ | Parvoz Bobojon Ghafurov |
| 2008 | Regar-TadAZ | Parvoz Bobojon Ghafurov |
| 2009 | Vakhsh Bokhtar | Regar-TadAZ |
| 2010 | Istiqlol | Regar-TadAZ |
| 2011 | Istiqlol | Regar-TadAZ |
| 2012 | Ravshan Kulob | Regar-TadAZ |
| 2013 | Ravshan Kulob | Istiqlol |
| 2014 | Istiqlol | Khayr Vahdat |
| 2015 | Istiqlol | FK Khujand |
| 2016 | Istiqlol | Hosilot Farkhor |
| 2017 | Istiqlol | FK Khujand |
| 2018 | Istiqlol | FK Khujand |
| 2019 | Istiqlol | FK Khujand |
| 2020 | Istiqlol | FK Khujand |
| 2021 | Istiqlol | FK Khujand |
| 2022 | Istiqlol | Ravshan Kulob |
| 2023 | Istiqlol | Ravshan Kulob |
| 2024 | Istiqlol | FK Khujand |
| 2025 | Istiqlol | Vakhsh Bokhtar |
| 2026 | Istiqlol | Regar-TadAZ |

**Rebaixados marcados na classificação:** 31 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Guardia Dushanbe (2), Hosilot Farkhor (2), Panjsher Balkh (2), Kuktosh Rudaki (2), Istaravshan (2017) (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tjk-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **2006 · 1:** «Week 1 [Apr 23]» → «Week 1»: a "Week 1 [Apr 23]" da RSSSF lista 9 jogos, com o Saroykamar, o Hujand, o Dinamo, o Olimi Karimzod, o Oriyono, o Parvoz e o TojikTelecom duas vezes: são jogos de mais de uma rodada sob a mesma data; os 9 ficam sem a data
- **2014 · 1:** «[Oct 15
Regar-TadAZ» → «[Oct 15]
Regar-TadAZ»: a data "[Oct 15" da 12ª rodada sem o "]": a leitura tomava a linha seguinte (Regar-TadAZ 3-0 Vahsh) como autores do jogo de cima e perdia o jogo; com ele, a tabela da RSSSF fecha
- **2017 · 1:** «Istiqlol     6-0 Barki» → «Barki        0-6 Istiqlol»: mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do Istiqlol); a tabela não muda
- **2017 · 2:** «Barki        2-2 Istiqlol» → «Istiqlol     2-2 Barki»: mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do Istiqlol); a tabela não muda
- **2017 · 3:** «Regar-TadAZ  0-0 Istiqlol» → «Istiqlol     0-0 Regar-TadAZ»: mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do Istiqlol); a tabela não muda
- **2017 · 4:** «Istiqlol     5-1 Vahsh» → «Vahsh        1-5 Istiqlol»: mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do Istiqlol); a tabela não muda
- **2026 · 1:** «11.Parvoz (Bobojon Ghafurov)» → «10.Parvoz (Bobojon Ghafurov)»: a tabela da RSSSF numera o Parvoz (18 pontos) como 11º, acima do Sardor (17 pontos), numerado 10º e marcado para a repescagem ("Relegation Playoff", a vaga do 11º): as posições estão trocadas; a tabela da Wikipédia dá o Parvoz em 10º e o Sardor em 11º
- **2026 · 2:** «10.Sardor (Tursunzoda)» → «11.Sardor (Tursunzoda)»: a tabela da RSSSF numera o Parvoz (18 pontos) como 11º, acima do Sardor (17 pontos), numerado 10º e marcado para a repescagem ("Relegation Playoff", a vaga do 11º): as posições estão trocadas; a tabela da Wikipédia dá o Parvoz em 10º e o Sardor em 11º

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 13)

- **1993:** a tabela da RSSSF dá 30 jogos ao Khulbuk Vose (o Hulbuk Vose), mas 7-6-15 somam 28, e a soma da tabela tem 2 vitórias a mais que derrotas (205 e 203): faltam 2 derrotas do Khulbuk, provavelmente dois jogos dados aos adversários; a Wikipédia dá 28 jogos com os mesmos números; fica a tabela da RSSSF como está
- **2004:** a tabela da RSSSF conta o Uroteppa x Safarbek Karimov da 36ª rodada (derrota dada aos dois, "Awarded 0-3 against both") com 3 gols contra cada um; o jogo fica sem placar (D-229), e a tabela dos jogos dá 3 gols contra a menos ao Istaravshan (62 x 65) e ao Khuja Karim Gozimalik (176 x 179); fica a tabela da RSSSF
- **2011:** os jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 3 clubes: Barkchi Hisor (o Energetik) 79-63 nos jogos e 78-64 na tabela; Khayr Vahdat 16-3-21 e 59-63 x 17-3-20 e 61-59; CSKA Pamir 17-4-19 e 68-68 x 16-4-20 e 65-69; a busca dos placares mostra que a tabela fecha com o CSKA Pamir 3-0 Khayr de 19/10 como 0-1 e mais um jogo do Khayr com o Energetik trocado (três combinações possíveis), mas não há outra fonte com os jogos (a RSSSF só tem a tabela, a Wikipédia não tem a matriz): ficam os placares do ogol
- **2015:** a matriz da Wikipédia dá Daleron-Uroteppa 0-3 Khayr Vahdat (a RSSSF e o ogol, 3-0) e Khayr Vahdat 3-0 Barkchi Hisor (a RSSSF, 1-0); fica a RSSSF, que fecha a tabela
- **2016:** a matriz da Wikipédia dá Khayr Vahdat 0-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF
- **2017:** a tabela da Wikipédia dá ao Hosilot Farkhor 17-55 (a RSSSF, 16-52, que fecha com os jogos); o ogol dá Istiqlol 5-4 CSKA Pamir em 25/11 (a RSSSF e a matriz da Wikipédia, 2-0): fica a RSSSF
- **2019:** a RSSSF e o ogol dão os três jogos entre Istiqlol e Vakhsh (Khatlon) na casa do Istiqlol (3-1, 5-0 e 2-2); a matriz da Wikipédia põe o 2-2 na casa do Vakhsh: fica a RSSSF, com o ogol
- **2018:** o ogol dá o outro mando, com o placar espelhado, em 5 jogos (Istiqlol x Regar-TadAZ em 1/4, Istiqlol x Kuktosh em 4/4, Vakhsh x Istiqlol em 19/8, Istiqlol x CSKA Pamir e Kuktosh x Regar-TadAZ em 7/11); a lista da RSSSF e as matrizes da Wikipédia (3 turnos, em duas matrizes) têm os mesmos jogos de cada mando, menos um (a matriz dá Istiqlol 3-1 Vakhsh; a RSSSF, Vakhsh 0-1 Istiqlol): fica a RSSSF, que fecha a tabela
- **2020:** o ogol tem 7 placares diferentes da RSSSF, quase todos trocados entre os jogos do mesmo par (Istiqlol 7-0 Dushanbe-83 em 8/4 e Dushanbe-83 1-2 Istiqlol em 4/10 no ogol estão nas datas trocadas); fica a RSSSF, que fecha a tabela e bate com a matriz da Wikipédia nos 90 jogos
- **2022:** a tabela da fase regular da Wikipédia dá ao Ravshan Kulob 19-16 (a RSSSF, 20-17) e ao Ravshan Zafarobod 20-35 (a RSSSF, 19-34); a matriz dá Ravshan Kulob 3-0 Regar-TadAZ (a RSSSF, 2-0, com os dois autores); fica a RSSSF, que fecha as tabelas
- **2024:** a tabela da Wikipédia dá ao Istiqlol 59-11 (a RSSSF, 62-11) e ao Eskhata 34-31 (a RSSSF, 34-34), e a matriz dá CSKA Pamir 5-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF, que fecha a tabela
- **2025:** a matriz da Wikipédia dá Regar-TadAZ 2-1 FK Khujand (a RSSSF e o ogol, 1-0, com o autor do gol); fica a RSSSF
- **2026:** a Wikipédia põe o Ravshan Kulob em 6º, o Vakhsh em 7º e o Barkchi em 8º (os três com 30 pontos); a RSSSF os ordena pelo confronto direto (Vakhsh 7, Barkchi 5, Ravshan 4 pontos entre eles): fica a ordem da RSSSF

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 2)

- **2014 · Istaravshan:** [clube = Daleron-Uroteppa] o ogol dá o mesmo código (314221) ao Daleron-Uroteppa de 2014 e 2015 e ao Istaravshan (2017), de 2019 em diante, e chama os dois de "Istaravshan"; a RSSSF ("Daleron-Öroteppa Istaravshan") e a Wikipédia (o artigo "FK Daleron-Uroteppa": formado pelos jogadores que saíram do FK Istaravshan, ficou com a vaga dele na liga) o separam (clubes_tjk.py)
- **2015 · Istaravshan:** [clube = Daleron-Uroteppa] o ogol dá o mesmo código (314221) ao Daleron-Uroteppa de 2014 e 2015 e ao Istaravshan (2017), de 2019 em diante, e chama os dois de "Istaravshan"; a RSSSF ("Daleron-Öroteppa Istaravshan") e a Wikipédia (o artigo "FK Daleron-Uroteppa": formado pelos jogadores que saíram do FK Istaravshan, ficou com a vaga dele na liga) o separam (clubes_tjk.py)

### Identidade dos clubes

Regras em `coleta/tjk-1/clubes_tjk.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Tajiquistão (Higher League, Ligai Olii): cada grafia de cada fonte (RSSSF, ogol,
Wikipédia, lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia inglesa da Wikipédia (Istiqlol, FK Khujand, Ravshan Kulob, Regar-TadAZ),
sem patrocinador e sem o "FK"/"FC" (menos no FK Khujand e no FK Danghara, em que o nome é o da cidade), com a cidade
quando o nome sozinho é genérico ou já existe em outro país ou no banco (Pakhtakor Proletarsk: há o Pakhtakor do
Uzbequistão; Dinamo Dushanbe, CSKA Dushanbe, Lokomotiv Dushanbe, Energetik: há outros em outros países; Zarafshon
Panjakent: há o Zarafshon Navoiy do uzb-1). As grafias mudam de época para época: a RSSSF usa a transliteração russa até
os anos 2000 (Kurgan-Tyube, Khodjent, Kulyab, Ura-Tyube, Pyanjsher), a tajique latina depois (Qurghonteppa, Hujand,
Kulob, Istaravshan) e, de 2020 em diante, letras tajiques (Xujand, Xuçand, Kölob, Kūlob, Duşanbe, Barqcī); o ogol
escreve "Istiklol", "Khosilot Farkhor", "CSKA Pomir". A chave tira os diacríticos, a cidade entre parênteses e o
"FK"/"FC".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tjk-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas das
páginas da RSSSF ("Name changes before or during season", "renamed", "reverted to"), pelo artigo ligado a cada linha das
tabelas da Wikipédia (casado com a tabela da RSSSF pelos números) e pelo código do clube no ogol:
- troca de nome, o mesmo clube:
  - Vakhsh Bokhtar = Vakhsh Kurgan-Tyube = Stroitel Kurgan-Tyube (1993: "Vakhsh Kurgan-Tyube became Stroitel"; 1994:
    "Stroitel Kurgan-Tyube became Vakhsh") = Nuri Vakhsh (1999; a Wikipédia liga a linha ao Vakhsh) = Vahsh
    Qurghonteppa = Khatlon/Xatlon Bokhtar (de 2018 a 2023: o artigo "Vakhsh Bokhtar", "formerly known as Khatlon Bokhtar",
    renomeado FC Khatlon em 6/2/2018; a cidade de Qurghonteppa passou a se chamar Bokhtar em 2018) = Vahsh/Vaxsh Boxtar
    (de 2024 em diante); ≠ "SKA Hatlon Farhor" (2003, de Farkhor);
  - FK Khujand = Khodjent = Hojent (1994) = Mekhnat Hojent (1995: "Hojent became Mekhnat Hojent") = Khojent (1996:
    "Mekhnat Khojent reverted to Khojent") = FC Khudjand = FK Hujand = FC Xujand/FK Xuçand;
  - Regar-TadAZ = Regar Tursunzade (1995: "Regar Tursunzade became Regar-Tadaz Tursunzade");
  - Shodmon Hisor = Shodmon Ghissar = F.Saidov Ghissar (1995: "Shodmon Ghissar became F.Saidov"; 1996: "F.Saidov
    Ghissar reverted to Shodmon Ghissar");
  - Hosilot Farkhor = Khosilot Parkhar (Пархар é o nome russo de Farkhor) = Parkhar (1995: "Khosilot Parkhar became
    Parkhar") = Farkhor Farkhor (1997) = SKA Hatlon Farhor (2003) = Hosilot/Khosilot Farxor: as tabelas da Wikipédia ligam
    todas essas linhas ao artigo "Khosilot Farkhor" (o "Hosilot Farkhor", "a professional football club from Farkhor");
  - Ravshan Kulob = Ravshan Kulyab/Kolob (1992 a 2000) = Ansol Kolob (2002) = Olymp/Olimp-Ansol Kulob (2003 e 2004): o
    artigo "Ravshan Kulob" ("formed in 1965 as FK Ansol Kulob ... renamed FK Olimp-Ansol Kulob in 2003, before changing
    to its current name in 2005"), e as tabelas da Wikipédia de 2002 a 2005 ligam o "Ansol Kulob" ao Ravshan;
    ≠ Ravshan Zafarobod (2022, outro clube, de Zafarobod);
  - Istaravshan = Istravshan Ura-Tyube (1992 a 1999) = Istravshan Uroteppa (2003) = FK Uroteppa (2004: "Istravshan
    Uroteppa renamed FK Uroteppa") = Istaravshan (2012 e 2013): o artigo "FC Istaravshan" dá os nomes em sequência
    ("1992–1995: Istaravshan; 1999: Istaravshan; 2004: Uroteppa; 2009–: Istaravshan"); a volta de 2017 é outro clube
    (refundação, abaixo); ≠ Daleron-Uroteppa (2014 e 2015: "formed of the players who left FK Istaravshan", que "were
    awarded their place in the Tajik League" quando o Istaravshan fechou; vaga transferida, outro clube);
  - Panjsher Balkh = SKA-Panjsher/"SKA Pyanjsher" (1997; nos jogos de 1997, também só "SKA") = Panjsher/Pyanjsher
    Kolkhozabad = Pandzhsher (Dzhaloliddin Balkh) = Panjsher (Balx): Kolkhozabad passou a se chamar Jaloliddin Balkhi
    (Balkh); o artigo "FC Panjshir" ("made their debut in the Tajik League under the name SKA-Panjsher. From 1998 to 2003
    the club used the name Panjsher");
  - Hulbuk Vose = Khulbuk Vose (1993 a 1996) = Ranjbar Vose/Vosse (1997 a 1999): o artigo "FC Hulbuk" ("founded in the
    town of Vose in 1992 ... In 1997, the club changed its name to Randzhbar Vose"); o FC Hulbuk de 2025 é outro clube
    (refundação, abaixo); ≠ Fayzkand Hulbuk (de 2020 a 2023, outro clube);
  - Varzob Dushanbe = BDA Dushanbe (2002 a 2004): o artigo "Varzob Dushanbe" ("Formed in 1996 as Varzob Dushanbe, the
    club changed to their current name [BDA] in 2001"), e as tabelas da Wikipédia de 2002 a 2004 ligam o BDA a ele;
  - Parvoz Bobojon Ghafurov = Aviator Chkalovsk (2003) = Aviator Bobojon Gafurov (2004: "Aviator relocated from Chkalovsk
    to neighboring Bobojon Gafurov early in the season") = Parvoz (de 2005 em diante): o artigo "Parvoz Bobojon Ghafurov"
    ("founded in 2001 as Aviator Chkalovsk ... Aviator moved to Ghafurov, were renamed Parvoz"); a mudança para a cidade
    vizinha foi no meio da temporada, sem venda da vaga;
  - Barkchi Hisor = Energetik Dushanbe (de 2007 a 2014) = Barki Tajik Dushanbe (2015 a 2017) = Barki (Gusar/Hisor, 2018)
    = Barqchi Hisor (de 2024 em diante): o artigo "Barkchi Hisor" ("Prior to the 2015 Tajik Season, Energetik Dushanbe
    were renamed Barqi Tojik Hisor"), e as tabelas da Wikipédia de 2009 e de 2015 a 2018 ligam as linhas aos dois
    artigos, que são o mesmo; a mudança para Hisor (a 20 km de Dushanbe) veio com a troca de nome, sem venda da vaga;
  - CSKA Pamir Dushanbe = SKA Pamir Dushanbe (de 1998 a 2006; nos jogos de 1998, também "Pamir") = CSKA Pomir (2007 a
    2009) = SSKA Pomir/Pamir (2010 e 2011) = KMVA Pomir (2012 a 2019) = KMVA (de 2020 em diante): o artigo "CSKA Pamir
    Dushanbe" ("Sometime in 1997 the club was recreated under aegis of the Ministry of Defense") e as tabelas da Wikipédia;
  - Dinamo Dushanbe = o Dinamo campeão de 1996 ("a completely new club based on the Department of the Interior", RSSSF
    1996) = o Dinamo de 2003, 2006, 2007 e 2008: o artigo "Dynamo Dushanbe" ("In 2007, Dynamo Dushanbe merged with
    Oriyono Dushanbe, keeping their name"; a fusão fica com o nome e a história do Dinamo); ≠ Oriyono Dushanbe (Oriyon,
    2003 e 2006; a RSSSF de 2007 diz "Oriyono Dushanbe were renamed Dinamo Dushanbe", mas em 2006 os dois jogaram a
    liga, e o artigo fala em fusão);
  - Sitora Dushanbe = "Khitora Dushanbe" (1992: a Wikipédia liga a linha ao Sitora; Ситора);
  - Saddam Sarband = Saddam Fayzali (1996) = Saddam-Faizali Sarband (1997) = Saddam Sarband (1998) = Saddam Surband
    Kurgan-Tyube (1999): o mesmo nome, Sarband fica ao lado de Qurghonteppa; a Wikipédia liga as linhas de 1997 a 1999
    ao mesmo artigo ("Saddam-Faizali Sarband");
  - Bofanda Dushanbe = Bofanda (1996) = Pofanda Dushanbe (1997; nos jogos de 1997, "Bofanda");
  - Bokhtar Panj = Bokhtar Pyandzh (1993) = Bokhtar (1996) = Bokhtar Pyanj (1997) = Bakhtiyer Pyanj (1998: a 1ª rodada da
    RSSSF dá "Bokhtar Pyanj" e a tabela "Bakhtiyer Pyanj", o mesmo clube; Pyandzh = Pyanj = Panj);
  - Khuja Karim Gozimalik = Khoja Karimov Gazimalik (1998) = Khuja Karim Gazimalik/Gozimalik (1999 a 2002) = Safarbek
    Karim Gozimalik (2003) = Safarbek Karimov Gozimalik (2004: "Safarbek Karimov is owned by the President of Tajikistan
    Football Federation Huja Karimov"); confirmado em 24/12/2026 pela "История футбольных клубов"
    (lena-dvorkina.narod.ru, Tajik.html, cópia do Archive de 13/08/2016): um clube só, «Сафарбек Каримов» (Гозималик)
    1998-2004, com o nome «Худжа Каримов» de 1998 a 2002 e «Сафарбек Каримов» em 2003 e 2004;
  - Umed Dushanbe = Samar-Umed Dushanbe (2003); confirmado em 24/12/2026 pela Wikipédia em tajique ("Самар-Умед"):
    "Соли 2003 номи худро ба «Самар-Умед» Душанбе иваз кард" (em 2003 trocou o nome para Samar-Umed);
  - Hima Dushanbe = HIMA Dushanbe; Saroykamar Panj = FK Saroy-Kamar; Guardia Dushanbe = Gvardia (Wikipédia 2009);
    Khayr Vahdat = Xayr Vahdat; Kuktosh Rudaki = Köktosh (Rödaki) = Kuktoş (Rudaki); Eskhata Khujand = Esxata Xujand;
    Dushanbe-83 = Duşanbe-83 (2020) = Duşanbe (2021).
- mudança de cidade, o mesmo clube (D-29 a 1, com a cidade de cada época na observação da classificação,
  explicacoes.CIDADE_EPOCA):
  - Saykhun Chkalovsk = Saikhun Khodjent (1992, em Khujand) = Saykhun Chkalovsk (1993 a 1995, na vizinha Chkalovsk):
    decisão do Guilherme de 24/12/2026, pela Wikipédia ru ("Сайхун (футбольный клуб)": "Клуб основан не позднее 1992
    года, в котором представлял Худжанд ... В 1993-1995 годах представлял соседний Чкаловск"; "1992 — «Сайхун»
    (Худжанд). 1993-1995 — «Сайхун» (Чкаловск)") e pela "История футбольных клубов" (Tajik.html), que traz um clube
    só, «Сайхун» (Чкаловск) 1992-1995 ("1992 — по данным rsssf команда представляла Худжанд").
- refundação, outro clube (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a, e o Pamir Dushanbe, abaixo; decisão do
  Guilherme de 24/12/2026); o clube de hoje se diz o mesmo, e a nota vai na classificação dos dois
  (explicacoes.NOTA_CLUBE):
  - Istaravshan (1992 a 2013) ≠ Istaravshan (2017), de 2019 em diante: a Wikipédia ru ("Истаравшан (футбольный
    клуб)") diz "в конце 2013 года прекратил существование из-за банкротства. Место «Истаравшана» в чемпионате
    Таджикистана было передано землякам из «Далерон-Уротеппа» ... В 2017 году клуб вновь вернулся" (deixou de existir
    por falência, a vaga foi para o Daleron e o clube voltou em 2017); o artigo en: "was folded in 2013, but has since
    reformed";
  - Hulbuk Vose (1993 a 1999) ≠ Hulbuk (2005), o FC Hulbuk de 2025: as Wikipédias en ("FC Hulbuk": "at the end of the
    1999 season, the club was dissolved. It was reactivated in 2005 under its historical name") e tg ("Ҳулбук": "Пас аз
    анҷоми мавсими соли 1999, бошгоҳ барҳам дода шуд ... соли 2005 ... дубора фаъол шуд"; "2000: барҳам хурда буд")
    e o footballfacts do Ranjbar ("Ликвидирован" em 2000).
- separados:
  - Pamir Dushanbe (1992 a 1995, campeão em 1992 e 1995) ≠ CSKA Pamir Dushanbe: a RSSSF de 1996 diz que o Pamir "does not
    exist anymore, all players moved to Uzbekistan", e o artigo do CSKA Pamir diz que o clube "was dissolved" e "was
    recreated" em 1997 pelo Ministério da Defesa (refundação, outro clube pela D-29 a); a lista de campeões da RSSSF conta
    os 2 títulos do "Pomir Dushanbe" à parte; a Wikipédia dá os 2 títulos ao CSKA Pamir. Confirmado separado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Tajik.html, cópia do Archive de 13/08/2016):
    "1996 — футбольный клуб расформирован, ведущие игроки переехали в Узбекистан; 1998 — футбольный клуб воссоздан при
    спонсорстве Министерства обороны под названием ФК «СКА ПВО Памир»" (dissolvido e recriado: refundação, como o
    Kokand 1912). As Wikipédias em russo e em tajique contam a mesma linha sem a palavra "dissolvido" ("на грани
    распада", à beira do fim), mas sem fonte na seção; os 2 títulos ficam com o Pamir Dushanbe;
  - CSKA Dushanbe (SKA Dushanbe 1995 e 1996, "former D2"; CSKA Dushanbe de 2004 a 2006) ≠ CSKA Pamir Dushanbe: em 2005 e
    2006 os dois jogaram a liga; o artigo "CSKA Dushanbe" diz que ele "was merged into CSKA Pamir Dushanbe" depois de 2006
    (a fusão ficou com a história do CSKA Pamir); as tabelas da Wikipédia ligam o "SKA Dushanbe" de 1995 e 1996 ao CSKA
    Dushanbe;
  - Lokomotiv Dushanbe (1999 e 2000) ≠ Lokomotiv-Pamir (2020): o artigo "FC Lokomotiv-Pamir" diz que o Lokomotiv "were
    revived in early 1999 before again being disbanded at the end of 2000 ... were refounded again in 2008, before
    merging with Pamir in 2017 to become Lokomotiv-Pamir" (refundação e fusão com outro nome: outro clube);
  - Dushanbe-83 ≠ Eskhata Khujand: o artigo do Eskhata diz "formerly known as FC Dushanbe-83", mas em 2021 os dois
    jogaram a liga (a RSSSF tem "Duşanbe (Duşanbe)" e "Esxata (Xuçand)" na mesma tabela);
  - Pakhtakor Proletarsk (1992 a 1996) ≠ Pakhtakor Dushanbe (1994 a 1996) ≠ Pakhtakor Kabadian (1997; nos jogos de 1997,
    só "Pakhtakor"); Farrukh Hisor (2002 e 2003) ≠ Shodmon Hisor, sem fonte que ligue os dois;
  - Daleron-Uroteppa ≠ Istaravshan; Fayzkand Hulbuk ≠ Hulbuk Vose; Ravshan Zafarobod ≠ Ravshan Kulob; Sardor Tursunzoda
    (2026) ≠ Regar-TadAZ; Saroykamar Panj ≠ Bokhtar Panj.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato da RSS Tajique (1937 e de 1948 a 1991: uma liga regional, sem os clubes que jogavam as divisões soviéticas), a copa, a supercopa, a copa da federação (FFT Cup), a copa da liga, a 2ª divisão (Liga Avval / Pervaya Liga / Ligai Yakum) e a repescagem.
- **Edições sem jogos:** 5 (1992, 1993, 1994, 1995, 1996).
- **Edições sem jogos** (5): 1992, 1993, 1994, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tjk-1.md`):

- TJK1-001 (baixa) B rebaixado no campo que ficou (D-269) — 1999; 2008: RSSSF taji99: "11.Lokomotiv Dushanbe ... Relegated", "12.Nuri Vakhsh Kurgan-Tyube ... Relegated"; taji00: os dois na 1ª divisão ("NB: There is no promotion nor relegation this season. But the Federation declared that any
- TJK1-002 (baixa) B saídas da liga sem nota — 1998; 2003; 2008: RSSSF taji03: "[*] league reduced to 10 teams 2004; the clubs marked * disappeared from the top level" (os 8 marcados); taji98: "Shodmon and SKA Pamir Dushanbe were excluded from the 1999 league for not ..."; taji08: "Di
- TJK1-003 (baixa) D grafias entre temporadas (D-313) — 2020 a 2026: D-313 (02/01/2027): juntar entre temporadas quando o jogador está no mesmo clube em temporadas seguidas; os dois ficam no Istiqlol de 2020 a 2026 sem interrupção (a coleta pediu para a revisão olhar este caso) | SUGESTÃO
- TJK1-004 (baixa) D artilheiro: fonte nova (D-312) — 2016 (e 1992 a 2021): Wikipédia ru (Чемпионат Таджикистана по футболу 2016, "Бомбардиры": Манучехр Джалилов, Истиклол, 22) e Wikipédia en (2016 Tajik League, "top_goalscorer = Manuchekhr Dzhalilov (22)") batem; a en tem o artilheiro de quase 

## 10. Arquivos e comandos

Código em `coleta/tjk-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Tajiquistão no ogol ("liga-tajiquistao") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Tajiquistão para data/coleta/tjk-1/rsssf/: a lista de campeões |
| `baixar_transfermarkt.py` | Baixa do transfermarkt (competição TAD1), para data/coleta/tjk-1/transfermarkt/ (pendências de fonte de 30/12/2026): |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tjk-1/wikipedia/: |
| `baixar_wikipedia_ru.py` | Baixa da Wikipédia em russo os artigos de temporada ("Чемпионат Таджикистана по футболу <ano>", 1992 a 2026) para |
| `campeoes.py` | Campeão de cada temporada da liga do Tajiquistão pela lista da RSSSF (data/coleta/tjk-1/rsssf/tajichamp.html, de |
| `clubes_tjk.py` | Identidade dos clubes da liga do Tajiquistão (Higher League, Ligai Olii): cada grafia de cada fonte (RSSSF, ogol, |
| `explicacoes.py` | Correções e casos especiais da liga do Tajiquistão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Tajiquistão, já com o nome de exibição dos clubes (clubes_tjk.py). A |
| `importar.py` | Monta o pacote do Campeonato Tajique (tjk-1, Higher League / Ligai Olii) em data/coleta/tjk-1/pacote/. Cópia |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Tajiquistão (data/coleta/tjk-1/rsssf/, pasta tablest/ da RSSSF; a temporada de |
| `parte2.py` | Temporadas da liga do Tajiquistão em fases, pela página da RSSSF: 2022 e 2023 (decisão do Guilherme de 23/12/2026: |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tjk-1.md) a partir do pacote e de data/coleta/tjk-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tjk-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tjk-1/`.
- Pacote: `data/coleta/tjk-1/pacote/`; relatório: `docs/coleta/tjk-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tjk-1/baixar_ogol.py
python coleta/tjk-1/baixar_rsssf.py
python coleta/tjk-1/baixar_transfermarkt.py
python coleta/tjk-1/baixar_wikipedia.py
python coleta/tjk-1/baixar_wikipedia_ru.py
python coleta/tjk-1/importar.py
python coleta/tjk-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tjk-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


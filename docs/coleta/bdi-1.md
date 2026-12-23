# Campeonato Burundiano (1ª divisão) — coleta de dados

Gerado por `python coleta/bdi-1/importar.py`. Pacote em `data/coleta/bdi-1/pacote/`.

**Edições:** 62, de 1963 a 2025/26, como a lista de campeões da RSSSF (`buruchamp.html`, "Number of Titles (61)"): 61 com campeão e 2003 sem (interrompido em agosto, "abandoned"). Temporadas: ano civil de 1963 a 2010 (sem 1973 e 1993) e duas metades de 2010/11 a 2025/26, como os títulos das páginas da RSSSF. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A):** 1973 e 1993 ("no championship") ficam de fora; 2003 entra sem campeão, com os 7 jogos conhecidos; de 2005 a 2007 entra só a fase nacional (as ligas de Bujumbura e do Interior ficam na observação); em 2001 e 2004 a edição é a liga de Bujumbura (o campeonato do Interior de 2001 fica de fora); os rótulos são os das páginas da RSSSF (o 2010 e o 2010/11 são edições distintas); Maniema e Maniema Fantastique são um clube só, TP Bata é o Vital'ô e LLB Académic é o LLB S4A; o vice vem da RSSSF onde houver, com uma fonte só antes de 2017/18.

**Fora do pacote:** 1973, 1993, a 2026/27 (em andamento), o campeonato do Interior de 2001, as ligas de Bujumbura e do Interior de 2005 a 2007, os "Reconciliation Matches" de 2004, a copa, a supercopa, a Ligue B e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, com o vice só na nota [*2] do Vital'ô; as páginas de temporada: de 1997 a 2009 parte dos jogos e topos de tabela; a temporada inteira de 2010 em diante; de 1963 a 1996 não há página, só o campeão); ogol (Liga do Burundi: os jogos de 2017/18 a 2025/26 e 5 de 1999, para conferir data e placar); Wikipédia (a lista de campeões em inglês, e em francês em 2024/25 e 2025/26: 2ª fonte do campeão; as tabelas dos artigos de temporada em inglês ou francês: 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, com a cidade nos nomes genéricos; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/bdi-1/clubes_bdi.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória, como fecham as tabelas de 2001 em diante; 2 até 1994, sem tabela que confirme). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stella Matutina | sem jogos (só o campeão) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stella Matutina | sem jogos (só o campeão) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Espoir de Bujumbura | sem jogos (só o campeão) |
| 1970 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão e o vice) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1972 | 2 | 0 (0) | 0 | 0 | 0 / 0 | BS Dynamik | sem jogos (só o campeão e o vice) |
| 1974 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão e o vice) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Prince Louis | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão) |
| 1978 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão e o vice) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão e o vice) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão) |
| 1989 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Inter FC de Bujumbura | sem jogos (só o campeão e o vice) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1991 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Inter Star | sem jogos (só o campeão e o vice) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Inter Star | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maniema Fantastique | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só o campeão) |
| 1997 | 12 | 6 (6) | 17 | 0 | 0 / 0 | Maniema Fantastique | jogos incompletos (só os resultados que a página traz) |
| 1998 | 3 | 2 (2) | 6 | 0 | 0 / 0 | Vital'ô | jogos incompletos (só os resultados que a página traz) |
| 1999 | 4 | 6 (6) | 4 | 0 | 0 / 0 | Vital'ô | jogos incompletos (só os resultados que a página traz) |
| 2000 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Vital'ô | sem jogos (só a classificação incompleta) |
| 2001 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Prince Louis | sem jogos (só a classificação incompleta) |
| 2002 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Muzinga | sem jogos (só o campeão) |
| 2003 | 12 | 7 (7) | 11 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos: só as rodadas 1 e 11, que a página traz) |
| 2004 | 4 | 5 (5) | 9 | 0 | 0 / 0 | Athlético Olympique | jogos incompletos (só os resultados que a página traz) |
| 2005 | 8 | 1 (1) | 3 | 0 | 0 / 0 | Inter Star | jogos incompletos (só os resultados que a página traz) |
| 2006 | 4 | 3 (3) | 2 | 1 | 0 / 0 | Vital'ô | jogos incompletos (só os resultados que a página traz) |
| 2007 | 8 | 13 (13) | 12 | 0 | 0 / 0 | Vital'ô | jogos incompletos (só os resultados que a página traz) |
| 2008 | 16 | 76 (76) | 163 | 0 | 0 / 0 | Inter Star | jogos incompletos (só os resultados que a página traz) |
| 2009 | 14 | 47 (47) | 114 | 0 | 0 / 0 | Vital'ô | jogos incompletos (só os resultados que a página traz) |
| 2010 | 12 | 132 (132) | 368 | 0 | 1 / 0 | Vital'ô | pontos corridos |
| 2010/11 | 12 | 132 (132) | 362 | 1 | 1 / 0 | Athlético Olympique | pontos corridos |
| 2011/12 | 12 | 133 (133) | 324 | 0 | 1 / 0 | Vital'ô | pontos corridos |
| 2012/13 | 12 | 135 (135) | 330 | 0 | 1 / 0 | Flambeau de l'Est | pontos corridos |
| 2013/14 | 14 | 182 (182) | 421 | 0 | 1 / 0 | LLB S4A | pontos corridos |
| 2014/15 | 16 | 240 (240) | 524 | 0 | 0 / 1 | Vital'ô | pontos corridos |
| 2015/16 | 16 | 240 (240) | 512 | 0 | 1 / 0 | Vital'ô | pontos corridos |
| 2016/17 | 16 | 241 (241) | 509 | 0 | 1 / 0 | LLB S4A | pontos corridos |
| 2017/18 | 16 | 240 (240) | 591 | 0 | 1 / 0 | Le Messager de Ngozi | pontos corridos |
| 2018/19 | 16 | 240 (240) | 560 | 0 | 1 / 0 | Aigle Noir de Makamba | pontos corridos |
| 2019/20 | 16 | 240 (240) | 638 | 0 | 1 / 0 | Le Messager de Ngozi | pontos corridos |
| 2020/21 | 16 | 240 (240) | 584 | 0 | 1 / 0 | Le Messager de Ngozi | pontos corridos |
| 2021/22 | 16 | 240 (240) | 499 | 0 | 1 / 0 | Flambeau du Centre | pontos corridos |
| 2022/23 | 16 | 240 (240) | 565 | 0 | 1 / 0 | Bumamuru | pontos corridos |
| 2023/24 | 16 | 241 (241) | 589 | 0 | 1 / 0 | Vital'ô | pontos corridos |
| 2024/25 | 16 | 240 (240) | 676 | 0 | 1 / 0 | Aigle Noir de Makamba | pontos corridos |
| 2025/26 | 16 | 240 (240) | 630 | 0 | 1 / 0 | Aigle Noir de Makamba | pontos corridos |

## Conferência e correções, edição a edição

### 1963

- a RSSSF não tem página da temporada: só o campeão da lista

### 1964

- a RSSSF não tem página da temporada: só o campeão da lista

### 1965

- a RSSSF não tem página da temporada: só o campeão da lista

### 1966

- a RSSSF não tem página da temporada: só o campeão da lista

### 1967

- a RSSSF não tem página da temporada: só o campeão da lista

### 1968

- a RSSSF não tem página da temporada: só o campeão da lista

### 1969

- a RSSSF não tem página da temporada: só o campeão da lista

### 1970

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1971

- a RSSSF não tem página da temporada: só o campeão da lista

### 1972

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1974

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1975

- a RSSSF não tem página da temporada: só o campeão da lista

### 1976

- a RSSSF não tem página da temporada: só o campeão da lista

### 1977

- a RSSSF não tem página da temporada: só o campeão da lista; o Vital'ô foi desclassificado ("Vital'ô were disqualified due to 'affaire Tchambala'")

### 1978

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1979

- a RSSSF não tem página da temporada: só o campeão da lista

### 1980

- a RSSSF não tem página da temporada: só o campeão da lista

### 1981

- a RSSSF não tem página da temporada: só o campeão da lista

### 1982

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1983

- a RSSSF não tem página da temporada: só o campeão da lista

### 1984

- a RSSSF não tem página da temporada: só o campeão da lista

### 1985

- a RSSSF não tem página da temporada: só o campeão da lista

### 1986

- a RSSSF não tem página da temporada: só o campeão da lista

### 1987

- a RSSSF não tem página da temporada: só o campeão da lista

### 1988

- a RSSSF não tem página da temporada: só o campeão da lista

### 1989

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1990

- a RSSSF não tem página da temporada: só o campeão da lista

### 1991

- a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")

### 1992

- a RSSSF não tem página da temporada: só o campeão da lista

### 1994

- a RSSSF não tem página da temporada: só o campeão da lista

### 1995

- a RSSSF não tem página da temporada: só o campeão da lista

### 1996

- a RSSSF não tem página da temporada: só o campeão da lista

### 1997

- jogos incompletos (só os resultados que a página traz)
- a página só traz seis resultados de junho e o campeão (Maniema)
- a página não diz o vice (só seis jogos)

### 1998

- jogos incompletos (só os resultados que a página traz)
- a página só traz dois jogos de novembro ("possibly playoff section") e a ordem dos três primeiros (Vital'ô, Inter Star e Elite)

### 1999

- Nos dois jogos em que a RSSSF só diz quem venceu ("bt"), o ogol dá o placar: Chanic 3-0 Maniema Fantastique (volta da semifinal, 7/11) e Vital'ô 1-0 Chanic (final, 21/11); fica a RSSSF, sem placar.
- A volta da semifinal Vital'ô 1-0 Inter Star (1-1 no total) foi decidida nos pênaltis ("Vital'O won on penalties"), sem o placar dos pênaltis na página.
- jogos incompletos (só os resultados que a página traz)
- a página só traz a fase final (semifinais em ida e volta e a final); o jogo do 3º lugar (Maniema x Inter Star) não foi jogado: o Inter Star não apareceu, em protesto contra a semifinal
- ogol: 5 jogos casados (edição 90222 do ogol, 5 jogos)
- W.O./pontos para o mandante — Chanic Maniema Fantastique (1999-11-07): bt
- não jogado — Maniema Fantastique Inter Star (1999-11-14)
- W.O./pontos para o mandante — Vital'ô Chanic (1999-11-21): bt

### 2000

- a página só traz os três primeiros (Vital'ô, Atlético Olympique e Arabica) e os outros participantes: Chanic, Inter Star, Elite, Etoile Filante, Maniema/Fantastique Express, Muzinga e Prince Louis

### 2001

- a liga de Bujumbura (9 clubes, "apparently restricted to (environs of) Bujumbura"), da qual a página só traz os quatro primeiros, com os pontos; o "Championnat National pour équipes de l'Intérieur" (Muyinga FC campeão, 1-0 sobre o Delta Star na final) fica de fora, como competição paralela

### 2002

- a página só traz o campeão ("Apparently Muzinga won the league title"): o campeonato foi adiado por um conflito entre a federação e 8 clubes, e "some sort of competition may have been carried out at the end of the year"

### 2003

- liga interrompida no fim de agosto por um conflito entre a federação e os presidentes dos clubes ("league interrupted towards the end of August"), sem campeão ("abandoned")
- jogos incompletos: só as rodadas 1 e 11, que a página traz
- liga de 12 clubes de Bujumbura; o campeonato do Interior (16 clubes) não está na página; a 2ª divisão repete o FC Touba 2-0 Lorenzia da 1ª rodada

### 2004

- jogos incompletos (só os resultados que a página traz)
- a liga de Bujumbura ("presumably identical to national championship"): a página só traz cinco jogos de abril e os quatro primeiros da classificação final (11/7); os "Reconciliation Matches" de março ficam de fora

### 2005

- jogos incompletos (só os resultados que a página traz)
- fase nacional entre os quatro primeiros da liga de Bujumbura e quatro clubes do Interior, da qual a página só traz a final; a liga de Bujumbura (Ligue A, 8 clubes, com alguns jogos e o líder em maio, Prince Louis) fica de fora
- corrigido — Inter Star x Muzinga (2005-11-13): a final da fase nacional (o único jogo que a página traz; sem título de fase)

### 2006

- jogos incompletos (só os resultados que a página traz)
- fase nacional entre o campeão e o vice de Bujumbura (Vital'ô e Prince Louis) e das províncias (Freedom e Zèbres): a página traz as semifinais de ida e a final, e só o confronto das de volta; a liga de Bujumbura (Ligue A, com o Vital'ô em 1º, 26 pontos, em 29/10) fica de fora

### 2007

- jogos incompletos (só os resultados que a página traz)
- fase nacional entre os quatro primeiros do grupo de Bujumbura e do Interior (2 grupos de 4, semifinais e final); os grupos de Bujumbura (Vital'ô 1º, 34 pontos em 14 jogos) e do Interior (Wazee 1º, 25 pontos em 12 jogos) ficam de fora; as tabelas dos grupos da fase nacional não trazem os gols
- W.O./pontos para o visitante — Zèbres de Gitega Athlético Olympique (2007-09-22): lt
- W.O./pontos para o mandante — Vital'ô Musongati (2007-09-22): bt
- W.O./pontos para o visitante — Wazee de Rumonge Inter Star (2007-09-23): lt
- W.O./pontos para o visitante — Volontaires de Kanyosha Flamengo de Ngagara (2007-09-23): lt
- W.O./pontos para o visitante — Wazee de Rumonge Volontaires de Kanyosha (2007-09-30): lt
- W.O./pontos para o mandante — Inter Star Flamengo de Ngagara (2007-10-01): bt
- W.O./pontos para o mandante — Inter Star Athlético Olympique (2007-11-04): bt

### 2008

- A página traz o mesmo mandante nos dois turnos em 9 confrontos dos jogos que a página traz; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- jogos incompletos (só os resultados que a página traz)
- liga de 16 clubes e 30 rodadas: a página traz parte dos jogos, a tabela depois da 28ª rodada (só os pontos, do 4º em diante; Santos rebaixado) e os quatro primeiros da final (Inter Star 76 pontos, Vital'ô 75, Flamingo e Atlético Olympique)
- W.O./pontos para o mandante — Flamengo de Ngagara Vital'ô (2008-01-27): bt
- decidido fora de campo — Inter Star Nile Olympic (2008-08-30): Nile dns
- W.O./pontos para o mandante — Vital'ô Zèbres de Gitega (s/d): bt
- W.O./pontos para o mandante — Inter Star Olympic Star de Muyinga (s/d): bt
- W.O./pontos para o mandante — Inter Star Alsafa Onze Africain (s/d): bt
- W.O./pontos para o mandante — Vital'ô Flamengo de Ngagara (s/d): bt

### 2009

- jogos incompletos (só os resultados que a página traz)
- liga de 14 clubes e 26 rodadas: a página traz parte dos jogos até a 24ª rodada e o campeão (Vital'ô); a classificação é a tabela depois da 22ª rodada ("Reported Table (rd 22)"), a última da página
- a página não diz o vice (a última tabela é a da 22ª rodada)
- abandonado/suspenso, sem valer — Wazee de Rumonge LLB S4A (2009-03-29)
- decidido fora de campo — Inter Star Prince Louis (2009-06-28): awarded 0-3; Inter Star fielded ineligible player

### 2010

- A página traz o mesmo mandante nos dois turnos em 22 confrontos (por exemplo, Athlético Olympique x Inter Star: 1-2 na 2ª rodada e 1-0 na 21ª); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- decidido fora de campo — Inter Star Delta Star de Gatumba (2010-04-08): awarded 2-0; abandoned at 3-0 in 5' as Delta had only 6 players left (they started the match with 8)
- decidido fora de campo — Wazee de Rumonge Muzinga (2010-08-14): awarded 2-0, forfait Muzinga due to colour clash shirts

### 2010/11

- A página traz o mesmo mandante nos dois turnos em 6 confrontos; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- decidido fora de campo — Royal FC de Muramvya Prince Louis (2010-11-14): awarded 2-0, forfait Prince Louis
- decidido fora de campo — Prince Louis Union Sporting de Bujumbura (2010-12-19): awarded 0-2, forfait Prince Louis
- decidido fora de campo — Royal FC de Muramvya Académie Tchité (2011-09-17): awarded 2-0
- decidido fora de campo — Espoir de Gatumba Maniema Fantastique (2011-09-18): awarded 2-0

### 2011/12

- A página traz o mesmo mandante nos dois turnos em 1 confronto (Vital'ô x Flamengo de Ngagara); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- abandonado/suspenso, sem valer — Kamenge Académie Tchité (2012-02-11): abandoned at 0-1 in 70'
- decidido fora de campo — Vital'ô Royal FC de Muramvya (2012-04-14): awarded 2-0; originally 0-1, Royal used ineligible player
- decidido fora de campo — Royal FC de Muramvya Académie Tchité (2012-07-28): awarded 2-0

### 2012/13

- abandonado/suspenso, sem valer — LLB S4A Royal FC de Muramvya (2012-11-18): abandoned at 0-0 in 9' due to torrential rain
- abandonado/suspenso, sem valer — LLB S4A Espoir de Gatumba (2012-12-23): abandoned at 1-0 at half-time due to torrential rain
- abandonado/suspenso, sem valer — Royal FC de Muramvya Vital'ô (2013-02-23): abandoned at 0-0 in 32' after a hill near the ground collapsed

### 2013/14

- A página traz o mesmo mandante nos dois turnos em 6 confrontos; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- um jogo não foi disputado ("remaining match not played"): Les Guêpiers du Lac (o Bujumbura City) x Inter Star, que fica no pacote como não jogado
- decidido fora de campo — Inter Star Flambeau de l'Est (2014-06-21): awarded 2-0; originally 0-5, but Flambeau found guilty of arranging the result
- decidido fora de campo — Le Messager de Ngozi Flambeau de l'Est (2014-07-02): awarded 2-0; originally 1-4, but Flambeau found guilty of arranging the result
- não jogado — Bujumbura City Inter Star (2014-07-06): apparently not played

### 2014/15

- Divergências que ficam: Inter Star e Académie Tchité têm um gol contra a mais na tabela que nos jogos. É o jogo entre os dois de 17/5/2015, "apparently awarded a 0-1 loss against both": a tabela conta a derrota e um gol contra para cada um ("overall goal difference -2 due to one match being awarded a 0-1 loss against both clubs"); a soma conta a derrota sem gols.
- A página traz o mesmo mandante nos dois turnos em 1 confronto (Académie Tchité x Le Messager de Ngozi); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- tabela publicada x jogos — buru2015:24: Inter Star tabela [30, 12, 7, 11, 34, 31] jogos [30, 12, 7, 11, 34, 30] — a Wikipédia traz [30, 12, 8, 10, 34, 30]
- tabela publicada x jogos — buru2015:24: Académie Tchité tabela [30, 5, 1, 24, 18, 88] jogos [30, 5, 1, 24, 18, 87] — a Wikipédia traz [30, 5, 2, 23, 18, 87]
- decidido fora de campo — Inter Star Académie Tchité (2015-05-17): apparently awarded a 0-1 loss against both

### 2015/16

- A página traz o mesmo mandante nos dois turnos em 2 confrontos (Le Messager de Ngozi x Les Jeunes Athlétiques e Vital'ô x LLB S4A); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- decidido fora de campo — Vital'ô Flambeau de l'Est (2015-09-13): awarded 2-0, Flambeau de l Est forfeited
- decidido fora de campo — Aigle Noir de Makamba Inter Star (2015-12-12): awarded 2-0, Inter Star forfeited
- decidido fora de campo — Le Messager de Ngozi Athlético Olympique (2015-12-12): awarded 2-0, Athlético Olympique foreited

### 2016/17

- abandonado/suspenso, sem valer — Magara Star Les Lierres (2016-12-03): abandoned at 0-2 at half-time due to waterlogged pitch
- decidido fora de campo — Rusizi de Cibitoke Le Messager de Bujumbura (2016-12-11): awarded 0-2; originally 3-1

### 2017/18

- ogol: 240 jogos casados (edição 125365 do ogol, 240 jogos)

### 2018/19

- O ogol dá outra data, de uma a três semanas antes da da RSSSF, em 30 jogos das primeiras rodadas e de novembro e dezembro (mesmo mando e mesmo placar): é a data marcada antes do adiamento; fica a da RSSSF.
- A página traz o mesmo mandante nos dois turnos em 3 confrontos (Les Lierres x LLB S4A, Flambeau de l'Est x Aigle Noir de Makamba e Athlético Olympique x Vital'ô), e o ogol também: fica a página.
- ogol: 240 jogos casados (edição 133460 do ogol, 240 jogos)
- data diferente no ogol — Les Lierres x LLB S4A: RSSSF 2018-08-25, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Rukinzo x Ngozi City (Muremera): RSSSF 2018-08-25, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Flambeau de l'Est x Aigle Noir de Makamba: RSSSF 2018-08-25, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Bujumbura City x Kayanza United: RSSSF 2018-08-25, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Olympic Star de Muyinga x Le Messager de Bujumbura: RSSSF 2018-08-25, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Le Messager de Ngozi x Vital'ô: RSSSF 2018-08-26, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Flambeau du Centre x Musongati: RSSSF 2018-08-26, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Bumamuru x Athlético Olympique: RSSSF 2018-08-26, ogol 2018-08-18; fica a da RSSSF
- data diferente no ogol — Kayanza United x Ngozi City (Muremera): RSSSF 2018-10-10, ogol 2018-10-19; fica a da RSSSF
- data diferente no ogol — Bujumbura City x Aigle Noir de Makamba: RSSSF 2018-10-10, ogol 2018-10-19; fica a da RSSSF
- data diferente no ogol — Flambeau du Centre x Le Messager de Bujumbura: RSSSF 2018-08-17, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Bumamuru x Rukinzo: RSSSF 2018-08-18, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Aigle Noir de Makamba x Vital'ô: RSSSF 2018-08-18, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Kayanza United x Les Lierres: RSSSF 2018-08-18, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Athlético Olympique x Ngozi City (Muremera): RSSSF 2018-08-18, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Musongati x Olympic Star de Muyinga: RSSSF 2018-08-19, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Bujumbura City x LLB S4A: RSSSF 2018-08-19, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Le Messager de Ngozi x Flambeau de l'Est: RSSSF 2018-08-19, ogol 2018-08-04; fica a da RSSSF
- data diferente no ogol — Aigle Noir de Makamba x Flambeau du Centre: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Olympic Star de Muyinga x Bumamuru: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Ngozi City (Muremera) x Bujumbura City: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — LLB S4A x Kayanza United: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Flambeau de l'Est x Vital'ô: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Les Lierres x Le Messager de Ngozi: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Rukinzo x Athlético Olympique: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Le Messager de Bujumbura x Musongati: RSSSF 2018-08-22, ogol 2018-08-11; fica a da RSSSF
- data diferente no ogol — Vital'ô x Flambeau du Centre: RSSSF 2018-12-12, ogol 2018-11-23; fica a da RSSSF
- data diferente no ogol — LLB S4A x Le Messager de Ngozi: RSSSF 2018-12-12, ogol 2018-11-23; fica a da RSSSF
- data diferente no ogol — Le Messager de Ngozi x Rukinzo: RSSSF 2018-12-19, ogol 2018-11-30; fica a da RSSSF
- data diferente no ogol — Vital'ô x Aigle Noir de Makamba: RSSSF 2018-12-19, ogol 2018-11-30; fica a da RSSSF

### 2019/20

- O ogol dá outra data, de uma semana a três meses antes da da RSSSF, em 16 jogos (mesmo mando e mesmo placar): é a data marcada antes do adiamento; fica a da RSSSF.
- ogol: 240 jogos casados (edição 153852 do ogol, 240 jogos)
- data diferente no ogol — Aigle Noir de Makamba x Les Lierres: RSSSF 2019-08-14, ogol 2019-08-10; fica a da RSSSF
- data diferente no ogol — Bumamuru x Le Messager de Ngozi: RSSSF 2019-10-02, ogol 2019-09-24; fica a da RSSSF
- data diferente no ogol — Olympic Star de Muyinga x Inter Star: RSSSF 2020-01-08, ogol 2020-01-04; fica a da RSSSF
- data diferente no ogol — Rukinzo x Vital'ô: RSSSF 2019-09-11, ogol 2019-08-10; fica a da RSSSF
- data diferente no ogol — Vital'ô x Aigle Noir de Makamba: RSSSF 2019-10-09, ogol 2019-08-17; fica a da RSSSF
- data diferente no ogol — Kayanza United x Inter Star: RSSSF 2019-11-06, ogol 2019-08-17; fica a da RSSSF
- data diferente no ogol — Olympic Star de Muyinga x Rukinzo: RSSSF 2019-10-02, ogol 2019-08-24; fica a da RSSSF
- data diferente no ogol — Kayanza United x Le Messager de Ngozi: RSSSF 2019-11-20, ogol 2019-08-24; fica a da RSSSF
- data diferente no ogol — Aigle Noir de Makamba x LLB S4A: RSSSF 2019-11-30, ogol 2019-08-24; fica a da RSSSF
- data diferente no ogol — Musongati x Vital'ô: RSSSF 2019-12-01, ogol 2019-08-24; fica a da RSSSF
- data diferente no ogol — Rukinzo x LLB S4A: RSSSF 2019-10-08, ogol 2019-08-31; fica a da RSSSF
- data diferente no ogol — LLB S4A x Bumamuru: RSSSF 2019-10-23, ogol 2019-09-28; fica a da RSSSF
- data diferente no ogol — Athlético Olympique x Rukinzo: RSSSF 2019-11-30, ogol 2019-11-14; fica a da RSSSF
- data diferente no ogol — LLB S4A x Aigle Noir de Makamba: RSSSF 2020-01-31, ogol 2020-01-18; fica a da RSSSF
- data diferente no ogol — Aigle Noir de Makamba x Le Messager de Ngozi: RSSSF 2020-03-04, ogol 2020-01-25; fica a da RSSSF
- data diferente no ogol — Musongati x Athlético Olympique: RSSSF 2020-05-21, ogol 2020-03-07; fica a da RSSSF

### 2020/21

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Vital'ô x Bujumbura City, nos dois turnos); fica o mando da RSSSF.
- Athlético Olympique x Aigle Noir de Makamba (0-0, 6/12/2020): o ogol dá o Aigle Noir como mandante, e a página traz o Athlético como mandante nos dois turnos; o mando da página provavelmente está trocado neste jogo, mas fica a página (a tabela não muda).
- ogol: 237 jogos casados (edição 150120 do ogol, 240 jogos)
- decidido fora de campo — Kayanza United Les Eléphants de Bubanza (2020-09-05): awarded 0-2, Kayanza forfeited
- decidido fora de campo — Bumamuru Bujumbura City (2020-09-06): awarded 0-2, Bumamuru forfeited

### 2021/22

- Les Crocos de Rumonge 1-2 Aigle Noir de Makamba (14/8/2021): o ogol dá Aigle Noir 3-2 Les Crocos (outro mando e outro placar, a mesma vitória do Aigle Noir); fica a RSSSF (a tabela fecha com os jogos).
- ogol: 239 jogos casados (edição 159971 do ogol, 240 jogos)
- placar diferente no ogol — Rukinzo x Aigle Noir de Makamba (2022-05-03): RSSSF 2-0, ogol 2-1; fica o da RSSSF

### 2022/23

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (Athlético Olympique x Bujumbura City e Musongati x BS Dynamik, nos dois turnos); fica o mando da RSSSF.
- ogol: 236 jogos casados (edição 166807 do ogol, 240 jogos)
- placar diferente no ogol — Aigle Noir de Makamba x Musongati (2023-05-20): RSSSF 3-2, ogol 3-1; fica o da RSSSF

### 2023/24

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Musongati x BS Dynamik, 7/10/2023, e Kayanza United x Moso Sugar, 13/4/2024); fica o mando da RSSSF.
- Inter Star 0-0 Aigle Noir de Makamba (2/12/2023): o ogol só tem o jogo marcado para 30/9, adiado ("ADI"), sem placar.
- ogol: 237 jogos casados (edição 176245 do ogol, 240 jogos)
- placar diferente no ogol — Magara Young Boys x Rukinzo (2023-11-04): RSSSF 1-4, ogol 0-4; fica o da RSSSF
- placar diferente no ogol — Aigle Noir de Makamba x Bumamuru (2024-01-24): RSSSF 4-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bumamuru x Tigre Noir de Ruyigi (2024-04-20): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- abandonado/suspenso, sem valer — Aigle Noir de Makamba Magara Young Boys (2023-11-25): abandoned at 0-0 in 31' due to rain

### 2024/25

- O ogol dá 0-0 em 5 jogos de 18 a 26/1/2025 que a RSSSF dá com gols (o placar não preenchido no ogol, provavelmente) e outro placar em mais 4; fica a RSSSF (a tabela fecha com os jogos).
- ogol: 240 jogos casados (edição 189219 do ogol, 240 jogos)
- placar diferente no ogol — Rukinzo x Aigle Noir de Makamba (2024-09-01): RSSSF 2-1, ogol 2-2; fica o da RSSSF
- data diferente no ogol — Le Messager de Ngozi x Inter Star: RSSSF 2024-10-27, ogol 2024-10-20; fica a da RSSSF
- placar diferente no ogol — Le Messager de Ngozi x Royal Vision 2026 (2024-11-06): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Moso Sugar x Bumamuru (2025-01-18): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Kayanza United x Le Messager de Ngozi (2025-01-19): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ngozi City x Musongati (2025-01-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Inter Star x Deira Academy (2025-01-24): RSSSF 4-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bumamuru x LLB S4A (2025-01-26): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — LLB S4A x Royal Vision 2026 (2025-04-05): RSSSF 1-2, ogol 1-3; fica o da RSSSF
- placar diferente no ogol — Ngozi City x Inter Star (2025-05-03): RSSSF 3-0, ogol 2-1; fica o da RSSSF
- decidido fora de campo — Aigle Noir de Makamba LLB S4A (2024-11-09): awarded 3-0, Amasipiri forfeited
- decidido fora de campo — Kayanza United Olympic Star de Muyinga (2024-11-24): awarded 0-3, Kayanza forfeited
- decidido fora de campo — LLB S4A Olympic Star de Muyinga (2025-01-18): awarded 0-3, Amasipiri forfeited
- decidido fora de campo — Olympic Star de Muyinga Moso Sugar (2025-05-03): awarded 3-0, Moso Sugar forfeited
- decidido fora de campo — Moso Sugar Flambeau du Centre (2025-05-07): awarded 0-3, Moso Sugar forfeited

### 2025/26

- O ogol traz Muzinga 2-2 Aigle Noir de Makamba (1/10/2025) duas vezes (jogos 11536870 e 12039467): são 241 jogos no ogol para 240 na RSSSF.
- ogol: 240 jogos casados (edição 203047 do ogol, 241 jogos)
- placar diferente no ogol — Bumamuru x BG Green Maze (2025-09-24): RSSSF 4-1, ogol 4-0; fica o da RSSSF
- placar diferente no ogol — Olympic Star de Muyinga x Musongati (2025-10-05): RSSSF 1-2, ogol 0-1; fica o da RSSSF
- decidido fora de campo — Musongati Bumamuru (2026-05-09): awarded 3-0, Bumamuru forfeited


# Campeonato Togolês (1ª divisão) — coleta de dados

Gerado por `python coleta/tog-1/importar.py`. Pacote em `data/coleta/tog-1/pacote/`.

**Edições:** 56, de 1961 a 2025/26, como a lista de campeões da RSSSF (`togochamp.html`, "Championships (55; since independence (April 1960))"): 55 com campeão e 2000 sem campeão ("not finished": a Super-Division não foi disputada). Temporadas: ano civil de 1961 a 1980, 1980/81, ano civil de 1982 a 2002 (a "1999" é a página 1998/99), duas metades de 2003/04 a 2006/07, 2009, 2011/12, 2013 e 2014, duas metades de 2016/17 a 2019/20, 2021 (ano civil) e duas metades de 2021/22 a 2025/26. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** a era colonial (1934 a 1960) fica de fora; 1963 ("not known") e os anos sem competição (1977, 1991, 1998, 2008, 2010 e 2015) ficam de fora; 2000 entra sem campeão, com a classificação parcial das duas poules; o Lomé 1 (a fusão de 1974 a 1977) é um clube próprio, com 3 títulos; o AS Douane e o AS OTR são o mesmo clube; os rótulos são os da RSSSF (1980/81 e 2021); 1979 e 1980 entram com o campeão e o vice.

**Fora do pacote:** a era colonial, 1963, os anos sem competição, a 2026/27, as copas (Coupe du Togo, Coupe de l'Indépendance, Royals Cup e outras), as supercopas, os torneios de pré-temporada, a 2ª e a 3ª divisões.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1982; as páginas de temporada: de 1979 a 2000 só tabelas, classificações incompletas ou o campeão, e os jogos de 2001 em diante, alguns anos com rodadas sem resultado); ogol (Campeonato do Togo: os jogos de 2017/18 a 2025/26, para conferir data e placar); Flashscore (os 240 jogos da 2011/12, que a RSSSF só tem com a tabela final: decisão do Guilherme, 26/12/2026, com a classificação pela tabela da RSSSF; e a 2ª fonte dos jogos da 2016/17, todos com o mesmo placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte); togofoot (2ª fonte de artilheiros de 2017/18, 2021/22, 2022/23 e 2023/24).

**Artilheiros:** só os de duas fontes (RSSSF, Wikipédia en, togofoot, Flashscore); os de uma fonte só ficam na nota da edição (pesquisa de pendências de fonte de 25/12/2026).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas: AC Barracuda = AS Togo-Port (RSSSF, nota de 2023/24; republicoftogo.com, 02/07/2023); AS OTR = AS Douane (RSSSF, nota de 2016/17; OTR, 18/09/2015; decisão do Guilherme, 23/12); Kakadlé (Défalé, prefeitura de Doufelgou) = a grafia "Kakadl" das páginas (identidade de confiança média). Regras em `coleta/tog-1/clubes_tog.py`.

**Regras:** o placar é o da RSSSF (na 2011/12, o do Flashscore). A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993); sem ela, a classificação incompleta da página (os participantes sem posição vêm depois, na ordem da página). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1961 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Modèle de Lomé | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Modèle de Lomé | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamic Togolais | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamic Togolais | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Modèle de Lomé | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Modèle de Lomé | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lomé 1 | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lomé 1 | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lomé 1 | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só o campeão) |
| 1979 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só o campeão e o vice) |
| 1980 | 2 | 0 (0) | 0 | 0 | 0 / 0 | OC Agaza | sem jogos (só o campeão e o vice) |
| 1980/81 | 11 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só a tabela final) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só o campeão e o vice) |
| 1983 | 10 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só a classificação incompleta) |
| 1984 | 9 | 0 (0) | 0 | 0 | 0 / 0 | OC Agaza | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFOSA | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFOSA | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Doumbé | sem jogos (só o campeão) |
| 1988 | 10 | 0 (0) | 0 | 0 | 0 / 0 | ASKO Kara | sem jogos (só a classificação incompleta) |
| 1989 | 10 | 0 (0) | 0 | 0 | 0 / 0 | ASKO Kara | sem jogos (só a classificação incompleta) |
| 1990 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Ifodjè | sem jogos (só a classificação incompleta) |
| 1992 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Filante de Lomé | sem jogos (só a classificação incompleta) |
| 1993 | 10 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só a classificação incompleta) |
| 1994 | 10 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só a classificação incompleta) |
| 1995 | 10 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só a tabela final) |
| 1996 | 10 | 0 (0) | 0 | 0 | 0 / 0 | ASKO Kara | sem jogos (só a classificação incompleta) |
| 1997 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Dynamic Togolais | sem jogos (só a tabela final) |
| 1999 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AC Semassi | sem jogos (só o campeão e as tabelas incompletas dos grupos da 1ª fase) |
| 2000 | 16 | 2 (2) | 9 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos (só os dois jogos do play-off do rebaixamento)) |
| 2001 | 16 | 117 (117) | 231 | 0 | 1 / 0 | Dynamic Togolais | jogos incompletos (a 1ª fase sem as rodadas 4, 6 e 7; a Super Division inteira) |
| 2002 | 16 | 222 (222) | 403 | 0 | 0 / 0 | AS OTR | jogos incompletos (a 16ª rodada e alguns jogos de outras sem resultado) |
| 2003/04 | 16 | 240 (240) | 465 | 0 | 1 / 0 | Dynamic Togolais | pontos corridos |
| 2004/05 | 14 | 93 (93) | 217 | 0 | 4 / 1 | AS OTR | 4 grupos + pontos corridos |
| 2005/06 | 16 | 209 (209) | 423 | 0 | 1 / 0 | Maranatha | pontos corridos |
| 2006/07 | 16 | 242 (242) | 407 | 0 | 1 / 0 | ASKO Kara | pontos corridos |
| 2009 | 16 | 240 (240) | 402 | 5 | 1 / 0 | Maranatha | pontos corridos |
| 2011/12 | 16 | 240 (240) | 447 | 0 | 0 / 1 | Dynamic Togolais | pontos corridos |
| 2013 | 16 | 242 (242) | 450 | 0 | 1 / 0 | Anges de Notsè | pontos corridos |
| 2014 | 12 | 134 (134) | 239 | 0 | 1 / 0 | AC Semassi | pontos corridos |
| 2016/17 | 14 | 182 (182) | 353 | 0 | 1 / 0 | AC Barracuda | pontos corridos |
| 2017/18 | 16 | 240 (240) | 456 | 0 | 1 / 0 | US Koroki | pontos corridos |
| 2018/19 | 14 | 184 (184) | 340 | 0 | 1 / 0 | ASC Kara | pontos corridos |
| 2019/20 | 14 | 140 (140) | 231 | 0 | 1 / 0 | ASKO Kara | pontos corridos |
| 2021 | 16 | 118 (118) | 280 | 0 | 2 / 0 | ASKO Kara | 2 grupos + jogos de classificação + mata-mata |
| 2021/22 | 16 | 142 (142) | 295 | 0 | 3 / 0 | ASKO Kara | 2 grupos + fase final |
| 2022/23 | 16 | 240 (240) | 450 | 0 | 1 / 0 | ASKO Kara | pontos corridos |
| 2023/24 | 16 | 242 (242) | 447 | 0 | 1 / 0 | ASKO Kara | pontos corridos |
| 2024/25 | 14 | 182 (182) | 365 | 0 | 1 / 0 | ASC Kara | pontos corridos |
| 2025/26 | 14 | 182 (182) | 294 | 0 | 1 / 0 | ASC Kara | pontos corridos |

## Conferência e correções, edição a edição

### 1961

- a RSSSF não tem página da temporada: só o campeão da lista

### 1962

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

- a RSSSF não tem página da temporada: só o campeão da lista

### 1971

- a RSSSF não tem página da temporada: só o campeão da lista

### 1972

- a RSSSF não tem página da temporada: só o campeão da lista

### 1973

- a RSSSF não tem página da temporada: só o campeão da lista

### 1974

- a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978

### 1975

- a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978

### 1976

- a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978

### 1978

- a RSSSF não tem página da temporada: só o campeão da lista

### 1979

- a página só traz o campeão e o vice ("Top Final Ranking"; "presumably played in knock-out or mini-group format, not as single nationwide league")

### 1980

- a página só traz o campeão e o vice ("Top Final Ranking"; "presumably played in knock-out or mini-group format, not as single nationwide league")

### 1980/81

- primeira liga nacional ("first ever nationwide league"); a página só traz a tabela final, sem jogos; o Tondja Sport (Lama-Kara) desistiu depois de 7 rodadas ("withdrew after 7 rounds") e não está na tabela

### 1982

- a RSSSF não tem página da temporada: só o campeão e o vice da lista ("[runners-up: ASFOSA (Lomé)]")

### 1983

- a página só traz a ordem e os pontos da tabela final, sem os jogos

### 1984

- a página só traz os quatro primeiros com os pontos três rodadas antes do fim ("Table with 3 rounds left to play") e os outros participantes sem posição ("9 clubs in total, Agaza won title")

### 1985

- a página só traz o campeão ("Champions: ASFOSA Lomé")

### 1986

- a RSSSF não tem página da temporada: só o campeão da lista

### 1987

- a RSSSF não tem página da temporada: só o campeão da lista

### 1988

- a página só traz o campeão, o último (Modèle, rebaixado) e os outros participantes sem posição

### 1989

- a página só traz a ordem, os jogos e os pontos da tabela final; o Gomido foi excluído no 2º turno ("had all matches declared losses"); a tabela de junho (9 rodadas) fica de fora

### 1990

- a página só traz a ordem, os jogos e os pontos da tabela final

### 1992

- a página só traz o campeão e os outros participantes sem posição; os dois abaixo da linha (Foadan e Sarasport) caíram (a página de 1993 não tem nenhum dos dois)

### 1993

- a página só traz o campeão, os outros participantes sem posição e o rebaixado (ASFOSA)

### 1994

- a página só traz os quatro primeiros (o 2º sem os pontos), os outros participantes sem posição e os dois rebaixados (Okiti e Foadan)

### 1995

- a página só traz a tabela final, sem jogos

### 1996

- a página só traz os três primeiros com os pontos (o 2º e o 3º sem o número da posição) e os outros participantes sem posição; o Semassi aparece como "suspended"

### 1997

- Linha consertada (ver CONSERTA_TEXTO): o Gbohloé-Su tem 22 jogos e 3 vitórias, 10 empates e 8 derrotas na página (21); os 19 pontos e a tabela inteira (79 vitórias e 78 derrotas) pedem 9 derrotas. Mesmo assim a tabela não fecha nos gols (237 marcados e 234 sofridos).
- a página só traz a tabela final, sem jogos; ninguém caiu ("No teams relegated")

### 1999

- a página é "Togo 1998/99": as tabelas dos dois grupos da 1ª fase com 5 jogos por clube (a página não traz a 1ª fase inteira) e o campeão do playoff de 6 ("Top-3 of each group qualify for championship playoff (10 rounds)"), sem a tabela do playoff; o Dynamic Togolais foi o 5º do playoff

### 2000

- temporada não terminada: a Super-Division (os 3 primeiros de cada poule) "was not played due to financial reasons" (RSSSF: "not finished")
- jogos incompletos (só os dois jogos do play-off do rebaixamento)
- classificação parcial das duas poules depois das 14 rodadas (só os 4 primeiros de cada uma com os jogos, os pontos e o saldo; os outros só com o nome), pela posição na poule e pelos pontos; entram os dois jogos do play-off do rebaixamento que a página traz; o Dumas e o Entente II caíram mesmo assim ("In spite of these results, Dumas and Entente II were relegated")

### 2001

- Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): as rodadas 4, 6 e 7 da 1ª fase.
- jogos incompletos (a 1ª fase sem as rodadas 4, 6 e 7; a Super Division inteira)
- as tabelas dos grupos da 1ª fase trazem o saldo no lugar dos gols (a classificação dos clubes que não foram à Super Division sai delas)
- corrigido — AS OTR x Maranatha (2001-07-22): vitória de 3-0 dada ao Maranatha ("awarded 0-3 to Maranatha"; abandonado com 1-1 aos 89' por invasão de campo), como na tabela
- abandonado/suspenso, sem valer — Gomido AS OTR (2001-04-01): abandoned due to rain
- decidido fora de campo — Dzahini Maranatha (2001-05-27): Dzahini forfeited
- decidido fora de campo — Dzahini ASKO Kara (2001-05-31): Dzahini forfeited
- decidido fora de campo — AS OTR Maranatha (2001-07-22): abandoned at 1-1 in 89' following a pitch

### 2002

- Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): os resultados que faltam nas rodadas 16 e 20.
- jogos incompletos (a 16ª rodada e alguns jogos de outras sem resultado)
- a tabela final da página só traz a ordem e os pontos (e o saldo do AS Douane e do Maranatha, empatados com 63); a tabela depois da 15ª rodada fica de fora
- abandonado/suspenso, sem valer — Abou Ossé Doumbé (2002-03-17): abandoned at 1-1 in 72' due to rain
- abandonado/suspenso, sem valer — AC Semassi OC Agaza (2002-06-09): abd due rain; game to replay
- decidido fora de campo — AC Semassi Gomido (2002-06-29): 2-0, awarded; Gomido did not have proper jerseys
- abandonado/suspenso, sem valer — Togo Telecom Gomido (2002-07-31): abandoned at 2-1 in 60' due to stone throwing by Gomido fans
- decidido fora de campo — FC La Semeuse ASKO Kara (2002-08-14): 3-0, awarded; ASKO shows irregular player; originally, 0-1
- decidido fora de campo — Sara Sport OC Agaza (2002-08-14): 3-0, awarded; Agaza dns
- decidido fora de campo — ASKO Kara AS OTR (2002-08-18): 0-3, awarded; ASKO shows irregular player; originally, 0-0
- W.O./pontos para o mandante — Maranatha Etoile Filante de Lomé (2002-08-19): bt

### 2003/04

- decidido fora de campo — AC Barracuda AS OTR (2003-08-31): awarded 3-0; originally 0-2, Douanes fielded ineligible player
- decidido fora de campo — ASKO Kara Dynamic Togolais (2003-09-06): awarded 0-3; abandoned at 1-1 in 88' following pitch invasion; data entre 06/09/2003 e 07/09/2003 (a página dá só o intervalo)
- decidido fora de campo — Maranatha Sara Sport (2003-10-26): awarded 3-0; abandoned at 1-0 in 67' due to incidents
- decidido fora de campo — ASKO Kara Abou Ossé (2003-11-09): awarded 3-0; abandoned at 2-0 in 81' due to pitch invasion by Abou Ossé fans
- decidido fora de campo — Maranatha Gomido (2004-01-18): awarded 3-0; abandoned at 2-0 in 35' due to incidents
- decidido fora de campo — Etoile Filante de Lomé Dynamic Togolais (2004-03-28): awarded 0-3; Etoile Filante forfait
- decidido fora de campo — Doumbé Etoile Filante de Lomé (2004-04-28): awarded 3-0; Etoile Filante forfait
- decidido fora de campo — Togo Telecom Etoile Filante de Lomé (2004-04-11): awarded 3-0; Etoile Filante forfait
- decidido fora de campo — AC Semassi Maranatha (2004-04-24): awarded 0-3; abandoned at 0-2 in 43'
- decidido fora de campo — Etoile Filante de Lomé AS OTR (2004-04-24): awarded 0-3; Etoile Filante forfait
- decidido fora de campo — Etoile Filante de Lomé Abou Ossé (2004-05-02): awarded 0-3; Etoile Filante forfait
- decidido fora de campo — Maranatha Etoile Filante de Lomé (2004-07-21): awarded 3-0; Etoile Filante forfait
- decidido fora de campo — Etoile Filante de Lomé OC Agaza (2004-07-28): awarded 0-3; Etoile Filante forfait

### 2004/05

- Divergência que fica (erro da tabela da RSSSF): na poule A da 1ª fase a tabela dá 4-8 nos gols do OC Agaza, e a soma da poule não fecha (24 gols marcados e 23 sofridos); os seis jogos do Agaza dão 4-9.
- Artilheiro de uma fonte só (não entra no pacote): Koumaï Madjabaou (AS Douane), sem os gols.
- Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): os gols do OC Agaza na poule A.
- tabela publicada x jogos — togo05:21: OC Agaza tabela [6, 1, 2, 3, 4, 8] jogos [6, 1, 2, 3, 4, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — AC Barracuda Doumbé (2005-04-30): awarded 3-0; Doumbé dns
- abandonado/suspenso, sem valer — AC Semassi Maranatha (2005-06-15): 0-0, abd at 20' due to the rain
- decidido fora de campo — Gomido Doumbé (2005-06-15): awarded 3-0; Doumbé dns
- decidido fora de campo — Doumbé AC Barracuda (2005-06-19): awarded 0-3; Doumbé dns
- decidido fora de campo — Togo Telecom Gomido (2005-06-19): awarded 3-0; Gomido dns
- decidido fora de campo — Doumbé Togo Telecom (2005-06-22): awarded 0-3; Doumbé dns
- decidido fora de campo — AC Semassi Doumbé (2005-06-26): awarded 3-0; Doumbé dns

### 2005/06

- a temporada acabou com jogos não disputados (a tabela tem de 25 a 28 jogos por clube); o Kakadlé desistiu no começo ("Withdrew") e não está na tabela
- corrigido — AC Semassi x Tchaoudjo AC (2006-03-19): vitória de 3-0 dada ao Semassi ("3-0 awarded; Tchaoudjo dns"), como na tabela (28 jogos do Semassi)
- jogos do Kakadlé anulados: desistiu no começo da temporada ("Withdrew"; os jogos com "Kakadlé dns") e caiu
- anulado — Kakadlé OC Agaza (2005-09-25): Kakadlé dns; desistiu no começo da temporada ("Withdrew"; os jogos com "Kakadlé dns") e caiu
- anulado — Maranatha Kakadlé (2005-10-02): Kakadlé dns; desistiu no começo da temporada ("Withdrew"; os jogos com "Kakadlé dns") e caiu
- abandonado/suspenso, sem valer — Gomido Etoile Filante de Lomé (2005-10-05): 2-0 abd 54' due rain
- anulado — Kakadlé ASKO Kara (2005-10-05): Kakadlé dns; desistiu no começo da temporada ("Withdrew"; os jogos com "Kakadlé dns") e caiu
- decidido fora de campo — Dynamic Togolais Abou Ossé (2005-10-16): awarded 3-0; Abou Ossé dirigents misses players licence
- decidido fora de campo — Maranatha Gomido (2006-01-15): awarded 3-0; 2-0, abd at 20'
- decidido fora de campo — Dynamic Togolais AC Semassi (2006-03-12): awarded 3-0; abd 1-0 at 36' due to the Sèmassi fans
- decidido fora de campo — Maranatha AS OTR (2006-03-19): awarded 3-0; abd 2-0 at 23' due to the AS Douanes fans
- decidido fora de campo — AC Semassi Tchaoudjo AC (2006-03-19): awarded 3-0; Tchaoudjo dns
- abandonado/suspenso, sem valer — AC Merlan Maranatha (2006-04-12): 1-1 abd at 85' due Merlan fans
- decidido fora de campo — Doumbé Etoile Filante de Lomé (2006-04-29): awarded 3-0; Etoile Filante dns

### 2006/07

- Artilheiro de uma fonte só (não entra no pacote): Mawuli Houedakor (Togo Telecom), sem os gols.
- decidido fora de campo — Maranatha US Masséda (2006-09-23): awarded 3-0; Masséda dns
- abandonado/suspenso, sem valer — AS OTR Tchaoudjo AC (2006-09-23): abandoned at 1-0 in 82' due to no light
- decidido fora de campo — AC Semassi OC Agaza (2006-09-24): awarded 3-0; Agaza dns
- decidido fora de campo — Etoile Filante de Lomé AC Semassi (2006-10-01): awarded 3-0; Sèmassi dns
- decidido fora de campo — Maranatha Etoile Filante de Lomé (2006-10-08): awarded 3-0; Etoile Filante dns
- decidido fora de campo — OC Agaza US Masséda (2006-11-19): awarded 0-3; originally 1-1; Agaza fielded ineligible player
- decidido fora de campo — Kotoko de Lavié Etoile Filante de Lomé (2007-02-25): awarded 3-0; Etoile Filante dns
- decidido fora de campo — Togo Telecom Maranatha (2007-02-25): awarded 3-0; Maranatha dns
- decidido fora de campo — US Masséda Maranatha (2007-07-15): awarded 3-0; Maranatha dns
- decidido fora de campo — Etoile Filante de Lomé US Koroki (2007-07-15): awarded 3-0; abandoned due to pitch invasion Koroki fans
- decidido fora de campo — Dynamic Togolais Doumbé (2007-08-04): awarded 0-3; Dyto dns
- decidido fora de campo — Etoile Filante de Lomé Maranatha (2007-08-04): awarded 3-0; Maranatha dns
- abandonado/suspenso, sem valer — Abou Ossé Kotoko de Lavié (2007-08-29): abandoned at 1-0 in 25' due to rain
- decidido fora de campo — Doumbé Kotoko de Lavié (2007-09-05): awarded 3-0; abandoned at 1-0 in 20' due to crowd trouble
- decidido fora de campo — Abou Ossé Dynamic Togolais (2007-09-12): awarded 3-0; abandoned at 3-0 in 80'; Dyto walked off

### 2009

- Depois da temporada o Maranatha perdeu cerca de 20 jogos por 0-3 (fraude na licença de um jogador) e foi rebaixado, mas ganhou no CAS em fevereiro de 2010 e ficou campeão (RSSSF; a Wikipédia en cita a RFI: "Maranatha sacré champion du Togo sur décision du TAS"). A página marca como dados só dois jogos (com o Gomido e com o Etoile Filante), com "awarded revoked by CAS in Feb 2010": valem os placares de campo, como na tabela final (ver CORRIGE).
- corrigido — Maranatha x Gomido (2009-07-09): o resultado dado foi revogado pelo CAS em fevereiro de 2010 ("awarded revoked by CAS in Feb 2010"): vale o placar de campo, como na tabela final (o Maranatha campeão)
- corrigido — Etoile Filante de Lomé x Maranatha (2009-07-11): o resultado dado foi revogado pelo CAS em fevereiro de 2010 ("awarded revoked by CAS in Feb 2010"): vale o placar de campo, como na tabela final (o Maranatha campeão)
- decidido fora de campo — Abou Ossé Gomido (2009-05-09): awarded 0-3; abandoned at 1-1 in 88'; data entre 09/05/2009 e 10/05/2009 (a página dá só o intervalo)
- decidido fora de campo — Foadan US Masséda (2009-06-06): awarded 3-0, Masséda dns; data entre 06/06/2009 e 07/06/2009 (a página dá só o intervalo)
- decidido fora de campo — ASKO Kara AC Merlan (2009-08-15): awarded 3-0; forfait Merlan; data entre 15/08/2009 e 16/08/2009 (a página dá só o intervalo)

### 2011/12

- Jogos do Flashscore (decisão do Guilherme, 26/12/2026): a página da RSSSF (togo2012) só traz a tabela final, que continua a classificação (Dynamic Togolais campeão, AS Douane, hoje AS OTR, vice). Os 240 jogos (34 rodadas no Flashscore, de 22/10/2011 a 21/10/2012) são do feed da página de resultados do Flashscore (132 no HTML e o resto nas duas páginas seguintes do feed, com o cabeçalho x-fsign), guardado em data/coleta/tog-1/flashscore/ (flashscore.py). O Etoile Filante e o US Masséda, que desistiram ("WITHDREW"), não têm jogos no Flashscore nem números na tabela.
- Divergência que fica: 11 das 16 linhas da tabela da RSSSF fecham com os jogos do Flashscore; não fecham AS OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port), Foadan e Okiti. Quatro placares, trocados, fazem as cinco fecharem (hipótese da pesquisa de 25/12, sem prova; não aplicada): Gomido 3-0 AS Douane (flashscore:GGGOOKHp) com 1-1, AS Togo-Port 1-0 AS Douane (vDrGH99O) com 0-1, Foadan 2-0 AS Douane (8juxB4iG) com 0-2 e Okiti 1-0 Foadan (E1idcft0, 20ª rodada) com 3-0. O Flashscore põe o Gomido mandante nos dois jogos com o AS Douane. Fica o placar do Flashscore, com a nota no jogo; a classificação é a da tabela.
- Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): o artilheiro (Euloge Placca Fessou, OC Agaza, 19 gols, só nas Wikipédias).
- a página da RSSSF só traz a tabela final (a classificação); os 240 jogos são do Flashscore (decisão do Guilherme, 26/12/2026). 11 das 16 linhas da tabela fecham com os jogos; não fecham, nos resultados e nos gols, AS OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port) e Foadan, e, só nos gols, Okiti: quatro placares diferentes explicariam as cinco (nota nos jogos), sem 3ª fonte para dizer qual está certo
- Flashscore: base dos jogos (240 jogos); a tabela da RSSSF é a classificação
- tabela publicada x jogos — togo2012:22: AS OTR tabela [30, 14, 6, 10, 31, 19] jogos [30, 12, 5, 13, 27, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — togo2012:22: Gomido tabela [30, 9, 13, 8, 30, 25] jogos [30, 10, 12, 8, 32, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — togo2012:22: AC Barracuda tabela [30, 9, 10, 11, 29, 26] jogos [30, 10, 10, 10, 30, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — togo2012:22: Foadan tabela [30, 10, 7, 13, 24, 24] jogos [30, 11, 7, 12, 26, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — togo2012:22: Okiti tabela [30, 10, 7, 13, 25, 29] jogos [30, 10, 7, 13, 23, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)

### 2013

- corrigido — Tchaoudjo AC x Maranatha (2013-06-06): o 0-3 é o placar dado ("apparently awarded") e o 0-1 o de campo ("originally reported 0-1"); a tabela conta o 0-3
- decidido fora de campo — Etoile Filante de Lomé Kotoko de Lavié (2013-05-12): awarded 0-3; Etoile Filante dns
- decidido fora de campo — Maranatha US Koroki (2013-05-12): awarded 3-0; Koroki dns
- decidido fora de campo — OC Agaza AC Semassi (2013-05-26): awarded 3-0; abandoned at 2-1 in 65' due to crowd trouble
- decidido fora de campo — Tchaoudjo AC 0-1 Maranatha (2013-06-06): apparently awarded; originally reported 0-1
- decidido fora de campo — OC Agaza Etoile Filante de Lomé (2013-06-30): awarded 3-0; abandoned at 1-0 in 85'
- abandonado/suspenso, sem valer — AS OTR Maranatha (2013-08-11): abandoned after 5'
- decidido fora de campo — AC Barracuda US Koroki (2013-09-25): awarded 3-0; Koroki dns
- abandonado/suspenso, sem valer — Unisport de Sokodé AC Semassi (2013-09-28): abandoned at 0-0 due to rain
- decidido fora de campo — Anges de Notsè Gomido (2013-09-29): awarded 3-0; abandoned at 1-0 in 76' due to pitch invasion by Gomido supporters
- decidido fora de campo — AC Semassi Dynamic Togolais (2013-11-02): awarded 0-3, Sèmassi dns
- decidido fora de campo — Gomido Tchaoudjo AC (2013-11-03): awarded 3-0, Tchaoudjo dns
- decidido fora de campo — AS OTR Etoile Filante de Lomé (2013-11-03): awarded 3-0, Etoile Filante dns
- decidido fora de campo — Gbikinti de Bassar AC Semassi (2013-11-10): awarded 3-0, Sèmassi dns
- decidido fora de campo — Etoile Filante de Lomé US Koroki (2013-11-10): awarded 0-3, Etoile Filante dns

### 2014

- corrigido — ASKO Kara x Gbikinti de Bassar (2014-11-02): derrota por 0-3 para os dois ("awarded 0-3 against both clubs"): a tabela conta um jogo, uma derrota e 3 gols contra para cada
- abandonado/suspenso, sem valer — Maranatha Gbikinti de Bassar (2014-05-10): abandoned at 1-1 in 85' due to heavy rain
- abandonado/suspenso, sem valer — OC Agaza Dynamic Togolais (2014-06-01): abandoned in 24' due to rain
- decidido fora de campo — Foadan Unisport de Sokodé (2014-07-26): awarded 0-3; originally 1-0, Foadan fielded ineligible player
- decidido fora de campo — Anges de Notsè Gomido (2014-08-03): awarded 3-0; abandoned at 1-0 in 71' due to pitch invasion by Gomido fans
- decidido fora de campo — AC Semassi Foadan (2014-10-05): awarded 0-3; originally 3-0; Sémassi fielded ineligible player
- decidido fora de campo — Anges de Notsè Dynamic Togolais (2014-11-02): awarded 0-3; forfait Anges
- decidido fora de campo — AS OTR Maranatha (2014-11-02): awarded 0-3; forfait Douanes
- decidido fora de campo — Foadan Gomido (2014-11-02): awarded 3-0; forfait Gomido
- decidido fora de campo — ASKO Kara Gbikinti de Bassar (2014-11-02): awarded 0-3 against both clubs; both forfeited

### 2016/17

- Flashscore (2ª fonte, pesquisa de 25/12/2026): os 182 jogos com o mesmo placar da RSSSF; 22 com outra data, fica a da RSSSF. Nas outras temporadas conferidas no Flashscore (2009, 2013 e 2014) nada muda.
- Artilheiro de uma fonte só (não entra no pacote): Ashraf Agoro (Unisport de Sokodé), 13 gols, só a Wikipédia en dá os gols.
- decidido fora de campo — AC Barracuda Kotoko de Lavié (2016-11-19): awarded 3-0, Kotoko dns
- decidido fora de campo — Gomido Kotoko de Lavié (2017-03-19): awarded 3-0; originally 3-2
- decidido fora de campo — Foadan Anges de Notsè (2017-05-28): awarded 3-0, Anges dns

### 2017/18

- O ogol (2ª fonte) põe 15 jogos um ano depois (as rodadas de 23 a 30 de dezembro de 2017 em dezembro de 2018) e dá outra data, de dias ou semanas, a outros 4; fica a data da RSSSF (os jogos casam pelo par de clubes e pelo placar).
- O jogo do ogol que não casa é Kotoko de Lavié x Maranatha (0-3): é o placar dado pelo tribunal; a RSSSF tem o 0-0 de campo, com o 0-3 dado ("awarded 0-3; originally 0-0").
- Artilheiro com duas fontes: Koudagba Kossi (ASC Kara), 18 gols (RSSSF e togofoot, https://togofoot.tg/d1-asck-un-parcours-de-champion/; outro artigo do togofoot dá 13).
- ogol: 239 jogos casados (edição 125231 do ogol, 240 jogos)
- data diferente no ogol — AC Barracuda x Kotoko de Lavié: RSSSF 2018-01-24, ogol 2018-01-17; fica a da RSSSF
- data diferente no ogol — Foadan x Espoir de Tsévié: RSSSF 2018-01-24, ogol 2018-01-28; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x AC Barracuda: RSSSF 2018-03-28, ogol 2018-02-14; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x AC Barracuda: RSSSF 2018-04-04, ogol 2018-03-11; fica a da RSSSF
- data diferente no ogol — AC Barracuda x ASC Kara: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Maranatha x Gomido: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x Kotoko de Lavié: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — ASKO Kara x Anges de Notsè: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Unisport de Sokodé x Dynamic Togolais: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — AS OTR x OC Agaza: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Foadan x US Koroki: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x AC Semassi: RSSSF 2017-12-23, ogol 2018-12-23; fica a da RSSSF
- data diferente no ogol — Unisport de Sokodé x ASKO Kara: RSSSF 2017-12-29, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — AC Semassi x Dynamic Togolais: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — US Koroki x AS OTR: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — ASC Kara x Gbikinti de Bassar: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — OC Agaza x AC Barracuda: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — Gomido x Foadan: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- data diferente no ogol — Anges de Notsè x Espoir de Tsévié: RSSSF 2017-12-30, ogol 2018-12-29; fica a da RSSSF
- decidido fora de campo — AC Semassi Unisport de Sokodé (2017-11-19): awarded 3-0, Unisport forfeited
- decidido fora de campo — Kotoko de Lavié Anges de Notsè (2017-12-10): awarded 0-3; originally 0-0, Kotoko fielded suspended player
- decidido fora de campo — Kotoko de Lavié Maranatha (2017-12-30): awarded 0-3; originally 0-0, Kotoko fielded suspended player
- decidido fora de campo — Foadan AC Barracuda (2018-02-25): awarded 3-0; abandoned at 1-0 in 45' due to pitch invasion after which Togo-Port refused to continue the match
- decidido fora de campo — ASKO Kara AS OTR (2018-06-24): awarded 0-3, match not played

### 2018/19

- O ogol dá outra data (de 4 a 22 dias antes da RSSSF) a 20 jogos; fica a data da RSSSF.
- Artilheiro de uma fonte só (não entra no pacote): Koudagba Kossi, 11 gols.
- ogol: 182 jogos casados (edição 134132 do ogol, 182 jogos)
- data diferente no ogol — ASC Kara x US Koroki: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — Foadan x AC Barracuda: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x Maranatha: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — Gbohloé-Su x Dynamic Togolais: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — Gomido x Anges de Notsè: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — AS OTR x Sara Sport: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — AC Semassi x ASKO Kara: RSSSF 2018-11-21, ogol 2018-11-17; fica a da RSSSF
- data diferente no ogol — Maranatha x Gbikinti de Bassar: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — Anges de Notsè x Gomido: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — Dynamic Togolais x Gbohloé-Su: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — US Koroki x ASC Kara: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — Sara Sport x AS OTR: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — AC Barracuda x Foadan: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — ASKO Kara x AC Semassi: RSSSF 2019-03-27, ogol 2019-03-23; fica a da RSSSF
- data diferente no ogol — US Koroki x AS OTR: RSSSF 2018-12-10, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Maranatha x Gomido: RSSSF 2018-12-10, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x US Koroki: RSSSF 2018-12-13, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Gomido x Sara Sport: RSSSF 2018-12-13, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Maranatha x ASKO Kara: RSSSF 2019-01-13, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Foadan x AS OTR: RSSSF 2019-01-13, ogol 2018-12-22; fica a da RSSSF
- abandonado/suspenso, sem valer — Maranatha AC Semassi (2018-09-22): abandoned at 0-1 due to rain
- abandonado/suspenso, sem valer — Maranatha ASC Kara (2019-03-10): abandoned at 1-0 due to inclement weather
- decidido fora de campo — Gbikinti de Bassar ASC Kara (2019-05-12): awarded 0-3, Gbikinti dns
- decidido fora de campo — Gomido Foadan (2019-05-12): awarded 3-0, Foadan dns

### 2019/20

- Artilheiro de uma fonte só (não entra no pacote): Yéré e Akakpo, 7 gols cada.
- parado pela Covid-19 depois da 20ª rodada (de 26) e encerrado em 26 de maio de 2020: "standings after round 20 considered final"; a federação declarou o ASKO campeão; ninguém caiu ("no clubs relegated; top level extended to 16 clubs")
- ogol: 140 jogos casados (edição 160592 do ogol, 140 jogos)
- decidido fora de campo — US Koroki AC Semassi (2019-11-17): awarded 0-3; abandoned at 2-1 in 77' due to violence; Koroki fielded ineligible players
- decidido fora de campo — US Koroki Ifodjè (2019-12-01): awarded 0-3, originally 2-0; Koroki fielded ineligible player
- decidido fora de campo — ASKO Kara Unisport de Sokodé (2019-12-29): awarded 3-0, originally 0-0; Unisport fielded ineligible player

### 2021

- Artilheiro de uma fonte só (não entra no pacote): Nane Richard, 14 gols.
- ogol: 118 jogos casados (edição 165040 do ogol, 118 jogos)

### 2021/22

- Artilheiro com duas fontes: Abdoul Razak Coulibaly (ASC Kara), 14 gols (Wikipédia en e togofoot de 08/11/2022).
- ogol: 142 jogos casados (edição 166149 do ogol, 142 jogos)
- decidido fora de campo — ASKO Kara AS Binah (2021-12-12): awarded 3-0; originally 1-1, Binah fielded ineligible player

### 2022/23

- Artilheiro com duas fontes: Justin Yéré Barowheou (ASKO Kara), 17 gols (Wikipédia en e togofoot de 05/06/2023).
- ogol: 240 jogos casados (edição 184055 do ogol, 240 jogos)

### 2023/24

- O ogol dá outra data, de 35 a 48 dias antes da RSSSF, a 39 jogos (31 deles em maio de 2024); fica a data da RSSSF. Dois jogos do ogol não casam: Gomido x Unisport de Sokodé (0-1, abandonado pela chuva na RSSSF) e Gbohloé-Su x Gbikinti de Bassar (0-0; 3-0 dado ao Gbohloé-Su na RSSSF, "Gbikinti forfeited").
- Artilheiro com duas fontes: Bruno Kokou Avotor (AS OTR), 18 gols (togofoot, resumo da 30ª rodada de 08/07/2024, https://togofoot.tg/d1-lonato-j30-recapitulatif-resultats-buteurs-et-classement-2/, e Flashscore); a Wikipédia en dá 15.
- ogol: 238 jogos casados (edição 187176 do ogol, 240 jogos)
- data diferente no ogol — Gbikinti de Bassar x Espoir de Tsévié: RSSSF 2024-06-10, ogol 2024-04-23; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x ASKO Kara: RSSSF 2024-06-16, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — AS Binah x AC Barracuda: RSSSF 2024-06-16, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — AS OTR x Gbohloé-Su: RSSSF 2024-06-16, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — Unisport de Sokodé x Kakadlé: RSSSF 2024-06-15, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — Gomido x Gbikinti de Bassar: RSSSF 2024-06-16, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — Doumbé x AC Semassi: RSSSF 2024-06-15, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — Dynamic Togolais x Tambo: RSSSF 2024-06-16, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — Entente II x ASC Kara: RSSSF 2024-06-15, ogol 2024-05-04; fica a da RSSSF
- data diferente no ogol — ASKO Kara x AS OTR: RSSSF 2024-06-23, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Kakadlé x Dynamic Togolais: RSSSF 2024-06-22, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x Unisport de Sokodé: RSSSF 2024-06-21, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Tambo x Entente II: RSSSF 2024-06-23, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — ASC Kara x Doumbé: RSSSF 2024-06-22, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — AC Semassi x AS Binah: RSSSF 2024-06-23, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — AC Barracuda x Gomido: RSSSF 2024-06-23, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Gbohloé-Su x Espoir de Tsévié: RSSSF 2024-06-23, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — AC Semassi x Kakadlé: RSSSF 2024-06-26, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x ASC Kara: RSSSF 2024-06-26, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — Doumbé x Tambo: RSSSF 2024-06-27, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — AS OTR x AC Barracuda: RSSSF 2024-06-27, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — AS Binah x Gbikinti de Bassar: RSSSF 2024-06-26, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — Dynamic Togolais x ASKO Kara: RSSSF 2024-06-26, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — Entente II x Gbohloé-Su: RSSSF 2024-06-26, ogol 2024-05-18; fica a da RSSSF
- data diferente no ogol — Tambo x Gomido: RSSSF 2024-06-30, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — Gbikinti de Bassar x AC Semassi: RSSSF 2024-06-29, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — ASKO Kara x AS Binah: RSSSF 2024-06-30, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — AC Barracuda x Gbohloé-Su: RSSSF 2024-06-30, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — Entente II x Doumbé: RSSSF 2024-06-30, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — ASC Kara x Dynamic Togolais: RSSSF 2024-06-29, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — Unisport de Sokodé x AS OTR: RSSSF 2024-06-30, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — Kakadlé x Espoir de Tsévié: RSSSF 2024-07-01, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — AC Semassi x ASKO Kara: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Dynamic Togolais x Unisport de Sokodé: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Gomido x ASC Kara: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — AS Binah x Entente II: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — AS OTR x Kakadlé: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x Tambo: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Doumbé x AC Barracuda: RSSSF 2024-07-07, ogol 2024-06-01; fica a da RSSSF
- decidido fora de campo — Gomido Doumbé (2023-11-05): awarded 0-3, originally 2-0
- decidido fora de campo — Espoir de Tsévié Gomido (2023-12-23): awarded 0-3; abandoned at 0-1 at half-time after violence against referees and visiting players
- decidido fora de campo — AS OTR ASC Kara (2024-01-14): awarded 0-3; abandoned at 1-2 in 68', OTR walked off
- decidido fora de campo — ASC Kara Espoir de Tsévié (2024-02-10): awarded 3-0; originally 0-0, Espoir fielded ineligible player
- abandonado/suspenso, sem valer — Tambo AS OTR (2024-04-21): abandoned at 0-0 in 17' due to heavy rain
- abandonado/suspenso, sem valer — Gomido Unisport de Sokodé (2024-06-26): abandoned at 0-1 in 40' due to rain
- decidido fora de campo — Gbohloé-Su Gbikinti de Bassar (2024-07-07): awarded 3-0, Gbikinti forfeited

### 2024/25

- O ogol dá 0-0 em 13 jogos que a RSSSF tem com outro placar (10 deles de janeiro de 2025: parece placar não lançado) e outro placar em 2 (ASKO Kara x Unisport de Sokodé, 1-0 no ogol e 1-1 na RSSSF; Espoir x Tambo, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final. O ogol dá outra data (7 dias antes) a 6 jogos de maio de 2025; fica a da RSSSF.
- Artilheiro de uma fonte só (não entra no pacote): Akoro Bilali, 12 gols.
- ogol: 182 jogos casados (edição 193562 do ogol, 182 jogos)
- placar diferente no ogol — ASKO Kara x Unisport de Sokodé (2025-01-12): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — AS Binah x AC Barracuda (2025-01-18): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Gbohloé-Su x Doumbé (2025-01-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASC Kara x Espoir de Tsévié (2025-01-19): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Unisport de Sokodé x Etoile Filante de Lomé (2025-01-19): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Entente II x ASKO Kara (2025-01-19): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Doumbé x ASC Kara (2025-01-22): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Gomido x AC Barracuda (2025-01-22): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Tambo x CDF Haknour (2025-01-22): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Tsévié x AS OTR (2025-01-22): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Unisport de Sokodé x AS Binah (2025-01-22): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASKO Kara x AC Barracuda (2025-02-16): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Tsévié x Tambo (2025-02-16): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Gbohloé-Su x AS OTR (2025-03-05): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Unisport de Sokodé x Entente II: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- data diferente no ogol — Gomido x AS Binah: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- data diferente no ogol — Etoile Filante de Lomé x Gbohloé-Su: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- data diferente no ogol — ASKO Kara x ASC Kara: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- data diferente no ogol — Espoir de Tsévié x CDF Haknour: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- data diferente no ogol — Tambo x AC Barracuda: RSSSF 2025-05-18, ogol 2025-05-11; fica a da RSSSF
- placar diferente no ogol — Gomido x Doumbé (2025-06-01): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Etoile Filante de Lomé Espoir de Tsévié (2024-12-18): awarded 0-3; originally 1-1, Etoile made 6 substitutions
- decidido fora de campo — ASC Kara ASKO Kara (2025-01-26): awarded 0-3, originally 1-1
- decidido fora de campo — Tambo Doumbé (2025-03-02): awarded 3-0, Doumbé forfeited
- decidido fora de campo — Doumbé Espoir de Tsévié (2025-03-06): awarded 0-3, Doumbé forfeited
- decidido fora de campo — AC Barracuda ASKO Kara (2025-06-01): awarded 3-0; originally 1-2
- decidido fora de campo — Gomido Etoile Filante de Lomé (2025-06-08): awarded 0-3; originally 1-1, Gomido used ineligible player

### 2025/26

- O ogol dá outro placar em 3 jogos (Gomido x Entente II, 0-0 no ogol e 0-1 na RSSSF; AS OTR x AC Barracuda, 1-1 e 0-1; ASKO Kara x ASC Kara, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final.
- Artilheiro de uma fonte só (não entra no pacote): Souleymane Coulibaly, 13 gols.
- ogol: 182 jogos casados (edição 209721 do ogol, 182 jogos)
- placar diferente no ogol — AS OTR x AC Barracuda (2025-11-23): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — ASKO Kara x ASC Kara (2025-11-23): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Gomido x Entente II (2026-01-04): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — ASC Kara Unisport de Sokodé (2025-11-16): awarded 3-0, Unisport forfeited
- decidido fora de campo — AC Semassi Tambo (2026-02-01): awarded 0-3; abandoned at 0-0 in 90' due to crowd trouble


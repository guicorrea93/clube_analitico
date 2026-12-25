# Campeonato Bonairiano (liga da B.V.B./F.F.B., 1ª divisão de Bonaire) — coleta de dados

Gerado por `python coleta/bon-1/importar.py`. Pacote em `data/coleta/bon-1/pacote/`.

**Edições:** 52, uma por título oficial da B.V.B./F.F.B., como a lista de campeões da RSSSF (`bonairechamp.html`, 51 títulos de 1960/61 a 2024/25, com o vice desde 1967/68), e 2019/20, abandonado sem campeão (covid-19). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A). De 1967 a 2010 a liga está numa seção "Bonaire <temporada>" das páginas das Antilhas Holandesas (`nedantAA.html`, `aruba67.html` e `aruba68.html`; lê-se só essa seção: Curaçao, Aruba e a Kopa Antiano ficam de fora); de 2013 em diante, a seção "Kampionato" das páginas `bonaireAAAA.html` (o rótulo do arquivo não é o da temporada: bonaire2015 = 2015/16, bonaire2017 = 2016/17, ..., bonaire2023 = 2023/24, bonaire2024 = 2024/25). Ficam de fora os três torneios de transição que a lista não conta como título (2000/01, 2002/03 e 2005/06), os anos sem liga (1964/65, 1966/67, 1973/74, 1982 e 2011), a 2025/26 (suspensa em junho de 2026, sem campeão), a liga dissidente da FDF de 2008 (Pre-Temporada e Kompetensia di Liga Semi-Prof), as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day Cup, Torneo 60 Aña), a Kopa Antiano e as divisões de baixo.

**Edições sem jogos (28) e com parte dos jogos (7):** 24 anos só com o campeão (17 deles com o vice, quando a lista dá); 4 só com as tabelas (1967/68, só a ordem dos quatro primeiros; 1973; 1974/75; 1999/00); 1976, 1977, 1983, 1988, 1997, 2001/02 e 2004/05 com parte dos jogos. As 17 edições com todos os jogos (1968/69, 2003/04, 2006/07 a 2010 e 2013 a 2024/25, com 2019/20 até a parada) fecham com as tabelas da página.

**Fonte:** RSSSF (`data/coleta/bon-1/rsssf/`). A ESPN não cobre a liga; o ogol fica só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/bon-1/clubes_bon.py` (Real Rincon = Real (Rincon) = SV Real; Atlétiko Tera Corá = ATC = SV Atlético (Tera Kòrá); o Atlétiko Flamingo, clube novo em 2008, separado do Flamingo dos anos 60 a 80; Juventus, Vitesse, Uruguay, Young Boys, Independiente, Deportivo e Flamingo com o país no nome).

**Pontos:** 2 por vitória até 1988, 3 de 1999/00 em diante (pelas tabelas da página).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1960/61 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1961/62 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1962/63 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1963/64 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1965/66 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | RSSSF (aruba67, tabela parcial) |
| 1968/69 | 4 | 19 (18) | 60 | 0 | 1 / 0 | Vitesse (Bonaire) | RSSSF (aruba68) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1970/71 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Rincon | lista de campeões da RSSSF (bonairechamp.html) |
| 1973 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Real Rincon | RSSSF (nedant73) |
| 1974/75 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | RSSSF (nedant75) |
| 1976 | 4 | 3 (3) | 9 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1977 | 5 | 11 (11) | 29 | 0 | 0 / 0 | Juventus (Bonaire) | RSSSF (nedant77) |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Rincon | lista de campeões da RSSSF (bonairechamp.html) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1983 | 7 | 2 (2) | 5 | 0 | 0 / 0 | Uruguay (Bonaire) | RSSSF (nedant83) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Rincon | lista de campeões da RSSSF (bonairechamp.html) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1988 | 8 | 1 (1) | 0 | 0 | 0 / 0 | Estrellas | RSSSF (nedant88) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vitesse (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Vespo | lista de campeões da RSSSF (bonairechamp.html) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Rincon | lista de campeões da RSSSF (bonairechamp.html) |
| 1997 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Real Rincon | lista de campeões da RSSSF (bonairechamp.html) |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | lista de campeões da RSSSF (bonairechamp.html) |
| 1999/00 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Estrellas | RSSSF (nedant00) |
| 2001/02 | 7 | 6 (6) | 10 | 0 | 0 / 0 | Estrellas | RSSSF (nedant02) |
| 2003/04 | 7 | 55 (55) | 181 | 1 | 2 / 0 | Real Rincon | RSSSF (nedant04 + jogos da fase final) |
| 2004/05 | 7 | 19 (19) | 37 | 1 | 0 / 0 | Juventus (Bonaire) | RSSSF (nedant05) |
| 2006/07 | 7 | 76 (76) | 245 | 1 | 2 / 0 | Vespo | RSSSF (nedant07 + jogos da fase final) |
| 2007/08 | 9 | 79 (79) | 258 | 147 | 2 / 0 | Juventus (Bonaire) | RSSSF (nedant08 + jogos da fase final) |
| 2009 | 9 | 86 (86) | 303 | 208 | 2 / 0 | Juventus (Bonaire) | RSSSF (nedant09 + jogos da fase final) |
| 2010 | 8 | 70 (70) | 233 | 0 | 2 / 0 | Juventus (Bonaire) | RSSSF (nedant2010 + jogos da fase final) |
| 2012 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus (Bonaire) | lista de campeões da RSSSF (bonairechamp.html) |
| 2013 | 9 | 85 (85) | 315 | 5 | 2 / 0 | Juventus (Bonaire) | RSSSF (bonaire2013 + jogos da fase final) |
| 2014 | 9 | 87 (87) | 380 | 4 | 2 / 0 | Real Rincon | RSSSF (bonaire2014 + jogos da fase final) |
| 2015/16 | 9 | 86 (86) | 297 | 0 | 3 / 0 | Atlétiko Flamingo | RSSSF (bonaire2015 + jogos da fase final) |
| 2016/17 | 9 | 94 (94) | 315 | 2 | 3 / 0 | Real Rincon | RSSSF (bonaire2017 + jogos da fase final) |
| 2017/18 | 9 | 94 (94) | 354 | 0 | 3 / 0 | Real Rincon | RSSSF (bonaire2018 + jogos da fase final) |
| 2018/19 | 8 | 56 (55) | 201 | 0 | 1 / 0 | Real Rincon | RSSSF (bonaire2019) |
| 2019/20 | 10 | 55 (55) | 242 | 0 | 0 / 0 | None | RSSSF (bonaire2020) |
| 2021 | 10 | 53 (52) | 166 | 3 | 2 / 0 | Real Rincon | RSSSF (bonaire2021 + jogos da fase final) |
| 2022 | 10 | 67 (67) | 263 | 3 | 3 / 0 | Real Rincon | RSSSF (bonaire2022 + jogos da fase final) |
| 2023/24 | 11 | 77 (77) | 379 | 0 | 3 / 0 | Real Rincon | RSSSF (bonaire2023 + jogos da fase final) |
| 2024/25 | 11 | 77 (77) | 413 | 4 | 3 / 0 | Real Rincon | RSSSF (bonaire2024 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1960/61

- a 1ª liga da B.V.B. atual (fundada em 31/05/1960 por oito clubes; a lista: "its first league competition finished in 1961"); as federações de mesmo nome de 1933-37 e 1954 não deixaram dados
- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1961/62

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1962/63

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1963/64

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1965/66

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1967/68

- só a ordem dos quatro primeiros ("Top Final Table", sem números): a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (aruba67); os outros três (Flamingo, Vespo e Uruguay) caíram para a nova B-Klasse ("the other 3 participants (Flamingo, Vespo, Uruguay) were relegated to the new B-Klasse") e entram no fim da classificação, sem posição conhecida entre eles, como rebaixados
- só a tabela: a página da RSSSF não tem os jogos

### 1968/69

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (aruba68): os quatro clubes do Hoofdklasse em três turnos (18 jogos); S.U.N.T. x Vitesse foi abandonado com 1-1 ("due to darkness") e o 1-1 seguinte é o jogo de novo ou a homologação do placar (a página não sabe: "replay or homologation abandoned match?"), como a tabela conta; o A-Klasse, de baixo, fica fora
- abandonado/suspenso, sem valer — S.U.N.T. Vitesse (Bonaire) (s/d): abandoned at 1-1 due to darkness

### 1969/70

- o vice é o Estrellas: o Real Rincon foi o 2º até um protesto do Estrellas ser aceito, os dois ficaram empatados e o Real Rincon não quis jogar o desempate (a nota da nedant70)
- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1970/71

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1971/72

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1973

- só a tabela: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant73); a tabela dá 6 pontos ao S.U.N.T. (3 vitórias e 2 empates dariam 8), sem nota na página: fica o publicado
- só a tabela: a página da RSSSF não tem os jogos

### 1974/75

- só a tabela: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant75)
- só a tabela: a página da RSSSF não tem os jogos

### 1976

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant76): só o 1º jogo do campeonato (Estrellas 1-0 Vespo) e a decisão do título entre o Juventus e o Real Rincon, empatados em pontos ("Championship Playoff": 3-2 e 2-1 para o Juventus); sem tabela, a classificação são o campeão e o vice da lista

### 1977

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant77): a tabela de 7 de outubro, os dois jogos que faltavam e a tabela final da fase regular (sem os gols); os três primeiros jogaram três triangulares pelo título: os dois primeiros só com empates (o "Real Rincon drw Juventus" do 2º, sem placar, entra como empate sem gols conhecidos e sem data: a página dá "[Nov 20?]"); o 3º, com prorrogação e pênaltis previstos para os empates, foi ganho pelo Juventus (duas vitórias); a classificação é a tabela do 3º triangular e, depois, a da fase regular
- empate sem placar conhecido — Real Rincon Juventus (Bonaire) (s/d)

### 1978

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1979

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1980/81

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1983

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant83): só uma tabela de 5 de outubro (2 a 4 jogos por clube, turno único) e a final (Uruguay 2-0 e 3-0 Estrellas); a classificação é o campeão e o vice e, depois, a ordem dessa tabela

### 1984

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1986

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1987

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1988

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant88): a tabela da fase regular, a do desempate do 2º lugar ("Second Place Playoff", com o Flamingo admitido "for unclear reasons") e a final, sem placar ("Juventus lt Estrellas": o Estrellas venceu); a classificação é o campeão e o vice e, depois, a ordem da tabela da fase regular
- vitória do visitante sem placar conhecido — Juventus (Bonaire) Estrellas (1988-10-09)

### 1989

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1992

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1993

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1994

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1995

- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1996

- a lista dá o placar da final (Real Rincon 0-0 e 1-0 Vespo), sem datas nem mando: os jogos ficam fora
- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1997

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant97, "Bonaire Championship"): só a final (Real Rincon 1-0 Estrellas)

### 1998/99

- só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 1999/00

- só as tabelas: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant00, "Bonaire Championship 2000"): a fase regular, a 2ª fase ("Final di Playoff"; a página: "total GD -2") e a final ("Kampeonato", dois jogos, 4-1 no agregado); a classificação é a tabela da final, depois a da 2ª fase e, depois, a da fase regular; a Juventus foi à Kopa Antiano no lugar do campeão Estrellas ("following 'irregularities'")
- só a tabela: a página da RSSSF não tem os jogos

### 2001/02

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant02, "Bonaire 2002"; o "Bonaire 2001" da mesma página é o torneio de transição 2000/01, fora): só uma tabela da fase regular de 20 de agosto, o playoff e a final (Estrellas 1-0 Real Rincon); o Uruguay foi excluído do playoff pelos incidentes de 25 de agosto e os resultados dele foram anulados; o ATC não apareceu contra o Real Rincon (dado por 0-3); a classificação é a tabela final do playoff e, depois, a ordem da tabela de 20 de agosto
- corrigido — Atlétiko Tera Corá x Uruguay (Bonaire) (2001-08-21): o Uruguay foi excluído do playoff em 12/09 e os resultados dele foram anulados
- corrigido — Real Rincon x Uruguay (Bonaire) (2001-08-25): o Uruguay foi excluído do playoff em 12/09 e os resultados dele foram anulados
- anulado — Atlétiko Tera Corá 3-2 Uruguay (Bonaire) (2001-08-21)
- anulado — Real Rincon 0-0 Uruguay (Bonaire) (2001-08-25)
- decidido fora de campo — Atlétiko Tera Corá Real Rincon (s/d): ATC dns, awarded 0-3

### 2003/04

- Estrellas x Uruguay, da última rodada do playoff, não foi jogado ("-" na página; a tabela tem 5 jogos para os dois)

### 2004/05

- A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant05): só os jogos conhecidos da fase regular e do playoff, as tabelas e a final, que teve três jogos (0-0, 0-0 e Juventus 1-0); a classificação é a tabela do playoff e, depois, a da fase regular

### 2006/07

- Juventus 1-2 Real Rincon deu os pontos ao Juventus (jogador irregular do Real Rincon), com os gols do campo na tabela; Uruguay x Estrellas foi dado ao Estrellas por 0-3 ("Uruguay dns"); a Super Cup de setembro fica fora
- corrigido — Juventus (Bonaire) x Real Rincon (2006-10-29): pontos para o Juventus: jogador irregular do Real Rincon ("points awarded to Juventus"); os gols do campo ficam na tabela ("goal record unchanged")
- W.O./pontos para o mandante — Juventus (Bonaire) 1-2 Real Rincon (2006-10-29): points awarded to Juventus; Rincon used ineligible player Juan Zuninga; goal record unchanged
- decidido fora de campo — Uruguay (Bonaire) Estrellas (2007-06-13): awarded 0-3, Uruguay dns

### 2007/08

- o campeonato da FFB começou com os quatro clubes que ficaram na federação (Juventus, Vitesse, Estrellas e ATC, três rodadas); os cinco clubes da FDF (Vespo, Real Rincon, Uruguay, Arriba Perú e Atlétiko Flamingo) voltaram à FFB em abril e entraram na liga unificada, em que os jogos de antes valeram ("matches played in FFB championship prior to unification remain valid"); a Pre-Temporada e a liga da FDF, abandonada, ficam fora
- Uruguay 4-3 ATC foi dado ao ATC por 0-3 em 29/07, mas a decisão foi revogada em 08/08: vale o 4-3, como a tabela; Vespo x Uruguay (0-0 no campo) foi dado ao Uruguay por 0-3
- a tabela final da página dá 34 pontos ao Juventus, 3 a mais do que as 10 vitórias e o empate (31), sem nota (a soma dos pontos da tabela passa em 3 a dos jogos): fica o publicado, e a ordem não muda
- tabela nedant08:554 fora da conferência: tabela das três primeiras rodadas do campeonato da FFB (só com os quatro clubes que ficaram na FFB), antes da liga unificada; a tabela final soma esses jogos com os da liga unificada
- decidido fora de campo — Vespo Uruguay (Bonaire) (2008-07-09): awarded 0-3; originally 0-0; Vespo listed 7 (instead of 6) subsitute players

### 2009

- o Atlétiko Flamingo perdeu 3 pontos por não ter jogado a 1ª rodada (o jogo foi dado ao Arriba Perú por 3-0); a final teve dois jogos (Juventus 2-1 e 2-1)
- decidido fora de campo — Arriba Perú Atlétiko Flamingo (2009-06-07): awarded 3-0; Flamingo showed with insufficiently many players

### 2010

- dois jogos do Vitesse abandonados foram completados no mesmo dia, 21 de abril (os 4 minutos que faltavam contra o Atlétiko Flamingo e o 2º tempo contra o ATC), como a página põe; Juventus x ATC, abandonado com 1-0 aos 90', foi dado ao Juventus por 2-0; o 3º jogo da final não foi preciso
- decidido fora de campo — Juventus (Bonaire) Atlétiko Tera Corá (2010-03-14): awarded 2-0; abandoned at 1-0 in 90'

### 2012

- a lista dá o placar da final (Juventus 2-0 Estrellas), sem data nem mando: o jogo fica fora
- só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada

### 2013

- sem ocorrências

### 2014

- decidido fora de campo — Vespo Vitesse (Bonaire) (2014-10-14): awarded 3-0; originally 2-3
- não jogado — Real Rincon Estrellas (2014-12-14)

### 2015/16

- o Estrellas desistiu (ou foi excluído) no fim do 1º turno e os oito jogos dele foram anulados: fica fora da classificação; a fase regular é seguida da Buelta di 6, da Buelta di 4 e da final; a Kopa MCB 2015, na mesma página, fica fora
- anulado — Estrellas 3-2 Vitesse (Bonaire) (2015-09-16): annulled
- anulado — Estrellas 3-1 Arriba Perú (2015-09-25): annulled
- anulado — Estrellas 1-1 Uruguay (Bonaire) (2015-10-13): annulled
- anulado — Juventus (Bonaire) 2-1 Estrellas (2015-10-25): annulled
- anulado — Atlétiko Tera Corá 2-4 Estrellas (2015-11-06): annulled
- anulado — Estrellas 1-4 Real Rincon (2015-11-15): annulled
- anulado — Estrellas 1-2 Vespo (2015-12-03): annulled
- anulado — Estrellas 2-2 Atlétiko Flamingo (2015-12-13): annulled

### 2016/17

- Uruguay x Vespo, abandonado com 0-2 no intervalo (o Uruguay saiu de campo), foi dado ao Vespo por 0-3
- decidido fora de campo — Uruguay (Bonaire) Vitesse (Bonaire) (2017-02-15): awarded 3-2; originally 0-2
- decidido fora de campo — Uruguay (Bonaire) Vespo (2017-08-20): awarded 0-3; abandoned at 0-2 at half-time, Uruguay walked off

### 2017/18

- decidido fora de campo — Vitesse (Bonaire) Vespo (2018-02-28): awarded 0-3, originally 2-2
- decidido fora de campo — Vitesse (Bonaire) Uruguay (Bonaire) (2018-04-04): awarded 3-0, originally 1-1
- decidido fora de campo — Atlétiko Tera Corá Uruguay (Bonaire) (2018-04-15): awarded 3-0, originally 0-2
- decidido fora de campo — Vitesse (Bonaire) Juventus (Bonaire) (2018-04-22): awarded 3-0, originally 0-1
- decidido fora de campo — Juventus (Bonaire) Atlétiko Tera Corá (2018-05-30): awarded 0-3, originally 2-0

### 2018/19

- turno e returno sem playoff (o campeão é o 1º da tabela); Atlétiko Flamingo x Juventus não foi jogado ("remaining match not played")
- não jogado — Atlétiko Flamingo Juventus (Bonaire) (2019-05-24)

### 2019/20

- campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada ("Table at abandonment", 11 rodadas); o Torneo 60 Aña FFB 2020, na mesma página, fica fora

### 2021

- Young Boys 4-2 Estrellas, de 04/06, foi anulado e jogado de novo em 19/08 (2-2); dois jogos foram dados fora de campo (Juventus 4-2 ATC, dado ao ATC por 0-3; Vespo 1-1 Young Boys, dado ao Vespo por 3-0); a FFB Cup, na mesma página, fica fora
- decidido fora de campo — Juventus (Bonaire) Atlétiko Tera Corá (2021-02-17): awarded 0-3; originally 4-2
- decidido fora de campo — Vespo Young Boys (Bonaire) (2021-02-21): awarded 3-0; originally 1-1
- anulado — Young Boys (Bonaire) 4-2 Estrellas (2021-06-04): annulled

### 2022

- decidido fora de campo — Real Rincon Juventus (Bonaire) (2022-03-21): awarded 3-0, Juventus dns
- decidido fora de campo — Young Boys (Bonaire) Uruguay (Bonaire) (2022-03-23): awarded 3-0, originally 0-1
- decidido fora de campo — Estrellas Juventus (Bonaire) (2022-07-17): awarded 3-0, Juventus dns
- decidido fora de campo — Arriba Perú Real Rincon (2022-07-03): awarded 0-3, Arriba Perú dns

### 2023/24

- decidido fora de campo — Young Boys (Bonaire) Vitesse (Bonaire) (2023-11-14): awarded 0-3, Young Boys dns

### 2024/25

- Young Boys x Independiente (2-3 no campo) foi dado ao Young Boys por 3-0 (jogador irregular do Independiente)
- decidido fora de campo — Young Boys (Bonaire) Independiente (Bonaire) (2025-03-14): awarded 3-0; originally 2-3, Independiente fielded ineligible player


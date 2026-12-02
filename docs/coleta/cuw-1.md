# Campeonato de Curaçao (C.V.B. / F.F.K.) — coleta de dados

Gerado por `python coleta/cuw-1/importar.py`. Pacote em `data/coleta/cuw-1/pacote/`.

**Edições:** 96, uma por temporada, como a lista de campeões da RSSSF (`curacaochamp.html`, 92 títulos de 1921 a 2025/26). Escopo decidido em 02/12/2026: o campeonato da federação da ilha desde o primeiro, de 1921 (em mata-mata); semiprofissional desde 1974 (Sekshon Pagá, depois Promé Divishon), a mesma competição; os torneios não terminados (1923/24, 1939, 1946, 2023/24) entram sem campeão; os anos sem campeonato não têm edição. Ficam fora a Kopa Antiano (campeonato das Antilhas Holandesas entre os melhores de Curaçao, Aruba e Bonaire, 1960-2010, torneio regional), a liga católica (K.S.C., 1939-1948) e a federação dissidente V.C.V.F. (1973).

**Edições sem jogos (60) e com jogos incompletos (5):** os anos sem página da RSSSF (só o campeão e o vice) e os que a página só tem as tabelas.

**Fontes:** RSSSF (`data/coleta/cuw-1/rsssf/`): de 1960 a 2010 a página é das Antilhas Holandesas e a seção de Curaçao começa no título "Curaçao <temporada>"; a repescagem contra clube da 2ª divisão fica fora. A ESPN não cobre a liga de Curaçao.

**Clubes:** nomes e identidades no começo de `coleta/cuw-1/clubes_cuw.py`. Homônimos de clubes do banco (holandeses e outros) levam a cidade: Veendam, Progreso, Stormvogels, Ajax, P.S.V., Arsenal, Independiente, Juliana, Volharding e Deportivo Portugués "de Willemstad"; Santa Cruz de Curaçao.

**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1921 | 8 | 8 (8) | 16 | 0 | 0 / 0 | Sparta | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1921/22 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juliana de Willemstad | lista de campeões da RSSSF (campeão e vice) |
| 1922/23 | 7 | 33 (33) | 65 | 2 | 1 / 0 | Sparta | RSSSF (nedant23) |
| 1923/24 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1924/25 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sparta | lista de campeões da RSSSF (campeão e vice) |
| 1925/26 | 6 | 13 (13) | 8 | 0 | 0 / 0 | Jong Holland | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1926/27 | 0 | 0 (0) | 0 | 0 | 0 / 0 | D.F.C. | lista de campeões da RSSSF (campeão e vice) |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1929 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Asiento | lista de campeões da RSSSF (campeão e vice) |
| 1930 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Asiento | lista de campeões da RSSSF (campeão e vice) |
| 1931 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Volharding de Willemstad | RSSSF (nedant31) |
| 1932 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | RSSSF (nedant32) |
| 1933 | 10 | 39 (39) | 107 | 0 | 1 / 0 | Transvaal | RSSSF (nedant33) |
| 1934/35 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Asiento | RSSSF (nedant34) |
| 1935/36 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | RSSSF (nedant35) |
| 1936/37 | 8 | 0 (0) | 0 | 0 | 0 / 0 | R.C.C. | RSSSF (nedant36) |
| 1937/38 | 9 | 69 (69) | 193 | 0 | 0 / 0 | Jong Holland | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1938 | 9 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant38) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1940-42 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1942/43 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Independiente de Willemstad | lista de campeões da RSSSF (campeão e vice) |
| 1943/44 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1944-46 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1948/49 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1949/50 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1950/51 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1951/52 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1952/53 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1953/54 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1955/56 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1958/59 | 0 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1959/60 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1960/61 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1961/62 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1962/63 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Veendam de Willemstad | lista de campeões da RSSSF (campeão e vice) |
| 1963/64 | 8 | 59 (57) | 212 | 0 | 1 / 0 | Jong Colombia | RSSSF (nedant64) |
| 1964/65 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Scherpenheuvel | lista de campeões da RSSSF (campeão e vice) |
| 1965/66 | 8 | 57 (56) | 185 | 0 | 1 / 0 | Jong Colombia | RSSSF (nedant66) |
| 1966/67 | 8 | 57 (56) | 204 | 0 | 0 / 1 | Jong Colombia | RSSSF (nedant67) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Colombia | lista de campeões da RSSSF (campeão e vice) |
| 1968/69 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Scherpenheuvel | lista de campeões da RSSSF (campeão e vice) |
| 1969/70 | 8 | 69 (68) | 212 | 0 | 1 / 1 | Jong Colombia | RSSSF (nedant70) |
| 1971/72 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant72) |
| 1973 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Jong Colombia | RSSSF (nedant73) |
| 1974/75 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Jong Colombia | RSSSF (nedant75) |
| 1976 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Jong Colombia | RSSSF (nedant76) |
| 1976/77 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant77) |
| 1978 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | RSSSF (nedant78) |
| 1979 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant79) |
| 1980 | 4 | 6 (6) | 14 | 0 | 0 / 0 | S.U.B.T. | lista de campeões da RSSSF (campeão e vice) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | lista de campeões da RSSSF (campeão e vice) |
| 1982 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant82) |
| 1983 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant83) |
| 1984 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant84) |
| 1985 | 8 | 0 (0) | 0 | 0 | 0 / 0 | S.U.B.T. | RSSSF (nedant85) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Centro Dominguito | lista de campeões da RSSSF (campeão e vice) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jong Colombia | lista de campeões da RSSSF (campeão e vice) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1993 | 2 | 2 (2) | 6 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1994 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Jong Colombia | lista de campeões da RSSSF (campeão e vice) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sithoc | lista de campeões da RSSSF (campeão e vice) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Undeba | lista de campeões da RSSSF (campeão e vice) |
| 1997 | 4 | 5 (5) | 14 | 0 | 0 / 0 | Undeba | RSSSF (nedant97) |
| 1998/99 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Jong Holland | RSSSF (nedant99) |
| 2000 | 10 | 60 (60) | 137 | 4 | 0 / 0 | Jong Colombia | RSSSF (nedant00) |
| 2001/02 | 10 | 113 (203) | 255 | 2 | 3 / 0 | Centro Barber | RSSSF (nedant02) |
| 2002/03 | 10 | 111 (201) | 260 | 0 | 3 / 0 | Centro Barber | RSSSF (nedant03) |
| 2003/04 | 10 | 94 (94) | 240 | 2 | 0 / 2 | Centro Barber | RSSSF (nedant04) |
| 2004/05 | 10 | 108 (108) | 275 | 38 | 1 / 2 | Centro Barber | RSSSF (nedant05) |
| 2005/06 | 10 | 92 (182) | 207 | 0 | 1 / 0 | Undeba | RSSSF (nedant06) |
| 2006/07 | 10 | 110 (199) | 315 | 2 | 2 / 1 | Centro Barber | RSSSF (nedant07) |
| 2007/08 | 10 | 97 (187) | 268 | 129 | 2 / 0 | Undeba | RSSSF (nedant08) |
| 2009 | 12 | 154 (153) | 412 | 323 | 3 / 0 | Hubentut Fortuna | RSSSF (nedant09) |
| 2009/10 | 11 | 132 (132) | 407 | 166 | 3 / 1 | Hubentut Fortuna | RSSSF (nedant2010) |
| 2010/11 | 10 | 113 (113) | 305 | 16 | 4 / 0 | Hubentut Fortuna | RSSSF (curacao2011) |
| 2012 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Centro Dominguito | RSSSF (curacao2012) |
| 2013 | 10 | 112 (112) | 310 | 5 | 3 / 0 | Centro Dominguito | RSSSF (curacao2013) |
| 2014 | 10 | 112 (112) | 340 | 1 | 3 / 0 | Centro Barber | RSSSF (curacao2014) |
| 2015 | 10 | 113 (113) | 370 | 0 | 3 / 0 | Centro Dominguito | RSSSF (curacao2015) |
| 2016 | 10 | 112 (112) | 388 | 3 | 4 / 0 | Centro Dominguito | RSSSF (curacao2016) |
| 2017 | 10 | 112 (112) | 330 | 0 | 3 / 0 | Centro Dominguito | RSSSF (curacao2017) |
| 2017/18 | 10 | 112 (112) | 286 | 1 | 3 / 0 | Jong Holland | RSSSF (curacao2018) |
| 2018/19 | 10 | 112 (112) | 308 | 0 | 4 / 0 | Vesta | RSSSF (curacao2019) |
| 2019/20 | 10 | 112 (112) | 353 | 1 | 4 / 0 | Scherpenheuvel | RSSSF (curacao2020) |
| 2021 | 10 | 112 (112) | 320 | 1 | 4 / 0 | Jong Holland | RSSSF (curacao2021) |
| 2022 | 10 | 112 (112) | 294 | 277 | 3 / 0 | Jong Holland | RSSSF (curacao2022) |
| 2023/24 | 10 | 71 (71) | 235 | 0 | 1 / 0 | None | RSSSF (curacao2024) |
| 2025/26 | 10 | 112 (112) | 394 | 1 | 3 / 0 | Inter Willemstad | RSSSF (curacao2026) |

## Conferência e correções, edição a edição

### 1921

- torneio em mata-mata: os jogos da página

### 1921/22

- sem página da RSSSF: só o campeão e o vice

### 1922/23

- anulado — Sparta 0-0 Juliana de Willemstad (s/d): annulled
- anulado — Jong Holland 0-0 Juliana de Willemstad (s/d): annulled
- anulado — Juliana de Willemstad 2-1 Asiento (s/d): annulled

### 1923/24

- sem página da RSSSF: só o campeão e o vice

### 1924/25

- sem página da RSSSF: só o campeão e o vice

### 1925/26

- anulado — Sparta 1-1 Volharding de Willemstad (s/d): annulled
- anulado — Paramaribo 0-0 Sparta (1925-09-13): annulled
- anulado — Jong Holland 0-0 Volharding de Willemstad (1925-09-27): annulled
- anulado — Sparta 2-1 Jong Holland (1925-10-11): annulled
- anulado — Volharding de Willemstad 5-0 D.F.C. (1925-10-18): annulled
- anulado — Sparta 7-0 D.F.C. (1925-11-01): annulled
- anulado — Volharding de Willemstad 0-0 Stormvogels de Willemstad (1925-11-01): annulled
- anulado — Volharding de Willemstad 0-0 Paramaribo (1925-11-01): annulled

### 1926/27

- sem página da RSSSF: só o campeão e o vice

### 1928

- sem página da RSSSF: só o campeão e o vice

### 1929

- sem página da RSSSF: só o campeão e o vice

### 1930

- sem página da RSSSF: só o campeão e o vice

### 1931

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1932

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1933

- anulado — Trekvogels 0-4 Volharding de Willemstad (1933-04-16): annulled

### 1934/35

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1935/36

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1936/37

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1937/38

- a liga foi encurtada depois de dezembro (nascimento da princesa Beatriz): dois dos quatro jogos finais estão na página sem placar ("presumably win", "presumably drawn"); o Volharding saiu da federação e o Jong Holland foi declarado campeão
- tabela nedant37:156 fora da conferência: tabela parcial de 22/12/1937 (depois a liga foi encurtada a quatro jogos)
- anulado — Asiento 2-4 Jong Holland (1938-04-25): annulled, replayed Jul 25
- não jogado — Volharding de Willemstad Asiento (1938-07-11)
- não jogado — Scherpenheuvel Hollandia (1938-09-05)
- não jogado — Asiento R.C.C. (1938-09-26)
- não jogado — Scherpenheuvel Hercules (1938-09-26)
- abandonado/suspenso, sem valer — S.U.B.T. Hollandia (1938-10-31)
- abandonado/suspenso, sem valer — Asiento Hollandia (1938-12-05): abandoned at 3-1
- não jogado — Hollandia R.C.C. (1938-12-19)

### 1938

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1939

- sem página da RSSSF: só o campeão e o vice

### 1940

- sem página da RSSSF: só o campeão e o vice

### 1940-42

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1942/43

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1943/44

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1944-46

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1946

- sem página da RSSSF: só o campeão e o vice

### 1947

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1948/49

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1949/50

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1950/51

- sem página da RSSSF: só o campeão e o vice

### 1951/52

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1952/53

- sem página da RSSSF: só o campeão e o vice

### 1953/54

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1955/56

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1956

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1958/59

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1959/60

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1960/61

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1961/62

- sem página da RSSSF: só o campeão e o vice

### 1962/63

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1963/64

- abandonado/suspenso, sem valer — Veendam de Willemstad Jong Colombia (1963-11-18): abandoned at 2-1 in 61'; to be replayed
- não jogado — Veendam de Willemstad Jong Colombia (1964-07-07): replay Nov 18, 1963; match was postponed on Jul 7; jogo repetido (o primeiro foi suspenso)

### 1964/65

- sem página da RSSSF: só o campeão e o vice

### 1965/66

- abandonado/suspenso, sem valer — Jong Colombia Veendam de Willemstad (1965-10-13): annulled, Jong Colombia won 3-1 but Oct 15]                                 used suspended player Hubert Constancia

### 1966/67

- Sithoc x Veendam: um jogo entre eles falta na página (a tabela o conta, empate 1-1)
- tabela publicada x jogos — nedant67:69: Sithoc tabela [14, 5, 5, 4, 20, 18] jogos [13, 5, 4, 4, 19, 17] — a diferença vem de Veendam de Willemstad x Sithoc (1966-08-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — nedant67:69: Veendam de Willemstad tabela [14, 3, 6, 5, 19, 25] jogos [13, 3, 5, 5, 18, 24] — a diferença vem de Veendam de Willemstad x Sithoc (1966-08-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- abandonado/suspenso, sem valer — Veendam de Willemstad Sithoc (1966-08-15): abandoned at 1-1 in 78' due to unplayable pitch; Aug 19]                                 replayed Oct 7
- abandonado/suspenso, sem valer — Veendam de Willemstad 1-1 Sithoc (1966-10-07): replay abandoned match Aug 15; jogo repetido (o primeiro foi suspenso)

### 1967/68

- sem página da RSSSF: só o campeão e o vice

### 1968/69

- sem página da RSSSF: só o campeão e o vice

### 1969/70

- Jong Holland: um gol a mais pró e contra nos jogos da página do que na tabela
- tabela publicada x jogos — nedant70:328: Jong Holland tabela [14, 3, 4, 7, 17, 35] jogos [14, 3, 4, 7, 18, 36] — a outra tabela publicada (nedant70) fecha com os jogos: o erro é desta tabela
- não jogado — Veendam de Willemstad S.U.B.T. (1970-04-22): no referee

### 1971/72

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1973

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1974/75

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1976

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1976/77

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1978

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1979

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1980

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1981

- sem página da RSSSF: só o campeão e o vice

### 1982

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1983

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1984

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1985

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1986

- sem página da RSSSF: só o campeão e o vice

### 1987

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1988

- sem página da RSSSF: só o campeão e o vice

### 1989

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1990/91

- sem página da RSSSF: só o campeão e o vice

### 1991

- sem página da RSSSF: só o campeão e o vice

### 1992

- sem página da RSSSF: só o campeão e o vice

### 1993

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1994

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1995/96

- sem página da RSSSF: só o campeão e o vice

### 1996

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1997

- sem ocorrências

### 1998/99

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2000

- sem ocorrências

### 2001/02

- abandonado/suspenso, sem valer — Jong Holland S.U.B.T. (2001-10-21): abandoned at 0-0

### 2002/03

- sem ocorrências

### 2003/04

- a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- Centro Barber, Victory Boys e Jong Colombia: placares da página com dois gols de diferença da tabela
- a repescagem contra clube da 2ª divisão fica fora
- tabela publicada x jogos — nedant04:57: Centro Barber tabela [18, 11, 6, 1, 47, 9] jogos [18, 11, 6, 1, 47, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — nedant04:57: Victory Boys tabela [18, 9, 7, 2, 32, 17] jogos [18, 9, 7, 2, 34, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — nedant04:57: Jong Colombia tabela [18, 7, 3, 8, 26, 21] jogos [18, 7, 3, 8, 24, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — nedant04:57: Santa Cruz de Curaçao tabela [17, 4, 3, 10, 10, 38] jogos [16, 3, 3, 10, 10, 38] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — nedant04:57: Centro Dominguito tabela [17, 3, 4, 10, 11, 24] jogos [16, 3, 4, 9, 11, 24] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — nedant04:314: Victory Boys tabela [3, 2, 1, 0, 4, 1] jogos [2, 2, 0, 0, 4, 1] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — nedant04:314: Sithoc tabela [3, 0, 2, 1, 1, 2] jogos [2, 0, 1, 1, 1, 2] — faltam 1 jogo(s) do clube na página
- não jogado — Sithoc Undeba (2005-12-14): referee dns

### 2004/05

- a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- a repescagem contra clube da 2ª divisão fica fora
- tabela publicada x jogos — nedant05:46: Victory Boys tabela [17, 10, 6, 1, 39, 15] jogos [16, 9, 6, 1, 35, 15] — a outra tabela publicada (nedant05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — nedant05:46: Centro Dominguito tabela [17, 8, 5, 4, 18, 19] jogos [16, 8, 5, 3, 18, 15] — a outra tabela publicada (nedant05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — nedant05:46: Jong Holland tabela [18, 3, 6, 9, 11, 17] jogos [18, 3, 6, 9, 11, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — nedant05:46: Santa Cruz de Curaçao tabela [17, 2, 1, 14, 16, 43] jogos [17, 2, 1, 14, 17, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — nedant05:372: Victory Boys tabela [3, 2, 0, 1, 1, 2] jogos [2, 1, 0, 1, 1, 2] — a outra tabela publicada (nedant05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — nedant05:372: Jong Colombia tabela [3, 0, 1, 2, 1, 2] jogos [2, 0, 1, 1, 1, 2] — a outra tabela publicada (nedant05) fecha com os jogos: o erro é desta tabela
- abandonado/suspenso, sem valer — Centro Dominguito 0-4 Victory Boys (2004-11-26): abandoned at 0-4 in 72';

### 2005/06

- não jogado — Victory Boys S.U.B.T. (2006-03-19): annulled, originally 1-1; May 6, replay]                                Victory Boys fielded
- abandonado/suspenso, sem valer — Undeba Centro Barber (2006-03-26): abandoned at 1-0 (due to

### 2006/07

- a página traz jogos só com o resultado ("lt", "bt") ou sem resultado ("-"); ficam fora, e a tabela publicada os conta: por isso clubes com um jogo a menos
- tabela publicada x jogos — nedant07:50: Undeba tabela [18, 9, 3, 6, 34, 21] jogos [17, 9, 2, 6, 34, 21] — a outra tabela publicada (nedant07) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — nedant07:50: Sithoc tabela [18, 8, 5, 5, 27, 21] jogos [17, 8, 4, 5, 27, 21] — a outra tabela publicada (nedant07) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — nedant07:50: Jong Holland tabela [17, 2, 5, 10, 11, 34] jogos [16, 2, 4, 10, 11, 34] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — nedant07:50: Centro Dominguito tabela [18, 3, 4, 11, 20, 35] jogos [17, 3, 3, 11, 20, 35] — a diferença vem de Centro Dominguito x Sithoc (2007-12-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- abandonado/suspenso, sem valer — Centro Dominguito 0-0 Sithoc (2007-12-08): abandoned at 0-0 in 80' after Dominguito Dec 9]                                    walked off; first awarded to Sithoc but

### 2007/08

- sem ocorrências

### 2009

- a repescagem contra clube da 2ª divisão fica fora
- não jogado — Centro Hubenil Mahuma Centro Barber (2009-05-07): annulled; originally 1-2; Barber

### 2009/10

- Sithoc: um gol a mais nos jogos da página do que na tabela da fase final
- tabela publicada x jogos — nedant2010:525: Sithoc tabela [3, 0, 1, 2, 1, 5] jogos [3, 0, 1, 2, 2, 5] — a outra tabela publicada (nedant2010) fecha com os jogos: o erro é desta tabela
- abandonado/suspenso, sem valer — Centro Dominguito Centro Barber (2009-12-20): annulled; originally 2-1, Ashar Bernardus 1-1,                      Dominguito fielded suspended

### 2010/11

- sem ocorrências

### 2012

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2013

- a repescagem contra clube da 2ª divisão fica fora
- decidido fora de campo — Vesta Hubentut Fortuna (2013-04-06): awarded 3-0; originally 1-3,
- decidido fora de campo — Centro Dominguito Hubentut Fortuna (2013-07-13): awarded 3-0; originally 0-1,

### 2014

- a repescagem contra clube da 2ª divisão fica fora

### 2015

- a repescagem contra clube da 2ª divisão fica fora
- tabela curacao2015:141 fora da conferência: parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- abandonado/suspenso, sem valer — Centro Dominguito Victory Boys (2015-09-26): abandoned at 1-1 in first half after

### 2016

- a repescagem contra clube da 2ª divisão fica fora
- decidido fora de campo — Vesta Victory Boys (2016-06-12): awarded 3-0, originally 1-1

### 2017

- tabela curacao2017:150 fora da conferência: parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- decidido fora de campo — Centro Barber Inter Willemstad (2017-05-05): awarded 0-3, originally 3-2
- decidido fora de campo — Undeba Centro Barber (2017-06-11): awarded 3-0, originally 0-2

### 2017/18

- decidido fora de campo — Hubentut Fortuna Scherpenheuvel (2017-12-01): awarded 0-3, originally 1-1
- decidido fora de campo — Inter Willemstad Victory Boys (2018-02-24): awarded 3-0, originally 0-4; Victory Boys Feb 25]                                     fielded suspended player (Jonathan Libiana)

### 2018/19

- decidido fora de campo — Centro Dominguito Inter Willemstad (2019-03-23): awarded 0-0; abandoned at 0-0 in 65' for
- decidido fora de campo — Jong Holland Scherpenheuvel (2019-07-08): awarded 0-0; not played due to a conflict

### 2019/20

- sem ocorrências

### 2021

- tabela curacao2021:143 fora da conferência: parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial
- decidido fora de campo — Undeba Inter Willemstad (2021-07-17): awarded 0-3; originally 4-1, Undeba used
- decidido fora de campo — Inter Willemstad S.U.B.T. (2021-11-19): awarded 0-3; originally 6-0; Inter

### 2022

- tabela curacao2022:191 fora da conferência: parte de baixo da tabela de meia temporada ("Halfway Table"), separada da de cima pela linha divisória: parcial

### 2023/24

- sem ocorrências

### 2025/26

- sem ocorrências


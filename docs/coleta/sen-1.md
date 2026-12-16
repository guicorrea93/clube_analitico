# Campeonato Senegalês (1ª divisão) — coleta de dados

Gerado por `python coleta/sen-1/importar.py`. Pacote em `data/coleta/sen-1/pacote/`.

**Edições:** 64, de 1959/60 a 2025/26, como a lista de campeões da RSSSF (`senechamp.html`, "since independence"): 62 campeões, e 1965 e 2019/20 sem campeão. Temporadas como as páginas (ano civil ou duas metades); a lista usa o ano do fim (o "1960" é a 1959/60, o "2001" a 2000/01 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisões do Guilherme (16/12, opção A nas duas):** o campeonato de antes da independência (1955/56 a 1958/59) fica de fora, como na Guiné; 1965 ("not awarded") e 2019/20 ("abandoned") entram sem campeão. 1966: vale a RSSSF (Saint-Louisienne), com a nota de que algumas fontes, como a Wikipédia, dão o Olympique de Thiès (como a D-44).

**Fora do pacote:** o campeonato de antes da independência, 1961 a 1963 (sem campeonato), a 2026/27 (em andamento), as copas e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, com o vice em três anos; páginas de 1959/60, 1981, 1982, 1984 e de cada temporada de 1988/89 em diante, fora 1990: até 1999 jogos e tabelas incompletos; a temporada inteira de 2000 em diante, fora 2010/11 e 2011/12); ogol (Ligue 1: os jogos de 2010/11 a 2025/26, para conferir data e placar, e a base dos jogos de 2010/11 e 2011/12, em que a RSSSF só traz a tabela); Wikipédia em inglês (lista de campeões, que copia a da RSSSF; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/sen-1/clubes_sen.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1959/60 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympique de Thiès | sem jogos (só o campeão) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louisienne | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Espoir de Saint-Louis | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só o campeão) |
| 1971 | 2 | 0 (0) | 0 | 0 | 0 / 0 | ASFA | sem jogos (só o campeão e o vice) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFA | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFA | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Gorée | sem jogos (só o campeão) |
| 1979 | 2 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police de Dakar | sem jogos (só o campeão e o vice) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | SEIB Diourbel | sem jogos (só o campeão) |
| 1981 | 14 | 0 (0) | 0 | 0 | 0 / 0 | US Gorée | sem jogos (só a tabela final) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jaraaf | sem jogos (só a classificação incompleta) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | SEIB Diourbel | sem jogos (só o campeão) |
| 1984 | 14 | 0 (0) | 0 | 0 | 0 / 0 | US Gorée | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | SEIB Diourbel | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Jeanne d'Arc | sem jogos (só o campeão) |
| 1988/89 | 16 | 54 (54) | 74 | 0 | 0 / 0 | ASC Jaraaf | jogos incompletos (só os resultados que a página traz) |
| 1990 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Port Autonome | sem jogos (só o campeão e o vice) |
| 1990/91 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Port Autonome | sem jogos (só a tabela final) |
| 1991/92 | 16 | 235 (235) | 177 | 0 | 0 / 0 | ASEC Ndiambour | jogos incompletos (só os resultados que a página traz) |
| 1992/93 | 15 | 165 (165) | 205 | 0 | 0 / 0 | AS Douanes de Dakar | jogos incompletos (só os resultados que a página traz) |
| 1993/94 | 20 | 11 (11) | 8 | 0 | 0 / 0 | ASEC Ndiambour | jogos incompletos (só os resultados que a página traz) |
| 1995 | 18 | 145 (145) | 197 | 3 | 1 / 1 | ASC Jaraaf | 2 grupos + mata-mata |
| 1996 | 16 | 105 (105) | 90 | 3 | 0 / 0 | Sonacos | jogos incompletos (só os resultados que a página traz) |
| 1997 | 14 | 56 (56) | 69 | 0 | 0 / 0 | AS Douanes de Dakar | jogos incompletos (só os resultados que a página traz) |
| 1998 | 14 | 83 (83) | 126 | 0 | 0 / 0 | ASEC Ndiambour | jogos incompletos (só os resultados que a página traz) |
| 1999 | 14 | 182 (182) | 305 | 0 | 0 / 1 | ASC Jeanne d'Arc | pontos corridos |
| 2000 | 12 | 132 (132) | 194 | 0 | 0 / 1 | ASC Jaraaf | pontos corridos |
| 2000/01 | 14 | 183 (183) | 221 | 40 | 1 / 0 | ASC Jeanne d'Arc | pontos corridos |
| 2001/02 | 14 | 174 (174) | 263 | 0 | 1 / 0 | ASC Jeanne d'Arc | pontos corridos |
| 2002/03 | 14 | 182 (182) | 255 | 0 | 1 / 0 | ASC Jeanne d'Arc | pontos corridos |
| 2003/04 | 20 | 382 (382) | 590 | 0 | 1 / 0 | ASC Jaraaf | pontos corridos |
| 2005 | 18 | 314 (314) | 519 | 0 | 0 / 1 | Port Autonome | pontos corridos |
| 2006 | 18 | 157 (157) | 244 | 0 | 3 / 0 | AS Douanes de Dakar | 2 grupos + fase final |
| 2006/07 | 18 | 172 (172) | 289 | 27 | 1 / 2 | AS Douanes de Dakar | 2 grupos + fase final |
| 2008 | 20 | 182 (182) | 286 | 72 | 2 / 0 | AS Douanes de Dakar | 2 grupos + jogos de classificação + mata-mata |
| 2009 | 18 | 146 (146) | 227 | 86 | 2 / 0 | ASC La Linguère | 2 grupos + mata-mata |
| 2010 | 18 | 146 (146) | 257 | 95 | 2 / 0 | ASC Jaraaf | 2 grupos + mata-mata |
| 2010/11 | 16 | 240 (240) | 369 | 0 | 0 / 1 | US Ouakam | pontos corridos |
| 2011/12 | 16 | 124 (124) | 194 | 0 | 3 / 0 | Casa Sports | 2 grupos + fase final |
| 2013 | 16 | 241 (241) | 388 | 0 | 1 / 0 | Diambars | pontos corridos |
| 2013/14 | 14 | 182 (182) | 345 | 0 | 1 / 0 | AS Pikine | pontos corridos |
| 2014/15 | 14 | 182 (182) | 350 | 0 | 1 / 0 | AS Douanes de Dakar | pontos corridos |
| 2015/16 | 14 | 182 (182) | 333 | 0 | 1 / 0 | US Gorée | pontos corridos |
| 2016/17 | 14 | 182 (182) | 403 | 0 | 1 / 0 | Génération Foot | pontos corridos |
| 2017/18 | 15 | 210 (210) | 456 | 0 | 1 / 0 | ASC Jaraaf | pontos corridos |
| 2018/19 | 14 | 182 (182) | 362 | 0 | 1 / 0 | Génération Foot | pontos corridos |
| 2019/20 | 14 | 91 (91) | 169 | 0 | 0 / 0 | — | temporada não terminada |
| 2021 | 14 | 182 (182) | 354 | 0 | 1 / 0 | Teungueth FC | pontos corridos |
| 2021/22 | 14 | 182 (182) | 311 | 0 | 1 / 0 | Casa Sports | pontos corridos |
| 2022/23 | 14 | 182 (182) | 309 | 0 | 1 / 0 | Génération Foot | pontos corridos |
| 2023/24 | 14 | 184 (184) | 306 | 0 | 0 / 1 | Teungueth FC | pontos corridos |
| 2024/25 | 16 | 240 (240) | 413 | 0 | 1 / 0 | ASC Jaraaf | pontos corridos |
| 2025/26 | 16 | 240 (240) | 382 | 0 | 0 / 1 | Teungueth FC | pontos corridos |

## Conferência e correções, edição a edição

### 1959/60

- a RSSSF só traz o campeão e uma tabela depois da 5ª rodada (3-2-1 pontos)

### 1964

- a RSSSF só traz o campeão; "some sources list US Rail (Thiès) as 1962 champions but omit the 1964 title of Olympique (Thiès)": vale a RSSSF

### 1965

- título não atribuído ("not awarded"), sem campeão
- a RSSSF só diz que o título não foi atribuído (decisão do Guilherme, 16/12/2026: entra sem campeão)

### 1966

- a RSSSF só traz o campeão; "some sources list Olympique (Thiès) as 1966 champions" (a Wikipédia en também): vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- campeão diferente na Wikipédia: Olympique de Thiès (RSSSF: Saint-Louisienne)

### 1967

- a RSSSF só traz o campeão

### 1968

- a RSSSF só traz o campeão

### 1969

- a RSSSF só traz o campeão

### 1970

- a RSSSF só traz o campeão

### 1971

- a RSSSF só traz o campeão

### 1972

- a RSSSF só traz o campeão

### 1973

- a RSSSF só traz o campeão

### 1974

- a RSSSF só traz o campeão

### 1975

- a RSSSF só traz o campeão

### 1976

- a RSSSF só traz o campeão

### 1977

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz o campeão

### 1980

- a RSSSF só traz o campeão

### 1981

- a RSSSF só traz a tabela final

### 1982

- a RSSSF só traz os dois primeiros da tabela final

### 1983

- a RSSSF só traz o campeão

### 1984

- a RSSSF só traz a tabela final com os pontos (os números completos só do campeão)

### 1985

- a RSSSF só traz o campeão

### 1986

- a RSSSF só traz o campeão

### 1987

- a RSSSF só traz o campeão

### 1988

- a RSSSF só traz o campeão

### 1988/89

- jogos incompletos (só os resultados que a página traz)
- a página começa na 10ª rodada; a classificação é a tabela final, só com os pontos

### 1990

- a RSSSF só traz o campeão

### 1990/91

- a RSSSF só traz a tabela final

### 1991/92

- jogos incompletos (só os resultados que a página traz)
- muitos jogos sem os gols ("missing goals for various matches"); a classificação é a tabela final reportada
- W.O./pontos para o mandante — AS Douanes de Dakar Damels de Tivaouane (s/d): bt
- W.O./pontos para o mandante — ASC La Linguère US Rail (s/d): bt
- W.O./pontos para o visitante — Casa Sports US Ouakam (s/d): lt
- W.O./pontos para o visitante — ASEC Ndiambour Dial Diop SC (s/d): lt
- W.O./pontos para o visitante — ETICS de Mboro US Gorée (s/d): lt
- W.O./pontos para o mandante — US Rail SOTRAC (s/d): bt
- W.O./pontos para o visitante — ASC Mbosse AS Douanes de Dakar (s/d): lt
- W.O./pontos para o mandante — ASEC Ndiambour ASC Jeanne d'Arc (s/d): bt
- W.O./pontos para o visitante — US Gorée US Rail (s/d): lt
- W.O./pontos para o mandante — SOTRAC Damels de Tivaouane (s/d): bt
- W.O./pontos para o visitante — US Ouakam ASC La Linguère (s/d): lt
- W.O./pontos para o mandante — Damels de Tivaouane US Ouakam (s/d): bt
- W.O./pontos para o mandante — US Rail Dial Diop SC (s/d): bt
- W.O./pontos para o visitante — SOTRAC ASC Jaraaf (s/d): lt
- W.O./pontos para o visitante — AS Douanes de Dakar ASEC Ndiambour (s/d): lt
- W.O./pontos para o mandante — ASC Jaraaf US Gorée (s/d): bt
- W.O./pontos para o mandante — ASEC Ndiambour ASC La Linguère (s/d): bt
- W.O./pontos para o visitante — US Ouakam Port Autonome (s/d): lt
- W.O./pontos para o mandante — Port Autonome Stade de Mbour (s/d): bt
- W.O./pontos para o visitante — Dial Diop SC AS Douanes de Dakar (s/d): lt
- W.O./pontos para o mandante — SOTRAC ETICS de Mboro (s/d): bt
- abandonado/suspenso, sem valer — ASC Jeanne d'Arc ASC Jaraaf (1992-03-21)
- W.O./pontos para o mandante — ASC Jeanne d'Arc ASC Jaraaf (s/d): bt; replay
- W.O./pontos para o visitante — Dial Diop SC Casa Sports (s/d): lt
- W.O./pontos para o visitante — US Gorée ASC Jeanne d'Arc (s/d): lt
- W.O./pontos para o mandante — SOTRAC US Ouakam (s/d): bt
- W.O./pontos para o mandante — AS Douanes de Dakar ETICS de Mboro (s/d): bt
- W.O./pontos para o visitante — Casa Sports ASEC Ndiambour (s/d): lt
- W.O./pontos para o visitante — Stade de Mbour ASC La Linguère (s/d): lt
- W.O./pontos para o mandante — Port Autonome ASC Jeanne d'Arc (s/d): bt
- W.O./pontos para o mandante — ASC Jeanne d'Arc ASC La Linguère (s/d): bt
- W.O./pontos para o mandante — AS Douanes de Dakar US Rail (s/d): bt
- W.O./pontos para o mandante — Port Autonome SOTRAC (s/d): bt
- W.O./pontos para o mandante — Casa Sports US Gorée (s/d): bt
- W.O./pontos para o mandante — ASEC Ndiambour ASC Jaraaf (s/d): bt
- W.O./pontos para o visitante — US Ouakam ASC Jeanne d'Arc (s/d): lt
- W.O./pontos para o visitante — US Gorée Port Autonome (s/d): lt
- W.O./pontos para o visitante — Casa Sports AS Douanes de Dakar (s/d): lt
- W.O./pontos para o mandante — ASC Mbosse ASC Jaraaf (s/d): bt
- W.O./pontos para o mandante — ASEC Ndiambour Stade de Mbour (s/d): bt
- W.O./pontos para o mandante — Dial Diop SC ASC La Linguère (s/d): bt
- W.O./pontos para o mandante — SOTRAC US Rail (s/d): bt
- W.O./pontos para o mandante — ASC Jeanne d'Arc Dial Diop SC (s/d): bt
- W.O./pontos para o visitante — US Gorée ASC Jaraaf (s/d): lt
- W.O./pontos para o mandante — SOTRAC AS Douanes de Dakar (s/d): bt
- W.O./pontos para o visitante — US Rail ETICS de Mboro (s/d): lt
- W.O./pontos para o mandante — ASC La Linguère ASEC Ndiambour (s/d): bt
- W.O./pontos para o mandante — Port Autonome US Ouakam (s/d): bt
- W.O./pontos para o mandante — ASC Jeanne d'Arc Damels de Tivaouane (s/d): bt
- W.O./pontos para o visitante — Casa Sports US Rail (s/d): lt
- W.O./pontos para o mandante — ASEC Ndiambour US Gorée (s/d): bt
- W.O./pontos para o mandante — ASC Jaraaf ASC La Linguère (s/d): bt
- W.O./pontos para o mandante — Stade de Mbour Port Autonome (s/d): bt
- W.O./pontos para o visitante — AS Douanes de Dakar Dial Diop SC (s/d): lt
- W.O./pontos para o mandante — Dial Diop SC SOTRAC (s/d): bt
- W.O./pontos para o mandante — Damels de Tivaouane US Gorée (s/d): bt
- W.O./pontos para o visitante — ASC Jeanne d'Arc Casa Sports (s/d): lt
- W.O./pontos para o visitante — AS Douanes de Dakar ASC Jaraaf (s/d): lt
- W.O./pontos para o mandante — Stade de Mbour US Ouakam (s/d): bt
- W.O./pontos para o mandante — US Gorée Dial Diop SC (1992-08-09): bt
- W.O./pontos para o visitante — US Rail ASC Jaraaf (1992-08-09): lt
- W.O./pontos para o visitante — Port Autonome ASC La Linguère (1992-08-09): lt

### 1992/93

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final, só com os jogos e os pontos; o Dial Diop SC foi desclassificado depois de dois W.O., com os jogos anulados; não houve rebaixamento
- jogos do Dial Diop SC anulados: desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — SODEFITEX Dial Diop SC (s/d): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- W.O./pontos para o mandante — US Rail ASC Jeanne d'Arc (s/d): bt
- W.O./pontos para o mandante — ASC Jaraaf ETICS de Mboro (s/d): bt
- W.O./pontos para o visitante — US Ouakam ASC Mbosse (s/d): lt
- anulado — Dial Diop SC SOTRAC (s/d): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- W.O./pontos para o visitante — ASC La Linguère AS Douanes de Dakar (s/d): lt
- W.O./pontos para o mandante — ASC Mbosse ASEC Ndiambour (s/d): bt
- W.O./pontos para o mandante — ASC Jeanne d'Arc Sonacos (s/d): bt
- W.O./pontos para o mandante — ETICS de Mboro US Ouakam (s/d): bt
- anulado — Stade de Mbour Dial Diop SC (s/d): bt; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-4 US Rail (1993-01-02): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — ASC Jeanne d'Arc 1-0 Dial Diop SC (1993-01-15): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — ASC La Linguère Dial Diop SC (s/d): bt; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- W.O./pontos para o visitante — Casa Sports Sonacos (s/d): lt
- W.O./pontos para o mandante — ASC Jaraaf ASEC Ndiambour (s/d): bt
- W.O./pontos para o mandante — US Ouakam SODEFITEX (s/d): bt
- W.O./pontos para o mandante — US Rail US Ouakam (s/d): bt
- W.O./pontos para o visitante — Port Autonome ASC Jeanne d'Arc (s/d): lt
- W.O./pontos para o mandante — ASEC Ndiambour ETICS de Mboro (s/d): bt
- W.O./pontos para o mandante — ASC Jaraaf ASC La Linguère (s/d): bt
- W.O./pontos para o mandante — AS Douanes de Dakar ASC Mbosse (s/d): bt
- anulado — Dial Diop SC Casa Sports (s/d): lt; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — ETICS de Mboro 1-0 Dial Diop SC (1993-02-13): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 1-1 ASC Mbosse (1993-03-06): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 2-0 Port Autonome (1993-03-28): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 1-0 AS Douanes de Dakar (1993-04-10): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-0 ASC Jaraaf (1993-04-14): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-1 SODEFITEX (1993-04-17): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — SOTRAC 0-0 Dial Diop SC (1993-05-05): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC Stade de Mbour (s/d): lt; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — US Rail 0-0 Dial Diop SC (1993-05-22): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-1 ASC Jeanne d'Arc (1993-05-29): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-1 ASC La Linguère (1993-06-05): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- W.O./pontos para o mandante — ASEC Ndiambour ASC Jaraaf (1993-06-05): bt; also reported 0-2
- W.O./pontos para o mandante — SODEFITEX US Ouakam (1993-06-27): bt
- anulado — Casa Sports 2-0 Dial Diop SC (1993-06-19): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Dial Diop SC 0-2 ETICS de Mboro (1993-07-03): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — ASC Mbosse Dial Diop SC (s/d): lt; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — Port Autonome 3-0 Dial Diop SC (1993-08-11): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — AS Douanes de Dakar 1-0 Dial Diop SC (1993-08-15): desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")
- anulado — ASC Jaraaf Dial Diop SC (1993-08-22): Dial Diop forfait; desclassificado depois de dois W.O. ("All matches that Dial Diop took part were annulled")

### 1993/94

- jogos incompletos (só os resultados que a página traz)
- dois grupos de 10 e a final entre os vencedores (Ndiambour 0-0 Rail, 4-3 nos pênaltis); a página só traz a 1ª rodada e a final

### 1995

- tabela publicada x jogos — sene95:306: US Ouakam tabela [16, 8, 5, 3, 21, 12] jogos [16, 8, 6, 2, 21, 10] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene95:306: SODEFITEX tabela [16, 4, 6, 6, 8, 10] jogos [16, 3, 7, 6, 6, 10] — a Wikipédia traz [16, 4, 6, 6, 7, 10]
- provável jogo da diferença: SODEFITEX 0-0 US Ouakam (1995-03-18, sene95:181); com 2-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- W.O./pontos para o visitante — ASC Diamono ASC Jaraaf (s/d): lt
- W.O./pontos para o mandante — US Rail ETICS de Mboro (s/d): bt
- W.O./pontos para o mandante — AS Douanes de Dakar US Gorée (s/d): bt
- W.O./pontos para o mandante — ER Guet-Ndarou ASC La Linguère (s/d): bt
- W.O./pontos para o visitante — ASC Jeanne d'Arc ETICS de Mboro (1995-02-22): lt
- W.O./pontos para o mandante — Espoirs de Bignona ASC Diamono (s/d): bt
- W.O./pontos para o mandante — US Rail Sonacos (s/d): bt
- W.O./pontos para o visitante — ETICS de Mboro SODEFITEX (s/d): lt
- W.O./pontos para o visitante — ER Guet-Ndarou Port Autonome (s/d): lt
- W.O./pontos para o mandante — ASFA ASC La Linguère (s/d): bt
- decidido fora de campo — SODEFITEX US Ouakam (1995-03-18): ? 2-0 awarded; originally 0-0
- decidido fora de campo — US Rail ASC Jaraaf (1995-04-09): awarded 2-0; Diaraf forfait
- W.O./pontos para o mandante — US Ouakam ASC Jeanne d'Arc (s/d): bt
- W.O./pontos para o visitante — ASC Jaraaf ETICS de Mboro (s/d): lt
- W.O./pontos para o mandante — US Rail ASC Diamono (s/d): bt
- W.O./pontos para o mandante — Sonacos SODEFITEX (s/d): bt
- W.O./pontos para o visitante — ASFA US Gorée (s/d): lt
- W.O./pontos para o visitante — ASEC Ndiambour ASC La Linguère (s/d): lt
- decidido fora de campo — ASFA ER Guet-Ndarou (1995-05-12): awarded 2-0; Guet-Ndarou forfait

### 1996

- jogos incompletos (só os resultados que a página traz)
- dois grupos de 8 e a final entre os vencedores (Sonacos 3-0 e 0-1 ASC La Linguère); a página traz as tabelas depois da 13ª rodada (a 14ª sem resultados) e a fase final sem as semifinais
- W.O./pontos para o visitante — US Rail Sonacos (s/d): lt
- W.O./pontos para o mandante — ASC La Linguère ASC Jaraaf (s/d): bt
- W.O./pontos para o mandante — ASEC Ndiambour US Ouakam (s/d): bt
- W.O./pontos para o visitante — ASC Yeggo ASC Jeanne d'Arc (s/d): lt
- W.O./pontos para o mandante — AS Douanes de Dakar CSS Richard-Toll (s/d): bt
- W.O./pontos para o mandante — ETICS de Mboro US Gorée (1996-02-14): bt
- W.O./pontos para o mandante — ASC La Linguère ASC Niayes (s/d): bt
- W.O./pontos para o visitante — ASFA Sonacos (s/d): lt
- W.O./pontos para o mandante — US Rail Port Autonome (s/d): bt
- W.O./pontos para o visitante — Espoirs de Bignona ASC Jaraaf (s/d): lt
- W.O./pontos para o visitante — ASEC Ndiambour ASC Jeanne d'Arc (s/d): lt
- W.O./pontos para o mandante — ETICS de Mboro US Ouakam (s/d): bt
- W.O./pontos para o mandante — AS Douanes de Dakar ASC Yeggo (s/d): bt
- W.O./pontos para o mandante — CSS Richard-Toll US Gorée (s/d): bt
- W.O./pontos para o visitante — Sonacos US Rail (s/d): lt
- W.O./pontos para o visitante — US Ouakam ASEC Ndiambour (s/d): lt
- W.O./pontos para o visitante — ASC Jeanne d'Arc ASC Yeggo (s/d): lt
- W.O./pontos para o visitante — Sonacos ASC Jaraaf (s/d): lt
- W.O./pontos para o mandante — Espoirs de Bignona Port Autonome (s/d): bt
- W.O./pontos para o mandante — ASC Niayes US Rail (s/d): bt
- W.O./pontos para o visitante — CSS Richard-Toll US Ouakam (s/d): lt
- W.O./pontos para o mandante — ASC Jeanne d'Arc AS Douanes de Dakar (s/d): bt
- W.O./pontos para o visitante — US Gorée ASEC Ndiambour (s/d): lt
- W.O./pontos para o mandante — ASC Niayes Espoirs de Bignona (s/d): bt
- W.O./pontos para o mandante — ASC Jaraaf US Rail (s/d): bt
- W.O./pontos para o visitante — US Ouakam AS Douanes de Dakar (s/d): lt
- W.O./pontos para o visitante — ASC Yeggo US Gorée (s/d): lt
- W.O./pontos para o visitante — ASFA ASC Jaraaf (s/d): lt
- W.O./pontos para o mandante — Sonacos ASC Niayes (s/d): bt
- W.O./pontos para o mandante — ASC Yeggo ASEC Ndiambour (s/d): bt
- W.O./pontos para o visitante — US Gorée US Ouakam (s/d): lt
- W.O./pontos para o mandante — AS Douanes de Dakar ETICS de Mboro (s/d): bt
- W.O./pontos para o visitante — CSS Richard-Toll ASC Jeanne d'Arc (s/d): lt

### 1997

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final, só com os jogos e os pontos
- W.O./pontos para o visitante — ASEC Ndiambour ASC Jaraaf (1997-12-29): lt; reported 0-0
- W.O./pontos para o visitante — CSS Richard-Toll AS Douanes de Dakar (s/d): lt
- W.O./pontos para o mandante — ASC Jeanne d'Arc Sonacos (s/d): bt
- W.O./pontos para o mandante — ASC Jaraaf US Ouakam (s/d): bt

### 1998

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final "reportada", só com os jogos e os pontos; o ASC La Linguère e a ESO (US Ouakam) caíram (o protesto da Linguère foi recusado depois do fim da temporada)

### 1999

- tabela publicada x jogos — sene99:14: ASEC Ndiambour tabela [26, 13, 7, 6, 27, 15] jogos [27, 13, 7, 7, 27, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene99:14: ASC Niayes tabela [26, 7, 12, 7, 19, 21] jogos [25, 7, 12, 6, 19, 19] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — ASEC Ndiambour 0-1 ASC Jeanne d'Arc (1999-09-08): awarded; abd at 0-1 in 76'

### 2000

- tabela publicada x jogos — sene00:14: US Gorée tabela [22, 9, 7, 6, 17, 16] jogos [22, 8, 8, 6, 16, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene00:14: ASC Jeanne d'Arc tabela [22, 8, 8, 6, 21, 13] jogos [22, 8, 9, 5, 22, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene00:14: CSS Richard-Toll tabela [22, 8, 7, 7, 21, 16] jogos [22, 7, 9, 6, 19, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — sene00:14: AS Douanes de Dakar tabela [22, 7, 6, 9, 16, 17] jogos [22, 6, 7, 9, 14, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene00:14: ASC Niayes tabela [22, 5, 9, 8, 11, 15] jogos [22, 5, 9, 8, 11, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene00:14: AS Cambérène tabela [22, 3, 8, 11, 9, 23] jogos [22, 3, 9, 10, 10, 22] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: US Gorée 1-1 ASC Jeanne d'Arc (2000-07-27, sene00:204); com 2-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — CSS Richard-Toll 0-2 AS Douanes de Dakar (2000-04-16): awarded; originally 0-0
- decidido fora de campo — CSS Richard-Toll 2-0 ASC Niayes (2000-06-25): awarded; was abandoned at 1-0 in 70'
- decidido fora de campo — CSS Richard-Toll 2-0 AS Cambérène (2000-07-23): awarded; originally 1-1; Ofuokwu Ndu Buisi ineligible
- decidido fora de campo — US Gorée 2-0 ASC Jeanne d'Arc (2000-07-27): awarded; originally 1-1; Emile Badiane ineligible

### 2000/01

- abandonado/suspenso, sem valer — US Rail ASC Jeanne d'Arc (2000-11-19): abandoned at 1-1 in 78' due to light failure
- W.O./pontos para o mandante — US Rail ASC Jeanne d'Arc (2000-12-10): awarded 0-0 win to Rail; originally 0-0; jogo repetido (o primeiro foi suspenso)
- W.O./pontos para o visitante — Sonacos US Gorée (2001-01-27): awarded 0-0 win to Gorée; originally 2-1, but SONACOS used ineligible player

### 2001/02

- decidido fora de campo — ASC Jeanne d'Arc US Rail (2002-01-18): awarded 2-0, Rail dns
- decidido fora de campo — Stade de Mbour ASEC Ndiambour (2002-03-17): awarded 0-2, Mbour played with two ineligible players; originally, 1-0

### 2002/03

- decidido fora de campo — US Rail ASC La Linguère (2002-12-15): awarded 2-0, originally 0-0
- decidido fora de campo — ASFA AS Douanes de Dakar (2003-06-22): awarded 0-2; abandoned at 0-0 in 65' after attack on referee by ASFA player Laba Camara
- decidido fora de campo — AS Douanes de Dakar Port Autonome (2003-06-29): awarded 0-2 (on Aug 11), originally 1-1; Port contested the eligibility of René Charles Ndiaye, formerly known as Jean René Charles Ndiaye;

### 2003/04

- decidido fora de campo — CSS Richard-Toll ASC Khombole (2003-12-20): awarded 2-0; originally 1-4; Khombole fielded ineligible player
- decidido fora de campo — ASC La Linguère ASC Khombole (2004-01-14): awarded 2-0; Khombole forfait
- abandonado/suspenso, sem valer — ASC Jaraaf ASEC Ndiambour (2004-01-17): 0-0 abd at 45'; due artificial light; to be replayed
- decidido fora de campo — ASC Saloum 0-2 AS Douanes de Dakar (2004-06-16): awarded 0-2; abd at 1-2
- abandonado/suspenso, sem valer — ASC La Linguère ASC HLM (2004-08-01): 0-0 abd at 17' due to rain
- W.O./pontos para o mandante — ASEC Ndiambour ASC Khombole (2004-08-30): bt
- W.O./pontos para o visitante — ASC Khombole US Rail (2004-09-06): lt
- W.O./pontos para o mandante — CSS Richard-Toll ASFA (2004-09-06): bt
- W.O./pontos para o mandante — Sonacos ASC Jeanne d'Arc (2004-09-29): bt

### 2005

- tabela publicada x jogos — sene05:18: ASC Jeanne d'Arc tabela [34, 10, 16, 8, 35, 30] jogos [34, 10, 16, 8, 35, 28] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — Port Autonome ASEC Ndiambour (2005-05-10): awarded 2-0; originally 1-1; Ndiambour fielded ineligible player
- não jogado — Guédiawaye FC ASC Jeanne d'Arc (2005-07-25): rained off
- não jogado — Guédiawaye FC ASC Jeanne d'Arc (2005-09-08): rained off
- não jogado — US Rail CSS Richard-Toll (2005-07-30): referees dns
- não jogado — Sonacos Port Autonome (2005-08-11): rained off
- abandonado/suspenso, sem valer — AS Douanes de Dakar Casa Sports (2005-08-20): 1-1, abd 45' due to the rain
- não jogado — ASEC Ndiambour ETICS de Mboro (2005-08-21): rained off
- não jogado — US Rail DUC (2005-09-08): rained off
- não jogado — Port Autonome AS Douanes de Dakar (2005-09-08): rained off
- decidido fora de campo — ASC Jaraaf ETICS de Mboro (2005-10-01): awarded 2-0; ETICS dns

### 2006

- não jogado — ASC Yakaar Sonacos (2006-01-04): police dns

### 2006/07

- 9 jogos com derrota por 0-2 para os dois clubes ("both 0-2 awarded", os dois não foram): entram sem placar, como derrota dos dois; a tabela da página conta os 2 gols sofridos de cada lado, e por isso os gols sofridos de ASC Jeanne d'Arc, ASC HLM, ASC Jaraaf, US Gorée, DUC, Renaissance de Dakar e ASC Yakaar ficam abaixo da tabela; 8 clubes foram excluídos de todas as competições nacionais (ficam na classificação dos grupos) e jogaram o "Tournoi du CCPC", fora do pacote
- tabela publicada x jogos — sene07:52: ASC Jeanne d'Arc tabela [16, 5, 5, 6, 18, 21] jogos [16, 5, 5, 6, 18, 19] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene07:52: ASC HLM tabela [16, 2, 7, 7, 8, 16] jogos [16, 2, 7, 7, 8, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene07:66: ASC Jaraaf tabela [16, 5, 3, 8, 10, 18] jogos [16, 5, 3, 8, 10, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene07:66: US Gorée tabela [16, 4, 4, 8, 12, 17] jogos [16, 4, 4, 8, 12, 11] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene07:66: DUC tabela [16, 2, 4, 10, 6, 20] jogos [16, 2, 4, 10, 6, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene07:66: Renaissance de Dakar tabela [16, 2, 4, 10, 5, 19] jogos [16, 2, 4, 10, 5, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — sene07:66: ASC Yakaar tabela [16, 2, 4, 10, 5, 20] jogos [16, 2, 4, 10, 5, 10] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — ASC Yakaar US Gorée (2007-03-22): both 0-2 awarded; Yakaar and Gorée dns
- decidido fora de campo — ASC Jeanne d'Arc AS Douanes de Dakar (2007-04-07): awarded 0-2; Jeanne d Arc dns
- decidido fora de campo — US Ouakam Port Autonome (2007-04-07): awarded 2-0; Port dns
- decidido fora de campo — Guédiawaye FC ASC Jaraaf (2007-04-07): awarded 2-0; Diaraf dns
- decidido fora de campo — ASC Yakaar Renaissance de Dakar (2007-04-07): both 0-2 awarded; Yakaar and Renaissance dns
- decidido fora de campo — DUC ASC Saloum (2007-04-07): awarded 0-2; DUC dns
- decidido fora de campo — ASC HLM AS Douanes de Dakar (2007-05-06): awarded 0-2; HLM dns
- decidido fora de campo — Port Autonome Thiès FC (2007-05-06): awarded 0-2; Port dns
- decidido fora de campo — Renaissance de Dakar Stade de Mbour (2007-05-05): awarded 0-2; Renaissance dns
- decidido fora de campo — ASC Yakaar DUC (2007-05-06): both 0-2 awarded; Yakaar and DUC dns
- decidido fora de campo — US Gorée ASC Jaraaf (2007-05-07): both 0-2 awarded; Gorée and Diaraf dns
- decidido fora de campo — Port Autonome ASC Xam-Xam (2007-06-24): awarded 0-2; Port dns
- decidido fora de campo — ASC HLM ASC Jeanne d'Arc (2007-06-24): both 0-2 awarded; HLM and Jeanne d Arc dns
- decidido fora de campo — Renaissance de Dakar DUC (2007-06-24): both 0-2 awarded; Renaissance and DUC dns
- decidido fora de campo — Stade de Mbour ASC Saloum (2007-06-24): awarded 2-0, originally 0-0
- decidido fora de campo — ASC Yakaar ASC Jaraaf (2007-06-25): both 0-2 awarded; Yakaar and Diaraf dns
- decidido fora de campo — US Gorée Guédiawaye FC (2007-06-25): awarded 0-2; Port dns
- decidido fora de campo — AS Douanes de Dakar ASC Jeanne d'Arc (2007-07-01): awarded 2-0; Jeanne d Arc dns
- decidido fora de campo — Port Autonome US Ouakam (2007-07-01): awarded 0-2; Port dns
- decidido fora de campo — ASC Jaraaf Guédiawaye FC (2007-07-01): awarded 0-2; Diaraf dns
- decidido fora de campo — Renaissance de Dakar ASC Yakaar (2007-07-01): both 0-2 awarded; Renaissance and Yakaar dns
- decidido fora de campo — ASC Saloum DUC (2007-07-01): awarded 2-0; DUC dns
- decidido fora de campo — Thiès FC ASC Jeanne d'Arc (2007-07-07): awarded 2-0; Jeanne d Arc dns
- decidido fora de campo — ASC HLM ASC Xam-Xam (2007-07-07): awarded 0-2; HLM dns
- decidido fora de campo — ASEC Ndiambour Port Autonome (2007-07-07): awarded 2-0; Port dns
- decidido fora de campo — US Gorée DUC (2007-07-07): both 0-2 awarded; Gorée and DUC dns
- decidido fora de campo — Casa Sports Renaissance de Dakar (2007-07-07): awarded 2-0; Renaissance dns
- decidido fora de campo — ASC Yakaar ASC Saloum (2007-07-07): awarded 0-2; Yakaar dns

### 2008

- abandonado/suspenso, sem valer — Sonacos ASC Xam-Xam (2008-07-25): abandoned at 1-1 in 45' due to rain
- decidido fora de campo — Stade de Mbour Casa Sports (2008-08-04): awarded 2-0; abandoned at 1-1 in 87'; Casa walked off
- abandonado/suspenso, sem valer — CNEPS Excellence Stade de Mbour (2008-08-31): abandoned at 0-0 in 80' due to rain
- decidido fora de campo — ASC Xam-Xam ASC Jeanne d'Arc (2008-11-14): awarded 0-2, Xam Xam dns
- decidido fora de campo — ASC Yakaar ASC Saloum (2008-11-16): awarded 2-0, Saloum dns

### 2009

- decidido fora de campo — Casa Sports Port Autonome (2009-05-17): awarded 2-0; Port and referees dns due to security concerns
- decidido fora de campo — AS Douanes de Dakar US Ouakam (2009-07-14): awarded 0-2, originally 0-0
- decidido fora de campo — Guédiawaye FC ASC Jeanne d'Arc (2009-07-19): awarded 0-2, originally 1-0; GFC appealed award
- decidido fora de campo — AS Douanes de Dakar ASC Yakaar (2009-07-23): awarded 2-0, originally 0-1
- decidido fora de campo — ASC Jaraaf ASC Yakaar (2009-08-02): awarded 2-0, originally 1-2
- decidido fora de campo — Sonacos US Gorée (2009-08-11): awarded 0-2, SUNEOR dns
- decidido fora de campo — DUC ASC Yakaar (2009-09-29): awarded 2-0; originally 0-1, Yakaar used player with fraudulent license

### 2010

- W.O./pontos para o mandante — ASC La Linguère Port Autonome (2010-07-18): bt; by 1 goal
- W.O./pontos para o mandante — ASC Jeanne d'Arc Stade de Mbour (2010-07-20): bt; by 1 goal
- decidido fora de campo — ASC Yakaar US Gorée (2010-04-02): awarded 2-0, originally 0-1
- decidido fora de campo — ASC Jaraaf Casa Sports (2010-06-10): awarded 2-0; not played due to colour clash; Casa did not have a reserve set in time
- decidido fora de campo — US Ouakam AS Pikine (2010-07-03): awarded 0-2; match abandoned

### 2010/11

- os jogos vêm do ogol (a página da RSSSF só traz a tabela final); diferenças de 1 gol entre as duas fontes em vários clubes (a tabela da Wikipédia confirma ora uma, ora a outra)
- ogol: base dos jogos (240 jogos)
- tabela publicada x jogos — sene2011:24: ASC Jaraaf tabela [30, 11, 14, 5, 31, 23] jogos [30, 11, 14, 5, 31, 24] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene2011:24: Casa Sports tabela [30, 12, 11, 7, 33, 23] jogos [30, 12, 11, 7, 33, 24] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene2011:24: US Gorée tabela [30, 11, 10, 9, 30, 23] jogos [30, 11, 10, 9, 29, 22] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene2011:24: DUC tabela [30, 10, 8, 12, 26, 26] jogos [30, 10, 8, 12, 27, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene2011:24: Guédiawaye FC tabela [30, 8, 13, 9, 20, 20] jogos [30, 9, 12, 9, 21, 21] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — sene2011:24: ASC Yakaar tabela [30, 8, 11, 11, 18, 21] jogos [30, 8, 11, 11, 19, 21] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sene2011:24: ASC Dahra tabela [30, 7, 12, 11, 16, 24] jogos [30, 7, 11, 12, 17, 25] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — sene2011:24: ASC Jeanne d'Arc tabela [30, 6, 11, 13, 17, 30] jogos [30, 6, 11, 13, 18, 30] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — sene2011:24: ASC HLM tabela [30, 4, 14, 12, 20, 31] jogos [30, 4, 14, 12, 19, 30] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)

### 2011/12

- os jogos vêm do ogol (a página da RSSSF só traz as tabelas): os 12 jogos da fase final ("Championship Playoff") estão nas rodadas 1 a 6 do ogol, depois do fim dos grupos (20/05/2012), e vão para a fase final pela data; o ogol dá o nome de hoje ("Mbour Petite Cote") ao Touré Kunda
- ogol: base dos jogos (124 jogos)

### 2013

- ogol: 208 jogos casados (edição 56439 do ogol, 240 jogos)
- placar diferente no ogol — US Ouakam x ASC La Linguère (2013-01-19): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Guédiawaye FC x Olympique de Ngor (2013-01-26): RSSSF 0-1, ogol 0-2; fica o da RSSSF
- abandonado/suspenso, sem valer — US Gorée Casa Sports (2013-06-17): abandoned at 1-0

### 2013/14

- ogol: 156 jogos casados (edição 75429 do ogol, 182 jogos)
- placar diferente no ogol — ASC Jaraaf x ASC Niary Tally (2014-03-02): RSSSF 2-3, ogol 1-3; fica o da RSSSF
- decidido fora de campo — ASC Jaraaf Casa Sports (2014-02-01): awarded 2-0; abandoned at 2-0 in 70' due to crowd trouble

### 2014/15

- ogol: 180 jogos casados (edição 91995 do ogol, 182 jogos)
- placar diferente no ogol — ASC La Linguère x Port Autonome (2015-05-02): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — ASC Niary Tally x Casa Sports (2015-05-24): RSSSF 0-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — ASC La Linguère x ASC Jaraaf (2015-07-12): RSSSF 2-1, ogol 1-1; fica o da RSSSF

### 2015/16

- ogol: 182 jogos casados (edição 99044 do ogol, 182 jogos)
- placar diferente no ogol — ASC La Linguère x Casa Sports (2016-01-03): RSSSF 2-2, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — ASEC Ndiambour x Stade de Mbour (2016-01-31): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — ASC La Linguère x Mbour Petite Côte (2016-02-16): RSSSF 2-1, ogol 0-1; fica o da RSSSF

### 2016/17

- ogol: 182 jogos casados (edição 107914 do ogol, 182 jogos)
- decidido fora de campo — Casa Sports Guédiawaye FC (2017-05-03): awarded 0-3; match forbidden by local authorities

### 2017/18

- ogol: 210 jogos casados (edição 125370 do ogol, 210 jogos)
- decidido fora de campo — Stade de Mbour US Ouakam (2018-06-10): awarded 0-3, Stade Mbour forfeited

### 2018/19

- ogol: 171 jogos casados (edição 134129 do ogol, 182 jogos)

### 2019/20

- campeonato abandonado (covid-19), sem campeão
- ogol: 91 jogos casados (edição 159592 do ogol, 91 jogos)

### 2021

- ogol: 182 jogos casados (edição 159594 do ogol, 182 jogos)

### 2021/22

- ogol: 182 jogos casados (edição 162008 do ogol, 182 jogos)
- placar diferente no ogol — ASEC Ndiambour x AS Pikine (2022-06-06): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — ASC Jaraaf AS Pikine (2021-12-18): awarded 0-2; abandoned at 1-0 in 90+5' due to crowd trouble

### 2022/23

- ogol: 182 jogos casados (edição 167904 do ogol, 182 jogos)
- decidido fora de campo — ASC Jaraaf AS Pikine (2022-12-11): awarded 3-0; abandoned at 1-0 in 68' due to crowd trouble
- decidido fora de campo — Guédiawaye FC Casa Sports (2023-05-14): awarded 0-3, abandoned at 0-1 in 89'

### 2023/24

- ogol: 182 jogos casados (edição 181388 do ogol, 182 jogos)
- tabela publicada x jogos — sene2024:30: ASC Jaraaf tabela [26, 10, 12, 4, 28, 18] jogos [26, 10, 11, 5, 26, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — sene2024:30: Stade de Mbour tabela [26, 4, 14, 8, 20, 23] jogos [26, 5, 13, 8, 21, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: ASC Jaraaf 0-3 Stade de Mbour (2023-12-30, sene2024:157); com 2-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Stade de Mbour 3-0 ASC Jaraaf (2024-05-13, sene2024:324); com 2-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- não jogado — Diambars Sonacos (2023-11-05): award of 0-3 annulled
- não jogado — Génération Foot US Gorée (2023-11-06): award of 0-3 annulled
- decidido fora de campo — Génération Foot Jamono Fatick (2023-11-13): awarded 0-3; Génération Foot forfeited after match was moved to Thiès
- decidido fora de campo — ASC Jaraaf 2-2 Stade de Mbour (2023-12-30): awarded 0-3 in May(!), award revoked in June
- decidido fora de campo — Stade de Mbour Jamono Fatick (2024-03-03): awarded 0-3; originally 2-2, Stade used ineligible player
- decidido fora de campo — Stade de Mbour ASC Jaraaf (2024-05-13): awarded 3-0; originally 0-2
- decidido fora de campo — ASC Jaraaf Jamono Fatick (2024-05-19): awarded 0-3; originally 0-0

### 2024/25

- ogol: 240 jogos casados (edição 190762 do ogol, 240 jogos)
- placar diferente no ogol — Sonacos x Jamono Fatick (2025-01-19): RSSSF 1-1, ogol 1-0; fica o da RSSSF

### 2025/26

- ogol: 240 jogos casados (edição 207598 do ogol, 240 jogos)
- tabela publicada x jogos — sene2026:28: Guédiawaye FC tabela [30, 7, 8, 15, 29, 34] jogos [30, 7, 8, 15, 28, 34] — a Wikipédia traz [21, 6, 5, 10, 21, 23]
- tabela publicada x jogos — sene2026:28: Sonacos tabela [30, 4, 13, 13, 18, 39] jogos [30, 4, 13, 13, 18, 38] — a Wikipédia traz [21, 3, 8, 10, 13, 31]
- provável jogo da diferença: Guédiawaye FC 0-2 Sonacos (2025-11-30, sene2026:102); com 1-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Sonacos 0-3 Guédiawaye FC (2026-03-26, sene2026:289); com 0-4 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — Guédiawaye FC 1-2 Sonacos (2025-11-30): abandoned at 1-2 in injury time due to crowd trouble; initially awarded 0-2; on appeal the original result stood
- decidido fora de campo — AS Pikine 0-0 ASC HLM (2026-02-15): awarded 2-0; originally 0-0, HLM included six amateur players on the match sheet whereas only two are allowed


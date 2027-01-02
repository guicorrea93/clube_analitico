# Campeonato Carioca (`bra-rj-1`) — documentação

Gerado por `python coleta/comum/documentar.py` a partir do pacote `data/coleta/bra-rj-1/pacote/` e dos módulos de `coleta/bra-rj-1/`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/bra-rj-1.md`.

## 1. O que temos

- **Edições:** 129, de 1906 a 2026.
- **Jogos:** 14077; **gols:** 44124; **gols com autor:** 3414 (8%); **cartões:** 0.
- **Clubes:** 84; **artilheiros:** 119 temporadas com artilheiro (128 linhas, com empates).
- **Classificação final:** 129 temporadas; **rodada a rodada:** 30 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2563 linhas.
- **No banco (`db/futebol.db`):** sim (129 edições, 14077 jogos).
- **Observação da competição:** 1ª divisão do Rio de Janeiro, de 1906 a 2026: até 1959 o campeonato do Distrito Federal (a cidade do Rio), de 1960 a 1974 o do estado da Guanabara e, depois da fusão de 1975, o do estado do Rio de Janeiro. Nos anos de ligas rivais (1912, 1924, 1933-1936) cada torneio reconhecido é uma edição ("1933 AMEA", "1933 LCF"); 1979 teve o campeonato normal e o Especial.

## 2. Fontes e regras

**Temporadas:** 1906 a 2026. Até 1959 é o campeonato do Distrito Federal (a cidade do Rio de Janeiro); de 1960 a 1974, o do estado da Guanabara; de 1975 em diante, o do estado do Rio de Janeiro. Nos anos de ligas rivais cada torneio reconhecido é uma edição: 1912 (AFRJ e LMSA), 1924 (LMDT e AMEA), 1933 e 1934 (AMEA e LCF), 1935 e 1936 (FMD e LCF), 1937 (LFRJ, a liga da pacificação, na temporada "1937"; e o torneio inacabado da FMD, "1937 FMD", título homologado pela FERJ em 2023). 1979 teve dois campeonatos reconhecidos: o Especial (fevereiro a abril) e o normal (maio a setembro). O campeonato do antigo estado do Rio (interior, até 1978) é outra competição e fica de fora.

**Fontes:** RSSSF Brasil (`tablesr/rj{ano}.htm`: jogos, fases, datas, autores e tabelas; `rj1979s.htm`: o Especial de 1979; não há página de 2025 nem de 2026); ogol (calendário de cada edição, de 1906 a 2026, e o código de cada clube; confere placares, traz a rodada e completa os jogos que a página não traz); Wikipédia em português (artigo do Campeonato Carioca: campeões e vices de cada ano, segunda fonte do campeão). Artilheiros pela lista da RSSSF (`rjtops.htm`).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela, fica a da RSSSF. Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db` ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF): 206 tabelas fecham com os jogos e 98 divergem (cada divergência é explicada no relatório, na temporada).
- Temporadas com alguma tabela divergente: 1912 AFRJ, 1913, 1916, 1917, 1918, 1921, 1922, 1923, 1924 LMDT, 1928, 1929, 1930, 1931, 1933 AMEA, 1933 LCF, 1934 AMEA, 1935 FMD, 1935 LCF, 1936 FMD, 1938, 1941, 1945, 1946, 1948, 1955, 1958, 1961, 1970, 1971, 1973, 1974, 1975, 1976, 1977, 1979, 1979 Especial, 1981, 1983, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 1995, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2009, 2010, 2011, 2012, 2013, 2022, 2024.
- Temporadas sem tabela para conferir: 1911, 1912 LMSA, 1915, 1934 LCF, 1944, 1980, 2018, 2020, 2025, 2026.
- Temporadas com menos jogos do que o ogol: 1912 AFRJ (27 de 30), 1931 (112 de 113), 1934 AMEA (39 de 41), 2011 (126 de 132), 2012 (128 de 134).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|
| 1900s | 103 | 100% | 10% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 598 | 99% | 12% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1074 | 100% | 10% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1129 | 100% | 11% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 1065 | 100% | 9% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1312 | 100% | 8% | 10% | 0% | 0% | 0% | 8% | 0.0 |
| 1960s | 1156 | 100% | 2% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1615 | 100% | 2% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1504 | 100% | 4% | 18% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1665 | 100% | 2% | 36% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1059 | 100% | 60% | 94% | 0% | 0% | 0% | 7% | 0.0 |
| 2010s | 1208 | 100% | 100% | 89% | 0% | 0% | 0% | 74% | 0.0 |
| 2020s | 589 | 100% | 100% | 61% | 0% | 0% | 0% | 27% | 0.0 |

**Fonte de cada jogo:** RSSSF Brasil: 13470; ogol: 448; Futebol Nacional: 159.

## 5. Formato ao longo do tempo

**Número de clubes:**

- 1906: 7 clubes
- 1907: 4 clubes
- 1908 a 1910: 6 clubes
- 1911: 4 clubes
- 1912 AFRJ: 7 clubes
- 1912 LMSA: 8 clubes
- 1913: 10 clubes
- 1914: 7 clubes
- 1915 a 1916: 8 clubes
- 1917 a 1919: 11 clubes
- 1920: 10 clubes
- 1921 a 1922: 14 clubes
- 1923: 16 clubes
- 1924 LMDT: 23 clubes
- 1924 AMEA: 8 clubes
- 1925: 12 clubes
- 1926 a 1927: 10 clubes
- 1928 a 1931: 11 clubes
- 1932: 12 clubes
- 1933 AMEA: 13 clubes
- 1933 LCF: 6 clubes
- 1934 AMEA: 10 clubes
- 1934 LCF: 7 clubes
- 1935 FMD: 9 clubes
- 1935 LCF: 6 clubes
- 1936 FMD: 7 clubes
- 1936 LCF: 6 clubes
- 1937: 12 clubes
- 1937 FMD: 8 clubes
- 1938 a 1940: 9 clubes
- 1941 a 1946: 10 clubes
- 1947 a 1952: 11 clubes
- 1953 a 1961: 12 clubes
- 1962 a 1964: 13 clubes
- 1965: 8 clubes
- 1966 a 1975: 12 clubes
- 1976 a 1977: 15 clubes
- 1978: 12 clubes
- 1979: 18 clubes
- 1979 Especial: 10 clubes
- 1980: 18 clubes
- 1981 a 1986: 12 clubes
- 1987: 14 clubes
- 1988 a 1990: 12 clubes
- 1991: 24 clubes
- 1992: 26 clubes
- 1993: 24 clubes
- 1994: 12 clubes
- 1995: 17 clubes
- 1996 a 1998: 12 clubes
- 1999: 13 clubes
- 2000: 14 clubes
- 2001: 16 clubes
- 2002 a 2007: 12 clubes
- 2008 a 2020: 16 clubes
- 2021: 17 clubes
- 2022 a 2026: 12 clubes

**Pontos por vitória:**

- 1906 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1906 a 1911: Campeonato Carioca
- 1912 AFRJ: Campeonato Carioca (AFRJ)
- 1912 LMSA: Campeonato Carioca (LMSA)
- 1913 a 1923: Campeonato Carioca
- 1924 LMDT: Campeonato Carioca (LMDT)
- 1924 AMEA: Campeonato Carioca (AMEA)
- 1925 a 1932: Campeonato Carioca
- 1933 AMEA: Campeonato Carioca (AMEA)
- 1933 LCF: Campeonato Carioca (LCF)
- 1934 AMEA: Campeonato Carioca (AMEA)
- 1934 LCF: Campeonato Carioca (LCF)
- 1935 FMD: Campeonato Carioca (FMD)
- 1935 LCF: Campeonato Carioca (LCF)
- 1936 FMD: Campeonato Carioca (FMD)
- 1936 LCF: Campeonato Carioca (LCF)
- 1937: Campeonato Carioca
- 1937 FMD: Campeonato Carioca (FMD)
- 1938 a 1979: Campeonato Carioca
- 1979 Especial: Campeonato Carioca Especial
- 1980 a 2026: Campeonato Carioca

**Formato de cada edição** (fases na ordem; grupos; mata-mata):

- 1906 a 1910: pontos corridos
- 1911: pontos corridos + mata-mata
- 1912 AFRJ a 1914: pontos corridos
- 1915: mata-mata + pontos corridos
- 1916 a 1918: pontos corridos
- 1919: mata-mata + pontos corridos
- 1920: pontos corridos
- 1921: pontos corridos + mata-mata + pontos corridos
- 1922 a 1923: pontos corridos
- 1924 LMDT: 3 grupos + pontos corridos
- 1924 AMEA a 1935 LCF: pontos corridos
- 1936 FMD: pontos corridos + mata-mata
- 1936 LCF a 1943: pontos corridos
- 1944: pontos corridos + mata-mata
- 1945 a 1967: pontos corridos
- 1968: 2 grupos + pontos corridos
- 1969 a 1972: pontos corridos
- 1973: pontos corridos + 2 grupos + mata-mata
- 1974 a 1979 Especial: pontos corridos
- 1980 a 1981: pontos corridos + mata-mata
- 1982 a 1985: pontos corridos
- 1986: pontos corridos + mata-mata
- 1987: pontos corridos
- 1988 a 1989: pontos corridos + mata-mata
- 1990: pontos corridos
- 1991: 2 grupos + mata-mata
- 1992: 2 grupos
- 1993: 2 grupos + mata-mata
- 1994: 2 grupos + mata-mata + pontos corridos
- 1995: pontos corridos + mata-mata + pontos corridos
- 1996: pontos corridos
- 1997: pontos corridos + mata-mata
- 1998: pontos corridos
- 1999: pontos corridos + mata-mata
- 2000: 2 grupos + pontos corridos + mata-mata
- 2001: pontos corridos + 2 grupos + mata-mata + pontos corridos + mata-mata
- 2002: pontos corridos + 2 grupos + mata-mata
- 2003: pontos corridos + mata-mata
- 2004 a 2005: 2 grupos + mata-mata + pontos corridos + mata-mata
- 2006: 2 grupos + mata-mata + pontos corridos + mata-mata + pontos corridos + mata-mata
- 2007 a 2009: 2 grupos + mata-mata + pontos corridos + mata-mata
- 2010: 2 grupos + mata-mata + pontos corridos + mata-mata + pontos corridos
- 2011 a 2012: 2 grupos + mata-mata + pontos corridos + mata-mata
- 2013: pontos corridos + mata-mata + 2 grupos + mata-mata
- 2014 a 2015: pontos corridos + mata-mata
- 2016: pontos corridos + 2 grupos + mata-mata
- 2017: pontos corridos + mata-mata + pontos corridos + mata-mata + pontos corridos + mata-mata
- 2018 a 2019: pontos corridos + 2 grupos + mata-mata + pontos corridos + mata-mata + pontos corridos + mata-mata
- 2020: pontos corridos + mata-mata + 2 grupos + mata-mata + pontos corridos + mata-mata
- 2021 a 2025: pontos corridos + mata-mata
- 2026: pontos corridos + mata-mata + pontos corridos + mata-mata

**Fases que aparecem** (número de temporadas): 1º Turno (65); 2º Turno (62); Fase única (48); Final (32); Primeira fase (19); 1º Turno - Final (17); 2º Turno - Final (17); 2º Turno - Semifinal (16); Fase final (15); 1º Turno - Semifinal (15); 3º Turno (12); Semifinal (12); Fase preliminar (10); Torneio de rebaixamento (7); Segunda fase (5); Taça Rio - Semifinal (4); Taça Rio - Final (4); Série B (3); Repescagem (2); Série B - Desempate do último lugar (1); 4º Turno (1); Desempate do vice (1); Terceira fase (1); Torneio extra (1); Quartas de final (1).

**Observações das edições:**

- 1907: título dividido entre Fluminense e Botafogo: terminaram empatados, a LMSA acabou sem decidir e a FERJ declarou os dois campeões em 1996 (D-07); sem vice
- 1908: artilheiro pela lista da RSSSF: Edwin Cox (Fluminense), 12 gols; o Futebol Nacional dá 11 (BRARJ1-017)
- 1909: jogo anulado, fora da conta: Bangu 0-1 América: anulado ("match anulled", a página); jogo anulado, fora da conta: Bangu 0-9 Fluminense: anulado ("match anulled", a página); jogo anulado, fora da conta: Bangu 4-2 Riachuelo: anulado ("match anulled", a página)
- 1926: jogo anulado, fora da conta: Flamengo 3-1 São Cristóvão: 01/08: "match interrupted and cancelled"
- 1929: jogo anulado, fora da conta: América 1-0 Botafogo: 11/08: "match canceled"; jogo anulado, fora da conta: SC AMÉRICA 3-2 MAVILIS FC: final da série de subúrbio (SC América, não o America FC); outra divisão
- 1931: jogo anulado, fora da conta: SC Brasil 2-3 Flamengo: 22/11: "match annulled"; vale o W.O. do Flamengo de 27/12
- 1932: jogo anulado, fora da conta: SC Brasil 1-2 Vasco: 08/05: "match cancelled"
- 1934 AMEA: artilheiro pela lista da RSSSF: Bianco (Andarahy), 18 gols; o Futebol Nacional dá 17 (BRARJ1-017)
- 1935 FMD: artilheiro pela lista da RSSSF: Ladislau (Bangu), 19 gols; o Futebol Nacional dá 18 (BRARJ1-017); jogo anulado, fora da conta: Botafogo 2-1 Bangu: 11/08: "match anulled and replayed in 24/Nov"; jogo anulado, fora da conta: Vasco 1-1 Botafogo: 15/09: "match anulled and replayed in 06/Oct"
- 1937: torneio da LFRJ, a liga da pacificação (FMD e LCF juntas); o da FMD, que parou no meio, é a edição "1937 FMD"
- 1937 FMD: torneio inacabado: parou na 8ª rodada (26 jogos) com a pacificação das ligas; a FMD proclamou o São Cristóvão campeão (invicto, 7 vitórias em 7 jogos) em 03/09/1937, e a FERJ homologou o título em dezembro de 2023
- 1963: jogo anulado, fora da conta: Bonsucesso 0-3 Fluminense: 20/07: anulado pelo TJD ("match cancelled"); jogo anulado, fora da conta: Madureira 1-1 Vasco: 18/08: anulado pelo TJD; jogado de novo em 25/09 (Madureira 1-2 Vasco)
- 2015: artilheiro pela lista da RSSSF: Fred (Fluminense), 12 gols; o Futebol Nacional dá 11 (BRARJ1-017)
- 2018: rebaixados: America e Bonsucesso, os 2 últimos do Grupo X (a página: "Os 2 últimos são rebaixados"; Wikipédia pt, Campeonato Carioca de 2018); o America joga o Carioca de 2019 (RC5-516)

## 6. Campeões, acessos, rebaixados e punições

**Títulos:**

- Flamengo: 40
- Fluminense: 33
- Vasco: 24
- Botafogo: 20
- América-RJ: 7
- São Cristóvão: 2
- Bangu: 2
- Paysandu-RJ: 1

**Acessos:** nenhum marcado no pacote.

**Rebaixamentos:** 57 no total; quem mais teve: América-RJ (6), Bonsucesso (5), Cabofriense (4), São Cristóvão (3), Olaria (3), Volta Redonda (3), Itaperuna (3), Friburguense (3).

**Punições em pontos:**

- 1907: Fluminense -2
- 1920: São Cristóvão -2
- 1920: Villa Isabel 2
- 1987: Fluminense -5
- 1992: Americano-RJ 1
- 1992: Itaperuna -6
- 1993: América de Três Rios -10
- 1994: Vasco 2
- 1994: Fluminense 1
- 1997: Botafogo 4
- 2009: Vasco -6
- 2010: Flamengo -2
- 2015: Barra Mansa -15
- 2022: Boavista-RJ -7

## 7. Correções e decisões (com o motivo)

Registradas nos módulos de `coleta/bra-rj-1/`; cada uma também aparece no relatório, na temporada.

### Temporadas com o ogol como base dos jogos (`importar.BASE_OGOL`)

- **2025:** sem página da RSSSF (a lista de campeões tem o link, mas a página não existe): os jogos vêm do ogol
- **2026:** sem página da RSSSF: os jogos vêm do ogol

### Tabelas publicadas parciais (fora da conferência) (`importar.TABELAS_PARCIAIS`)

- **2018:** a página da RSSSF parou em fevereiro de 2018 (44 jogos sem placar, na Taça Rio): as tabelas dela são parciais e não servem de conferência; os outros jogos vêm do ogol
- **2020:** a página da RSSSF parou em março de 2020 (21 jogos sem placar): as tabelas dela são parciais e não servem de conferência; os outros jogos vêm do ogol

### Observações das edições (`importar.OBS_EDICAO`)

- **2015:** artilheiro pela lista da RSSSF: Fred (Fluminense), 12 gols; o Futebol Nacional dá 11 (BRARJ1-017)
- **1935 FMD:** artilheiro pela lista da RSSSF: Ladislau (Bangu), 19 gols; o Futebol Nacional dá 18 (BRARJ1-017) / jogo anulado, fora da conta: Botafogo 2-1 Bangu: 11/08: "match anulled and replayed in 24/Nov" / jogo anulado, fora da conta: Vasco 1-1 Botafogo: 15/09: "match anulled and replayed in 06/Oct"
- **1934 AMEA:** artilheiro pela lista da RSSSF: Bianco (Andarahy), 18 gols; o Futebol Nacional dá 17 (BRARJ1-017)
- **1908:** artilheiro pela lista da RSSSF: Edwin Cox (Fluminense), 12 gols; o Futebol Nacional dá 11 (BRARJ1-017)
- **1907:** título dividido entre Fluminense e Botafogo: terminaram empatados, a LMSA acabou sem decidir e a FERJ declarou os dois campeões em 1996 (D-07); sem vice
- **1937:** torneio da LFRJ, a liga da pacificação (FMD e LCF juntas); o da FMD, que parou no meio, é a edição "1937 FMD"
- **1937 FMD:** torneio inacabado: parou na 8ª rodada (26 jogos) com a pacificação das ligas; a FMD proclamou o São Cristóvão campeão (invicto, 7 vitórias em 7 jogos) em 03/09/1937, e a FERJ homologou o título em dezembro de 2023
- **1909:** jogo anulado, fora da conta: Bangu 0-1 América: anulado ("match anulled", a página) / jogo anulado, fora da conta: Bangu 0-9 Fluminense: anulado ("match anulled", a página) / jogo anulado, fora da conta: Bangu 4-2 Riachuelo: anulado ("match anulled", a página)
- **1926:** jogo anulado, fora da conta: Flamengo 3-1 São Cristóvão: 01/08: "match interrupted and cancelled"
- **1929:** jogo anulado, fora da conta: América 1-0 Botafogo: 11/08: "match canceled" / jogo anulado, fora da conta: SC AMÉRICA 3-2 MAVILIS FC: final da série de subúrbio (SC América, não o America FC); outra divisão
- **1931:** jogo anulado, fora da conta: SC Brasil 2-3 Flamengo: 22/11: "match annulled"; vale o W.O. do Flamengo de 27/12
- **1932:** jogo anulado, fora da conta: SC Brasil 1-2 Vasco: 08/05: "match cancelled"
- **1963:** jogo anulado, fora da conta: Bonsucesso 0-3 Fluminense: 20/07: anulado pelo TJD ("match cancelled") / jogo anulado, fora da conta: Madureira 1-1 Vasco: 18/08: anulado pelo TJD; jogado de novo em 25/09 (Madureira 1-2 Vasco)

### Clube trocado pelo ogol numa temporada (código -> código) (`importar.CORRIGE_OGOL`)

- **1987 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)
- **1988 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)
- **1989 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)
- **1990 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)
- **1991 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)
- **1992 · 3161:** [71868] AA Cabofriense, a de 1983-1996 (a AD Cabofriense é de 1997)

### Nome da página casado à mão com o clube (`importar.NOME_MANUAL`)

- **1999 · Cabofriense:** [3161] AD Cabofriense, fundada em 1997 (Série B carioca de 1998); a AA Cabofriense se licenciou em 1993 (Wikipédia; RC5-001 e RC5-020)
- **1906 · F. & Athletic:** [98591] o Football & Athletic de Niterói escrito abreviado num jogo da página
- **1916 · Carioca:** [98437] Carioca FC, o mesmo dos anos seguintes no ogol (o calendário de 1916 não o tem)
- **1917 · CATTETE:** [98582] Cattete FC (o do ogol em 1912 AFRJ)
- **1917 · Cattete:** [98582] Cattete FC
- **1929 · MAVILIS FC:** [98489] Mavilis, o mesmo de 1933-1934 no ogol
- **1918 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1918 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1919 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1919 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1920 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1920 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1921 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1921 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1922 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1922 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1923 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1923 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1924 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1924 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1925 · Americano FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1925 · AMERICANO FC:** [98562] Americano FC, do Rio (o do ogol em 1924 LMDT): o nome parecido levava ao America FC
- **1998 · America:** [2228] America FC, do Rio: o casamento pelos jogos levava ao Americano de Campos
- **1999 · America:** [2228] America FC, do Rio: o casamento pelos jogos levava ao Americano de Campos
- **1991 · Bonsucesso:** [3151] Bonsucesso FC (grupo B do 1º turno)
- **1995 · Barra:** [68504] Barra FC, de Teresópolis: a repescagem contra o Entrerriense (Wikipédia; CL4-011)
- **1991 · Nova Cidade:** [38858] Nova Cidade, de Nilópolis (grupo B do 1º turno)

### Jogos anulados (`importar.JOGOS_ANULADOS`)

- **1909 · Bangu · América · 0 · 1:** anulado ("match anulled", a página)
- **1909 · Bangu · Fluminense · 0 · 9:** anulado ("match anulled", a página)
- **1909 · Bangu · Riachuelo · 4 · 2:** anulado ("match anulled", a página)
- **1926 · Flamengo · São Cristóvão · 3 · 1:** 01/08: "match interrupted and cancelled"
- **1929 · América · Botafogo · 1 · 0:** 11/08: "match canceled"
- **1931 · SC Brasil · Flamengo · 2 · 3:** 22/11: "match annulled"; vale o W.O. do Flamengo de 27/12
- **1932 · SC Brasil · Vasco · 1 · 2:** 08/05: "match cancelled"
- **1935 FMD · Botafogo · Bangu · 2 · 1:** 11/08: "match anulled and replayed in 24/Nov"
- **1935 FMD · Vasco · Botafogo · 1 · 1:** 15/09: "match anulled and replayed in 06/Oct"
- **1963 · Bonsucesso · Fluminense · 0 · 3:** 20/07: anulado pelo TJD ("match cancelled")
- **1963 · Madureira · Vasco · 1 · 1:** 18/08: anulado pelo TJD; jogado de novo em 25/09 (Madureira 1-2 Vasco)
- **1906 · F. ATHLETIC C · RIACHUELO F. C · 5 · 2:** jogo anotado depois da fonte, no fim da página (4/11/1906): o Riachuelo não jogou o campeonato de 1906 (não está na tabela nem no ogol)
- **1928 · SC AMÉRICA · CAMPO GRANDE AC · 1 · 0:** decisão da série de subúrbio (SC América, não o America FC); outra divisão
- **1929 · SC AMÉRICA · MAVILIS FC · 3 · 2:** final da série de subúrbio (SC América, não o America FC); outra divisão
- **1930 · GS SANTA CRUZ · SC AMÉRICA · 2 · 0:** final da série de subúrbio (GS Santa Cruz x SC América); outra divisão
- **1913 · São Cristóvão · América · 1 · 0:** 23/11/1913, anulado: o São Cristóvão escalou José Camarinha, que não estava inscrito na Liga; jogado de novo em 30/11 (0-1) (Futebol Nacional)
- **1975 · Vasco · Bangu · 3 · 1:** 20/02/1975, anulado: a federação impugnou a súmula (Jair Pereira, do Vasco, sem condição de jogo, pela nota da página); o jogo refeito em 21/04 foi W.O. (Futebol Nacional: [Cancelado])
- **1919 · CARIOCA · PALMEIRAS · 4 · 1:** repescagem, 11/01/1920, anulado pela Metropolitana: o Carioca escalou jogadores irregulares (Villa e Horácio Veiga); vale o Palmeiras 4x2 de 21/03/1920 (súmula da página)

### Jogos do ogol ignorados (`importar.OGOL_IGNORAR`)

- **4294727:** 1971, 27/06: Bangu - América não foi jogado ("Both teams forfeited protesting against Olaria"; a tabela da página dá 13 jogos aos dois)
- **4292789:** 1973, 15/08: Olaria - América não foi jogado ("[not played]" na página)
- **4317116:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317115:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317108:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317103:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317096:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317091:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317086:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317083:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317078:** 1928, 1º turno: o Syrio e Libanez estava suspenso
- **4317075:** 1928, 1º turno: o Syrio e Libanez estava suspenso

### Ocorrências explicadas, por temporada (`explicacoes.EXPLICACOES`)

- **1907:** título dividido entre Fluminense e Botafogo: terminaram empatados (Botafogo 10 pontos e Fluminense 8 na tabela da RSSSF, os dois com 2 pontos perdidos), não houve acordo sobre o desempate e a LMSA acabou sem declarar campeão; em 1996 a FERJ declarou os dois campeões (RSSSF; Lance; Wikipédia). O pacote tem o Fluminense em campeao, o Botafogo em co_campeao e o vice vazio (D-07, como o Paulista 1973)
- **1921:** o desempate Flamengo x América foi 1-1 no tempo normal e 1-0 na prorrogação: fica 2-1 para o Flamengo
- **1937:** torneio da LFRJ (a liga da pacificação: FMD e LCF juntas), campeão o Fluminense. O torneio da FMD, disputado antes, é a edição "1937 FMD"
- **1937 FMD:** torneio da FMD, que parou na 8ª rodada (26 jogos, de 02/05 a 11/07) com a pacificação entre a FMD e a LCF; os jogos não foram anulados. A FMD proclamou o São Cristóvão campeão em 03/09/1937 (invicto, 7 vitórias em 7 jogos); o título ficou esquecido e a FERJ o homologou em dezembro de 2023, depois do dossiê do jornalista André Luiz Pereira Nunes (cerimônia em 13/01/2024; Super Rádio Tupi, 09/01/2024). A lista de campeões da RSSSF é de antes e ainda diz "unfinished": o campeão vem de importar.CAMPEOES_MANUAIS. O ogol não tem essa edição; os jogos vêm só da RSSSF
- **1979:** artilheiro: a RSSSF dá Zico 26 no campeonato normal e 34 no Especial; a Wikipédia, o contrário. Fica a RSSSF

### Clube do ogol casado à mão com o nome do banco (`clubes_rj1.MANUAL_DB`)

- **3333:** [J.Malucelli] o ogol escreve 'JMalucelli'; é o J. Malucelli do banco (Série A 2000)
- **24836:** [Novorizontino] Grêmio Novorizontino (2010-); o banco separou o GE Novorizontino (1973-1999) em 20/11/2026

### Nome de exibição de clube novo, dado à mão (`clubes_rj1.MANUAL_NOVO`)

- **rs-petropolitano-f-c:** [Petropolitano] "Petropolitano F.C" na página: o Petropolitano FC, de Petrópolis; troca de nome com o ok do Guilherme em 04/12/2026
- **68358:** [Corinthians Prudente] EC Corinthians de Presidente Prudente (1996): não é o Corinthians paulistano do banco
- **45210:** [Maringá] Maringá FC fundado em 2010 (Copa do Brasil 2025): não é o GE Maringá do banco
- **241210:** [Maringá FC 1995] Maringá FC fundado em 1995 (Copa do Brasil 1997): outro clube, nome como no ogol
- **60858:** [GE Novorizontino] Grêmio Esportivo Novorizontino (1973-1999, campeão de 1994): outro clube; o 'Novorizontino' do banco fica com o Grêmio Novorizontino, fundado em 2010 (decisão do Guilherme, 20/11/2026)
- **20122:** [Linhares EC] dois clubes de Linhares-ES: o EC (anos 1990) e o FC (anos 2000); o sufixo já distingue
- **9783:** [Linhares FC] dois clubes de Linhares-ES: o EC (anos 1990) e o FC (anos 2000); o sufixo já distingue

### Fichas do ogol com cidade ou estado errados (`clubes_rj1.FICHA_CORRIGIDA`)

- **98567:** cidade → Rio de Janeiro; uf → RJ; estado → Rio de Janeiro; nome_completo → None; fundacao → None

### Anos com torneio à parte na página (fica fora) (`rsssf_rj1.ANOS_A_PARTE`)

- 2009, 2010, 2011, 2012

### Anos com turnos (Taça Guanabara, Taça Rio) nos títulos das fases (`rsssf_rj1.TURNOS`)

- 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2018, 2019, 2020, 2021, 2022, 2023, 2024

### Letras trocadas na página da RSSSF (`rsssf_rj1.LETRAS`)

- **Ta�a:** Taça
- **S�o:** São
- **Crist�v�o:** Cristóvão
- **Am�rica:** América
- **Mac�:** Macaé
- **Maca�:** Macaé
- **Volta Redonda:** Volta Redonda
- **Friburguense:** Friburguense
- **Gon�alo:** Gonçalo
- **Niter�i:** Niterói
- **Cabofriense:** Cabofriense
- **Bonsucesso:** Bonsucesso
- **Tr�s:** Três
- **Itaperuna:** Itaperuna
- **Petr�polis:** Petrópolis
- **Serrano:** Serrano
- **Ol�ria:** Olaria

### Títulos divididos (D-07) (`importar.CAMPEOES_DIVIDIDOS`)

- **1907:** Fluminense / Botafogo

### Páginas da RSSSF corrigidas na leitura (`rsssf.CORRECOES`, registradas em `coleta/bra-rj-1/rsssf_*.py`)

- **rj1906.htm:** W.O. "0-WO": o visitante não compareceu; letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; placar " x " de um jogo que faltava
- **rj1907.htm:** W.O. com quem faltou escrito na linha de baixo; letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1908.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1909.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; W.O. com a data na frente
- **rj1910.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; W.O. com a data na frente
- **rj1911.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1912.htm:** W.O. com quem faltou escrito na linha de baixo; letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1913.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1914.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1915.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; placar " x " com espaços
- **rj1916.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1917.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; placar " x " de um jogo que faltava
- **rj1918.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1919.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1920.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1921.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; 1921: o desempate Flamengo x América foi 1-1 no tempo normal e 1-0 na prorrogação (a prorrogação vinha numa linha à parte e virava um jogo de um clube "Extra-Time: Flamengo")
- **rj1922.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1923.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; pontos dados fora de campo; o local e a observação depois do jogo
- **rj1924.htm:** letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; os 3 jogos da Série B dados aos adversários do São Paulo-Rio (jogador irregular); W.O. com a data na frente
- **rj1925.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; data da ficha do jogo
- **rj1926.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1927.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1928.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; explicação dos pontos entre parênteses
- **rj1929.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1930.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1931.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; W.O. "WOx0" (o WO marca quem faltou)
- **rj1932.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1933.htm:** letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1934.htm:** letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1935.htm:** W.O. dos jogos do Carioca depois do abandono; letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1936.htm:** letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; o desempate na linha do título
- **rj1937.htm:** letras trocadas por "�" na página; ano de duas ligas: lê só o trecho da liga da temporada; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; 1937 FMD: data "dd / mm –" e os jogos do dia nas linhas de baixo
- **rj1938.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1939.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1940.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1941.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1942.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1943.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1944.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1945.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1946.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1947.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1948.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1949.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1950.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1951.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1952.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1953.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; colchete dos autores sem o "]"
- **rj1954.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1955.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1956.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1957.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1958.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1959.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1960.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1961.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1962.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1963.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1964.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1965.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1966.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1967.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1968.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1969.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1970.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1971.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1972.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1973.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1974.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1975.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1976.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1977.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1978.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1979.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1979s.htm:** data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim
- **rj1980.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1981.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1982.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1983.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1984.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1985.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1986.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1987.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1988.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1989.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1990.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; data dd/mm na frente e o local do jogo no fim; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1991.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1992.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1993.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1994.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1995.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1996.htm:** a Taça Cidade Maravilhosa sai; letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1997.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj1998.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio
- **rj1999.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2000.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2001.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2002.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2003.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2004.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2005.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2006.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2007.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2008.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2009.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2010.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2011.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2012.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2013.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; torneios de consolação entre os turnos ficam de fora; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2014.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio
- **rj2015.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; o desempate do rebaixamento é uma fase à parte
- **rj2016.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; 2016: a 1ª fase (grupos A e B); 2016: a 2ª fase tem o grupo C (Taça Guanabara, os 8 de cima) e o grupo D (Taça Rio, os 8 de baixo); 2016: grupo C da 2ª fase; 2016: semifinal da Taça Rio (vaga na Série D); 2016: final da Taça Rio
- **rj2017.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio
- **rj2018.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2019.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2020.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2021.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2022.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2023.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2024.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio; turnos (Taça Guanabara e Taça Rio) nos títulos das fases
- **rj2025.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio
- **rj2026.htm:** letras trocadas por "�" na página; data com o mês por extenso na frente do jogo; Fluminense de Nova Friburgo separado do Fluminense do Rio
- **rjcamp.htm:** parêntese aberto na nota em português: o leitor emendava a linha de 1906 nela; parêntese sem fechar no Botafogo de 1912 (AFRJ): o leitor emendava a linha de 1913 nela

## 8. O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** 3.383 gols com autor, quase todos de 2010 em diante (74% dos gols dos anos 2010). Nas outras
  décadas a RSSSF não traz os autores ou traz num formato que o leitor ainda não junta ao jogo ("Gols: ..." na linha de
  baixo, nos anos 1900); só entram quando a soma bate com o placar (pendência).
- **W.O. sem vencedor:** o ogol traz cerca de 66 W.O. (1908-1935) sem dizer quem venceu; o vencedor sai da tabela
  publicada, e o W.O. conta como vitória sem gols. Sem como decidir pela tabela, fica fora (ver as temporadas).
- **Torneios à parte:** os de consolação entre os turnos (2009-2012) e as séries de subúrbio (1928-1930) ficam fora.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima.

## 9. Pendências e próximos passos

- Autores dos gols: só 3.383 (quase todos de 2010 em diante). Nas outras décadas a página não traz os autores ou traz num formato que o leitor ainda não junta ao jogo ("Gols: ..." na linha de baixo, nos anos 1900).
- 127 tabelas divergentes a explicar (ou corrigir) uma a uma no relatório; jogos avulsos do fim das páginas (súmulas sem par na lista: 1915, 1917-1919, 1924 AMEA, 1925, 1938, 1944, 1959, 1976) a conferir.
- Artilheiros de 2015 em diante: a lista da RSSSF (rjtops.htm) parou em 2014; a Wikipédia em português tem a tabela ano a ano (pt_lista.txt), ainda não lida.

## 10. Arquivos e comandos

| Arquivo | O que faz |
|---|---|
| `coleta/bra-rj-1/baixar_ogol.py` | Baixa o calendário de cada edição do Campeonato Carioca no ogol para data/coleta/bra-rj-1/ogol/rj1_{temporada}.json e a ficha de cada clube para data/coleta/bra-rj-1/ogol/clubes.json. |
| `coleta/bra-rj-1/baixar_rsssf.py` | Baixa as páginas do Campeonato Carioca da RSSSF Brasil para data/coleta/bra-rj-1/rsssfbrasil/. |
| `coleta/bra-rj-1/baixar_wiki.py` | Baixa o código do artigo "Campeonato Carioca de Futebol" da Wikipédia em português para data/coleta/bra-rj-1/wikipedia/pt_lista.txt (a lista de campeões ano a ano, segunda fonte do campeão). |
| `coleta/bra-rj-1/clubes_rj1.py` | Identidade dos clubes do Campeonato Carioca (mesmo método do Paulista, coleta/bra-sp-1/clubes_sp1.py; clube já nomeado em outra coleta usa o mesmo nome, pelo cadastro comum data/coleta/comum/clubes_ogol.json). |
| `coleta/bra-rj-1/edicoes.py` | Edições do Campeonato Carioca (1ª divisão, `bra-rj-1`): temporadas, anos e nomes oficiais. |
| `coleta/bra-rj-1/explicacoes.py` | Textos do relatório do Campeonato Carioca (1ª divisão) que não saem do código: introdução, explicações de cada temporada e o fim. |
| `coleta/bra-rj-1/importar.py` | Junta as fontes do Campeonato Carioca (1ª divisão) e grava o pacote em data/coleta/bra-rj-1/pacote/ e o relatório em docs/coleta/bra-rj-1.md. Mesmo método do Paulista (coleta/bra-sp-1/importar.py, de onde este foi copiad |
| `coleta/bra-rj-1/pacote.py` | Grava o pacote do Campeonato Carioca (data/coleta/bra-rj-1/pacote/) e o relatório (docs/coleta/bra-rj-1.md), no formato de docs/agente-coleta-COMECE-AQUI.md, seção 4. Chamado por importar.py. |
| `coleta/bra-rj-1/rsssf_rj1.py` | Leitura das páginas do Campeonato Carioca da RSSSF Brasil (data/coleta/bra-rj-1/rsssfbrasil/rj{ano}.htm). |

- Fontes baixadas: `data/coleta/bra-rj-1/` (futebolnacional, ogol, rsssfbrasil, wikipedia). Pacote: `data/coleta/bra-rj-1/pacote/`. Relatório: `docs/coleta/bra-rj-1.md`.
- Código comum: `coleta/comum/` (`rsssf.py` leitor das páginas da RSSSF Brasil, `ogol.py` calendários e fichas, `gols.py` autores dos gols, `registro.py` cadastro comum de nomes `data/coleta/comum/clubes_ogol.json`, `baixar.py` download educado).
- Refazer do zero (da raiz do `clube_analitico`, logs no scratchpad):

  - `python coleta/bra-rj-1/baixar_ogol.py` (ver o docstring)
  - `python coleta/bra-rj-1/baixar_rsssf.py` (ver o docstring)
  - `python coleta/bra-rj-1/baixar_wiki.py` (ver o docstring)
  - `python coleta/bra-rj-1/importar.py` (grava o pacote e o relatório; `importar.py <ano>` só mostra, sem gravar)
  - `python coleta/comum/testar_carga.py bra-rj-1 <pasta temporária>` (deve terminar com `-> OK`)
  - `python coleta/comum/documentar.py`


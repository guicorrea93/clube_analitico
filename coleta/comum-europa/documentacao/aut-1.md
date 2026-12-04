# Campeonato Austríaco (`aut-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/aut-1/pacote/` e do importador `coleta/aut-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/aut-1.md`.

## 1. O que temos

- **Edições:** 114, de 1911/12 a 2025/26.
- **Jogos:** 18673; **gols:** 62589; **gols com autor:** 8349 (13%); **cartões:** 12751; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 81; **artilheiros:** 114 temporadas com artilheiro (121 linhas, com empates).
- **Classificação final:** 114 temporadas; **rodada a rodada:** 106 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2836 linhas, de 228 tabelas.
- **Observação da competição:** Os 114 títulos que a federação (ÖFB) reconhece, desde 1911/12: o campeonato de Viena até 1937/38, a Gauliga Ostmark de 1938/39 a 1943/44 (período alemão; os campeões também jogaram o Campeonato Alemão, competição ger-1), a liga nacional e a Bundesliga. Não inclui 1944/45 (interrompida, sem campeão).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-aut-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela), lista de campeões e de artilheiros;
- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de uma temporada sem campeão, a marca da tabela). O grupo intermediário com clubes da 2ª divisão (1985/86 a 1992/93) e os play-offs de acesso ficam de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 48 tabelas, saldo em 83, confronto direto em 7).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 239 tabelas fecham com os jogos e 13 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1980/81.
- Temporadas com alguma tabela divergente: 1911/12, 1928/29, 1931/32, 1940/41, 1946/47, 1957/58, 1978/79, 1980/81, 1998/99, 2000/01, 2006/07, 2019/20.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 827 | 100% | 35% | 76% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1420 | 100% | 17% | 89% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1118 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 922 | 100% | 0% | 73% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1794 | 100% | 76% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1906 | 100% | 48% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2042 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2020 | 100% | 0% | 86% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1824 | 100% | 12% | 91% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1800 | 100% | 100% | 100% | 38% | 0% | 0% | 0% | 37% | 1.8 |
| 2010s | 1830 | 100% | 100% | 93% | 97% | 37% | 0% | 0% | 61% | 2.4 |
| 2020s | 1170 | 100% | 100% | 73% | 100% | 86% | 0% | 0% | 100% | 4.4 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1911/12: 11 clubes
- 1912/13 a 1918/19: 10 clubes
- 1919/20: 12 clubes
- 1920/21 a 1922/23: 13 clubes
- 1923/24: 12 clubes
- 1924/25: 11 clubes
- 1925/26 a 1927/28: 13 clubes
- 1928/29: 12 clubes
- 1929/30: 11 clubes
- 1930/31: 10 clubes
- 1931/32 a 1936/37: 12 clubes
- 1937/38 a 1938/39: 10 clubes
- 1939/40: 8 clubes
- 1940/41: 10 clubes
- 1941/42: 9 clubes
- 1942/43: 11 clubes
- 1943/44: 9 clubes
- 1945/46: 12 clubes
- 1946/47: 11 clubes
- 1947/48 a 1948/49: 10 clubes
- 1949/50 a 1950/51: 13 clubes
- 1951/52 a 1967/68: 14 clubes
- 1968/69: 15 clubes
- 1969/70 a 1970/71: 16 clubes
- 1971/72: 15 clubes
- 1972/73: 16 clubes
- 1973/74: 17 clubes
- 1974/75 a 1981/82: 10 clubes
- 1982/83 a 1984/85: 16 clubes
- 1985/86 a 1992/93: 12 clubes
- 1993/94 a 2017/18: 10 clubes
- 2018/19 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1911/12 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1911/12 a 1923/24: Erste Klasse
- 1924/25 a 1936/37: I. Liga
- 1937/38: Nationalliga
- 1938/39 a 1943/44: Gauliga Ostmark
- 1945/46 a 1948/49: Liga
- 1949/50 a 1964/65: Staatsliga A
- 1965/66 a 1973/74: Nationalliga
- 1974/75 a 2025/26: Bundesliga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1985/86: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1986/87: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1987/88: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1988/89: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1989/90: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1990/91: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1991/92: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1992/93: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Play-off europeu (mata_mata, ida_volta)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols: 61 temporadas
- pontos, média de gols (goal average): 48 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 22 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 8 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1988/89: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1989/90: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1990/91: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1991/92: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1992/93: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 1998/99: punições: Vorwärts Steyr -3 pontos
- 2006/07: punições: Sturm Graz -13 pontos; Grazer AK -28 pontos
- 2013/14: punições: Admira Wacker -5 pontos
- 2018/19: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2019/20: punições: LASK -12 pontos; pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2020/21: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2021/22: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2022/23: punições: Austria Viena -3 pontos; pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2023/24: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2024/25: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2025/26: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Rapid Viena: 32
- Austria Viena: 24
- Red Bull Salzburg: 17
- Wacker Innsbruck: 10
- Admira Wacker: 8
- First Vienna: 6
- Sturm Graz: 5
- Wiener Sport-Club: 3
- LASK: 2
- Wiener AF: 1
- Wiener AC: 1
- Floridsdorfer AC: 1
- Hakoah Viena: 1
- Wacker Viena: 1
- VÖEST Linz: 1
- Grazer AK: 1

**Rebaixamentos:** 182 no total; quem mais caiu: First Vienna (7), Simmeringer SC (7), LASK (7), Wiener AC (6), Red Bull Salzburg (6).

**Punições em pontos:**

- 1988/89: Wacker Innsbruck -16
- 1988/89: Admira Wacker -15
- 1988/89: Austria Viena -15
- 1988/89: Rapid Viena -12
- 1988/89: First Vienna -11
- 1988/89: Wiener Sport-Club -10
- 1988/89: Grazer AK -11
- 1988/89: St. Pölten -12
- 1989/90: Wacker Innsbruck -17
- 1989/90: Austria Viena -15
- 1989/90: Rapid Viena -14
- 1989/90: Admira Wacker -14
- 1989/90: Sturm Graz -11
- 1989/90: Red Bull Salzburg -10
- 1989/90: St. Pölten -10
- 1989/90: First Vienna -10
- 1990/91: Austria Viena -15
- 1990/91: Wacker Innsbruck -16
- 1990/91: Sturm Graz -13
- 1990/91: Rapid Viena -14
- 1990/91: Red Bull Salzburg -13
- 1990/91: Admira Wacker -9
- 1990/91: Vorwärts Steyr -11
- 1990/91: DSV Leoben -10
- 1991/92: Austria Viena -16
- 1991/92: Red Bull Salzburg -17
- 1991/92: Wacker Innsbruck -14
- 1991/92: Admira Wacker -13
- 1991/92: Rapid Viena -13
- 1991/92: VÖEST Linz -14
- 1991/92: Vorwärts Steyr -8
- 1991/92: St. Pölten -9
- 1992/93: Austria Viena -14
- 1992/93: Red Bull Salzburg -14
- 1992/93: Admira Wacker -12
- 1992/93: Rapid Viena -13
- 1992/93: Wacker Innsbruck -14
- 1992/93: St. Pölten -11
- 1992/93: Wiener Sport-Club -13
- 1992/93: Vorwärts Steyr -11
- 1998/99: Vorwärts Steyr -3
- 2006/07: Sturm Graz -13
- 2006/07: Grazer AK -28
- 2013/14: Admira Wacker -5
- 2018/19: Red Bull Salzburg -28
- 2018/19: LASK -23
- 2018/19: Wolfsberger AC -15
- 2018/19: Austria Viena -15
- 2018/19: Sturm Graz -16
- 2018/19: St. Pölten -15
- 2018/19: Rapid Viena -14
- 2018/19: Mattersburg -15
- 2018/19: Rheindorf Altach -9
- 2018/19: Admira Wacker -11
- 2018/19: Hartberg -13
- 2018/19: Wacker Innsbruck (2002) -9
- 2019/20: Red Bull Salzburg -24
- 2019/20: Rapid Viena -20
- 2019/20: Wolfsberger AC -19
- 2019/20: LASK -31
- 2019/20: Hartberg -15
- 2019/20: Sturm Graz -16
- 2019/20: Austria Viena -13
- 2019/20: Rheindorf Altach -12
- 2019/20: St. Pölten -9
- 2019/20: Mattersburg -9
- 2019/20: Admira Wacker -10
- 2019/20: WSG Tirol -10
- 2020/21: Red Bull Salzburg -26
- 2020/21: Rapid Viena -23
- 2020/21: Sturm Graz -20
- 2020/21: LASK -21
- 2020/21: Wolfsberger AC -17
- 2020/21: WSG Tirol -15
- 2020/21: Hartberg -15
- 2020/21: Austria Viena -13
- 2020/21: SV Ried -8
- 2020/21: Rheindorf Altach -11
- 2020/21: Admira Wacker -7
- 2020/21: St. Pölten -11
- 2021/22: Red Bull Salzburg -28
- 2021/22: Sturm Graz -19
- 2021/22: Austria Viena -17
- 2021/22: Wolfsberger AC -19
- 2021/22: Rapid Viena -16
- 2021/22: Austria Klagenfurt -15
- 2021/22: WSG Tirol -12
- 2021/22: LASK -13
- 2021/22: Rheindorf Altach -7
- 2021/22: SV Ried -15
- 2021/22: Hartberg -11
- 2021/22: Admira Wacker -10
- 2022/23: Red Bull Salzburg -28
- 2022/23: Sturm Graz -24
- 2022/23: LASK -19
- 2022/23: Rapid Viena -17
- 2022/23: Austria Viena -19
- 2022/23: Austria Klagenfurt -15
- 2022/23: Wolfsberger AC -11
- 2022/23: Austria Lustenau -14
- 2022/23: WSG Tirol -14
- 2022/23: Hartberg -9
- 2022/23: Rheindorf Altach -9
- 2022/23: SV Ried -9
- 2023/24: Sturm Graz -23
- 2023/24: Red Bull Salzburg -25
- 2023/24: LASK -18
- 2023/24: Rapid Viena -17
- 2023/24: Hartberg -17
- 2023/24: Austria Klagenfurt -17
- 2023/24: Wolfsberger AC -15
- 2023/24: Austria Viena -17
- 2023/24: Blau-Weiß Linz -10
- 2023/24: Rheindorf Altach -10
- 2023/24: WSG Tirol -7
- 2023/24: Austria Lustenau -5
- 2024/25: Sturm Graz -23
- 2024/25: Red Bull Salzburg -19
- 2024/25: Austria Viena -23
- 2024/25: Wolfsberger AC -18
- 2024/25: Rapid Viena -17
- 2024/25: Blau-Weiß Linz -17
- 2024/25: LASK -16
- 2024/25: Hartberg -13
- 2024/25: WSG Tirol -10
- 2024/25: Grazer AK -8
- 2024/25: Rheindorf Altach -8
- 2024/25: Austria Klagenfurt -11
- 2025/26: LASK -19
- 2025/26: Sturm Graz -19
- 2025/26: Red Bull Salzburg -19
- 2025/26: Austria Viena -18
- 2025/26: Rapid Viena -17
- 2025/26: Hartberg -17
- 2025/26: SV Ried -14
- 2025/26: Wolfsberger AC -13
- 2025/26: Rheindorf Altach -15
- 2025/26: Grazer AK -10
- 2025/26: WSG Tirol -16
- 2025/26: Blau-Weiß Linz -8

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aut-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2006/07 · Pasching:** vendeu a licença, e o Austria Kärnten jogou 2007/08 no lugar dele (RSSSF, oost07)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **1960/61 · Rapid Viena · Wacker Viena · 1961-04-15:** [0, 3] interrompido aos 65' com 1-1, quando um torcedor agrediu um jogador do Wacker; a federação deu 0-3 (RSSSF, oost61)
- **1968/69 · FC Kärnten · Admira Wacker · 1968-10-20:** [3, 0] 3-1 em campo; o Admira fez 3 substituições, só 2 eram permitidas, e a federação deu 3-0 (RSSSF, oost69)
- **1971/72 · Simmeringer SC · LASK · 1971-12-14:** [0, 3] interrompido aos 70' com 0-2; a federação deu 0-3 (RSSSF, oost72)
- **2012/13 · Wacker Innsbruck (2002) · Sturm Graz · 2012-11-24:** [0, 3] interrompido aos 90+1' com 0-1; a federação deu 0-3 ao Sturm (RSSSF, oost2013; a matriz da Wikipédia dá 0-1)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1980/81:** a tabela da Wikipédia e a da RSSSF dão 46-49 ao Wiener Sport-Club, mas a soma da tabela da Wikipédia não fecha (509 gols pró, 489 contra): pelos jogos são 69 gols sofridos (erro de digitação das fontes)

## 8. O que não deu para coletar

- **Autores dos gols e cartões** antes da cobertura da ESPN.
- **O grupo intermediário de 1985/86 a 1992/93** (com clubes da 2ª divisão; fora do escopo).
- **Datas conferidas:** cerca de 280 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol, à espera de uma 3ª fonte (contadas temporada a temporada acima).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Autores dos gols e cartões só onde a ESPN cobre.
- De 1911/12 a 1915/16 e de 1938/39 a 1942/43, alguns jogos foram decididos fora de campo com o placar de campo valendo para os gols das tabelas: o jogo fica 3-0 para o vencedor (como o ogol registra), com o placar de campo na observação.
- Datas: o ogol erra o ano em alguns jogos antigos (corrigidos pela RSSSF); cerca de 280 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada) e ficam as do ogol, à espera de uma 3ª fonte.
- Fora do escopo (decisão do Guilherme, 02/12/2026): 1944/45 (interrompido, sem campeão) e, de 1985/86 a 1992/93, o grupo intermediário com clubes da 2ª divisão (fica só o grupo do título e a 1ª fase).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia, com duas exceções: o artigo do Admira Wacker cobre também o SC Wacker Wien (até a fusão de 1971) e o VfB Mödling (até a de 1997), que jogaram contra o Admira, e aí vale o nome visível; e o link "SV Austria Salzburg" (o clube refundado em 2005) nas temporadas antigas é o Austria Salzburg de antes de 2005, que fica com o Red Bull Salzburg. Rapid Viena, First Vienna e Admira Wacker com o mesmo nome do ger-1.
- Decisão D-29 h (04/12/2026): Wacker Innsbruck, Swarovski Tirol e Tirol Innsbruck num clube; o de 2002 à parte. 1. Wiener Neustädter SC (1908) e SC Wiener Neustadt (2008) separados (AUT1-003).
- Clubes que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt, Linz, Nicholson/FC Wien, Reichsbahn/Ostbahn): o importador escolhe o membro que está nas tabelas da temporada (FAMILIAS).
- W.O. de mesa com o placar de campo nas tabelas (1911/12 a 1915/16, 1938/39 a 1942/43): fica o 3-0, e o cálculo das tabelas usa os gols de campo (MESA e a regra do 3-0 do ogol). Os demais W.O. pelas notas "awd" da RSSSF, com a nota na observação. O 3-0 do ogol que fecha com as tabelas e difere da matriz da Wikipédia é placar de campo (a matriz troca o mando nesses jogos).
- 1935/36: Austria x Libertas não disputado, derrota por 0-0 para os dois; 1941/42: os jogos do Sturm, que desistiu, anulados; 1980/81: a tabela da Wikipédia dá 49 gols sofridos ao Sport-Club (são 69; a soma não fecha).

## 10. Arquivos

- Código: `coleta/aut-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_aut.py`.
- Fontes baixadas: `data/coleta/aut-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-aut-1/`.
- Pacote: `data/coleta/aut-1/pacote/`; relatório: `docs/coleta/aut-1.md`.
- Refazer do zero: `python coleta/aut-1/baixar.py ...` (ver o docstring), `python coleta/aut-1/importar.py`, `python coleta/comum-europa/testar_carga.py aut-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


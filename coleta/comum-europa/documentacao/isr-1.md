# Campeonato Israelense (`isr-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/isr-1/pacote/` e do importador `coleta/isr-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/isr-1.md`.

## 1. O que temos

- **Edições:** 74, de 1949/50 a 2025/26.
- **Jogos:** 16314; **gols:** 40670; **gols com autor:** 301 (1%); **cartões:** 5; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 51; **artilheiros:** 70 temporadas com artilheiro (82 linhas, com empates).
- **Classificação final:** 74 temporadas; **rodada a rodada:** 40 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2517 linhas, de 140 tabelas.
- **Observação da competição:** A liga do Estado de Israel: a Israeli League (1949/50), a Liga Alef (1951/52 a 1954/55), a Liga Leumit (1955/56 a 1998/99) e a Israeli Premier League (desde 1999/00). Não inclui a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico), cujos 8 títulos a federação conta.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-israelita"): base dos jogos desde 1985/86, com data, hora (no horário de Brasília; no pacote, a hora local de Israel) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-isr-1/`;
- Wikipédia (en): matriz de resultados (base dos jogos de 1949/50 a 1984/85, sem datas; depois, conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: as tabelas (israhist.html até 1987/88 e a página de cada temporada), a lista de campeões (israchamp.html) e a de artilheiros (isratops.html);
- ESPN ("isr.1"): estádio, público e, em 2020/21, os gols e os cartões.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1981/82 e 3-1-0 desde 1982/83. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (a matriz tem blocos de três e quatro turnos que às vezes trocam clubes). Quando a matriz não fecha com as tabelas, a classificação fica com os números publicados. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 115 tabelas, confronto direto em 2, número de vitórias em 2).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 170 tabelas fecham com os jogos e 54 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1949/50, 1955/56, 1961/62, 1962/63, 1964/65, 1965/66, 1966/68, 1969/70, 1973/74, 1976/77, 1978/79, 1980/81, 1983/84, 2000/01, 2001/02, 2011/12, 2013/14.
- Temporadas com alguma tabela divergente: 1949/50, 1953/54, 1955/56, 1956/57, 1961/62, 1962/63, 1964/65, 1965/66, 1966/68, 1969/70, 1973/74, 1976/77, 1978/79, 1980/81, 1983/84, 1985/86, 1988/89, 2000/01, 2001/02, 2003/04, 2005/06, 2011/12, 2012/13, 2013/14, 2014/15, 2015/16, 2024/25, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: 1983/84 (240 de 247).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 156 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1064 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 2046 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2408 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2322 | 48% | 48% | 48% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2328 | 54% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2073 | 100% | 36% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2477 | 100% | 92% | 87% | 39% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1440 | 100% | 100% | 80% | 83% | 0% | 0% | 0% | 8% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1949/50: 13 clubes
- 1951/52 a 1953/54: 12 clubes
- 1954/55: 14 clubes
- 1955/56: 12 clubes
- 1956/57: 10 clubes
- 1957/58 a 1962/63: 12 clubes
- 1963/64: 15 clubes
- 1964/65 a 1974/75: 16 clubes
- 1975/76: 18 clubes
- 1976/77: 16 clubes
- 1977/78: 14 clubes
- 1978/79 a 1986/87: 16 clubes
- 1987/88 a 1988/89: 14 clubes
- 1989/90 a 1992/93: 12 clubes
- 1993/94: 14 clubes
- 1994/95 a 1998/99: 16 clubes
- 1999/00: 14 clubes
- 2000/01 a 2008/09: 12 clubes
- 2009/10 a 2011/12: 16 clubes
- 2012/13 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1949/50 a 1981/82: 2
- 1982/83 a 2025/26: 3

**Nome oficial:**

- 1949/50: Israeli League
- 1951/52 a 1954/55: Liga Alef
- 1955/56 a 1998/99: Liga Leumit
- 1999/00 a 2025/26: Ligat ha'Al

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1985/86: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1987/88: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1988/89: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1989/90: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1990/91: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1991/92: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2009/10: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2010/11: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 71 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 44 temporadas
- pontos, número de vitórias, saldo de gols: 2 temporadas
- pontos, confronto direto, saldo de gols: 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1949/50: punições: Hapoel Petah Tikva -1 pontos; Beitar Tel Aviv -1 pontos
- 1978/79: punições: Hapoel Rishon LeZion -2 pontos
- 1988/89: punições: Maccabi Haifa -2 pontos; Hapoel Petah Tikva -2 pontos; Hapoel Jerusalem -1 pontos; Maccabi Tel Aviv -2 pontos; Hapoel Tzafririm Holon -2 pontos; Hapoel Tel Aviv -4 pontos
- 1997/98: punições: Hapoel Ironi Ashkelon -2 pontos
- 1999/00: punições: Maccabi Tel Aviv -4 pontos
- 2000/01: punições: Beitar Jerusalem -1 pontos
- 2002/03: punições: Hapoel Kfar Saba -3 pontos
- 2003/04: punições: Maccabi Ahi Nazareth -3 pontos
- 2006/07: punições: Maccabi Tel Aviv -2 pontos; Hapoel Petah Tikva -3 pontos
- 2008/09: punições: Beitar Jerusalem -3 pontos
- 2009/10: punições: Hapoel Tel Aviv -35 pontos; Maccabi Haifa -38 pontos; Maccabi Tel Aviv -26 pontos; Bnei Yehuda Tel Aviv -22 pontos; Beitar Jerusalem -23 pontos; F.C. Ashdod -21 pontos; Bnei Sakhnin -20 pontos; Maccabi Petah Tikva -17 pontos; Hapoel Be'er Sheva -20 pontos; Maccabi Netanya -18 pontos
- 2010/11: punições: Hapoel Ramat Gan Givatayim -4 pontos; Maccabi Haifa -35 pontos; Hapoel Tel Aviv -32 pontos; Maccabi Tel Aviv -25 pontos; Bnei Yehuda Tel Aviv -24 pontos; Hapoel Ironi Kiryat Shmona -24 pontos; Maccabi Netanya -22 pontos; Maccabi Petah Tikva -21 pontos; Hapoel Acre -20 pontos; Hapoel Be'er Sheva -19 pontos; Hapoel Haifa -22 pontos
- 2011/12: punições: Hapoel Tel Aviv -3 pontos; Bnei Sakhnin -2 pontos; Beitar Jerusalem -2 pontos; Hapoel Petah Tikva -9 pontos; Maccabi Petah Tikva -3 pontos
- 2014/15: punições: Maccabi Tel Aviv -2 pontos; Hapoel Tel Aviv -2 pontos; Beitar Jerusalem -1 pontos
- 2015/16: punições: Beitar Jerusalem -2 pontos
- 2016/17: punições: Hapoel Tel Aviv -9 pontos
- 2017/18: punições: Hapoel Acre -2 pontos
- 2022/23: punições: Maccabi Haifa -3 pontos; Hapoel Be'er Sheva -3 pontos; Beitar Jerusalem -3 pontos; Hapoel Tel Aviv -1 pontos
- 2023/24: punições: Maccabi Haifa -2 pontos; Bnei Sakhnin -1 pontos; Hapoel Tel Aviv -1 pontos; Beitar Jerusalem -5 pontos
- 2024/25: punições: Hapoel Be'er Sheva -2 pontos; Maccabi Haifa -1 pontos; Bnei Sakhnin -1 pontos; Beitar Jerusalem -1 pontos
- 2025/26: punições: Hapoel Tel Aviv -2 pontos; Ironi Tiberias -8 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Maccabi Tel Aviv: 21
- Maccabi Haifa: 16
- Hapoel Tel Aviv: 7
- Hapoel Petah Tikva: 6
- Hapoel Be'er Sheva: 6
- Beitar Jerusalem: 6
- Maccabi Netanya: 5
- Hakoah Amidar Ramat Gan: 2
- Hapoel Ramat Gan Givatayim: 1
- Hapoel Kfar Saba: 1
- Bnei Yehuda Tel Aviv: 1
- Hapoel Haifa: 1
- Hapoel Ironi Kiryat Shmona: 1

**Rebaixamentos:** 146 no total; quem mais caiu: Hapoel Kfar Saba (11), Maccabi Petah Tikva (8), Hapoel Ramat Gan Givatayim (7), Beitar Tel Aviv (7), Bnei Yehuda Tel Aviv (6).

**Punições em pontos:**

- 1949/50: Hapoel Petah Tikva -1
- 1949/50: Beitar Tel Aviv -1
- 1978/79: Hapoel Rishon LeZion -2
- 1988/89: Maccabi Haifa -2
- 1988/89: Hapoel Petah Tikva -2
- 1988/89: Hapoel Jerusalem -1
- 1988/89: Maccabi Tel Aviv -2
- 1988/89: Hapoel Tzafririm Holon -2
- 1988/89: Hapoel Tel Aviv -4
- 1997/98: Hapoel Ironi Ashkelon -2
- 1999/00: Maccabi Tel Aviv -4
- 2000/01: Beitar Jerusalem -1
- 2002/03: Hapoel Kfar Saba -3
- 2003/04: Maccabi Ahi Nazareth -3
- 2006/07: Maccabi Tel Aviv -2
- 2006/07: Hapoel Petah Tikva -3
- 2008/09: Beitar Jerusalem -3
- 2009/10: Hapoel Tel Aviv -35
- 2009/10: Maccabi Haifa -38
- 2009/10: Maccabi Tel Aviv -26
- 2009/10: Bnei Yehuda Tel Aviv -22
- 2009/10: Beitar Jerusalem -23
- 2009/10: F.C. Ashdod -21
- 2009/10: Bnei Sakhnin -20
- 2009/10: Maccabi Petah Tikva -17
- 2009/10: Hapoel Be'er Sheva -20
- 2009/10: Maccabi Netanya -18
- 2010/11: Hapoel Ramat Gan Givatayim -4
- 2010/11: Maccabi Haifa -35
- 2010/11: Hapoel Tel Aviv -32
- 2010/11: Maccabi Tel Aviv -25
- 2010/11: Bnei Yehuda Tel Aviv -24
- 2010/11: Hapoel Ironi Kiryat Shmona -24
- 2010/11: Maccabi Netanya -22
- 2010/11: Maccabi Petah Tikva -21
- 2010/11: Hapoel Acre -20
- 2010/11: Hapoel Be'er Sheva -19
- 2010/11: Hapoel Haifa -22
- 2011/12: Hapoel Tel Aviv -3
- 2011/12: Bnei Sakhnin -2
- 2011/12: Beitar Jerusalem -2
- 2011/12: Hapoel Petah Tikva -9
- 2011/12: Maccabi Petah Tikva -3
- 2014/15: Maccabi Tel Aviv -2
- 2014/15: Hapoel Tel Aviv -2
- 2014/15: Beitar Jerusalem -1
- 2015/16: Beitar Jerusalem -2
- 2016/17: Hapoel Tel Aviv -9
- 2017/18: Hapoel Acre -2
- 2022/23: Maccabi Haifa -3
- 2022/23: Hapoel Be'er Sheva -3
- 2022/23: Beitar Jerusalem -3
- 2022/23: Hapoel Tel Aviv -1
- 2023/24: Maccabi Haifa -2
- 2023/24: Bnei Sakhnin -1
- 2023/24: Hapoel Tel Aviv -1
- 2023/24: Beitar Jerusalem -5
- 2024/25: Hapoel Be'er Sheva -2
- 2024/25: Maccabi Haifa -1
- 2024/25: Bnei Sakhnin -1
- 2024/25: Beitar Jerusalem -1
- 2025/26: Hapoel Tel Aviv -2
- 2025/26: Ironi Tiberias -8

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/isr-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1998/99 · Maccabi Ironi Ashdod:** fundiu-se com o Hapoel Ashdod no F.C. Ashdod, que ficou com a vaga dele em 1999/2000 (Wikipédia, 1999/2000)

## 8. O que não deu para coletar

- **Datas de 1949/50 a 1984/85:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz e as tabelas.
- **Autores dos gols e cartões:** só em 2020/21 (a ESPN não tem os lances nos outros anos).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1949/50 a 1984/85 (o ogol não tem os jogos; a base é a matriz da Wikipédia) e sem autores dos gols e cartões fora de 2020/21 (a ESPN só tem os lances nesse ano).
- Temporadas da matriz (1961/62 a 1980/81) com diferenças pequenas entre os jogos e as tabelas: ficam os números publicados na classificação. 2011/12 e 2013/14: um ou dois jogos que nem o ogol nem a matriz dão como as tabelas.
- 1949/50: o jogo Hapoel Petah Tikva 2-3 Beitar Tel Aviv foi anulado (nota da Wikipédia), mas está na matriz.
- Fora do escopo (decisão do Guilherme, 16/12/2026): a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico), as barragens com a 2ª divisão e 2026/27.
- Sem hora em 2.445 jogos (1990/91 a 1994/95, 1999/00 a 2005/06 e alguns outros): o ogol dá a meia-noite do dia vista de Brasília (19:00 a 22:00), a hora que ele põe quando não tem a hora; na hora local cairia de madrugada, e o jogo fica sem hora.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 1985/86 (os jogos "0000-00-00" ficam sem data) e a matriz da Wikipédia antes. As trocas de placar e mando pela matriz só ficam quando melhoram a conferência da temporada inteira (2000/01: a matriz troca o Maccabi Netanya e o Maccabi Petah Tikva; o ogol fecha sozinho).
- 2024/25: o ogol repete o jogo da 17ª rodada na 4ª; a 4ª (Beitar 3-2 Maccabi Haifa, 22/10/2024) pela RSSSF.
- Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos: Hakoah Amidar Ramat Gan, Hapoel Ramat Gan Givatayim, F.C. Ashdod (desde 1999) separado do Maccabi Ironi Ashdod (fundiu-se nele).
- Pontos 2-1-0 até 1981/82, 3-1-0 desde 1982/83; artilheiros pela RSSSF (isratops.html).
- Hora na ordem da PE-57 (25/12/2026): duas fontes que concordam valem contra uma; sem isso, vale a ESPN, depois o ogol. A ESPN e o ogol divergem em 29 jogos de 2016/17 a 2024/25 (14 com 1 hora de diferença, vários no domingo da troca de horário, com o ogol 1 hora depois). Fica a hora da ESPN, com a lista nas ocorrências da temporada.
- Parecer de 26/12/2026. Item 4: 3 W.O. de 1954/55 com "awd" e o placar de campo. Item 2: em 1955/56, o Beitar Tel Aviv fica com os números publicados (10-0-12, 20 pontos; Wikipédia e RSSSF). Em 2000/01 a tabela se divide depois da 33ª rodada (EXCECOES_ORDEM). Pendente com o Guilherme: 1985/86, cujo "Grupo do título" é a tabela depois da 29ª rodada.

## 10. Arquivos

- Código: `coleta/isr-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_isr.py`.
- Fontes baixadas: `data/coleta/isr-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-isr-1/`.
- Pacote: `data/coleta/isr-1/pacote/`; relatório: `docs/coleta/isr-1.md`.
- Refazer do zero: `python coleta/isr-1/baixar.py ...` (ver o docstring), `python coleta/isr-1/importar.py`, `python coleta/comum-europa/testar_carga.py isr-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


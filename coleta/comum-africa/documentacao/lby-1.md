# Campeonato Líbio (`lby-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/lby-1/pacote/`, do código `coleta/lby-1/` e do relatório `docs/coleta/lby-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 54, de 1963/64 a 2025/26; 7 sem jogos.
- **Jogos:** 5958 (5872 com placar); **gols:** 13185; **gols com autor:** 6 (0%); **cartões:** 0.
- **Clubes:** 72; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 53 edições; **tabelas publicadas guardadas para conferência:** 785 linhas.
- **No banco:** sim; **último commit do pacote:** 1eb8e3459.
- **Observação da competição:** Campeonato nacional da Líbia de 1963/64 a 2025/26, como a lista de campeões da RSSSF (Libyan Premier League): 51 campeões e 3 edições não terminadas (1978/79, 2010/11, 2018/19); os anos sem campeonato (1979-82, 2011-13, 2014/15, 2016/17, 2019/20) não são edição. Sem os campeonatos regionais de antes de 1963.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Líbia (lby-1): de 1963/64 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 15/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1963/64, como a lista da RSSSF (libchamp.html, "A national league championship exists since
1963"): 51 títulos e 3 edições não terminadas (1978/79, 2010/11 e 2018/19), 54 edições. Os anos sem campeonato
(1979-82, 2011-13, 2014/15, 2016/17 e 2019/20) não são edição. Ficam de fora os campeonatos regionais de antes de 1963
(Tripolitânia, Cirenaica, Fezzan), a copa, a supercopa e as divisões de baixo. 1978/79: a RSSSF dá "not finished" e a
Wikipédia en dá o Darnes campeão "after a vote by the LFF": fica sem campeão, com a nota (decisão do Guilherme, 16/12,
como a D-44).

Temporadas como a lista da RSSSF: duas metades, fora "1966/68" (uma edição de 1966 a 1968), 1987, 2000, 2016 e 2021 (ano
civil; a Wikipédia chama 2016 e 2021 de "2015–16" e "2020–21").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("First
  level", "League Division 1", "Premier League"; as páginas de 2009/10 em diante repetem o título no índice do topo);
  linha final None: a copa ou outra divisão (FIM_PADRAO).
- tabelas: anos em que a página só tem as tabelas.
- matriz: a tabela de confrontos (1992/93).
- ogol: o calendário do ogol (liga-libia), quando a RSSSF não tem os jogos (`ogol` = id da edição no ogol).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1985/86 e em 1992/93; "3-2-1 point system" em 1987 e
1991/92; 3-1-0 desde 1993/94 ("change to 3 points/win").
```

**Edições:** 54, de 1963/64 a 2025/26, como a lista de campeões da RSSSF (`libchamp.html`, "a national league championship exists since 1963"): 51 campeões e 3 edições não terminadas (1978/79, 2010/11, 2018/19). Duas metades, fora 1966/68 (uma edição de 1966 a 1968), 1987, 2000, 2016 e 2021. Pesquisa de 15/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada: jogos, tabelas, autores dos gols); ogol (liga-libia: data, rodada e placar para conferir; a base dos jogos onde a RSSSF não os tem); Wikipédia em inglês (lista de campeões, 2ª fonte).

**Clubes:** a transliteração da RSSSF recente, com a cidade quando o nome se repete ("Al-Ahli de Trípoli", "Al-Ahli de Benghazi", "Al-Ittihad de Trípoli"). Regras em `coleta/lby-1/clubes_lby.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 31.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 1968/69, 1992/93, 2002/03, 2003/04, 2025/26.
- **Edições sem tabela para conferir** (18): 1963/64, 1964/65, 1969/70, 1978/79, 1985/86, 1987/88, 1988/89, 1989/90, 1990/91, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000, 2000/01, 2010/11.
- **Edições com menos jogos que o esperado:** 1992/93 (333 de 343).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 6 | 152 | 100% | 0% | 86% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 9 | 591 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 8 | 531 | 95% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 553 | 39% | 0% | 1% | 1% | 37% | 0% | 0% | 0.0 |
| 2000s | 11 | 1904 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 5 | 660 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1567 | 100% | 0% | 80% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963/64 a 1964/65: 2 clubes
- 1965/66 a 1966/68: 3 clubes
- 1968/69: 12 clubes
- 1969/70: 2 clubes
- 1970/71 a 1973/74: 11 clubes
- 1974/75: 12 clubes
- 1975/76 a 1977/78: 3 clubes
- 1978/79: 0 clubes
- 1982/83 a 1984/85: 16 clubes
- 1985/86: 4 clubes
- 1987: 18 clubes
- 1987/88 a 1990/91: 1 clubes
- 1991/92: 21 clubes
- 1992/93: 19 clubes
- 1993/94: 21 clubes
- 1994/95 a 1995/96: 1 clubes
- 1996/97: 25 clubes
- 1997/98: 1 clubes
- 1998/99: 16 clubes
- 2000: 15 clubes
- 2000/01: 2 clubes
- 2001/02: 16 clubes
- 2002/03 a 2004/05: 14 clubes
- 2005/06: 18 clubes
- 2006/07: 14 clubes
- 2007/08 a 2008/09: 16 clubes
- 2009/10: 14 clubes
- 2010/11 a 2013/14: 16 clubes
- 2016: 21 clubes
- 2017/18: 28 clubes
- 2018/19 a 2021: 24 clubes
- 2021/22 a 2022/23: 20 clubes
- 2023/24: 21 clubes
- 2024/25: 35 clubes
- 2025/26: 36 clubes

**Pontos por vitória:**

- 1963/64 a 1985/86: 2
- 1987: 3
- 1987/88 a 1990/91: 2
- 1991/92: 3
- 1992/93: 2
- 1993/94 a 2025/26: 3

**Nome oficial:**

- 1963/64 a 2025/26: Libyan Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1963/64 a 1964/65: mata-mata
- 1965/66 a 1966/68: fase final + mata-mata
- 1968/69: pontos corridos
- 1969/70: mata-mata
- 1970/71 a 1971/72: pontos corridos
- 1972/73: pontos corridos + mata-mata
- 1973/74 a 1974/75: pontos corridos
- 1975/76 a 1977/78: fase final
- 1978/79: temporada não terminada
- 1982/83 a 1984/85: 2 grupos + mata-mata
- 1985/86: mata-mata
- 1987: pontos corridos
- 1987/88: jogos incompletos (só as rodadas 1 a 3, sem tabela)
- 1988/89 a 1990/91: sem jogos (só o campeão)
- 1991/92: pontos corridos
- 1992/93: pontos corridos + fase final
- 1993/94: jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos)
- 1994/95 a 1995/96: sem jogos (só o campeão)
- 1996/97: jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos)
- 1997/98: sem jogos (só o campeão)
- 1998/99: jogos incompletos (só a rodada 10 da 1ª fase; a classificação é a das tabelas)
- 2000: jogos incompletos (só parte das rodadas dos grupos; a classificação é a das tabelas)
- 2000/01: mata-mata
- 2001/02 a 2004/05: pontos corridos
- 2005/06: 2 grupos + grupos do título e do rebaixamento
- 2006/07 a 2009/10: pontos corridos
- 2010/11: temporada não terminada (jogos incompletos: 104 dos 119)
- 2013/14 a 2016: 2 grupos + fase final
- 2017/18: 4 grupos + grupos do título e do rebaixamento
- 2018/19: temporada não terminada
- 2021: 2 grupos + mata-mata
- 2021/22: 2 grupos + fase final + mata-mata
- 2022/23 a 2023/24: 2 grupos + fase final
- 2024/25: 4 grupos + grupos do título e do rebaixamento + pontos corridos
- 2025/26: 4 grupos + fase final + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1965/66: Fase final (liga); Final (mata_mata, jogo_unico)
- 1966/68: Fase final (liga); Final (mata_mata, jogo_unico)
- 1972/73: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1982/83: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1983/84: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1984/85: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1985/86: Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1992/93: Primeira fase (liga); Fase final (liga)
- 2000: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2005/06: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 2013/14: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2016: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2017/18: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2021: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021/22: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, jogo_unico)
- 2022/23: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2023/24: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2024/25: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (grupos, 2 grupos); Hexagonal final (liga)
- 2025/26: Primeira fase (grupos, 4 grupos); Fase final (grupos, 2 grupos); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 41 edições
- lista de campeões da RSSSF: 7 edições
- calculada com os jogos que a página traz: 5 edições

**Observações das edições:**

- 1970/71: Al-Charara, Al-Swihli e Al-Shabab Al-Arabe desistiram ("Withdrew" na tabela final, sem jogos): ficam fora da classificação
- 1978/79: não terminado, sem campeão; a RSSSF dá "not finished" (sem página do ano); a Wikipédia en dá o Darnes campeão "after a vote by the LFF": aqui vale a RSSSF, sem campeão (decisão do Guilherme, 16/12/2026)
- 1987: pontos 3-2-1 (vitória, empate, derrota)
- 1988/89: a RSSSF só traz o campeão
- 1989/90: a RSSSF só traz o campeão
- 1990/91: a RSSSF só traz o campeão
- 1991/92: pontos 3-2-1 (vitória, empate, derrota)
- 1994/95: a RSSSF só traz o campeão
- 1995/96: a RSSSF só traz o campeão
- 1997/98: a RSSSF só traz o campeão
- 2003/04: o play-off de 21/05 (Al-Charara, 12º, 1-1 Al-Shat, da 2ª divisão, 2-4 nos pênaltis) fica fora: o Al-Charara caiu e o Al-Shat subiu ("Promoted: Al-Uruba, Al-Mustaqbal and Al-Shat")
- 2007/08: a repescagem de julho/agosto (Al-Tahaddi, 13º, com três clubes da 2ª divisão) fica fora: o Al-Tahaddi caiu e o Al-Wifaq de Sabratha subiu
- 2009/10: a repescagem de junho (Al-Olympique, 11º, 1-0 e 2-1 contra o Al-Wahda de Trípoli, da 2ª divisão) fica fora: o Al-Olympique ficou; depois todos os rebaixados foram perdoados e a liga passou a 16 clubes, com o Al-Wahda ("later all relegated teams were reprieved and the top level extended to 16 clubs"; "later Wahda were also promoted")
- 2010/11: abandonado (guerra civil), sem campeão; a classificação é a tabela no abandono da RSSSF; os jogos são do Soccerway (decisão D-88), de 24/10/2010 a 04/02/2011
- 2017/18: fica fora o "2018 CAF Competitions Playoff" (16 e 25/11/2017: os líderes dos grupos na metade da 1ª fase, em mata-mata, pelas vagas nos torneios da CAF; Al-Tahaddi 2-1 Al-Ittihad de Trípoli na final)
- 2018/19: abandonado, sem campeão
- 2021/22: a repescagem de junho/julho (Al-Khums e Shabab Al-Jabal contra Al-Thahra e Al-Wefaq de Ajdabiya, da 2ª divisão) fica fora: "all clubs remain at former level"

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Ittihad de Trípoli: 18
- Al-Ahli de Trípoli: 14
- Al-Ahli de Benghazi: 4
- Al-Tahaddi: 3
- Al-Madina de Trípoli: 3
- Al-Nasr de Benghazi: 3
- Al-Mahalla: 2
- Al-Dhahra: 1
- Al-Shat: 1
- Al-Olympique: 1
- Al-Swihli: 1
- Sem campeão: 1978/79, 2010/11, 2018/19

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1963/64 | Al-Ahli de Trípoli | Al-Ahli de Benghazi |
| 1964/65 | Al-Ittihad de Trípoli | Al-Hilal de Benghazi |
| 1965/66 | Al-Ittihad de Trípoli | Darnes |
| 1966/68 | Al-Tahaddi | Al-Ittihad de Trípoli |
| 1968/69 | Al-Ittihad de Trípoli | Al-Ahli de Benghazi |
| 1969/70 | Al-Ahli de Benghazi | Al-Ahli de Trípoli |
| 1970/71 | Al-Ahli de Trípoli | Al-Ahli de Benghazi |
| 1971/72 | Al-Ahli de Benghazi | Al-Ahli de Trípoli |
| 1972/73 | Al-Ahli de Trípoli | Al-Ahli de Benghazi |
| 1973/74 | Al-Ahli de Trípoli | Al-Afriqi |
| 1974/75 | Al-Ahli de Benghazi | Al-Ahli de Trípoli |
| 1975/76 | Al-Madina de Trípoli | Al-Ahli de Benghazi |
| 1976/77 | Al-Tahaddi | Al-Ittihad de Trípoli |
| 1977/78 | Al-Ahli de Trípoli | Al-Nasr de Benghazi |
| 1978/79 | — | — |
| 1982/83 | Al-Madina de Trípoli | Al-Ahli de Trípoli |
| 1983/84 | Al-Ahli de Trípoli | Al-Nasr de Benghazi |
| 1984/85 | Al-Dhahra | Al-Ahli de Benghazi |
| 1985/86 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 1987 | Al-Nasr de Benghazi | Al-Madina de Trípoli |
| 1987/88 | Al-Ittihad de Trípoli | — |
| 1988/89 | Al-Ittihad de Trípoli | — |
| 1989/90 | Al-Ittihad de Trípoli | — |
| 1990/91 | Al-Ittihad de Trípoli | — |
| 1991/92 | Al-Ahli de Benghazi | Al-Ahli de Trípoli |
| 1992/93 | Al-Ahli de Trípoli | Al-Ittihad de Trípoli |
| 1993/94 | Al-Ahli de Trípoli | Al-Ittihad de Trípoli |
| 1994/95 | Al-Ahli de Trípoli | — |
| 1995/96 | Al-Shat | — |
| 1996/97 | Al-Tahaddi | Al-Mahalla |
| 1997/98 | Al-Mahalla | — |
| 1998/99 | Al-Mahalla | Al-Shat |
| 2000 | Al-Ahli de Trípoli | Al-Hilal de Benghazi |
| 2000/01 | Al-Madina de Trípoli | Al-Tahaddi |
| 2001/02 | Al-Ittihad de Trípoli | Al-Nasr de Benghazi |
| 2002/03 | Al-Ittihad de Trípoli | Al-Nasr de Benghazi |
| 2003/04 | Al-Olympique | Al-Ittihad de Trípoli |
| 2004/05 | Al-Ittihad de Trípoli | Al-Uruba |
| 2005/06 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 2006/07 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 2007/08 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 2008/09 | Al-Ittihad de Trípoli | Al-Ahli de Benghazi |
| 2009/10 | Al-Ittihad de Trípoli | Al-Ahli de Benghazi |
| 2010/11 | — | — |
| 2013/14 | Al-Ahli de Trípoli | Al-Ittihad de Trípoli |
| 2016 | Al-Ahli de Trípoli | Al-Swihli |
| 2017/18 | Al-Nasr de Benghazi | Al-Ahli de Benghazi |
| 2018/19 | — | — |
| 2021 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 2021/22 | Al-Ittihad de Trípoli | Al-Ahli de Trípoli |
| 2022/23 | Al-Ahli de Trípoli | Al-Ahli de Benghazi |
| 2023/24 | Al-Nasr de Benghazi | Al-Ahli de Benghazi |
| 2024/25 | Al-Ahli de Trípoli | Al-Hilal de Benghazi |
| 2025/26 | Al-Swihli | Al-Nasr de Benghazi |

**Rebaixados marcados na classificação:** 79 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Dhahra (4), Al-Charara (4), Al-Soukour (4), Al-Wahda de Trípoli (4), Al-Murooj (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1998/99: Al-Soukour -1
- 2003/04: Al-Ahli de Trípoli -1
- 2003/04: Al-Swihli -1
- 2005/06: Al-Ittihad de Trípoli +1
- 2005/06: Al-Ahli de Trípoli +3
- 2005/06: Al-Olympique +3
- 2005/06: Rafik de Sorman +3
- 2005/06: Al-Charara +1
- 2005/06: Al-Uruba +3
- 2005/06: Al-Majd de Trípoli +1
- 2006/07: Al-Nasr de Benghazi -1
- 2006/07: Rafik de Sorman -2
- 2007/08: Al-Akhdar -3
- 2007/08: Al-Nasr de Benghazi -1
- 2007/08: Al-Soukour -1
- 2008/09: Al-Jazeera -4
- 2009/10: Al-Ahli de Benghazi -1
- 2021: Al-Swihli -2
- 2022/23: Darnes -3
- 2022/23: Al-Khums -3
- 2022/23: Al-Madina de Trípoli -3
- 2022/23: Al-Ittihad de Misrata -3
- 2022/23: Al-Mahalla -3
- 2022/23: Shabab Al-Jabal -3
- 2023/24: Al-Ittihad de Trípoli -3
- 2024/25: Al-Nasr de Benghazi +3
- 2024/25: Al-Madina de Trípoli +2
- 2024/25: Al-Ittihad de Misrata +1
- 2024/25: Al-Sadaqa +1
- 2024/25: Al-Olympique +2
- 2024/25: Al-Tahaddi +1
- 2024/25: Al-Watan -1
- 2024/25: Al-Ansar Al-Bayda -1
- 2024/25: Al-Wefaq de Ajdabiya -2
- 2024/25: Al-Nahda de Sabha +3
- 2025/26: Al-Qadisiyah de Bani Walid -1
- 2025/26: Al-Ittihad de Gharyan -3
- 2025/26: Abe Al-Ashhar -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lby-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **lib92 · 195:** «Al-Nasr Al-  at Khums» → «Al-Nasr  at Al-Khums»: a coluna do local ("Al-Khums") vem partida e o "Al-" ficou junto do nome do visitante
- **lib92 · 207:** «Al-Nasr Derna» → «Al-Nasr  at Derna»: a coluna do local ("Derna") vem colada ao nome do visitante, com um espaço só

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 9)

- **1987 · lib87:202:** [descartado] a liga foi em turno único (17 jogos): o Al-Shabab 0-0 Al-Nasr de 26/06 já está na rodada 4 (adiado para 26/06) e a página o repete na rodada 14
- **1983/84 · lib84:141:** [gm = 0, gv = 1, nota = placar da tabela de confrontos da página (a lista de jogos troca os placares de Al-Nasr x Al-Dhahra e Al-Nasr x Darnes)] a lista de jogos dá 3-1; a tabela de confrontos da página dá 0-1 (com ela o grupo A fecha com a tabela)
- **1983/84 · lib84:149:** [gm = 3, gv = 1, nota = placar da tabela de confrontos da página (a lista de jogos troca os placares de Al-Nasr x Al-Dhahra e Al-Nasr x Darnes)] a lista de jogos dá 0-1; a tabela de confrontos da página dá 3-1 (com ela o grupo A fecha com a tabela)
- **2000 · lib00:209:** [data = None, rodada = None] a "Championship Final" não tem data na página (herdava a data e a rodada do "Round 9 [May 12]")
- **2022/23 · lib2023:531:** [nota = awarded 0-2, Ittihad dns; in Radès] a nota da página vem em duas colunas ("[awarded 0-2, Ittihad dns]  [in Radès]")
- **2022/23 · lib2023:532:** [nota = awarded 0-2, Ahly B dns; in Monastir] a nota da página vem em duas colunas ("[awarded 0-2, Ahly B dns]   [in Monastir]")
- **2024/25 · lib2025:939:** [nota = Arena Civica, Milano; abandoned at 2-0 just before half-time; result apparently stood] a nota da página continua na linha de baixo, depois do local do outro jogo
- **2024/25 · lib2025:940:** [nota = Stadio Città di Meda, Meda] o fim da nota da linha de cima ("result apparently stood]") estava junto do local
- **2025/26 · ogol:12214308:** [inverte = True, gm = 0, gv = 1, nota = placar e mando do Soccerway (jogo jBefTNoD); o ogol dá Al-Ahli de Trípoli 0-1 Al-Madina] o ogol dá Al-Ahli 0-1 Al-Madina; o Soccerway dá Al-Madina 0-1 Al-Ahli, que fecha os dois clubes com a tabela da fase final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **1968/69:** Darnes e Al-Wahda não fecham com a tabela: a da Wikipédia en fecha com os jogos para o Al-Wahda (erro de digitação da tabela da RSSSF) e dá um terceiro número para o Darnes; o Al-Wahda 4-1 Darnes de 10/01 explicaria a diferença com 4-3, mas só a tabela indica isso: o placar fica o da página. A página também põe o Al-Ahli de Trípoli em dois jogos em 18/10 (rodada 3)
- **1983/84:** dois placares do Al-Nasr de Benghazi vêm da tabela de confrontos do grupo A, na própria página (l.167-175): Al-Nasr 0-1 Al-Dhahra (20/04) e Al-Nasr 3-1 Darnes (19/06); a lista de jogos troca os dois placares, e com os da tabela de confrontos os 8 clubes do grupo fecham com a tabela final (os outros 54 jogos do grupo batem com ela)
- **1992/93:** os jogos vêm da tabela de confrontos da página ("Cross-Table", sem datas; 10 células em branco), que não fecha com a tabela final em 19 dos 19 clubes (gols e um ou dois resultados por clube): a própria página avisa "2 more losses than wins; total goal difference +3" na tabela. Sem outra fonte dos jogos, fica a tabela de confrontos; a classificação é a tabela final, e o desempate do título (Al-Ahli 2-0 Al-Ittihad, 02/08/1993) vem da página
- **2002/03:** Al-Tersana e Al-Dhahra não fecham com a tabela por um gol sofrido (30 x 31 e 70 x 69); sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os placares ficam os da página
- **2003/04:** Al-Akhdar não fecha com a tabela por um gol (26-28 x 25-27); sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os placares ficam os da página. Quatro jogos de setembro e o da volta têm o mesmo mandante na página (mando não conferível)
- **2005/06:** o grupo de acesso e rebaixamento ("Promotion/Relegation") juntou os 4º a 8º de cada grupo da 1ª fase com dois clubes da 2ª divisão (Al-Soukour e Al-Harati): os jogos ficam na fase (decidem o rebaixamento), mas os dois clubes ficam fora da classificação final (plano de coleta 2.2; o Al-Soukour subiu, o Al-Harati não). A classificação: a Super Division (1º a 6º), os que ficaram pelo grupo de acesso e rebaixamento (7º a 11º, pelos pontos do grupo), os cinco que caíram nele (12º a 16º) e os 9ºs da 1ª fase (17º e 18º), como a D-02
- **2010/11:** os 104 jogos vêm do Soccerway (decisão D-88): todas as rodadas de 3 a 15 (a 14ª com 7 jogos) e um jogo da 1ª; faltam 15 dos 119 jogos da tabela no abandono da RSSSF, que fica a classificação (sem campeão). A soma dos 104 jogos cabe na tabela em todos os 16 clubes (nenhum número passa do da tabela; faltam 1 ou 2 jogos por clube). Na revisão de 16/12, a tabela de confrontos da Wikipédia fr bateu com o Soccerway em 102 dos 104 jogos
- **2025/26:** os jogos vêm do ogol (a página da RSSSF só traz as tabelas e a final); o ogol não dá placar a 5 jogos ("ANU" em 4 jogos do Al-Soukour, "DA" em Al-Ittihad de Gharyan x Al-Ittihad de Trípoli), que vêm do Soccerway (LBY1-008: com eles os 7 clubes fecham com a tabela); o Al-Ahli de Trípoli x Al-Madina de 14/05 fica com o placar e o mando do Soccerway (Al-Madina 0-1 Al-Ahli, o que fecha a tabela da fase final). O grupo de cada jogo da 1ª fase vem das tabelas da RSSSF (as fases "1" e "2" do ogol misturavam os grupos 1 e 2, LBY1-009). O ogol ainda difere da tabela em alguns placares (os prováveis estão abaixo); sem terceira fonte, ficam os do ogol

### Identidade dos clubes

Regras em `coleta/lby-1/clubes_lby.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes líbios: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (transliteração da RSSSF recente), com a cidade quando o nome se repete em outro
  país ou na própria Líbia ("Al-Ahli de Trípoli", "Al-Ahli de Benghazi", "Al-Ittihad de Trípoli", "Al-Ittihad de
  Misrata", "Al-Hilal de Benghazi", "Al-Nasr de Benghazi", "Al-Wahda de Trípoli");
- as páginas abreviam e mudam a grafia ("Ahly B", "Ahly T", "Al-Ahli Bengh.", "Socour", "Suqoor", "Sokour", "Sweahly",
  "Swehly", "Shawehly", "Tersana", "Tirsana", "Murooj", "Moroug", "Mourouje", "Afriki", "Afriqi", "Africy", "Agdar",
  "Akdhar", "Olomby", "Olympic"): cada grafia na regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a): Al-Shurta = Ittihad Al-Shurta = Polic = Al-Amen Al-Aam (o clube
  da polícia de Trípoli; 2008/09, D-87 a); Al-Tahra (2001/02) = Al-Dhahra (D-87 b); Al-Bashaer (1982/83) = Al-Bashayer de
  Misrata (D-87 c); o Al-Wiffak de Benghazi (1998/99) fica separado do Al-Wifaq de Sabratha (D-87 d); Al-Ittihad Al-Askari = Ittihad Askari = Al-Ittihad Military; That Al-Remal = Al-Remal; Al-Shabab Al-Arabe =
  Al-Shabab (1974/75 a 1987); VPG Rafik = Rafik de Sorman;
- "Al-Ahli" sozinho (1998/99 a 2006/07) é o de Trípoli ou o de Benghazi conforme a edição: vai no Edicao.nomes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** os campeonatos regionais de antes de 1963 (Tripolitânia, Cirenaica, Fezzan), os anos sem campeonato (1979-82, 2011-13, 2014/15, 2016/17, 2019/20), 2026/27 (em andamento), a copa, a supercopa, as divisões de baixo e a liga da base aérea de Wheelus (1967/68).
- **Edições sem jogos** (7): 1978/79, 1988/89, 1989/90, 1990/91, 1994/95, 1995/96, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Edições sem jogos: 1988/89 a 1990/91, 1994/95, 1995/96 e 1997/98 (só o campeão da lista da RSSSF); 1987/88 só com as 3 primeiras rodadas (a classificação fica só com o campeão); 1993/94 e 1996/97 só com o jogo do título (a classificação é a das tabelas dos grupos); 1998/99 só com a rodada 10 e 2000 só com parte das rodadas (as tabelas dão a classificação). Fonte que resolveria: o arquivo da federação líbia (LFF) ou jornais de Trípoli e Benghazi.
- 1992/93: os jogos vêm da tabela de confrontos da página (sem datas, 10 células em branco), que não fecha com a tabela final em nenhum clube; sem outra fonte, fica a tabela de confrontos.
- 2025/26: os jogos vêm do ogol (a RSSSF só tem as tabelas); 5 jogos sem placar no ogol ("ANU", "DA") e alguns placares diferentes da tabela da RSSSF.
- Divergências pequenas sem terceira fonte de jogos (a tabela da Wikipédia en confirma a da RSSSF): 1968/69 (Darnes), 1983/84 (Al-Dhahra e Darnes), 2002/03 (Al-Tersana e Al-Dhahra, um gol), 2003/04 (Al-Akhdar, um gol). Mando repetido na página em alguns pares (2000, 2003/04, 2008/09, 2017/18, 2021/22): não muda a tabela.
- 2005/06: dois clubes da 2ª divisão (Al-Soukour e Al-Harati) jogaram o grupo de acesso e rebaixamento: os jogos ficam na fase e os dois ficam fora da classificação (LBY1-004). 2007/08: a repescagem com clubes da 2ª divisão ficou fora. 1978/79: sem campeão (RSSSF); a Wikipédia dá o Darnes por votação da LFF (decisão do Guilherme, 16/12).
- Autores dos gols quase só nos jogos do título (as páginas não trazem); cartões, nenhum; artilheiros só em 2003/04 e 2008/09 (duas fontes, D-75). O ogol só tem jogos de 2009/10 e de 2020/21 em diante (conferência e, em 2025/26, a base).
- Identidade a conferir: "Al-Ahli" sozinho é o de Trípoli ou o de Benghazi pela tabela do ano (1998/99: Benghazi; 2001/02 a 2004/05: Trípoli); Al-Shurta = Ittihad Al-Shurta = Polic; Al-Ittihad Al-Askari = Military Union (ogol); Al-Bashaer (1982/83) e Al-Bashayer (2023/24) ficaram separados; Al-Wiffak de Benghazi (1998/99) e Al-Wifaq de Sabratha separados; Al-Tahra (2001/02, "[Tarhurah?]") e Al-Thahra (2021/22) separados.
- Revisão de 24/12 (LBY1-001 a 020): feita. Ficam: os artilheiros de 2007/08 e 2009/10 só nas Wikipédias en e fr (mesma linhagem; a en de 2009/10 se contradiz); 2024/25: pela D-02, o Al-Bashayer (rebaixado no Relegation Playoff) fica acima do Khaleej Surt; 2025/26: Al-Madina, Al-Khums, Al-Qadisiyah, Al-Ta'awon, Darnes, Swihli e Ittihad ainda não fecham com a tabela (placares do ogol, sem 3ª fonte); 2009/10: o Al-Ahli de Trípoli (desclassificado) segue calculado e sem marca. Fonte nova: o Soccerway (2010/11, 104 jogos; 2025/26, 5).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/lby-1.md`):

- LBY1-001 (alta) B rebaixados (faltam) — 1970/71; 1998/99; 2000; 2001/02; 2003/04; 2005/06; 2006/07; 2017/18: RSSSF: lib71 l.26 "11 Al-Dhahra ... Relegated"; lib99 l.68-71 "Relegation Playoff ... 13.Al-Intilak Relegated, 14.Al-Wiffak Relegated, 15.Al-Nasr Relegated, 16.Al-Soukour Relegated" + "The relegation of Al-Nasr (Benghazi
- LBY1-002 (alta) B rebaixados (a mais) — 2001/02; 2004/05; 2009/10; 2024/25: RSSSF lib02 l.29 "apparently Al-Sawaed were relegated instead of Al-Swihli"; lib2010 l.402 "NB: later all relegated teams were reprieved and the top level extended to 16 clubs"; lib2025 l.39 "Al-Wefaq Ajdabiya apparently
- LBY1-003 (alta) B classificação (fase do rebaixamento) — 1998/99: RSSSF lib99 l.61-71: "Relegation Playoff" com a posição final de 9 a 16: 9.Al-Shawehly 14 8-4-2 14-6 28, 10.Al-Mourouj 27, 11.Al-Yarmouk 26, 12.Al-Wahda 21, 13.Al-Intilak 17 Relegated, 14.Al-Wiffak 17 Relegated, 15.Al-Na
- LBY1-004 (alta) B classificação (clubes da 2ª divisão) — 2005/06: RSSSF lib06 l.489-510: "Promotion/Relegation" em dois grupos de 6 (5 da 1ª + 1 da 2ª): A) Rafik 20, Al-Soukour 19, Al-Hilal 18 | Al-Wahda 18, Al-Mustaqbal 11, Al-Magd 2 Relegated; B) Al-Charara 19, Al-Shat 17, Al-Madina 
- LBY1-005 (media) C fases (playoff da CAF como final) — 2017/18: RSSSF lib2018 l.661-671: "2018 CAF Competitions Playoff / NB: between the 4 group leaders at the half-way stage, to determine participation in the 2018 CAF club competitions; in knock-out format" | SUGESTÃO: tirar os 3 j
- LBY1-006 (media) B classificação (promoção contra a 2ª divisão) — 2003/04; 2009/10; 2021/22: RSSSF lib04 l.333-336 ("Play Off [May 21]" e "Promoted: ... Al-Shat"); lib2010 l.405-413 ("Promotion/Relegation Playoff ... Olympique remain at 1st, Wahda at 2nd level"); lib2022 l.535-545 ("Promotion/Relegation Playoff"
- LBY1-007 (media) C placar (resolvido pela matriz da página) — 1983/84: RSSSF lib84 l.164-172, tabela de confrontos do grupo A (na mesma página): linha Al-Nasr: DHA "0-1", DAR "3-1"; com esses dois placares os 8 clubes fecham com a tabela final (l.152-161: Al-Dhahra 9-2-3 27-12, Darnes 1-2-1
- LBY1-008 (media) C jogos que faltam (2025/26) — 2025/26: Soccerway (feed da página de resultados 2025-2026): Al-Ittihad Gharyan 0-2 Al-Ittihad (26/04/2026), Al-Hilal 2-1 Al-Suqoor (24/04), Al-Suqoor 1-2 Al-Anwar (19/04), Al-Sadaqa 2-2 Al-Suqoor (14/04), Al-Suqoor 1-1 Military 
- LBY1-009 (media) C grupos (2025/26) — 2025/26: RSSSF lib2026 l.22-55: grupo 1 com 10 clubes (Ahli Tripoli, Swihli, Madina, ... 18 jogos cada) e grupo 2 com 9 (Ittihad Tripoli, Olympique, Ittihad Misrata, ... 16 jogos cada) | SUGESTÃO: grupo de cada jogo pela tabela d
- LBY1-010 (media) C grupos (2013/14) — 2013/14: RSSSF lib2014 l.17-41: "Group A" (Al-Ahli Tripoli, Madina, Hilal, Swihli, Nasr, Akhdar, Khaleej Surt, Tirsana) e "Group B" (Ittihad, Ahli Benghazi, Wahda, Darnes, Najma, Olympique, Tahaddi, Shat), 8 clubes cada; as rodad
- LBY1-011 (media) B classificação (tabela não lida) — 1970/71: RSSSF lib71 l.13-29: "Final Table" no formato "  1 Al-Ahli Tripoli  20 11 7 2 32 16 29" (sem ponto e sem traço): 8 Al-Tahaddi 23-24, 9 Al-Africy 23-27, 11 Al-Dhahra Relegated, 12 Al-Charara / 13 Al-Swihli / 14 Al-Shabab 
- LBY1-012 (media) E clube (mesmo clube com outro nome) — 2008/09: RSSSF lib09 l.56-57: "Ittihad Al-Shurta (Police Unit) were renamed Ittihad Al-Amen Al-'Aam (Public Security Unit) before the season"; lib08 l.490 "Promoted: ... Ittihad Al-Shurta"; Wikipédia fr 2008-2009 (tabela e relégu
- LBY1-013 (media) E clube (identidade) — 2001/02: RSSSF lib02 l.21 "11.Al-Tahra ... [Tarhurah?]" e lib03 l.24 "13.Al-Dhahra ... Relegated [Tarhurah?]" (a mesma nota); lib02 "Promoted: Al-Wahda and Al-Soukour" (14 = 16 - 4 rebaixados + 2: o 11º de 2001/02 continua em 200
- LBY1-014 (baixa) E clube (identidade) — 1982/83; 1998/99; 2021/22: Al-Bashaer: a Wikipédia ar dá "نادي البشائر مصراتة" com 3 temporadas (= 1982/83 + 2023/24 + 2024/25; a RSSSF de 1982/83 não diz a cidade). Wiffak: RSSSF lib99 l.38 "Al-Wiffak (Benghazi)"; a Wikipédia fr 1998-1999 liga a 
- LBY1-015 (baixa) C jogos (2010/11 sem jogos) — 2010/11: Soccerway 2010-2011: 104 jogos (24/10/2010 a 04/02/2011, até a rodada 15); Wikipédia fr 2010-2011: tabela de confrontos com 125 células, que batem com o Soccerway em 102 dos 104 jogos (revisao/LBY1/fr_2011.py); a fr põe 
- LBY1-016 (baixa) B ordem dos eliminados (D-02; como o CIV1-019) — 1983/84; 1984/85; 2000; 2017/18; 2021; 2021/22; 2022/23; 2024/25: D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; lista em revisao/LBY1/varredura.txt ("pontos fora de ordem") | SUGESTÃO: dentro da mesma fase, pontos, saldo e gol
- LBY1-017 (baixa) C data (título de mata-mata sem data) — 2000: RSSSF lib00 l.160 "Round 9 [May 12]" e l.204 "Championship Final" (sem data) | SUGESTÃO: sem data; o leitor deixa sem data "Final"/"Semifinals" sozinhos (RC5-083/TAN1-001) mas não "Championship Final"; fonte: https://www
- LBY1-018 (baixa) C observação (nota em duas colunas; RC5-122) — 2022/23; 2024/25: RSSSF lib2023 e lib2025 (nota em duas colunas: o local fica na coluna da direita) | SUGESTÃO: "awarded 0-2, Ahly B dns; in Monastir" etc. (o local na cidade/estádio do jogo); é o mesmo defeito do RC5-122 (leitor comum); 
- LBY1-019 (baixa) D artilheiros (duas fontes) — 2003/04; 2007/08; 2008/09; 2009/10: Wikipédia en (artigos de temporada que a coleta guardou, top_goalscorer) e Wikipédia fr (infobox "meilleur buteur") dão o mesmo: 2003/04 Ahmed Sa'ad 14; 2007/08 Abdelhameed al-Zaidani 21; 2008/09 Samir Al-Wahaj 19; 2009/
- LBY1-020 (baixa) C placar/mando (fontes divergentes, sem 3ª) — 2018/19; 2021; 2021/22; 2022/23; 2003/04: Soccerway https://int.soccerway.com/libya/premier-league-2021-2022/results/ (e 2020-2021, 2022-2023, 2018-2019); revisao/LBY1/sw_x_pacote.txt; https://fr.wikipedia.org/wiki/Championnat_de_Libye_de_football_2003-2004 | SU

## 10. Arquivos e comandos

Código em `coleta/lby-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão da Líbia no ogol para data/coleta/lby-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Líbia para data/coleta/lby-1/rsssf/: a lista de campeões |
| `baixar_soccerway.py` | Jogos do Soccerway (página de resultados da Premier League líbia) para data/coleta/lby-1/soccerway/<rótulo>.json. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Libyan Premier League") e o de cada temporada |
| `clubes_lby.py` | Identidade dos clubes líbios: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Líbia (lby-1): de 1963/64 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Líbia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Líbia e grava o pacote em data/coleta/lby-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/lby-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/lby-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/lby-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-lby-1/`.
- Pacote: `data/coleta/lby-1/pacote/`; relatório: `docs/coleta/lby-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/lby-1/baixar_ogol.py
python coleta/lby-1/baixar_rsssf.py
python coleta/lby-1/baixar_soccerway.py
python coleta/lby-1/baixar_wikipedia.py
python coleta/lby-1/importar.py
python coleta/lby-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py lby-1 <scratchpad>
python coleta/comum-africa/documentar.py
```


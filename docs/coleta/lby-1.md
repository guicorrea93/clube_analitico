# Campeonato Líbio (1ª divisão) — coleta de dados

Gerado por `python coleta/lby-1/importar.py`. Pacote em `data/coleta/lby-1/pacote/`.

**Edições:** 54, de 1963/64 a 2025/26, como a lista de campeões da RSSSF (`libchamp.html`, "a national league championship exists since 1963"): 51 campeões e 3 edições não terminadas (1978/79, 2010/11, 2018/19). Duas metades, fora 1966/68 (uma edição de 1966 a 1968), 1987, 2000, 2016 e 2021. Pesquisa de 15/12/2026, aprovada pelo Guilherme em 16/12.

**Fora do pacote:** os campeonatos regionais de antes de 1963 (Tripolitânia, Cirenaica, Fezzan), os anos sem campeonato (1979-82, 2011-13, 2014/15, 2016/17, 2019/20), 2026/27 (em andamento), a copa, a supercopa, as divisões de baixo e a liga da base aérea de Wheelus (1967/68).

**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada: jogos, tabelas, autores dos gols); ogol (liga-libia: data, rodada e placar para conferir; a base dos jogos onde a RSSSF não os tem); Wikipédia em inglês (lista de campeões, 2ª fonte).

**Clubes:** a transliteração da RSSSF recente, com a cidade quando o nome se repete ("Al-Ahli de Trípoli", "Al-Ahli de Benghazi", "Al-Ittihad de Trípoli"). Regras em `coleta/lby-1/clubes_lby.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1963/64 | 2 | 2 (2) | 2 | 0 | 0 / 0 | Al-Ahli de Trípoli | mata-mata |
| 1964/65 | 2 | 2 (2) | 3 | 0 | 0 / 0 | Al-Ittihad de Trípoli | mata-mata |
| 1965/66 | 3 | 7 (7) | 28 | 0 | 1 / 0 | Al-Ittihad de Trípoli | fase final + mata-mata |
| 1966/68 | 3 | 7 (7) | 25 | 0 | 1 / 0 | Al-Tahaddi | fase final + mata-mata |
| 1968/69 | 12 | 132 (132) | 450 | 0 | 0 / 1 | Al-Ittihad de Trípoli | pontos corridos |
| 1969/70 | 2 | 2 (2) | 6 | 0 | 0 / 0 | Al-Ahli de Benghazi | mata-mata |
| 1970/71 | 11 | 110 (110) | 258 | 0 | 1 / 0 | Al-Ahli de Trípoli | pontos corridos |
| 1971/72 | 11 | 110 (110) | 249 | 0 | 1 / 0 | Al-Ahli de Benghazi | pontos corridos |
| 1972/73 | 11 | 111 (111) | 230 | 0 | 1 / 0 | Al-Ahli de Trípoli | pontos corridos + mata-mata |
| 1973/74 | 11 | 110 (110) | 230 | 0 | 1 / 0 | Al-Ahli de Trípoli | pontos corridos |
| 1974/75 | 12 | 132 (132) | 308 | 0 | 1 / 0 | Al-Ahli de Benghazi | pontos corridos |
| 1975/76 | 3 | 6 (6) | 16 | 0 | 1 / 0 | Al-Madina de Trípoli | fase final |
| 1976/77 | 3 | 6 (6) | 7 | 0 | 1 / 0 | Al-Tahaddi | fase final |
| 1977/78 | 3 | 6 (6) | 12 | 0 | 1 / 0 | Al-Ahli de Trípoli | fase final |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1982/83 | 16 | 117 (117) | 268 | 0 | 2 / 0 | Al-Madina de Trípoli | 2 grupos + mata-mata |
| 1983/84 | 16 | 113 (113) | 240 | 0 | 2 / 0 | Al-Ahli de Trípoli | 2 grupos + mata-mata |
| 1984/85 | 16 | 117 (117) | 227 | 0 | 2 / 0 | Al-Dhahra | 2 grupos + mata-mata |
| 1985/86 | 4 | 5 (5) | 17 | 0 | 0 / 0 | Al-Ittihad de Trípoli | mata-mata |
| 1987 | 18 | 153 (153) | 314 | 0 | 1 / 0 | Al-Nasr de Benghazi | pontos corridos |
| 1987/88 | 1 | 26 (26) | 43 | 0 | 0 / 0 | Al-Ittihad de Trípoli | jogos incompletos (só as rodadas 1 a 3, sem tabela) |
| 1988/89 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Ittihad de Trípoli | sem jogos (só o campeão) |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Ittihad de Trípoli | sem jogos (só o campeão) |
| 1990/91 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Ittihad de Trípoli | sem jogos (só o campeão) |
| 1991/92 | 21 | 210 (210) | 366 | 0 | 1 / 0 | Al-Ahli de Benghazi | pontos corridos |
| 1992/93 | 19 | 333 (343) | 561 | 2 | 0 / 1 | Al-Ahli de Trípoli | pontos corridos + fase final |
| 1993/94 | 21 | 1 (1) | 1 | 1 | 0 / 0 | Al-Ahli de Trípoli | jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Ahli de Trípoli | sem jogos (só o campeão) |
| 1995/96 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Shat | sem jogos (só o campeão) |
| 1996/97 | 25 | 1 (1) | 2 | 0 | 0 / 0 | Al-Tahaddi | jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos) |
| 1997/98 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Mahalla | sem jogos (só o campeão) |
| 1998/99 | 16 | 8 (8) | 16 | 0 | 0 / 0 | Al-Mahalla | jogos incompletos (só a rodada 10 da 1ª fase; a classificação é a das tabelas) |
| 2000 | 15 | 50 (50) | 95 | 0 | 0 / 0 | Al-Ahli de Trípoli | jogos incompletos (só parte das rodadas dos grupos; a classificação é a das tabelas) |
| 2000/01 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Al-Madina de Trípoli | mata-mata |
| 2001/02 | 16 | 240 (240) | 631 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2002/03 | 14 | 182 (182) | 465 | 0 | 0 / 1 | Al-Ittihad de Trípoli | pontos corridos |
| 2003/04 | 14 | 182 (182) | 364 | 0 | 0 / 1 | Al-Olympique | pontos corridos |
| 2004/05 | 14 | 182 (182) | 307 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2005/06 | 18 | 234 (234) | 510 | 0 | 5 / 0 | Al-Ittihad de Trípoli | 2 grupos + grupos do título e do rebaixamento |
| 2006/07 | 14 | 168 (168) | 332 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2007/08 | 16 | 241 (241) | 618 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2008/09 | 16 | 242 (242) | 576 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2009/10 | 14 | 182 (182) | 440 | 0 | 1 / 0 | Al-Ittihad de Trípoli | pontos corridos |
| 2010/11 | 16 | 104 (104) | 236 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos: 104 dos 119) |
| 2013/14 | 16 | 127 (127) | 294 | 0 | 3 / 0 | Al-Ahli de Trípoli | 2 grupos + fase final |
| 2016 | 21 | 112 (112) | 265 | 0 | 3 / 0 | Al-Ahli de Trípoli | 2 grupos + fase final |
| 2017/18 | 28 | 193 (193) | 452 | 0 | 6 / 0 | Al-Nasr de Benghazi | 4 grupos + grupos do título e do rebaixamento |
| 2018/19 | 24 | 124 (124) | 211 | 0 | 2 / 0 | — | temporada não terminada |
| 2021 | 24 | 268 (268) | 559 | 0 | 2 / 0 | Al-Ittihad de Trípoli | 2 grupos + mata-mata |
| 2021/22 | 20 | 196 (196) | 419 | 3 | 3 / 0 | Al-Ittihad de Trípoli | 2 grupos + fase final + mata-mata |
| 2022/23 | 20 | 195 (195) | 384 | 0 | 3 / 0 | Al-Ahli de Trípoli | 2 grupos + fase final |
| 2023/24 | 21 | 216 (216) | 476 | 0 | 3 / 0 | Al-Nasr de Benghazi | 2 grupos + fase final |
| 2024/25 | 35 | 371 (371) | 917 | 0 | 9 / 0 | Al-Ahli de Trípoli | 4 grupos + grupos do título e do rebaixamento + pontos corridos |
| 2025/26 | 36 | 321 (321) | 753 | 0 | 3 / 3 | Al-Swihli | 4 grupos + fase final + mata-mata |

## Conferência e correções, edição a edição

### 1963/64

- sem ocorrências

### 1964/65

- sem ocorrências

### 1965/66

- sem ocorrências

### 1966/68

- sem ocorrências

### 1968/69

- Darnes e Al-Wahda não fecham com a tabela: a da Wikipédia en fecha com os jogos para o Al-Wahda (erro de digitação da tabela da RSSSF) e dá um terceiro número para o Darnes; o Al-Wahda 4-1 Darnes de 10/01 explicaria a diferença com 4-3, mas só a tabela indica isso: o placar fica o da página. A página também põe o Al-Ahli de Trípoli em dois jogos em 18/10 (rodada 3)
- tabela publicada x jogos — lib69:18: Darnes tabela [22, 8, 4, 10, 40, 37] jogos [22, 7, 4, 11, 38, 37] — a Wikipédia traz [22, 8, 4, 10, 38, 37]
- tabela publicada x jogos — lib69:18: Al-Wahda de Trípoli tabela [22, 6, 3, 13, 36, 45] jogos [22, 6, 3, 13, 36, 43] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- decidido fora de campo — Darnes Al-Wahda de Trípoli (1969-05-23): 2-0 penalty for no show

### 1969/70

- sem ocorrências

### 1970/71

- Al-Charara, Al-Swihli e Al-Shabab Al-Arabe desistiram ("Withdrew" na tabela final, sem jogos): ficam fora da classificação
- decidido fora de campo — Al-Ittihad de Trípoli Al-Tahaddi (1971-06-25): awarded 0-2; penalty for no show

### 1971/72

- decidido fora de campo — Al-Madina de Trípoli Al-Afriqi (1972-05-05): awarded 2-0; Al-Africy dns

### 1972/73

- decidido fora de campo — Al-Afriqi Al-Ahli de Trípoli (1973-05-12): awarded 0-2; Al-Africy dns

### 1973/74

- sem ocorrências

### 1974/75

- sem ocorrências

### 1975/76

- sem ocorrências

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- não terminado, sem campeão
- a RSSSF dá "not finished" (sem página do ano); a Wikipédia en dá o Darnes campeão "after a vote by the LFF": aqui vale a RSSSF, sem campeão (decisão do Guilherme, 16/12/2026)

### 1982/83

- não jogado — Al-Bashayer Al-Shabab Al-Arabe (1983-07-15)
- decidido fora de campo — Al-Swihli Al-Kudos (1983-05-21): awarded 2-0; Al-Kudos dns

### 1983/84

- dois placares do Al-Nasr de Benghazi vêm da tabela de confrontos do grupo A, na própria página (l.167-175): Al-Nasr 0-1 Al-Dhahra (20/04) e Al-Nasr 3-1 Darnes (19/06); a lista de jogos troca os dois placares, e com os da tabela de confrontos os 8 clubes do grupo fecham com a tabela final (os outros 54 jogos do grupo batem com ela)
- corrigido — Al-Nasr de Benghazi x Al-Dhahra (1984-04-20): a lista de jogos dá 3-1; a tabela de confrontos da página dá 0-1 (com ela o grupo A fecha com a tabela)
- corrigido — Al-Nasr de Benghazi x Darnes (1984-06-19): a lista de jogos dá 0-1; a tabela de confrontos da página dá 3-1 (com ela o grupo A fecha com a tabela)
- decidido fora de campo — Al-Ittihad de Trípoli Al-Kudos (1984-06-07): awarded 2-0; Al-Kudos dns
- decidido fora de campo — Al-Ahli de Benghazi Al-Charara (1984-05-24): awarded 2-0; Al-Charara dns
- decidido fora de campo — Al-Afriqi Al-Wahda de Trípoli (1984-06-06): awarded 2-0; Al-Wahda dns
- decidido fora de campo — Al-Ahli de Trípoli Al-Charara (1984-06-26): awarded 2-0; Al-Charara dns

### 1984/85

- decidido fora de campo — Al-Remal Al-Mahalla (1985-05-23): awarded 0-2; Al-Remal dns
- decidido fora de campo — Al-Nasr de Benghazi Al-Kudos (1985-06-23): awarded 2-0; Al-Kudos dns

### 1985/86

- sem ocorrências

### 1987

- corrigido — Al-Shabab Al-Arabe x Al-Nasr de Benghazi (1987-06-26): a liga foi em turno único (17 jogos): o Al-Shabab 0-0 Al-Nasr de 26/06 já está na rodada 4 (adiado para 26/06) e a página o repete na rodada 14

### 1987/88

- jogos incompletos (só as rodadas 1 a 3, sem tabela)

### 1988/89

- a RSSSF só traz o campeão

### 1989/90

- a RSSSF só traz o campeão

### 1990/91

- a RSSSF só traz o campeão

### 1991/92

- sem ocorrências

### 1992/93

- os jogos vêm da tabela de confrontos da página ("Cross-Table", sem datas; 10 células em branco), que não fecha com a tabela final em 19 dos 19 clubes (gols e um ou dois resultados por clube): a própria página avisa "2 more losses than wins; total goal difference +3" na tabela. Sem outra fonte dos jogos, fica a tabela de confrontos; a classificação é a tabela final, e o desempate do título (Al-Ahli 2-0 Al-Ittihad, 02/08/1993) vem da página
- tabela publicada x jogos — lib93:15: Al-Ahli de Trípoli tabela [36, 20, 13, 3, 39, 11] jogos [36, 21, 12, 3, 41, 9] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Ittihad de Trípoli tabela [36, 20, 13, 3, 35, 12] jogos [36, 20, 13, 3, 38, 13] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Ahli de Benghazi tabela [36, 17, 9, 10, 42, 29] jogos [36, 17, 9, 10, 44, 29] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Darnes tabela [36, 12, 15, 9, 27, 26] jogos [35, 12, 15, 8, 26, 23] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Nasr de Benghazi tabela [36, 14, 8, 14, 41, 41] jogos [34, 12, 9, 13, 39, 41] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Soukour tabela [36, 12, 12, 12, 25, 26] jogos [36, 12, 12, 12, 26, 29] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Swihli tabela [36, 13, 9, 14, 39, 33] jogos [35, 13, 8, 14, 37, 29] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Afriqi tabela [36, 10, 15, 11, 21, 25] jogos [36, 9, 15, 12, 18, 28] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Dhahra tabela [36, 7, 21, 8, 17, 19] jogos [36, 7, 21, 8, 19, 19] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Tersana tabela [36, 12, 10, 14, 38, 43] jogos [35, 11, 10, 14, 37, 42] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Ittihad Al-Askari tabela [36, 10, 13, 13, 36, 33] jogos [35, 10, 12, 13, 33, 31] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Wahda de Trípoli tabela [36, 9, 15, 12, 27, 29] jogos [32, 9, 13, 10, 26, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Madina de Trípoli tabela [36, 9, 15, 12, 26, 30] jogos [33, 8, 13, 12, 23, 29] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Mahalla tabela [36, 9, 14, 13, 29, 32] jogos [32, 9, 11, 12, 28, 32] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Majd de Trípoli tabela [36, 8, 16, 12, 23, 29] jogos [35, 8, 14, 13, 22, 30] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Murooj tabela [36, 9, 14, 13, 22, 33] jogos [34, 9, 13, 12, 29, 32] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Hilal de Benghazi tabela [36, 10, 12, 14, 27, 36] jogos [36, 10, 11, 15, 28, 38] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Rafik de Sorman tabela [36, 9, 13, 14, 22, 33] jogos [36, 9, 12, 15, 22, 38] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib93:15: Al-Akhdar tabela [36, 11, 7, 18, 23, 36] jogos [36, 11, 7, 18, 23, 40] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos

### 1993/94

- jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos)

### 1994/95

- a RSSSF só traz o campeão

### 1995/96

- a RSSSF só traz o campeão

### 1996/97

- jogos incompletos (só o jogo do título; a classificação é a das tabelas dos grupos)

### 1997/98

- a RSSSF só traz o campeão

### 1998/99

- jogos incompletos (só a rodada 10 da 1ª fase; a classificação é a das tabelas)

### 2000

- jogos incompletos (só parte das rodadas dos grupos; a classificação é a das tabelas)
- corrigido — Al-Ahli de Trípoli x Al-Hilal de Benghazi (s/d): a "Championship Final" não tem data na página (herdava a data e a rodada do "Round 9 [May 12]")
- W.O./pontos para o mandante — Al-Mahalla Al-Shat (s/d): bt
- W.O./pontos para o visitante — Al-Shat Al-Jadida (s/d): lt

### 2000/01

- sem ocorrências

### 2001/02

- sem ocorrências

### 2002/03

- Al-Tersana e Al-Dhahra não fecham com a tabela por um gol sofrido (30 x 31 e 70 x 69); sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os placares ficam os da página
- tabela publicada x jogos — lib03:14: Al-Tersana tabela [26, 7, 7, 12, 23, 30] jogos [26, 7, 7, 12, 23, 31] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — lib03:14: Al-Dhahra tabela [26, 4, 4, 18, 22, 70] jogos [26, 4, 4, 18, 22, 69] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — Al-Ittihad de Trípoli Al-Ahli de Trípoli (2003-05-09): awarded 2-0; 1-1 Al Ahli abd at half time
- decidido fora de campo — Rafik de Sorman Al-Soukour (2003-05-23): awarded 0-2, originally 4-0

### 2003/04

- Al-Akhdar não fecha com a tabela por um gol (26-28 x 25-27); sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os placares ficam os da página. Quatro jogos de setembro e o da volta têm o mesmo mandante na página (mando não conferível)
- o play-off de 21/05 (Al-Charara, 12º, 1-1 Al-Shat, da 2ª divisão, 2-4 nos pênaltis) fica fora: o Al-Charara caiu e o Al-Shat subiu ("Promoted: Al-Uruba, Al-Mustaqbal and Al-Shat")
- tabela publicada x jogos — lib04:15: Al-Akhdar tabela [26, 6, 11, 9, 26, 28] jogos [26, 6, 11, 9, 25, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos

### 2004/05

- anulado — Al-Nasr de Benghazi 4-0 Al-Tahaddi (2004-09-10): annulled
- anulado — Al-Ahli de Trípoli 3-1 Rafik de Sorman (2004-09-11): annulled
- anulado — Al-Ahli de Trípoli 3-0 Al-Tahaddi (2004-09-17): annulled
- anulado — Al-Nasr de Benghazi 2-1 Al-Wifaq de Sabratha (2004-09-18): annulled
- anulado — Al-Uruba 1-1 Al-Nasr de Benghazi (2004-09-24): annulled
- anulado — Al-Wifaq de Sabratha 1-2 Al-Ahli de Trípoli (2004-09-25): annulled
- anulado — Al-Nasr de Benghazi 0-1 Al-Ittihad de Trípoli (2004-10-01): annulled
- anulado — Al-Uruba 1-2 Al-Ahli de Trípoli (2004-10-01): annulled
- anulado — Al-Hilal de Benghazi 0-3 Al-Nasr de Benghazi (2004-10-12): annulled
- anulado — Al-Ahli de Trípoli 0-2 Al-Ittihad de Trípoli (2004-10-12): annulled
- anulado — Al-Ahli de Trípoli 1-0 Al-Hilal de Benghazi (2004-11-19): annulled
- anulado — Al-Nasr de Benghazi 0-1 Al-Akhdar (2004-11-20): annulled
- anulado — Al-Mustaqbal 3-2 Al-Nasr de Benghazi (2004-11-26): annulled
- anulado — Al-Akhdar 0-1 Al-Ahli de Trípoli (2004-11-26): annulled
- anulado — Al-Shat 1-1 Al-Nasr de Benghazi (2004-12-10): annulled
- anulado — Al-Ahli de Trípoli 2-1 Al-Mustaqbal (2004-12-10): annulled
- anulado — Al-Nasr de Benghazi 1-2 Al-Ahli de Trípoli (2004-12-17): annulled
- anulado — Al-Madina de Trípoli 0-0 Al-Nasr de Benghazi (2005-01-01): annulled
- anulado — Al-Ahli de Trípoli 2-1 Al-Shat (2005-01-01): annulled
- anulado — Al-Ahli de Trípoli 2-0 Al-Madina de Trípoli (2005-01-07): annulled
- anulado — Al-Swihli 1-2 Al-Nasr de Benghazi (2005-01-07): annulled
- anulado — Al-Swihli 1-3 Al-Ahli de Trípoli (2005-01-15): annulled
- anulado — Al-Nasr de Benghazi 2-1 Al-Olympique (2005-01-15): annulled
- anulado — Rafik de Sorman 1-2 Al-Nasr de Benghazi (2005-01-28): annulled
- anulado — Al-Olympique 1-0 Al-Ahli de Trípoli (2005-02-01): annulled
- anulado — Al-Tahaddi 1-0 Al-Nasr de Benghazi (2005-02-18): annulled
- anulado — Rafik de Sorman 2-2 Al-Ahli de Trípoli (2005-02-18): annulled
- anulado — Al-Wifaq de Sabratha 0-0 Al-Nasr de Benghazi (2005-02-24): annulled
- anulado — Al-Tahaddi 1-4 Al-Ahli de Trípoli (2005-02-25): annulled
- anulado — Al-Nasr de Benghazi 5-0 Al-Uruba (2005-03-03): annulled
- anulado — Al-Ahli de Trípoli 3-2 Al-Wifaq de Sabratha (2005-03-03): annulled
- anulado — Al-Ahli de Trípoli 2-0 Al-Uruba (2005-03-10): annulled
- anulado — Al-Ittihad de Trípoli 2-0 Al-Nasr de Benghazi (2005-03-11): annulled
- não jogado — Al-Nasr de Benghazi Al-Hilal de Benghazi (2005-04-21): annulled
- anulado — Al-Ittihad de Trípoli 1-1 Al-Ahli de Trípoli (2005-04-30): annulled
- não jogado — Al-Akhdar Al-Nasr de Benghazi (2005-04-29): annulled
- anulado — Al-Hilal de Benghazi 2-1 Al-Ahli de Trípoli (2005-05-05): annulled
- não jogado — Al-Nasr de Benghazi Al-Mustaqbal (2005-05-08): annulled
- não jogado — Al-Ahli de Trípoli Al-Akhdar (2005-05-10): annulled
- não jogado — Al-Nasr de Benghazi Al-Shat (2005-05-13): annulled
- não jogado — Al-Mustaqbal Al-Ahli de Trípoli (2005-06-24): annulled
- não jogado — Al-Ahli de Trípoli Al-Nasr de Benghazi (2005-06-24): annulled
- não jogado — Al-Nasr de Benghazi Al-Madina de Trípoli (2005-07-01): annulled
- não jogado — Al-Shat Al-Ahli de Trípoli (s/d): annulled
- não jogado — Al-Madina de Trípoli Al-Ahli de Trípoli (2005-07-05): annulled
- não jogado — Al-Nasr de Benghazi Al-Swihli (2005-07-05): annulled
- não jogado — Al-Ahli de Trípoli Al-Swihli (2005-07-08): annulled
- não jogado — Al-Olympique Al-Nasr de Benghazi (2005-07-08): annulled
- não jogado — Al-Nasr de Benghazi Rafik de Sorman (2005-07-12): annulled
- não jogado — Al-Ahli de Trípoli Al-Olympique (2005-07-12): annulled

### 2005/06

- o grupo de acesso e rebaixamento ("Promotion/Relegation") juntou os 4º a 8º de cada grupo da 1ª fase com dois clubes da 2ª divisão (Al-Soukour e Al-Harati): os jogos ficam na fase (decidem o rebaixamento), mas os dois clubes ficam fora da classificação final (plano de coleta 2.2; o Al-Soukour subiu, o Al-Harati não). A classificação: a Super Division (1º a 6º), os que ficaram pelo grupo de acesso e rebaixamento (7º a 11º, pelos pontos do grupo), os cinco que caíram nele (12º a 16º) e os 9ºs da 1ª fase (17º e 18º), como a D-02
- Al-Soukour fora da classificação final: clube da 2ª divisão no "Promotion/Relegation" (plano de coleta 2.2)
- Al-Harati fora da classificação final: clube da 2ª divisão no "Promotion/Relegation" (plano de coleta 2.2)
- decidido fora de campo — Al-Shat Al-Wifaq de Sabratha (2005-09-24): awarded 0-2; originally 1-0
- decidido fora de campo — Al-Akhdar Al-Ittihad de Trípoli (2006-04-18): awarded 0-2; 1 point deducted; 0-1, suspended at 75'

### 2006/07

- anulado — Al-Madina de Trípoli 1-0 Al-Charara (2006-09-16): annulled
- anulado — Al-Charara 1-1 Rafik de Sorman (2006-09-21): annulled
- anulado — Al-Hilal de Benghazi 1-0 Al-Charara (2006-11-02): annulled
- anulado — Al-Charara 1-1 Al-Ahli de Benghazi (2006-11-07): annulled
- anulado — Al-Ittihad de Trípoli 1-1 Al-Charara (2006-11-14): annulled
- anulado — Al-Charara 0-1 Al-Akhdar (2006-11-25): annulled
- anulado — Al-Shat 1-0 Al-Charara (2006-12-07): annulled
- anulado — Al-Charara 1-1 Al-Tahaddi (2006-12-12): annulled
- anulado — Al-Olympique 2-1 Al-Charara (2006-12-16): annulled
- anulado — Al-Charara 2-0 Al-Soukour (2006-12-21): annulled
- anulado — Al-Nasr de Benghazi 3-2 Al-Charara (2006-12-27): annulled
- anulado — Al-Charara 0-2 Al-Ahli de Trípoli (2007-01-06): annulled

### 2007/08

- a repescagem de julho/agosto (Al-Tahaddi, 13º, com três clubes da 2ª divisão) fica fora: o Al-Tahaddi caiu e o Al-Wifaq de Sabratha subiu
- decidido fora de campo — Al-Shat Al-Nasr de Benghazi (2007-12-14): awarded 2-0, Al-Nasr dns; Al-Nasr 1 point deducted
- não jogado — Al-Akhdar Al-Ittihad de Trípoli (2008-03-15): annulled; originally 2-1

### 2008/09

- abandonado/suspenso, sem valer — Al-Ahli de Trípoli Al-Akhdar (2008-11-03): abandoned at 3-2 in 90+4'
- abandonado/suspenso, sem valer — Al-Jazeera Al-Ahli de Trípoli (2008-11-11): abandoned at 1-1
- decidido fora de campo — Al-Akhdar Al-Ahli de Benghazi (2008-12-20): awarded 2-0; originally 0-0, Al-Ahli Benghazi fielded ineligible player
- decidido fora de campo — Al-Jazeera Al-Ittihad de Trípoli (2009-01-16): awarded 0-2; abandoned at 0-1 in 90+4'; home fans attacked referee; Jazeera 3 points deducted
- decidido fora de campo — Al-Swihli Al-Jazeera (2009-01-20): awarded 2-0; Jazeera dns; Jazeera 1 point deducted
- decidido fora de campo — Al-Shat Al-Akhdar (2009-04-17): awarded 2-0; originally 1-3, Akhdar fielded ineligible player

### 2009/10

- a repescagem de junho (Al-Olympique, 11º, 1-0 e 2-1 contra o Al-Wahda de Trípoli, da 2ª divisão) fica fora: o Al-Olympique ficou; depois todos os rebaixados foram perdoados e a liga passou a 16 clubes, com o Al-Wahda ("later all relegated teams were reprieved and the top level extended to 16 clubs"; "later Wahda were also promoted")
- ogol: 181 jogos casados (edição 12333 do ogol, 182 jogos)
- placar diferente no ogol — Al-Najma x Al-Ahli de Trípoli (2010-02-03): RSSSF 0-1, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Al-Akhdar x Al-Hilal de Benghazi (2010-05-26): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- decidido fora de campo — Al-Ahli de Benghazi Al-Ittihad de Trípoli (2009-10-23): awarded 0-2; abandoned at 1-2; Al-Ahli Benghazi 1 point deducted
- anulado — Al-Ahli de Trípoli 3-2 Al-Akhdar (2010-01-29): annulled
- anulado — Al-Najma 0-1 Al-Ahli de Trípoli (2010-02-03): annulled
- anulado — Al-Ahli de Trípoli 2-1 Al-Olympique (2010-02-18): annulled
- anulado — Al-Swihli 1-2 Al-Ahli de Trípoli (2010-03-25): annulled
- decidido fora de campo — Al-Madina de Trípoli Al-Swihli (2010-03-29): awarded 2-0; originally 1-1, Swihli used suspended player
- anulado — Al-Tersana 1-2 Al-Ahli de Trípoli (2010-03-29): annulled
- anulado — Al-Ahli de Trípoli 2-1 Al-Ahli de Benghazi (2010-04-08): annulled
- anulado — Al-Ahli de Trípoli 1-2 Al-Ittihad de Trípoli (2010-04-12): annulled
- não jogado — Al-Hilal de Benghazi Al-Ahli de Trípoli (2010-04-28): award of 2-0 annulled; Ahli Tripoli dns
- não jogado — Al-Ahli de Trípoli Al-Nasr de Benghazi (2010-05-05): award of 0-2 annulled; Ahli Tripoli dns
- não jogado — Al-Shat Al-Ahli de Trípoli (2010-05-18)
- decidido fora de campo — Al-Hilal de Benghazi Al-Tahaddi (2010-05-21): awarded 2-0, originally 1-3
- não jogado — Al-Ahli de Trípoli Al-Madina de Trípoli (2010-05-22)
- não jogado — Al-Tahaddi Al-Ahli de Trípoli (2010-05-27)
- não jogado — Al-Ahli de Trípoli Khaleej Surt (2010-06-01)

### 2010/11

- os 104 jogos vêm do Soccerway (decisão D-88): todas as rodadas de 3 a 15 (a 14ª com 7 jogos) e um jogo da 1ª; faltam 15 dos 119 jogos da tabela no abandono da RSSSF, que fica a classificação (sem campeão). A soma dos 104 jogos cabe na tabela em todos os 16 clubes (nenhum número passa do da tabela; faltam 1 ou 2 jogos por clube). Na revisão de 16/12, a tabela de confrontos da Wikipédia fr bateu com o Soccerway em 102 dos 104 jogos
- abandonado (guerra civil), sem campeão
- jogos incompletos: 104 dos 119
- a classificação é a tabela no abandono da RSSSF; os jogos são do Soccerway (decisão D-88), de 24/10/2010 a 04/02/2011
- Soccerway (2010-2011): 104 jogos (data/coleta/lby-1/soccerway/2010-2011.json)

### 2013/14

- decidido fora de campo — Al-Ittihad de Trípoli Al-Ahli de Benghazi (2014-06-27): awarded 2-0, Ahli Benghazi dns

### 2016

- decidido fora de campo — Al-Ahli de Trípoli 3-0 Al-Ahli de Benghazi (2016-11-16): abandoned at 3-0; result stood or match awarded 3-0

### 2017/18

- fica fora o "2018 CAF Competitions Playoff" (16 e 25/11/2017: os líderes dos grupos na metade da 1ª fase, em mata-mata, pelas vagas nos torneios da CAF; Al-Tahaddi 2-1 Al-Ittihad de Trípoli na final)
- decidido fora de campo — Al-Ahli de Benghazi Al-Ta'awon (2018-03-31): awarded 2-0
- decidido fora de campo — Al-Andalus Al-Nasr de Benghazi (2017-09-15): awarded 0-2, originally 0-0
- não jogado — Al-Ahli de Benghazi Al-Ittihad de Trípoli (2018-05-27): local security personnel and Saiqa Force fighters attacked the away team prior to the match
- decidido fora de campo — Al-Nasr de Benghazi Al-Ittihad de Trípoli (2018-06-13): awarded 2-0, Ittihad dns

### 2018/19

- abandonado, sem campeão
- decidido fora de campo — Al-Ittihad de Trípoli Al-Shat (2018-11-21): awarded 2-0, Shat forfeited
- decidido fora de campo — Al-Swihli Al-Madina de Trípoli (2019-03-10): awarded 0-2

### 2021

- ogol: 72 jogos casados (edição 154230 do ogol, 72 jogos)
- abandonado/suspenso, sem valer — Shabab Al-Jabal Al-Sadaqa (2021-02-09): abandoned at 0-0
- decidido fora de campo — Al-Anwar Al-Nasr de Benghazi (2021-03-10): awarded 0-2; abandoned at 1-2
- decidido fora de campo — Al-Ta'awon Al-Akhdar (2021-06-08): awarded 0-2; originally 2-2
- decidido fora de campo — Al-Olympique Al-Swihli (2021-03-03): awarded 2-0; originally 1-0, Swihli 2 points deducted

### 2021/22

- a repescagem de junho/julho (Al-Khums e Shabab Al-Jabal contra Al-Thahra e Al-Wefaq de Ajdabiya, da 2ª divisão) fica fora: "all clubs remain at former level"
- ogol: 196 jogos casados (edição 167845 do ogol, 196 jogos)
- decidido fora de campo — Al-Hilal de Benghazi Shabab Al-Jabal (2022-05-14): awarded 0-2; originally 1-0

### 2022/23

- ogol: 190 jogos casados (edição 186142 do ogol, 195 jogos)
- corrigido — Al-Ittihad de Trípoli x Al-Ahli de Trípoli (2023-07-13): a nota da página vem em duas colunas ("[awarded 0-2, Ittihad dns]  [in Radès]")
- corrigido — Al-Ahli de Benghazi x Abu Salim (2023-07-13): a nota da página vem em duas colunas ("[awarded 0-2, Ahly B dns]   [in Monastir]")
- placar diferente no ogol — Al-Hilal de Benghazi x Al-Ahli de Benghazi (2023-02-26): RSSSF 0-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Al-Swihli x Al-Olympique (2023-05-19): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Al-Ahli de Trípoli x Al-Nasr de Benghazi (2023-06-25): RSSSF 3-1, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Al-Ahli de Benghazi x Al-Hilal de Benghazi (2023-07-09): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Al-Tahaddi Shabab Al-Jabal (2023-02-11): awarded 2-0, Shabab Al-Jabal dns
- decidido fora de campo — Al-Hilal de Benghazi Darnes (2023-02-11): awarded 2-0, Darnes dns
- decidido fora de campo — Abu Salim Al-Ittihad de Misrata (2023-02-11): awarded 2-0, Ittihad Misrata dns
- decidido fora de campo — Al-Khums Al-Swihli (2023-02-11): awarded 0-2, Khums dns
- não jogado — Al-Mahalla Al-Madina de Trípoli (2023-02-12): neither showed; match declared void
- decidido fora de campo — Al-Ittihad de Trípoli Al-Olympique (2023-02-13): awarded 0-2, Ittihad Tripoli dns
- decidido fora de campo — Al-Ittihad de Trípoli Al-Ahli de Trípoli (2023-07-13): awarded 0-2, Ittihad dns; in Radès
- decidido fora de campo — Al-Ahli de Benghazi Abu Salim (2023-07-13): awarded 0-2, Ahly B dns; in Monastir

### 2023/24

- ogol: 187 jogos casados (edição 186143 do ogol, 195 jogos)
- placar diferente no ogol — Abu Salim x Al-Khums (2023-12-30): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Hilal de Benghazi x Al-Akhdar (2024-06-28): RSSSF 2-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Al-Nasr de Benghazi x Al-Swihli (2024-07-06): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Al-Madina de Trípoli x Al-Ahli de Trípoli (2024-07-06): RSSSF 1-2, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Al-Nasr de Benghazi x Al-Ahli de Trípoli (2024-07-14): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- decidido fora de campo — Al-Murooj Al-Akhdar (2024-02-29): awarded 2-0, originally 0-2
- não jogado — Al-Hilal de Benghazi Al-Akhdar (2024-05-27): Akhdar refused to play following attacks on their team and their fans; initially awarded 2-0; then to be replayed on Jun 15 in Marj; then awarded 2-0 shortly before rematch ordered for Jun 28 in Ajdabiya

### 2024/25

- ogol: 371 jogos casados (edição 193564 do ogol, 371 jogos)
- corrigido — Al-Ahli de Trípoli x Al-Ahli de Benghazi (2025-07-25): a nota da página continua na linha de baixo, depois do local do outro jogo
- corrigido — Al-Ittihad de Trípoli x Al-Akhdar (2025-07-25): o fim da nota da linha de cima ("result apparently stood]") estava junto do local
- placar diferente no ogol — Al-Hilal de Benghazi x Al-Ahli de Benghazi (2025-01-06): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Ittihad de Misrata x Abe Al-Ashhar (2025-01-17): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Watan x Al-Dhahra (2025-01-22): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Khaleej Surt Al-Ansar Al-Bayda (2024-12-18): awarded 2-0; originally 1-1
- decidido fora de campo — Al-Wefaq de Ajdabiya Al-Akhdar (2024-12-24): awarded 0-2; originally 1-2
- decidido fora de campo — Al-Soukour Al-Borouq (2025-02-20): awarded 0-2; originally 1-0
- decidido fora de campo — Branes Al-Mahdia (2024-12-19): awarded 2-0, originally 1-2
- decidido fora de campo — Al-Bashayer Al-Nahda de Sabha (2025-02-04): awarded 2-0, Nahda forfeited
- decidido fora de campo — Al-Khums Asarya (2025-02-27): awarded 2-0, originally 1-3
- decidido fora de campo — Al-Watan Al-Ahli de Trípoli (2025-03-14): awarded 0-2, originally 0-0
- abandonado/suspenso, sem valer — Al-Ahli de Trípoli Al-Ittihad de Trípoli (2025-06-18): abandoned at 0-1; match apparently declared void

### 2025/26

- os jogos vêm do ogol (a página da RSSSF só traz as tabelas e a final); o ogol não dá placar a 5 jogos ("ANU" em 4 jogos do Al-Soukour, "DA" em Al-Ittihad de Gharyan x Al-Ittihad de Trípoli), que vêm do Soccerway (LBY1-008: com eles os 7 clubes fecham com a tabela); o Al-Ahli de Trípoli x Al-Madina de 14/05 fica com o placar e o mando do Soccerway (Al-Madina 0-1 Al-Ahli, o que fecha a tabela da fase final). O grupo de cada jogo da 1ª fase vem das tabelas da RSSSF (as fases "1" e "2" do ogol misturavam os grupos 1 e 2, LBY1-009). O ogol ainda difere da tabela em alguns placares (os prováveis estão abaixo); sem terceira fonte, ficam os do ogol
- ogol: base dos jogos (316 jogos)
- Soccerway (2025-2026): 5 jogos (data/coleta/lby-1/soccerway/2025-2026.json)
- tabela publicada x jogos — lib2026:30: Al-Madina de Trípoli tabela [18, 8, 4, 6, 23, 22] jogos [18, 7, 4, 7, 21, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:30: Al-Khums tabela [18, 5, 5, 8, 19, 31] jogos [18, 5, 6, 7, 19, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:30: Al-Qadisiyah de Bani Walid tabela [18, 6, 2, 10, 11, 24] jogos [18, 6, 3, 9, 12, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:63: Al-Ta'awon tabela [16, 7, 5, 4, 19, 14] jogos [16, 8, 5, 3, 22, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:63: Darnes tabela [16, 5, 5, 6, 16, 16] jogos [16, 4, 5, 7, 15, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:99: Al-Swihli tabela [5, 4, 1, 0, 9, 1] jogos [5, 4, 1, 0, 8, 1] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — lib2026:99: Al-Ittihad de Trípoli tabela [5, 2, 2, 1, 5, 5] jogos [5, 2, 2, 1, 5, 4] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Al-Swihli 2-0 Al-Khums (2025-12-25, ogol:11969937); com 3-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Al-Ta'awon 3-1 Darnes (2026-02-26, ogol:12067458); com 0-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Al-Ittihad de Trípoli 0-1 Al-Swihli (2026-05-14, ogol:12214317); com 0-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- corrigido — Al-Madina de Trípoli x Al-Ahli de Trípoli (2026-05-14): o ogol dá Al-Ahli 0-1 Al-Madina; o Soccerway dá Al-Madina 0-1 Al-Ahli, que fecha os dois clubes com a tabela da fase final


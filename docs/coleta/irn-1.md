# Campeonato Iraniano (1ª divisão) — coleta de dados

Gerado por `python coleta/irn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/irn-1/pacote/`.

**Edições:** 44, de 1970/71 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): Local League (1970/71 e
1971/72), Takht Jamshid Cup (1973/74 a 1978/79), Qods League (1989/90), Azadegan League (1991/92 a 2000/01) e Iran Pro
League (Persian Gulf Pro League, 2001/02 em diante). 1978/79 (revolução) e 2025/26 (guerra de 2026) sem campeão, com a
tabela e os jogos até a parada. Sem campeonato nacional (sem edição): 1972/73, 1979/80 a 1988/89 e 1990/91. Campeão e
vice: a lista da Wikipédia em inglês ("List of Iranian football champions"), igual à da RSSSF (`iranchamp.html`) nas
44 temporadas. Títulos: Persepolis 16, Esteghlal 9 (com o Taj), Pas Tehran 5, Sepahan 5, Saipa 3, Foolad 2, Esteghlal
Khuzestan 1, Tractor 1.

**Fora do pacote:** a Qods League das seleções provinciais (1985/86 a 1988/89), as ligas regionais (a de Tehran), a Copa
Hazfi, a Supercopa, a 2ª divisão (Azadegan League de 2001/02 em diante), a repescagem e a disputa de vaga na Liga dos
Campeões da AFC de 2025/26.

**Fontes:** RSSSF (`data/coleta/irn-1/rsssf/`, pasta `tablesi/` do site: tabelas de todos os anos; jogos do mata-mata de
1970/71, 1971/72, 1989/90, 1992/93 e 1994/95 e da fase de liga de 1998/99 a 2024/25, menos 2010/11 e 2011/12; autores dos
gols sobretudo em 2001/02 e de 2003/04 a 2005/06; público em 1999/00 e 2000/01); ogol (competição "liga-iraniana", jogos
de 2005/06 a 2025/26: `data/coleta/irn-1/ogol/` e `data/cache/ogol-irn-1/`); Wikipédia em inglês (campeões e vices,
1970/71, nomes da Qods League de 1989/90 e a identidade dos clubes, em `data/coleta/irn-1/wikipedia/`). A ESPN não tem
a liga.

**Clubes:** 108. Nome atual, na grafia mais comum (Esteghlal, Persepolis, Tractor, Shahr Khodro), com a cidade quando
as fontes a usam para distinguir. Identidade (decisões do Guilherme, 02/12): Taj = Esteghlal; Persepolis = Piroozi; Pas
Tehran ≠ Pas Hamedan (vaga vendida em 2007); Saba Battery (Tehran) ≠ Saba Qom (mudou de cidade em 2008); Esteghlal Ahvaz
≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj). Do agente, pelos artigos dos clubes: Paykan (1967),
desfeito em 1970, ≠ Paykan (2000, cotas do Bahman); Esteghlal Rasht (= Taj Rasht) ≠ Damash Gilan (= Pegah Gilan, que
comprou a vaga em 2002); Foolad ≠ Jonoob Ahvaz (o Foolad ocupou a vaga em 1995); Shahr Khodro = Padideh ≠ Mes
Sarcheshmeh; o Paykan que passou 2008-2012 em Qazvin fica um clube só (a confirmar). Regras em
`coleta/irn-1/clubes_irn.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; W.O. (`wo`)
sem placar. Jogos: da RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha
a tabela da RSSSF (e o `awd` da RSSSF vale sobre o ogol); os jogos sem placar no ogol entram pela RSSSF. Classificação: a
tabela da RSSSF, com o campeão e o vice oficiais em cima; nos anos de grupos e mata-mata, o campeão, o vice e os
semifinalistas pelo mata-mata e os demais pela posição no grupo (números da fase de grupos). Pontos por vitória tirados
da tabela: 2 até 1994/95 e 3 de 1995/96 em diante; punições em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF.
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas de pontos corridos com os jogos todos); os
placares do ogol contra os da RSSSF; o campeão e o vice em duas fontes.

**Edições sem jogos:** 11 (1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1991/92, 1993/94, 1995/96, 1996/97, 1997/98).

**Resumo:** 6754 jogos, 2287 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1970/71 | 24 | 12 | 46 | 3 | RSSSF | Esteghlal | Pas Tehran |
| 1971/72 | 27 | 16 | 68 | 0 | RSSSF | Persepolis | Pas Tehran |
| 1973/74 | 12 | 0 | 0 | 0 | nenhuma | Persepolis | Esteghlal |
| 1974/75 | 12 | 0 | 0 | 0 | nenhuma | Esteghlal | Persepolis |
| 1975/76 | 16 | 0 | 0 | 0 | nenhuma | Persepolis | Homa |
| 1976/77 | 16 | 0 | 0 | 0 | nenhuma | Pas Tehran | Persepolis |
| 1977/78 | 16 | 0 | 0 | 0 | nenhuma | Pas Tehran | Persepolis |
| 1978/79 | 16 | 0 | 0 | 0 | nenhuma | — | — |
| 1989/90 | 22 | 5 | 16 | 0 | RSSSF | Esteghlal | Persepolis |
| 1991/92 | 12 | 0 | 0 | 0 | nenhuma | Pas Tehran | Esteghlal |
| 1992/93 | 16 | 2 | 4 | 0 | RSSSF | Pas Tehran | Persepolis |
| 1993/94 | 14 | 0 | 0 | 0 | nenhuma | Saipa | Persepolis |
| 1994/95 | 24 | 5 | 5 | 1 | RSSSF | Saipa | Esteghlal |
| 1995/96 | 16 | 0 | 0 | 0 | nenhuma | Persepolis | Bahman |
| 1996/97 | 16 | 0 | 0 | 0 | nenhuma | Persepolis | Bahman |
| 1997/98 | 15 | 0 | 0 | 0 | nenhuma | Esteghlal | Pas Tehran |
| 1998/99 | 16 | 240 | 521 | 0 | RSSSF | Persepolis | Esteghlal |
| 1999/00 | 14 | 182 | 425 | 133 | RSSSF | Persepolis | Esteghlal |
| 2000/01 | 12 | 132 | 317 | 248 | RSSSF | Esteghlal | Persepolis |
| 2001/02 | 14 | 182 | 382 | 380 | RSSSF | Persepolis | Esteghlal |
| 2002/03 | 14 | 182 | 402 | 45 | RSSSF | Sepahan | Pas Tehran |
| 2003/04 | 14 | 182 | 459 | 408 | RSSSF | Pas Tehran | Esteghlal |
| 2004/05 | 16 | 240 | 545 | 531 | RSSSF | Foolad | Zob Ahan |
| 2005/06 | 16 | 240 | 541 | 538 | RSSSF | Esteghlal | Pas Tehran |
| 2006/07 | 16 | 240 | 561 | 0 | ogol | Saipa | Esteghlal Ahvaz |
| 2007/08 | 18 | 306 | 721 | 0 | ogol | Persepolis | Sepahan |
| 2008/09 | 18 | 306 | 781 | 0 | ogol | Esteghlal | Zob Ahan |
| 2009/10 | 18 | 306 | 782 | 0 | ogol | Sepahan | Zob Ahan |
| 2010/11 | 18 | 306 | 742 | 0 | ogol | Sepahan | Esteghlal |
| 2011/12 | 18 | 306 | 720 | 0 | ogol | Sepahan | Tractor |
| 2012/13 | 18 | 306 | 686 | 0 | ogol | Esteghlal | Tractor |
| 2013/14 | 16 | 240 | 493 | 0 | ogol | Foolad | Persepolis |
| 2014/15 | 16 | 240 | 536 | 0 | ogol | Sepahan | Tractor |
| 2015/16 | 16 | 240 | 502 | 0 | ogol | Esteghlal Khuzestan | Persepolis |
| 2016/17 | 16 | 240 | 504 | 0 | ogol | Persepolis | Esteghlal |
| 2017/18 | 16 | 240 | 512 | 0 | ogol | Persepolis | Zob Ahan |
| 2018/19 | 16 | 240 | 475 | 0 | ogol | Persepolis | Sepahan |
| 2019/20 | 16 | 240 | 503 | 0 | ogol | Persepolis | Esteghlal |
| 2020/21 | 16 | 240 | 476 | 0 | ogol | Persepolis | Sepahan |
| 2021/22 | 16 | 240 | 434 | 0 | ogol | Esteghlal | Persepolis |
| 2022/23 | 16 | 240 | 480 | 0 | ogol | Persepolis | Sepahan |
| 2023/24 | 16 | 240 | 523 | 0 | ogol | Persepolis | Esteghlal |
| 2024/25 | 16 | 240 | 475 | 0 | ogol | Tractor | Sepahan |
| 2025/26 | 16 | 178 | 320 | 0 | ogol | — | — |

## Conferência e observações, edição a edição

### 1970/71

- Formato: fase regional (4 regiões) e fase final (2 grupos de 4, semifinais e final).
- Jogos: RSSSF.
- Local League: fase regional em 4 regiões (Kerman, Rezaeieh, Rasht e Isfahan; nas duas últimas, 2 grupos e mata-mata) e fase final em Tehran com os 2 primeiros de cada região (2 grupos de 4, semifinais e final); o Persepolis entrou na fase final no lugar do Paykan (1967), que se desfez. Semifinal Taj x Persepolis abandonada em 1-1 aos 80' (o Persepolis saiu de campo): 3-0 para o Taj; o Persepolis não jogou a disputa do 3º lugar (W.O. para o Taj Abadan). Pênaltis: a RSSSF dá 4-3 (semifinal Arya x Giv) e 3-2 (final da região C), a Wikipédia 5-4 e 4-3; ficam os da RSSSF.
- classificação: campeão, vice e semifinalistas pelo mata-mata, os demais pela posição no grupo e pelos pontos; os números são os da fase de grupos; abaixo dos 8 da fase final, os da fase regional pela fase alcançada.
- Paykan (1967): +1 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1971/72

- Formato: fase regional (4 regiões com grupos e mata-mata) e fase final de 8 em pontos corridos.
- Jogos: RSSSF.
- Local League: fase regional em 4 regiões, cada uma com 2 grupos, semifinais, 3º lugar e final; os 2 finalistas de cada região foram à fase final de 8 em turno e returno (só a tabela).
- classificação: a fase final; abaixo dos 8, os da fase regional pela fase alcançada.

### 1973/74

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Navard Ahvaz: +2 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1974/75

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1975/76

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Persepolis: -2 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1976/77

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1977/78

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1978/79

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela na parada).
- Jogos: nenhuma.
- temporada abandonada pela revolução (lista oficial: não concluída); tabela na parada, sem os gols, e sem campeão.

### 1989/90

- Formato: dois grupos, semifinais e final.
- Jogos: RSSSF.
- Qods League: 2 grupos de 11 em turno e returno, semifinais de ida e volta e final em jogo único.
- classificação: campeão, vice e semifinalistas pelo mata-mata, os demais pela posição no grupo e pelos pontos; os números são os da fase de grupos.

### 1991/92

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992/93

- Formato: dois grupos, semifinais e final.
- Jogos: RSSSF.
- 2 grupos de 8, semifinais e final; a semifinal Pas Tehran x Tractor (Pas classificado no agregado) não tem placares na RSSSF e fica de fora; final 1-1 com o Pas nos pênaltis.
- classificação: campeão, vice e semifinalistas pelo mata-mata, os demais pela posição no grupo e pelos pontos; os números são os da fase de grupos.
- Vahdat Sari: +1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Aboomoslem: -2 ponto(s) na tabela da RSSSF (punição ou bônus).

### 1993/94

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF chama a temporada de "Azadegan League 1993".

### 1994/95

- Formato: dois grupos, semifinais e final.
- Jogos: RSSSF.
- 2 grupos de 12, semifinais de ida e volta e final; a semifinal Persepolis x Esteghlal (ida) foi abandonada em 2-2 aos 80' por invasão de campo e dada ao Esteghlal por 3-0; na tabela da RSSSF o Zob Ahan e o Nassaji não têm vitórias, empates e derrotas.
- classificação: campeão, vice e semifinalistas pelo mata-mata, os demais pela posição no grupo e pelos pontos; os números são os da fase de grupos.

### 1995/96

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1996/97

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1997/98

- Formato: pontos corridos, 15 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1998/99

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a RSSSF traz a tabela oficial e outra calculada dos resultados conhecidos (5 clubes marcados com diferença); fica a oficial.
- A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados ("* indicates discrepancy with results"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a oficial na classificação; os jogos são os da página..
- Diferenças: tabela, Persepolis: RSSSF {'jogos': 30, 'vitorias': 19, 'empates': 8, 'derrotas': 3, 'gols_pro': 56, 'gols_contra': 21}, jogos {'jogos': 30, 'vitorias': 19, 'empates': 8, 'derrotas': 3, 'gols_pro': 55, 'gols_contra': 21}; tabela, Pas Tehran: RSSSF {'jogos': 30, 'vitorias': 9, 'empates': 15, 'derrotas': 6, 'gols_pro': 30, 'gols_contra': 25}, jogos {'jogos': 30, 'vitorias': 9, 'empates': 15, 'derrotas': 6, 'gols_pro': 29, 'gols_contra': 27}; tabela, Aboomoslem: RSSSF {'jogos': 30, 'vitorias': 10, 'empates': 7, 'derrotas': 13, 'gols_pro': 37, 'gols_contra': 37}, jogos {'jogos': 30, 'vitorias': 10, 'empates': 7, 'derrotas': 13, 'gols_pro': 36, 'gols_contra': 37}; tabela, Tractor: RSSSF {'jogos': 30, 'vitorias': 7, 'empates': 13, 'derrotas': 10, 'gols_pro': 30, 'gols_contra': 35}, jogos {'jogos': 30, 'vitorias': 7, 'empates': 13, 'derrotas': 10, 'gols_pro': 29, 'gols_contra': 33}; tabela, Zob Ahan: RSSSF {'jogos': 30, 'vitorias': 9, 'empates': 6, 'derrotas': 15, 'gols_pro': 23, 'gols_contra': 32}, jogos {'jogos': 30, 'vitorias': 9, 'empates': 6, 'derrotas': 15, 'gols_pro': 26, 'gols_contra': 32}; tabela, Malavan: RSSSF {'jogos': 30, 'vitorias': 7, 'empates': 11, 'derrotas': 12, 'gols_pro': 21, 'gols_contra': 26}, jogos {'jogos': 30, 'vitorias': 7, 'empates': 11, 'derrotas': 12, 'gols_pro': 22, 'gols_contra': 26}.

### 1999/00

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2000/01

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2001/02

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Artilheiro: Hamidreza Enayati (Aboomoslem), 15.

### 2002/03

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2003/04

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2004/05

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Artilheiro: Enayati (Esteghlal), 20.

### 2005/06

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Zob Ahan: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- ogol: 233 placares iguais, 4 diferentes.
- Diferenças: 2005-11-14 Sepahan 1-3 Rah Ahan (ogol 0-1); 2005-11-14 Saipa 1-1 Aboomoslem (ogol 0-0); 2005-11-18 Saipa 1-0 Esteghlal Ahvaz (ogol 2-1); 2006-04-21 Rah Ahan 2-1 Shamoushak (ogol 2-0).
- Artilheiro: Reza Enayati (Esteghlal), 21.

### 2006/07

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 90 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Pas Tehran: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- RSSSF: 239 placares iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- 239 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Persepolis: -6 ponto(s) na tabela da RSSSF (punição ou bônus).
- Sepahan: -3 ponto(s) na tabela da RSSSF (punição ou bônus).
- RSSSF: 306 placares iguais, 0 diferentes.

### 2008/09

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Pas Hamedan x Mes Kerman: placar da RSSSF (o ogol dá 0-0).
- Esteghlal Ahvaz x Foolad: placar da RSSSF (o ogol dá 1-1).
- Damash Gilan x Aboomoslem: placar da RSSSF (o ogol dá 0-0).
- Mes Kerman x Damash Gilan: placar da RSSSF (o ogol dá 0-0).
- Esteghlal Ahvaz x Mes Kerman: placar da RSSSF (o ogol dá 2-0).
- 111 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 306 placares iguais, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Steel Azin x Esteghlal Ahvaz: placar da RSSSF (o ogol dá 1-1).
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 304 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Sem os jogos na RSSSF (só a tabela). Com o Shahrdari Tabriz 2-4 Paykan do transfermarkt (IRN1-005), sobram Zob Ahan (1 gol sofrido a mais) e Naft Tehran (1 gol marcado a mais); os dois jogos entre eles (2-0 e 1-2) e os demais jogos dos dois batem no ogol, no transfermarkt e na Wikipédia en: a diferença deve ser da tabela da RSSSF..
- 7 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Diferenças: tabela, Zob Ahan: RSSSF {'jogos': 34, 'vitorias': 18, 'empates': 9, 'derrotas': 7, 'gols_pro': 49, 'gols_contra': 30}, jogos {'jogos': 34, 'vitorias': 18, 'empates': 9, 'derrotas': 7, 'gols_pro': 49, 'gols_contra': 31}; tabela, Naft Tehran: RSSSF {'jogos': 34, 'vitorias': 7, 'empates': 15, 'derrotas': 12, 'gols_pro': 37, 'gols_contra': 44}, jogos {'jogos': 34, 'vitorias': 7, 'empates': 15, 'derrotas': 12, 'gols_pro': 38, 'gols_contra': 44}.

### 2011/12

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Sem os jogos na RSSSF (só a tabela), os jogos do ogol deixam Damash Gilan e Persepolis com 1 gol de diferença (um placar entre os dois, ou com um terceiro, deve ter 1 gol trocado); sem outra fonte, ficam os do ogol..
- Diferenças: tabela, Damash Gilan: RSSSF {'jogos': 34, 'vitorias': 11, 'empates': 11, 'derrotas': 12, 'gols_pro': 33, 'gols_contra': 39}, jogos {'jogos': 34, 'vitorias': 11, 'empates': 11, 'derrotas': 12, 'gols_pro': 34, 'gols_contra': 38}; tabela, Persepolis: RSSSF {'jogos': 34, 'vitorias': 10, 'empates': 12, 'derrotas': 12, 'gols_pro': 51, 'gols_contra': 53}, jogos {'jogos': 34, 'vitorias': 10, 'empates': 12, 'derrotas': 12, 'gols_pro': 50, 'gols_contra': 54}.

### 2012/13

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- 13 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 306 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Mes Kerman x Rah Ahan: placar da RSSSF (o ogol dá 2-1).
- 31 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Persepolis: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Esteghlal: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Tractor: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Malavan: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- Damash Gilan: -1 ponto(s) na tabela da RSSSF (punição ou bônus).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 8 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 29 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Shahr Khodro: -6 ponto(s) na tabela da RSSSF (punição ou bônus).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Machine Sazi x Persepolis: placar da RSSSF (o ogol dá 0-3).
- 40 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Esteghlal Khuzestan: -6 ponto(s) na tabela da RSSSF (punição ou bônus).
- RSSSF: 239 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- RSSSF: 239 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 jogo(s) sem placar no ogol entraram pela RSSSF.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 238 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 jogo(s) sem placar no ogol entraram pela RSSSF.
- Persepolis x Mes Rafsanjan: placar da RSSSF (o ogol dá 2-1).
- 3 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 233 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 16 clubes (jogos até a parada).
- Jogos: ogol.
- temporada abandonada pela guerra de 2026 (ataques americanos e israelenses; lista oficial: não concluída); jogos e tabela até a parada, sem campeão.
- A tabela da RSSSF na parada conta o Chadormalou 5-1 Gol Gohar de campo (20/02/2026); o jogo foi dado por 0-3 ao Gol Gohar (transfermarkt e Wikipédia en, IRN1-003), e por isso os dois diferem da tabela. O Esteghlal x Malavan dado por 3-0 fecha com ela..
- 22 jogos marcados para depois da parada (adiados no ogol) não foram jogados.
- 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte).
- Diferenças: tabela na parada, Gol Gohar: RSSSF 23 jogos 24-24, jogos do ogol 23 jogos 26-19; tabela na parada, Chadormalou: RSSSF 22 jogos 27-19, jogos do ogol 22 jogos 22-21.

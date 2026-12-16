# Campeonato Malaio (1ª divisão) — coleta de dados

Gerado por `python coleta/mas-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mas-1/pacote/`.

**Edições:** 44, de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): Liga Malaysia (1982-1988, a fase
de classificação da Malaysia Cup), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1
(1998-2003) e Malaysia Super League (2004 em diante; 2005/06 a 2007/08 de dois anos, 2024/25 e 2025/26 também).
Campeão, vice e 3º: a lista da RSSSF (`malaychamp.html`). 2020 interrompida pela covid. Títulos: Johor Darul Ta'zim 12, Selangor 6, Sri Pahang 5, Penang 3, Kedah Darul Aman 3, Singapore FA 2, Kuala Lumpur City 2, Perak 2, Kelantan 2, Melaka United 1, Johor FA 1, Sabah 1, Sarawak 1, Perlis 1, Negeri Sembilan 1, Lions XII 1.

**Fora do pacote:** 1979 a 1981 (a liga era a fase de classificação da Malaysia Cup, sem campeão), a Malaysia Cup, a FA
Cup, a Charity Shield, a 2ª divisão (Premier League) e a 3ª (FAM League), os campeonatos estaduais e a repescagem.

**Fontes:** RSSSF (`data/coleta/mas-1/rsssf/`, pasta `tablesm/`: uma página por temporada, ver `ARQUIVO` no
`ler_rsssf.py`; tabelas de todas, com só os pontos em 1987, 1990 e 1991 e só os 3 primeiros em 1982; jogos de 1989 (25
conhecidos), 1994, 1995 e 1996 em parte, de 1997 a 2010 e de 2013 em diante; autores dos gols em vários anos antigos);
ogol (competição "liga-malaia", jogos de 2009, 2010 e de 2013 a 2024/25: `data/coleta/mas-1/ogol/` e
`data/cache/ogol-mas-1/`); Wikipédia em inglês (artigos das temporadas de 1989 em diante, com a tabela e a matriz de
resultados, e os artigos dos clubes, em `data/coleta/mas-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi
baixado.

**Clubes:** 44, com o país (Singapore FA e Lions XII, de Singapura; Brunei FA e DPMM, do Brunei). Nome atual (ou o
último), sem "FC"; os times estaduais com o nome do estado. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/mas-1/clubes_mas.py`): a privatização dos times estaduais (2020-2021) é troca de nome (Kuala Lumpur
City = Federal Territory; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA...); Johor Darul Ta'zim = Johor FC ≠
Johor FA (campeão de 1991); separados: Kelantan ≠ Kelantan Darul Naim, Sarawak ≠ Sarawak United, Melaka United ≠
Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM, Singapore FA ≠ Lions XII.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado fica de fora. A liga nunca teve mata-mata: o da página é da Malaysia Cup. Jogos: da RSSSF onde
o ogol não tem, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do
ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Correções com prova em `coleta/mas-1/explicacoes.py`.
Classificação: a tabela final da RSSSF (a da Wikipédia em 1989, 1990 e 1993, quando a RSSSF só tem os pontos), com o
campeão e o vice em cima. Pontos por vitória tirados da tabela (1999: o empate decidido nos pênaltis vale 2 ou 1).
Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 13 (1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 2011, 2012).

**Resumo:** 3880 jogos, 1596 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1982 | 3 | 0 | 0 | 0 | nenhuma | Penang | Kuala Lumpur City |
| 1983 | 16 | 0 | 0 | 0 | nenhuma | Melaka United | Penang |
| 1984 | 16 | 0 | 0 | 0 | nenhuma | Selangor | Sri Pahang |
| 1985 | 16 | 0 | 0 | 0 | nenhuma | Singapore FA | Johor FA |
| 1986 | 16 | 0 | 0 | 0 | nenhuma | Kuala Lumpur City | Singapore FA |
| 1987 | 17 | 0 | 0 | 0 | nenhuma | Sri Pahang | Kuala Lumpur City |
| 1988 | 17 | 0 | 0 | 0 | nenhuma | Kuala Lumpur City | Singapore FA |
| 1989 | 9 | 25 | 62 | 0 | RSSSF | Selangor | Kuala Lumpur City |
| 1990 | 10 | 0 | 0 | 0 | nenhuma | Selangor | Singapore FA |
| 1991 | 10 | 0 | 0 | 0 | nenhuma | Johor FA | Sri Pahang |
| 1992 | 10 | 0 | 0 | 0 | nenhuma | Sri Pahang | Terengganu |
| 1993 | 10 | 0 | 0 | 0 | nenhuma | Kedah Darul Aman | Sarawak |
| 1994 | 16 | 8 | 25 | 6 | RSSSF | Singapore FA | Kedah Darul Aman |
| 1995 | 15 | 7 | 28 | 0 | RSSSF | Sri Pahang | Selangor |
| 1996 | 15 | 130 | 315 | 0 | RSSSF | Sabah | Kedah Darul Aman |
| 1997 | 15 | 210 | 598 | 92 | RSSSF | Sarawak | Kedah Darul Aman |
| 1998 | 12 | 132 | 365 | 0 | RSSSF | Penang | Sri Pahang |
| 1999 | 10 | 90 | 241 | 0 | RSSSF | Sri Pahang | Penang |
| 2000 | 12 | 132 | 360 | 0 | RSSSF | Selangor | Penang |
| 2001 | 12 | 132 | 361 | 0 | RSSSF | Penang | Terengganu |
| 2002 | 14 | 182 | 492 | 488 | RSSSF | Perak | Selangor |
| 2003 | 13 | 156 | 454 | 454 | RSSSF | Perak | Kedah Darul Aman |
| 2004 | 8 | 84 | 271 | 271 | RSSSF | Sri Pahang | Public Bank |
| 2005 | 8 | 84 | 239 | 239 | RSSSF | Perlis | Sri Pahang |
| 2005/06 | 8 | 84 | 223 | 0 | RSSSF | Negeri Sembilan | Melaka Telekom |
| 2006/07 | 13 | 156 | 482 | 32 | RSSSF | Kedah Darul Aman | Perak |
| 2007/08 | 13 | 156 | 480 | 14 | RSSSF | Kedah Darul Aman | Negeri Sembilan |
| 2009 | 14 | 182 | 544 | 0 | ogol | Selangor | Perlis |
| 2010 | 14 | 182 | 479 | 0 | ogol | Selangor | Kelantan |
| 2011 | 14 | 0 | 0 | 0 | nenhuma | Kelantan | Terengganu |
| 2012 | 14 | 0 | 0 | 0 | nenhuma | Kelantan | Lions XII |
| 2013 | 12 | 132 | 323 | 0 | ogol | Lions XII | Selangor |
| 2014 | 12 | 132 | 347 | 0 | ogol | Johor Darul Ta'zim | Selangor |
| 2015 | 12 | 132 | 411 | 0 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2016 | 12 | 132 | 387 | 0 | ogol | Johor Darul Ta'zim | Felda United |
| 2017 | 12 | 132 | 408 | 0 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2018 | 12 | 132 | 402 | 0 | ogol | Johor Darul Ta'zim | Perak |
| 2019 | 12 | 132 | 401 | 0 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2020 | 12 | 66 | 218 | 0 | ogol | Johor Darul Ta'zim | Kedah Darul Aman |
| 2021 | 12 | 132 | 357 | 0 | ogol | Johor Darul Ta'zim | Kedah Darul Aman |
| 2022 | 12 | 132 | 388 | 0 | ogol | Johor Darul Ta'zim | Terengganu |
| 2023 | 14 | 182 | 625 | 0 | ogol | Johor Darul Ta'zim | Selangor |
| 2024/25 | 13 | 156 | 475 | 0 | ogol | Johor Darul Ta'zim | Selangor |
| 2025/26 | 13 | 156 | 514 | 0 | RSSSF | Johor Darul Ta'zim | Kuching City |

## Conferência e observações, edição a edição

### 1982

- Formato: pontos corridos, 3 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a liga era a fase de classificação da Malaysia Cup; a RSSSF só dá os 3 primeiros e os classificados (4º a 8º) e não tem os jogos.

### 1983

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1984

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1985

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1986

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1987

- Formato: pontos corridos, 17 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1988

- Formato: pontos corridos, 17 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1989

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1990

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1991

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1993

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1994

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a tabela da RSSSF é a de 13/08/1994, com 27 ou 28 jogos de 30 (a temporada não tinha acabado); o campeão é o da lista (Singapore FA).

### 1995

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.

### 1996

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.

### 1997

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.

### 1998

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 1999

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o empate era decidido nos pênaltis, com um ponto a mais para quem ganhava (2 por empate com vitória nos pênaltis, 1 por empate com derrota); a tabela da RSSSF separa os dois empates ("2/ 3").

### 2000

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2001

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Diferenças: tabela, Kelantan: RSSSF {'jogos': 22, 'vitorias': 11, 'empates': 5, 'derrotas': 6, 'gols_pro': 33, 'gols_contra': 21}, jogos {'jogos': 22, 'vitorias': 11, 'empates': 6, 'derrotas': 5, 'gols_pro': 33, 'gols_contra': 20}; tabela, Melaka United: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 4, 'derrotas': 12, 'gols_pro': 25, 'gols_contra': 38}, jogos {'jogos': 22, 'vitorias': 5, 'empates': 5, 'derrotas': 12, 'gols_pro': 24, 'gols_contra': 38}; tabela RSSSF x Wikipédia, Perlis: 22 9-4-9 31-31 x 22 9-4-9 31-21.

### 2002

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Artilheiro: Khalid Jamlus (Perak), 17.

### 2003

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- Artilheiro: Phillimon Chipeta (Perlis), 23.

### 2004

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- Artilheiro: Frank Seator (Perak), 14; Indra Putra Mahayuddin (Sri Pahang), 14.

### 2005

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- Wikipédia: 56 placares iguais, 28 diferentes.
- Diferenças: 2005-04-30 Melaka Telekom 0-1 Selangor MPPJ (Wikipédia 0-0); 2005-05-21 Melaka Telekom 0-0 Public Bank (Wikipédia 1-2); 2005-05-21 Perak 3-1 Perlis (Wikipédia 1-2); 2005-05-21 Selangor MPPJ 1-1 Sri Pahang (Wikipédia 1-2); 2005-05-21 Sabah 2-1 Penang (Wikipédia 0-4); 2005-06-11 Public Bank 0-4 Perak (Wikipédia 2-1); 2005-06-11 Sri Pahang 3-2 Sabah (Wikipédia 3-3); 2005-06-11 Perlis 4-0 Selangor MPPJ (Wikipédia 2-0); 2005-06-18 Perak 3-1 Melaka Telekom (Wikipédia 0-0); 2005-06-18 Selangor MPPJ 2-1 Public Bank (Wikipédia 2-4); 2005-06-18 Sabah 0-1 Perlis (Wikipédia 2-0); 2005-06-18 Sri Pahang 2-1 Penang (Wikipédia 4-1); 2005-06-25 Public Bank 1-0 Sabah (Wikipédia 1-3); 2005-06-25 Melaka Telekom 3-1 Selangor MPPJ (Wikipédia 0-0); 2005-06-25 Perlis 2-1 Sri Pahang (Wikipédia 5-1); 2005-06-25 Penang 0-3 Perak (Wikipédia 2-1); 2005-07-02 Selangor MPPJ 1-5 Perak (Wikipédia 3-1); 2005-07-02 Sabah 4-1 Melaka Telekom (Wikipédia 1-1); 2005-07-02 Sri Pahang 0-0 Public Bank (Wikipédia 1-2); 2005-07-02 Perlis 1-0 Penang (Wikipédia 2-0); 2005-07-05 Public Bank 3-3 Perlis (Wikipédia 0-2); 2005-07-05 Melaka Telekom 3-2 Sri Pahang (Wikipédia 1-1); 2005-07-05 Perak 3-0 Sabah (Wikipédia 2-0); 2005-07-05 Penang 1-3 Selangor MPPJ (Wikipédia 2-3); 2005-07-09 Sabah 0-1 Selangor MPPJ (Wikipédia 1-1); 2005-07-09 Sri Pahang 1-0 Perak (Wikipédia 4-1); 2005-07-09 Perlis 4-0 Melaka Telekom (Wikipédia 1-2); 2005-07-09 Penang 1-0 Public Bank (Wikipédia 3-1).
- Artilheiro: Zacharia Simukonda (Perlis), 18; Julio Cesar Rodrigues (Sabah), 18.

### 2005/06

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.

### 2006/07

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Melaka Telekom: 24 10-6-8 35-35 x 24 10-6-8 34-33; tabela RSSSF x Wikipédia, Selangor: 24 8-4-12 28-35 x 24 8-4-12 27-36.

### 2007/08

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.

### 2009

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- UPB-MyTeam x Kuala Muda Naza: placar da RSSSF (o ogol dá 1-2).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2009-06-23 Sri Pahang 2-3 UPB-MyTeam (Wikipédia 1-2); tabela RSSSF x Wikipédia, Terengganu: 26 15-2-9 46-32 x 26 15-2-9 46-29; tabela RSSSF x Wikipédia, UPB-MyTeam: 26 9-3-14 29-50 x 26 9-3-14 28-49; tabela RSSSF x Wikipédia, Sri Pahang: 26 5-2-19 32-63 x 26 5-2-19 31-62.

### 2010

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 2012

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 2013

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 130 placares iguais, 0 diferentes.
- Wikipédia: 130 placares iguais, 0 diferentes.

### 2015

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Sime Darby x PDRM: placar da RSSSF (o ogol dá 1-3).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 131 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 0 diferentes.

### 2017

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Kelantan x Kedah Darul Aman: placar da RSSSF (o ogol dá 1-0).
- Kedah Darul Aman x Johor Darul Ta'zim: placar da RSSSF (o ogol dá 0-2).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- T-Team: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Kelantan: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 3 diferentes.
- Diferenças: 2017-02-18 T-Team 2-2 PKNS (Wikipédia 2-1); 2017-07-11 T-Team 3-1 Kelantan (Wikipédia 1-3); 2017-07-26 Penang 2-0 Sri Pahang (Wikipédia 0-2).

### 2018

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- PKNS x Kelantan: placar da RSSSF (o ogol dá 4-1).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2018-06-26 Kedah Darul Aman 2-0 PKNS (Wikipédia 2-1).

### 2019

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- PKNP x Perak: placar da RSSSF (o ogol dá 0-0).
- 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2019-02-22 Kuala Lumpur City 0-1 Terengganu (Wikipédia 1-0).

### 2020

- Formato: pontos corridos, 12 clubes (interrompida; jogos até a parada).
- Jogos: ogol.
- temporada interrompida pela covid: 11 rodadas de 22, com a tabela do dia como final (Johor Darul Ta'zim campeão).
- Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 65 placares iguais, 0 diferentes.
- Wikipédia: 64 placares iguais, 1 diferentes.
- Diferenças: 2020-09-19 UiTM 2-1 Terengganu (Wikipédia 3-1).

### 2021

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 131 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2021-08-25 Petaling Jaya City 1-4 Kedah Darul Aman (Wikipédia 1-5).

### 2022

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 177 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 13 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- Kuala Lumpur City: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Kedah Darul Aman: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 155 placares iguais, 0 diferentes.
- Wikipédia: 154 placares iguais, 1 diferentes.
- Diferenças: 2025-02-07 Kelantan Darul Naim 1-6 Penang (Wikipédia 0-3).

### 2025/26

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- Wikipédia: 128 placares iguais, 0 diferentes.

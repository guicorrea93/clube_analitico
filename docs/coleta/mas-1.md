# Campeonato Malaio (1ª divisão) — coleta de dados

Gerado por `python coleta/mas-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mas-1/pacote/`.

**Edições:** 44, de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): Liga Malaysia (1982-1988, a fase
de classificação da Malaysia Cup), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1
(1998-2003) e Malaysia Super League (2004 em diante; 2005/06 a 2007/08 de dois anos, 2024/25 e 2025/26 também).
Campeão, vice e 3º: a lista da RSSSF (`malaychamp.html`). 2020 interrompida pela covid. Títulos: Johor Darul Ta'zim 12, Selangor 6, Sri Pahang 5, Penang 3, Kedah Darul Aman 3, Singapore FA 2, Kuala Lumpur City 2, Perak 2, Kelantan 2, Melaka United 1, Johor FA 1, Sabah 1, Sarawak 1, Perlis 1, Negeri Sembilan 1, Lions XII 1.

**Fora do pacote:** 1979 a 1981 (a liga era a fase de classificação da Malaysia Cup, sem campeão), a Malaysia Cup, a FA
Cup, a Charity Shield, a 2ª divisão (Premier League) e a 3ª (FAM League), os campeonatos estaduais e a repescagem.

**Fontes:** RSSSF (`data/coleta/mas-1/rsssf/`, pasta `tablesm/`: uma página por temporada, ver `ARQUIVO` no
`ler_rsssf.py`; tabelas de todas, com só os pontos em 1987, 1989, 1990, 1991 e 1993 e só os 3 primeiros em 1982; jogos
de 1989 (25 conhecidos), 1994, 1995 e 1996 em parte, de 1997 a 2010 e de 2013 em diante; autores dos gols em vários anos
antigos); ogol (competição "liga-malaia", jogos de 2009, 2010 e de 2013 a 2024/25: `data/coleta/mas-1/ogol/` e
`data/cache/ogol-mas-1/`; a hora passada do horário de Brasília para o da Malásia); Wikipédia em inglês (artigos das
temporadas de 1989 em diante, com a tabela e a matriz de resultados, e os artigos dos clubes, em
`data/coleta/mas-1/wikipedia/`); arquivo malaysiafootball-dimos (blog, `data/coleta/mas-1/dimos/`, `ler_dimos.py`):
os jogos de 1987 e 1989 e a tabela de 1987, só onde fecham com a RSSSF (decisão D-98). Da revisão de 16/12/2026: o
transfermarkt (datas de 15 jogos do ogol e os artilheiros de 2017 a 2022, `data/cache/tmart-mas-1/`), o Soccerway (o
placar de 2001 e 3 datas de 2017 e 2019, `data/cache/sw-mas-1/`) e a Wikipédia em malaio (artilheiros). A ESPN não tem a
liga. Das pendências de fonte de 25/12/2026 (`coleta/mas-1/extras.py`): o transfermarkt por rodada (`tm_rodadas.py`,
2016 a 2025/26: autores dos gols e público; `data/coleta/mas-1/transfermarkt/`, páginas em `data/cache/tm-mas-1/`), a
Wikipédia em malaio (`wiki_ms.py`, `data/coleta/mas-1/wikipedia/ms/`: as caixas de jogo de 2009, 2012, 2016, 2017,
2024/25 e 2025/26, com autores e público, e as matrizes de resultados de 2011 e 2012) e o Soccerway (`soccerway.py`,
data e rodada de 2011 e 2012). Com elas entram os 182 jogos de 2011 e os 182 de 2012 (as matrizes da en e da ms, com
o calendário do transfermarkt e as caixas da ms em 2012 e o Soccerway em 2011), que refazem a tabela da RSSSF nos 14
clubes (o critério da D-98); 2011 tem 69 jogos sem data (rodadas 1 a 10, sem fonte com a data).

**Clubes:** 42, com o país (Singapore FA e Lions XII, de Singapura; Brunei FA e DPMM, do Brunei). Nome atual (ou o
último), sem "FC"; os times estaduais com o nome do estado. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/mas-1/clubes_mas.py`): a privatização dos times estaduais (2020-2021) é troca de nome (Kuala Lumpur
City = Federal Territory; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA...); Johor Darul Ta'zim = Johor FC ≠
Johor FA (campeão de 1991); Kelantan The Real Warriors = Kelantan Darul Naim = Kelantan United (D-97); o "Air Force" de
1988 é o ATM (D-96); separados: Kelantan ≠ Kelantan The Real Warriors, Sarawak ≠ Sarawak United, Melaka United ≠
Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM, Singapore FA ≠ Lions XII.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado fica de fora. A liga nunca teve mata-mata: o da página é da Malaysia Cup. Jogos: da RSSSF onde
o ogol não tem, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do
ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Jogo de rodada com vários dias na RSSSF ("[Apr 5,6]",
"[Jul 24-26]", "[23/24.03]"; 40 de 1997, 35 de 1998 e 5 de 1999, sem outra fonte com o dia): sem data, com "data entre
... (a página dá só o intervalo)" na observação (D-228, 25/12/2026; o 1º dia só ordena os jogos, e os ids não mudam).
Jogo suspenso e completado depois do minuto em que parou (3: 2023 e 2024/25): um jogo só, com o placar final, a data do
início e a nota "suspenso em ... e completado em ..." (D-259; a data do fim só ordena os jogos).
Autores dos gols das fontes novas só no jogo de mesmo placar e com os gols somando o placar, lado a lado; o público só
onde o pacote não tinha. Correções com prova em `coleta/mas-1/explicacoes.py`.
Classificação: a tabela final da RSSSF; quando ela só tem os pontos, as vitórias, empates, derrotas e gols da
Wikipédia (1989, 1990 e 1993) ou do arquivo dimos (1987), com os pontos, a ordem e as notas da RSSSF; o campeão e o vice
em cima. Pontos por vitória tirados da tabela, ou da época quando a tabela não tem vitórias (2 em 1983 e de 1990 a 1992;
1999: o empate decidido nos pênaltis vale 2 ou 1). Rebaixado: o marcado na tabela da RSSSF e, fora do padrão
(repescagem, play-off, divisão da liga em 1989, queda que a RSSSF não marca), o que a fonte chama de queda, com o motivo
na observação (D-18); quem caiu em campo e ficou pela desistência de outro (2009, Sri Pahang) fica com a marca e a
nota (D-319); as saídas sem queda (desistência, licença negada, expulsão) com a nota da fonte. Artilheiro: a soma
dos gols com autor quando ao menos 95% dos gols têm autor (menos onde há autores das caixas da Wikipédia ms, que dão o
mesmo jogador com dois nomes); onde duas fontes dão o mesmo jogador e os mesmos gols (D-75), fica o delas.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia; os do transfermarkt (rodadas e, em 2005, o
calendário) e os das caixas da Wikipédia ms contra os do pacote.

**Edições sem jogos:** 10 (1982, 1983, 1984, 1985, 1986, 1988, 1990, 1991, 1992, 1993).

**Resumo:** 4427 jogos, 6741 gols com autor; sem cartões (o transfermarkt por rodada só tem as expulsões, sem os
amarelos) e sem estádio (as caixas da ms escrevem o mesmo estádio de vários jeitos).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1982 | 16 | 0 | 0 | 0 | nenhuma | Penang | Kuala Lumpur City |
| 1983 | 16 | 0 | 0 | 0 | nenhuma | Melaka United | Penang |
| 1984 | 16 | 0 | 0 | 0 | nenhuma | Selangor | Sri Pahang |
| 1985 | 16 | 0 | 0 | 0 | nenhuma | Singapore FA | Johor FA |
| 1986 | 16 | 0 | 0 | 0 | nenhuma | Kuala Lumpur City | Singapore FA |
| 1987 | 17 | 136 | 391 | 0 | arquivo dimos | Sri Pahang | Kuala Lumpur City |
| 1988 | 17 | 0 | 0 | 0 | nenhuma | Kuala Lumpur City | Singapore FA |
| 1989 | 9 | 72 | 202 | 0 | arquivo dimos | Selangor | Kuala Lumpur City |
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
| 2001 | 12 | 132 | 362 | 0 | RSSSF | Penang | Terengganu |
| 2002 | 14 | 182 | 492 | 488 | RSSSF | Perak | Selangor |
| 2003 | 13 | 156 | 454 | 454 | RSSSF | Perak | Kedah Darul Aman |
| 2004 | 8 | 84 | 271 | 271 | RSSSF | Sri Pahang | Public Bank |
| 2005 | 8 | 84 | 239 | 239 | RSSSF | Perlis | Sri Pahang |
| 2005/06 | 8 | 84 | 223 | 0 | RSSSF | Negeri Sembilan | Melaka Telekom |
| 2006/07 | 13 | 156 | 482 | 32 | RSSSF | Kedah Darul Aman | Perak |
| 2007/08 | 13 | 156 | 480 | 14 | RSSSF | Kedah Darul Aman | Negeri Sembilan |
| 2009 | 14 | 182 | 544 | 514 | ogol | Selangor | Perlis |
| 2010 | 14 | 182 | 479 | 0 | ogol | Selangor | Kelantan |
| 2011 | 14 | 182 | 440 | 0 | Wikipédia | Kelantan | Terengganu |
| 2012 | 14 | 182 | 489 | 486 | Wikipédia | Kelantan | Lions XII |
| 2013 | 12 | 132 | 323 | 0 | ogol | Lions XII | Selangor |
| 2014 | 12 | 132 | 347 | 0 | ogol | Johor Darul Ta'zim | Selangor |
| 2015 | 12 | 132 | 411 | 0 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2016 | 12 | 132 | 387 | 381 | ogol | Johor Darul Ta'zim | Felda United |
| 2017 | 12 | 132 | 408 | 408 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2018 | 12 | 132 | 402 | 402 | ogol | Johor Darul Ta'zim | Perak |
| 2019 | 12 | 132 | 401 | 387 | ogol | Johor Darul Ta'zim | Sri Pahang |
| 2020 | 12 | 66 | 218 | 211 | ogol | Johor Darul Ta'zim | Kedah Darul Aman |
| 2021 | 12 | 132 | 357 | 357 | ogol | Johor Darul Ta'zim | Kedah Darul Aman |
| 2022 | 12 | 132 | 388 | 388 | ogol | Johor Darul Ta'zim | Terengganu |
| 2023 | 14 | 182 | 625 | 625 | ogol | Johor Darul Ta'zim | Selangor |
| 2024/25 | 13 | 156 | 475 | 472 | ogol | Johor Darul Ta'zim | Selangor |
| 2025/26 | 13 | 156 | 514 | 514 | RSSSF | Johor Darul Ta'zim | Kuching City |

## Conferência e observações, edição a edição

### 1982

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a liga era a fase de classificação da Malaysia Cup; a RSSSF só dá os 3 primeiros e os classificados (4º a 8º) e não tem os jogos.
- 16 participantes: a RSSSF dá a ordem dos 3 primeiros e, sem ordem, os 5 que ficaram do 4º ao 8º (Malacca, Pahang, Perlis, Sabah e Terengganu) e os outros 8.

### 1983

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1984

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1985

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Melaka foi suspenso no meio da temporada e os resultados dele foram anulados (RSSSF malay85); a tabela tem os outros 16.

### 1986

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Sabah desistiu em 18/03/1986, com 12 jogos feitos, e os resultados dele foram anulados (arquivo malaysiafootball-dimos, Piala Malaysia 1986); a tabela da RSSSF tem os outros 16.
- a tabela do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/11/piala-malaysia-1986.html) fica de fora: os pontos ou os clubes diferem dos da RSSSF (decisão D-98).
- o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/11/piala-malaysia-1986.html) tem 138 jogos da fase de liga (de 120), que refazem a tabela de 2 dos 16 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela).

### 1987

- Formato: pontos corridos, 17 clubes (jogos do arquivo malaysiafootball-dimos, um blog, conferidos com a tabela da RSSSF).
- Jogos: arquivo dimos.
- tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/piala-malaysia-1987.html; blog, conferido com os pontos da RSSSF: decisão D-98).
- jogos do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/piala-malaysia-1987.html; blog, decisão D-98): os 136 jogos refazem a tabela de todos os 17 clubes.

### 1988

- Formato: pontos corridos, 17 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/09/piala-malaysia-1988.html) tem 135 jogos da fase de liga (de 136), que refazem a tabela de 14 dos 17 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela).

### 1989

- Formato: pontos corridos, 9 clubes (jogos do arquivo malaysiafootball-dimos, um blog, conferidos com a tabela da RSSSF).
- Jogos: arquivo dimos.
- tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos).
- Kelantan: a Wikipédia en (e a tabela do arquivo malaysiafootball-dimos) dá 26 gols contra ao Kelantan; com 26 a soma dos gols contra (203) passa a dos gols pró (202) em 1, e os 72 jogos do dimos dão 25.
- jogos do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1989.html; blog, decisão D-98): os 72 jogos refazem a tabela de todos os 9 clubes.
- 23 dos 25 jogos conhecidos da RSSSF iguais no arquivo dimos (data, mando e placar); 2 diferente(s): fica o do dimos, com o qual a tabela fecha.
- RSSSF: 23 placares iguais, 2 diferentes.
- Diferenças: 1989-07-01 Kuala Lumpur City 3-0 Selangor na RSSSF (1989-07-01 Selangor 0-3 Kuala Lumpur City no arquivo dimos); 1989-07-05 Sri Pahang 2-0 Johor FA na RSSSF (1989-07-05 Sri Pahang 2-1 Johor FA no arquivo dimos).

### 1990

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- tabela com os pontos e a ordem da RSSSF (malay90) e as vitórias, empates, derrotas e gols da Wikipédia en; em 1990 a vitória valia 2 pontos (RSSSF, Wikipédia ms e arquivo malaysiafootball-dimos: Selangor 25, Singapore 25); o módulo da Wikipédia somava 3.
- tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos).
- o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1990.html) tem 88 jogos da fase de liga (de 90), que refazem a tabela de 7 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela).

### 1991

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a tabela do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/12/liga-semi-pro-1991.html) fica de fora: ela não fecha por dentro (gols pró 239 e contra 245, vitórias 65 e derrotas 70) (decisão D-98).
- o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/12/liga-semi-pro-1991.html) tem 88 jogos da fase de liga, que refazem a tabela de 5 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela).

### 1992

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2012/03/liga-semi-pro-1992.html) tem 91 jogos da fase de liga (de 90), que refazem a tabela de 7 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela).

### 1993

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos).
- Perak: a Wikipédia en dá 3 gols pró ao Perak (erro de digitação): com 23 a soma dos gols pró da tabela (261) fecha com a dos gols contra.

### 1994

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a tabela da RSSSF é a de 13/08/1994, com 27 ou 28 jogos de 30 (a temporada não tinha acabado); o campeão é o da lista (Singapore FA).
- Artilheiro: Hashim Mustapha (Kelantan), 25.

### 1995

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.
- Artilheiro: Scott Ollerenshaw (Sabah), 22.

### 1996

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.

### 1997

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- Brunei FA x Kelantan (1997-08-09): corrigido: a RSSSF (malay97) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Kelantan 0-1 Brunei FA (Stadium Sultan Muhammad IV, Kota Bharu), com a mesma data e o mesmo placar.
- Selangor x Perak (1997-09-02): corrigido: a RSSSF (malay97) dá o Selangor em casa nos dois jogos do par; o arquivo dimos dá Perak 2-1 Selangor (Stadium Perak, Ipoh), com a mesma data e o mesmo placar.
- autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- 40 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia.
- Artilheiro: Laszlo Repasi (Perak), 19.

### 1998

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Brunei FA x Olympic 2000 (1998-04-04): corrigido: a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Olympic 2000 0-0 Brunei FA (Stadium Merdeka, Kuala Lumpur), com a mesma data e o mesmo placar.
- Brunei FA x Negeri Sembilan (1998-05-09): corrigido: a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Negeri Sembilan 1-1 Brunei FA (Stadium Tuanku Abdul Rahman, Paroi), com a mesma data e o mesmo placar.
- 35 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia.

### 1999

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o empate era decidido nos pênaltis, com um ponto a mais para quem ganhava (2 por empate com vitória nos pênaltis, 1 por empate com derrota); a tabela da RSSSF separa os dois empates ("2/ 3").
- 5 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia.
- Artilheiro: Azman Adnan (Penang), 13.

### 2000

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.

### 2001

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Melaka United x Kelantan (2001-07-14): corrigido: a lista de jogos da RSSSF (malay01) dá 1-1; o Soccerway dá 2-1, e com ele a tabela da RSSSF e a da Wikipédia en fecham para os dois clubes.
- Diferenças: tabela RSSSF x Wikipédia, Perlis: 22 9-4-9 31-31 x 22 9-4-9 31-21.

### 2002

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (os gols não mudam).
- Artilheiro: Khalid Jamlus (Perak), 17.

### 2003

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- autores: 5 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- Artilheiro: Phillimon Chipeta (Perlis), 23.

### 2004

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- Artilheiro: Indra Putra Mahayuddin (Sri Pahang), 15.

### 2005

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a matriz de resultados da Wikipédia en tem uma célula por mando, e a temporada teve 3 turnos: em 28 jogos a célula é o placar de outro jogo do mesmo par (antes listados como diferenças).
- autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- o calendário do transfermarkt (saison 2004) dá 84 dos 84 jogos com a mesma data, o mesmo mando e o mesmo placar da RSSSF.
- Wikipédia: 56 placares iguais, 0 diferentes.
- transfermarkt: 84 placares iguais, 0 diferentes.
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
- Kelantan x Plus FC (2009-01-03): corrigido: a RSSSF (malay09) e o transfermarkt dão 26/05/2009; o ogol dá 03/01/2009.
- UPB-MyTeam x Kuala Muda Naza: placar da RSSSF (o ogol dá 1-2).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 162 jogos e público de 6 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2009; 172 placares iguais, 4 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- autores: 11 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (5 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Wikipédia ms: 172 placares iguais, 4 diferentes.
- Diferenças: 2009-06-23 Sri Pahang 2-3 UPB-MyTeam (Wikipédia 1-2); tabela RSSSF x Wikipédia, Terengganu: 26 15-2-9 46-32 x 26 15-2-9 46-29; tabela RSSSF x Wikipédia, UPB-MyTeam: 26 9-3-14 29-50 x 26 9-3-14 28-49; tabela RSSSF x Wikipédia, Sri Pahang: 26 5-2-19 32-63 x 26 5-2-19 31-62.

### 2010

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Selangor x Penang (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Negeri Sembilan x Perak (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Kuala Lumpur City x Kelantan (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Plus FC x Kedah Darul Aman (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Sri Pahang x Perlis (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Terengganu x Johor FA (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- Johor Darul Ta'zim x T-Team (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010.
- 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 14 clubes.
- Jogos: Wikipédia.
- jogos de 2011 pelas fontes novas (as matrizes de resultados da Wikipédia en e ms e o Soccerway (rodadas 7 e 11 a 26)): os 182 refazem a tabela da RSSSF dos 14 clubes (critério da D-98; pendência de fonte de 25/12/2026); 1 placar(es) com uma fonte contra; 0 datas com duas fontes iguais, 113 com uma, 69 sem data.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: sem data Terengganu 0-0 Sabah (Wikipédia 3-0).

### 2012

- Formato: pontos corridos, 14 clubes.
- Jogos: Wikipédia.
- jogos de 2012 pelas fontes novas (as matrizes de resultados da Wikipédia en e ms, as caixas de jogo da ms (data, hora e placar) e o calendário do transfermarkt (saison 2011)): os 182 refazem a tabela da RSSSF dos 14 clubes (critério da D-98; pendência de fonte de 25/12/2026); 7 placar(es) com uma fonte contra; 179 datas com duas fontes iguais, 3 com uma, 0 sem data; 18 data(s) com uma fonte contra.
- autores dos gols de 171 jogos e público de 69 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2012; 182 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- autores: 8 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (5 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- Wikipédia: 182 placares iguais, 0 diferentes.
- Wikipédia ms: 182 placares iguais, 0 diferentes.

### 2013

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Perak 7º e PKNS 8º, pelos pontos (29 e 28) e pela Wikipédia en; a RSSSF inverte os dois.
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
- autores dos gols de 11 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2015; 132 placares iguais, 0 diferentes); em 112 os gols da página não somam o placar; autores dos gols de 111 jogos e público de 122 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2016; 131 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- autores: 19 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (10 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam).
- RSSSF: 131 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Wikipédia ms: 131 placares iguais, 0 diferentes.

### 2017

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Kelantan x Melaka United (2017-01-21): corrigido: a RSSSF (malay2017) e o transfermarkt dão 21/02/2017; o ogol dá 21/01/2017.
- Kelantan x Johor Darul Ta'zim (2017-04-21): corrigido: a RSSSF (malay2017) e o transfermarkt dão 12/04/2017; o ogol dá 21/04/2017.
- PKNS x Kedah Darul Aman (2017-05-09): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três.
- Sarawak x Selangor (2017-05-09): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três.
- Kedah Darul Aman x Johor Darul Ta'zim (2017-11-04): corrigido: a RSSSF (malay2017) e o transfermarkt dão 28/10/2017; o ogol dá 04/11/2017; o ogol dá 0-2 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-0), com o qual a tabela da RSSSF fecha.
- Kelantan x Kedah Darul Aman: placar da RSSSF (o ogol dá 1-0).
- autores dos gols de 125 jogos e público de 129 pelo transfermarkt (páginas de rodada, saison_id 2016; 132 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 1 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2017; 131 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- T-Team: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Kelantan: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 3 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Wikipédia ms: 131 placares iguais, 0 diferentes.
- Diferenças: 2017-02-18 T-Team 2-2 PKNS (Wikipédia 2-1); 2017-07-11 T-Team 3-1 Kelantan (Wikipédia 1-3); 2017-07-26 Penang 2-0 Sri Pahang (Wikipédia 0-2).
- Artilheiro: Mohammed Ghaddar (Kelantan), 23.

### 2018

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- PKNS x Kelantan (2018-03-17): corrigido: a RSSSF (malay2018) e o transfermarkt dão 09/03/2018; o ogol dá 17/03/2018; o ogol dá 4-1 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (1-0), com o qual a tabela da RSSSF fecha.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- autores dos gols de 127 jogos e público de 10 pelo transfermarkt (páginas de rodada, saison_id 2017; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Diferenças: 2018-06-26 Kedah Darul Aman 2-0 PKNS (Wikipédia 2-1).
- Artilheiro: Rufino Segovia (Selangor), 19.

### 2019

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Johor Darul Ta'zim x PKNS (2019-04-20): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2019) dão 20/04/2019; a RSSSF (malay2019) dá 19/04/2019: fica a data das três.
- PKNP x Perak (2019-04-30): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 27/04/2019; o ogol dá 30/04/2019; o ogol dá 0-0 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-4), com o qual a tabela da RSSSF fecha.
- Petaling Jaya City x Perak (2019-06-16): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 14/06/2019; o ogol dá 16/06/2019.
- Johor Darul Ta'zim x Petaling Jaya City (2019-07-10): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 16/07/2019; o ogol dá 10/07/2019.
- 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 125 jogos e público de 127 pelo transfermarkt (páginas de rodada, saison_id 2018; 132 placares iguais, 0 diferentes); em 3 os gols da página não somam o placar (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Diferenças: 2019-02-22 Kuala Lumpur City 0-1 Terengganu (Wikipédia 1-0).
- Artilheiro: Kpah Sherman (PKNS), 14.

### 2020

- Formato: pontos corridos, 12 clubes (interrompida; jogos até a parada).
- Jogos: ogol.
- temporada interrompida pela covid: 11 rodadas de 22, com a tabela do dia como final (Johor Darul Ta'zim campeão).
- autores dos gols de 62 jogos e público de 1 pelo transfermarkt (páginas de rodada, saison_id 2019; 66 placares iguais, 0 diferentes); em 1 os gols da página não somam o placar (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- PDRM: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 65 placares iguais, 0 diferentes.
- Wikipédia: 64 placares iguais, 1 diferentes.
- transfermarkt: 66 placares iguais, 0 diferentes.
- Diferenças: 2020-09-19 UiTM 2-1 Terengganu (Wikipédia 3-1).
- Artilheiro: Ifedayo Olusegun (Selangor), 12.

### 2021

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- autores dos gols de 124 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2020; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 131 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Diferenças: 2021-08-25 Petaling Jaya City 1-4 Kedah Darul Aman (Wikipédia 1-5).
- Artilheiro: Ifedayo Olusegun (Selangor), 26.

### 2022

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 124 jogos e público de 132 pelo transfermarkt (páginas de rodada, saison_id 2021; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- RSSSF: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.
- Artilheiro: Bergson da Silva (Johor Darul Ta'zim), 29.

### 2023

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- artilheiro pela Wikipédia en (lista da MFL) e pela Wikipédia ms: Ayron del Valle 23 (D-75); a soma dos autores do transfermarkt (625 de 625 gols) e a lista do transfermarkt dão 22.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- autores dos gols de 175 jogos e público de 182 pelo transfermarkt (páginas de rodada, saison_id 2022; 182 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 177 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Ayron del Valle (Selangor), 23.

### 2024/25

- Formato: pontos corridos, 13 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- autores dos gols de 150 jogos e público de 155 pelo transfermarkt (páginas de rodada, saison_id 2024; 156 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 0 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2024-25; 155 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- Kuala Lumpur City: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Kedah Darul Aman: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 155 placares iguais, 0 diferentes.
- Wikipédia: 154 placares iguais, 1 diferentes.
- transfermarkt: 156 placares iguais, 0 diferentes.
- Wikipédia ms: 155 placares iguais, 0 diferentes.
- Diferenças: 2025-02-07 Kelantan The Real Warriors 1-6 Penang (Wikipédia 0-3).
- Artilheiro: Bergson da Silva (Johor Darul Ta'zim), 32.

### 2025/26

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- autores dos gols de 149 jogos e público de 50 pelo transfermarkt (páginas de rodada, saison_id 2025; 156 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 0 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2025-26; 155 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar).
- Wikipédia: 128 placares iguais, 0 diferentes.
- transfermarkt: 156 placares iguais, 0 diferentes.
- Wikipédia ms: 155 placares iguais, 0 diferentes.
- Artilheiro: Bergson da Silva (Johor Darul Ta'zim), 27.

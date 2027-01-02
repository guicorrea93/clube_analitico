# Campeonato Iemenita (1ª divisão) — coleta de dados

Gerado por `python coleta/yem-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/yem-1/pacote/`.

**Edições:** 26. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga do Iêmen unificado, de 1990/91 a
2023/24, as 26 edições da lista de campeões da RSSSF, `yemenchamp.html`, "Number of Wins (25; since 1990)": os 25
campeões e **2014/15 sem campeão**, abandonada pela guerra civil, com a tabela do abandono). Não houve liga em 1992/93,
1995/96, de 2015 a 2019, em 2020/21, 2022/23 e 2024/25. Campeão: a lista da RSSSF (a Wikipédia bate nos 25). Vice e 3º:
a tabela final ou o mata-mata, conferidos com a lista de campeões da Wikipédia. Títulos: Al-Ahli de Sanaa 7, Al-Wahda de Sanaa 4, Al-Sha'ab de Ibb 3, Al-Saqr 3, Al-Tilal 2, Al-Hilal de Hodeida 2, Al-Urooba de Zabid 1, Al-Yarmuk Al-Rawda 1, Al-Sha'ab Hadramaut 1, Fahman 1.

Decisões do Guilherme (23/12/2026):
- a **2025/26**, suspensa desde 04/10/2026 pela volta da guerra, fica fora (entra quando acabar ou for encerrada);
- **2019/20** (YFA Tournament, o Al-Sha'ab Hadramaut campeão nos pênaltis) é oficial, em duas fases: a classificatória
  regional (só as tabelas e os desempates do 1º lugar) e a fase final de Seiyun (grupos e mata-mata);
- **rótulos da RSSSF** ("2002", "2005", "2006", "2007", "2019/20", "2021"); o da Wikipédia (2001–02, 2004–05, 2005–06,
  2006–07, 2020, 2021–22) fica na observação da edição;
- os **jogos anulados** dos clubes excluídos (os três de Áden em 2021; o Al-Saqr e o Al-Taliya de Taiz em 2023/24) ficam
  fora, com a exclusão na observação;
- o **desempate do título** de 2011/12 (Al-Sha'ab de Ibb 3-2 Al-Ittihad de Ibb) é uma fase própria, como no Kuwait;
- os títulos do Iêmen do Norte e do Sul (até 1989/90) ficam só na observação da competição.

O que há em cada período:
- só a tabela, com 1 ou 2 resultados soltos: 1991/92, 1993/94, 1994/95, 1996/97; 1997/98 com 7 jogos; 2010/11 sem
  jogos; 2011/12 só com o desempate do título;
- jogos sem a data de cada jogo (a RSSSF dá o intervalo dos dias da rodada; ficam sem data, com "data entre 4 e 5/12 (a
  página dá só o intervalo)", D-228): a maior parte de 1998/99, 1999/2000, 2002/03 e 2003/04; jogos com data de 2000/01
  e de 2002 a 2014/15, 2021 e 2023/24;
- jogos incompletos: 1998/99 (139 dos 182), 2000/01 (119 dos 240) e 2002 (167 dos 182), os outros sem resultado na
  RSSSF ("-", "ppd");
- autores dos gols em 2002/03 (alguns), 2003/04 e 2005;
- em fases: 1990/91 (4 grupos só com as tabelas, semifinais, 3º lugar e final em ida e volta), 1999/2000 (2 grupos e o
  playoff do título), 2019/20 (fase regional e fase final), 2021 (2 grupos, semifinais, 3º lugar e final) e 2023/24 (2
  grupos e o "Golden Square"); desempates do título em 2011/12 e do 2º lugar em 2007/08. A ordem nas edições em fases:
  a fase alcançada (D-02, D-263) e, entre os eliminados na mesma fase, os pontos da última fase de liga que todos
  jogaram (por jogo só com grupos de tamanhos diferentes: a fase classificatória de 2019/20; D-247), o saldo e os gols pró.

**Fora do pacote:** as copas (President Cup, Unity Cup, September 26 Cup, Super Cup, Naseem, Tourism, Ali Mohsen
Al-Muraisi Cup...), a 2ª divisão, a repescagem ("Relegation Playoff" de 1999/2000, 2005, 2007 e 2021), as ligas
regionais (Aden Premier League, Sanaa League, Queen Belquis League, os torneios de 2020) e as ligas do Norte, do Sul e
de Áden colonial; os jogos sem resultado ("-", "ppd", "n/p" anulado, "bye"). Os dois resultados sem placar da liga
(1997/98, 19ª rodada: "bt" e "drw") entram com `vit_m` e `emp`, os gols vazios (código comum (a), 02/01/2027).

**Fontes:** RSSSF (`data/coleta/yem-1/rsssf/`, pasta `tablesy/`: a lista de campeões e as 26 páginas de temporada, de
`yemen91.html` a `yemen2024.html`; a `yemen2022.html` é a liga de 2021); ogol (competição "campeonato-do-iemen", id
3339: jogos só na final de 1999/2000, na final de 2019/20, em 2021, rótulo "2020/21", e em 2023/24; as outras edições
vêm vazias; em `data/coleta/yem-1/ogol/` e `data/cache/ogol-yem-1/`); Wikipédia em inglês (o artigo da liga, com os
campeões, vices, 3º e artilheiros; os artigos das temporadas, com a tabela, parcial em 1998-99, 2000-01 e 2002; os
artigos dos clubes, em `data/coleta/yem-1/wikipedia/clubes/`).

**Clubes:** 51, todos do Iêmen. Nome da RSSSF, com hífen no "Al-"; com a cidade em português quando o nome se
repete no país ou já existe em outro país (Al-Ahli de Sanaa, de Taiz, de Hodeida e de Ghayl Ba Wazir; Al-Wahda de Sanaa
e de Áden; Al-Sha'ab de Ibb e de Sanaa; Al-Hilal de Hodeida; Al-Ittihad de Ibb; Al-Taliya de Taiz e de Lahij; Al-Shorta,
Al-Minaa de Áden...); os clubes da fase regional de 2019/20 com a cidade que o YemSport (a fonte da RSSSF) põe no nome
(Al-Ain de Abyan, Al-Intilaq de Lahij, Al-Fath de Dhamar, Al-Tadamun de Al-Qaida; decisão do Guilherme de 24/12/2026).
Identidade pela regra D-29 a (motivos no `coleta/yem-1/clubes_yem.py`):
Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa); Al-Shula = Al-Shoala = Shula; 22 May = May 22; Al-Tadamun Hadramaut = Al-Tadamon
(Mukalla); Al-Samoon = Al-Samoun (Shihr) (a confirmar); Al-Salam de Al-Garfa = o Al-Salam do grupo de Mukalla de 2019/20
(confirmado pelo YemSport); Al-Nasir de Al-Dhale = o "Al-Nasr (Aden)" da RSSSF no grupo Aden 2 de 2019/20 (o YemSport:
"Nasr Al-Dhale"; decisão do Guilherme de 24/12/2026); separados: Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (a Wikipédia liga o primeiro ao artigo do segundo
em quatro temporadas, um erro: os dois estão na tabela de 2000/01), Al-Mukalla ≠ Al-Sha'ab Hadramaut.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados e de clubes excluídos ficam de fora, e o
excluído fica no fim da classificação, sem posição e sem números, como rebaixado quando a vaga dele foi para a 2ª divisão (2010/11 e
2023/24; código comum (e), 02/01/2027; os de Áden de 2021, que saíram para a liga de Áden, não). Jogos: a RSSSF; o ogol só confere. O mando é o da lista da RSSSF; quando ela põe o mesmo clube
em casa nos dois jogos do par, fica a lista, com a nota (não há matriz de resultados). Correções com prova em
`coleta/yem-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases,
a final, o 3º lugar, os semifinalistas e depois cada fase (os números somam as tabelas das fases de grupos). Pontos por
vitória tirados da tabela (2 até 1993/94, 3 depois). Rebaixado: o marcado na tabela, os que perderam a repescagem
(1999/2000, 2005, 2007 e 2021) e, em 1990/91, os 4 últimos de cada grupo, que jogaram a 2ª divisão de 1991/92 ("bottom-4
of each group played 2nd level 1991/92", como a D-113). Artilheiro (D-75, duas fontes que se conferem): o da lista de
campeões da Wikipédia conferido com a lista de artilheiros da RSSSF (yementops, 1991/92 a 2002/03), com a página da
temporada (2003/04) ou com o national-football-teams.com (2005 e 2006; D-324); 1990/91 e 2007 a
2011/12 sem artilheiro (só a Wikipédia, ou as fontes não se conferem).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol.

**Edições sem jogos:** 1 (2010/11).

**Resumo:** 2526 jogos, 862 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1990/91 | 32 | 8 | 22 | 0 | RSSSF | Al-Tilal | Al-Minaa de Áden |
| 1991/92 | 16 | 1 | 10 | 0 | RSSSF | Al-Ahli de Sanaa | Al-Tilal |
| 1993/94 | 14 | 1 | 7 | 0 | RSSSF | Al-Ahli de Sanaa | Hassan Abyan |
| 1994/95 | 12 | 2 | 8 | 0 | RSSSF | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 1996/97 | 12 | 2 | 4 | 0 | RSSSF | Al-Wahda de Sanaa | Al-Tilal |
| 1997/98 | 12 | 9 | 15 | 0 | RSSSF | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 1998/99 | 14 | 139 | 368 | 0 | RSSSF | Al-Ahli de Sanaa | Al-Wahda de Sanaa |
| 1999/00 | 16 | 120 | 295 | 0 | RSSSF | Al-Ahli de Sanaa | Al-Taliya de Taiz |
| 2000/01 | 16 | 119 | 275 | 0 | RSSSF | Al-Ahli de Sanaa | Al-Sha'ab de Ibb |
| 2002 | 14 | 167 | 397 | 0 | RSSSF | Al-Wahda de Sanaa | Al-Ahli de Sanaa |
| 2002/03 | 12 | 132 | 314 | 103 | RSSSF | Al-Sha'ab de Ibb | Al-Tilal |
| 2003/04 | 12 | 132 | 335 | 302 | RSSSF | Al-Sha'ab de Ibb | Al-Ahli de Sanaa |
| 2005 | 14 | 182 | 490 | 457 | RSSSF | Al-Tilal | Al-Saqr |
| 2006 | 14 | 182 | 503 | 0 | RSSSF | Al-Saqr | Al-Sha'ab de Ibb |
| 2007 | 14 | 182 | 410 | 0 | RSSSF | Al-Ahli de Sanaa | Hassan Abyan |
| 2007/08 | 14 | 183 | 403 | 0 | RSSSF | Al-Hilal de Hodeida | Al-Ahli de Sanaa |
| 2008/09 | 14 | 182 | 375 | 0 | RSSSF | Al-Hilal de Hodeida | Al-Ahli de Sanaa |
| 2009/10 | 14 | 182 | 422 | 0 | RSSSF | Al-Saqr | Al-Tilal |
| 2010/11 | 11 | 0 | 0 | 0 | nenhuma | Al-Urooba de Zabid | Al-Tilal |
| 2011/12 | 14 | 1 | 5 | 0 | RSSSF | Al-Sha'ab de Ibb | Al-Ittihad de Ibb |
| 2013 | 14 | 182 | 445 | 0 | RSSSF | Al-Yarmuk Al-Rawda | Al-Sha'ab Hadramaut |
| 2013/14 | 14 | 182 | 421 | 0 | RSSSF | Al-Saqr | Al-Ahli de Sanaa |
| 2014/15 | 14 | 110 | 269 | 0 | RSSSF | — | — |
| 2019/20 | 34 | 6 | 9 | 0 | RSSSF | Al-Sha'ab Hadramaut | Al-Wahda de Áden |
| 2021 | 11 | 54 | 115 | 0 | RSSSF | Fahman | Al-Wahda de Sanaa |
| 2023/24 | 12 | 66 | 151 | 0 | RSSSF | Al-Ahli de Sanaa | Al-Tadamun Hadramaut |

## Conferência e observações, edição a edição

### 1990/91

- Formato: 4 grupos de 8 em turno e returno (só as tabelas), as semifinais, a disputa do 3º lugar e a final dos campeões dos grupos, em ida e volta.
- Jogos: RSSSF.
- primeira liga do Iêmen unificado: 16 clubes do Norte e 16 do Sul em 4 grupos de 8 (4 de cada lado em cada grupo; jogados de 01/11/1990 a 15/03/1991; a RSSSF só tem as tabelas), os campeões dos grupos nas semifinais, a disputa do 3º lugar e a final em ida e volta; os 4 primeiros de cada grupo formaram a 1ª divisão de 1991/92.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; a yementops começa em 1991/92).

### 1991/92

- Formato: pontos corridos, 16 clubes (1 dos 240 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e um resultado solto ("Tilal Aden 9-1 Samoun", a maior goleada); temporada de 14/11/1991 a 25/09/1992; 2 pontos por vitória.
- Artilheiro: Sharaf Mahfood (Al-Tilal), 30.

### 1993/94

- Formato: pontos corridos, 14 clubes (1 dos 182 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e um resultado solto ("Shamsan Aden 7-0 Al-Shaab Sanaa", a maior goleada); temporada de 26/08/1993 a 12/11/1994; 2 pontos por vitória; não houve liga em 1992/93.
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.
- Artilheiro: Mohammad Al-Azazy (Al-Zohra), 19.

### 1994/95

- Formato: pontos corridos, 12 clubes (2 dos 132 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e dois resultados soltos; primeira temporada com 3 pontos por vitória ("introduction of 3 points/win"); de 13/04/1995 a 30/09/1995.
- tabela da Wikipédia: 12 linhas iguais à tabela da RSSSF, 0 diferentes.
- Artilheiro: Jiab Bashafaay (Hassan Abyan), 25.

### 1996/97

- Formato: pontos corridos, 12 clubes (2 dos 132 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e dois jogos da última rodada ("Final Round"); de 05/09/1996 a 14/03/1997; não houve liga em 1995/96 (só a copa).
- Artilheiro: Jameel Al-Maktry (Shamsan), 21.

### 1997/98

- Formato: pontos corridos, 12 clubes (7 dos 132 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e 9 jogos (a abertura, um jogo de fevereiro, os 5 da 18ª rodada e 2 da 19ª); os da 19ª vêm só com o resultado ("bt", "drw"), sem o placar: entram como vitória ou empate sem placar (código comum (a), 02/01/2027).
- a tabela da Wikipédia difere em 10 das 12 linhas (outra versão da tabela final, que põe o Al-Shula em 3º, como a lista de campeões dela; a RSSSF põe o Al-Sha'ab de Ibb): fica a da RSSSF, a fonte das tabelas de todas as temporadas; a RSSSF não tem os jogos para decidir.
- a lista de campeões da Wikipédia põe o Al-Shula como 3º; a tabela da RSSSF dá o Al-Sha'ab de Ibb (3º).
- correção na página da RSSSF: 1ª rodada, Al-Ahli de Sanaa 1-1 Al-Sha'ab de Ibb: a nota da disputa de pênaltis (sem valor na tabela) vem na linha de baixo, entre colchetes, no lugar dos autores; passa para a observação do jogo.
- tabela da Wikipédia: 2 linhas iguais à tabela da RSSSF, 10 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Wahda de Sanaa: 22 16-2-4 55-21 x 22 15-3-4 56-21; tabela RSSSF x Wikipédia, Al-Ahli de Sanaa: 22 14-4-4 46-13 x 22 14-5-3 46-13; tabela RSSSF x Wikipédia, Al-Sha'ab de Ibb: 22 14-3-5 44-25 x 22 13-4-5 42-26; tabela RSSSF x Wikipédia, Hassan Abyan: 22 13-3-6 41-25 x 22 12-4-6 37-26; tabela RSSSF x Wikipédia, Al-Shula: 22 12-5-5 42-32 x 22 13-5-4 46-28; tabela RSSSF x Wikipédia, Al-Sha'ab Hadramaut: 22 7-7-8 34-41 x 22 7-7-8 35-38; tabela RSSSF x Wikipédia, Al-Ittihad de Ibb: 22 7-5-10 28-32 x 22 7-5-10 28-33; tabela RSSSF x Wikipédia, Al-Zohra: 22 7-3-12 26-34 x 22 7-3-12 27-33; tabela RSSSF x Wikipédia, Al-Taliya de Taiz: 22 5-3-14 25-56 x 22 5-3-14 23-56; tabela RSSSF x Wikipédia, Al-Ahli de Hodeida: 22 3-7-12 16-32 x 22 3-7-12 15-31.
- Artilheiro: Adel Al-Salimi (Al-Ahli de Sanaa), 20.

### 1998/99

- Formato: pontos corridos, 14 clubes (139 dos 182 jogos).
- Jogos: RSSSF.
- a RSSSF tem todas as rodadas, mas 31 jogos vêm sem o resultado ("-" e "ppd", da 14ª rodada em diante); a maior parte das rodadas só com o intervalo dos dias ("[Dec 4,5]"), sem a data de cada jogo.
- 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- a tabela da Wikipédia é parcial (138 jogos; a da RSSSF tem 182): não confere.
- Artilheiro: Fathi Jabir (Al-Tilal), 22.

### 1999/00

- Formato: dois grupos de 8 em turno e returno e o playoff do título dos 2 primeiros de cada grupo (semifinais, disputa do 3º lugar e final, em ida e volta).
- Jogos: RSSSF.
- os 2 últimos de cada grupo jogaram a repescagem ("Relegation Playoffs", 23/04/2000: Hassan Abyan 2-1 Shamsan e Al-Sharara 0-3 Al-Sha'ab de Sanaa), que fica de fora; o Al-Sharara e o Shamsan caíram; a maior parte das rodadas só com o intervalo dos dias, sem a data de cada jogo.
- 4 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- a Wikipédia chama a temporada de 1999–2000.
- correção na página da RSSSF: 4ª rodada, grupo 1: "Sha'ab  S" com dois espaços (o Al-Sha'ab de Sanaa, o único Sha'ab do grupo 1).
- ogol: 2 placares iguais, 0 diferentes.
- Artilheiro: Adel Al-Salimi (Al-Ahli de Sanaa), 17.

### 2000/01

- Formato: pontos corridos, 16 clubes (119 dos 240 jogos).
- Jogos: RSSSF.
- a RSSSF tem as rodadas 1 a 15 (com jogos adiados, "ppd") e jogos soltos das rodadas 16 a 18 e 24: 119 dos 240 jogos; o Al-Wahda de Sanaa perdeu 4 pontos ("[-4]" na tabela).
- a tabela da Wikipédia é parcial (107 jogos; a da RSSSF tem 240): não confere.
- Al-Wahda de Sanaa: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Ali Al-Nono (Al-Ahli de Sanaa), 24.

### 2002

- Formato: pontos corridos, 14 clubes (167 dos 182 jogos).
- Jogos: RSSSF.
- a RSSSF tem todas as rodadas, mas 15 jogos vêm sem o resultado ("-").
- 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- a tabela da Wikipédia é parcial (167 jogos; a da RSSSF tem 182): não confere.
- a Wikipédia chama a temporada de 2001–02.
- a lista de campeões da Wikipédia põe o Al-Hilal de Hodeida como 3º; a tabela da RSSSF dá o Al-Sha'ab de Ibb (3º).
- Artilheiro: Adel Al-Salimi (Al-Ahli de Sanaa), 18.

### 2002/03

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF do Al-Ahli de Sanaa (7-8-7, 22-20) e do Al-Ahli de Hodeida (5-9-8, 22-29) fecha com os jogos se o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada for 1-0; a lista da rodada dá 0-1 (o placar invertido) e não há outra fonte com o jogo: fica o placar da lista.
- 28 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- correção na página da RSSSF: o nome do autor com "_" no lugar do hífen (erro de digitação).
- 4 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Ahmed al-Zary -> Ahmad al-Zary; Ashraf Muhsim -> Ashraf Muhsin; Khalid bin Braik -> Khalid Bin Brik; Muhsin Abdul Raqeeb -> Muhsim Abdul Raqeeb).
- tabela da Wikipédia: 12 linhas iguais à tabela da RSSSF, 0 diferentes.
- Diferenças: tabela, Al-Ahli de Sanaa: RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 8, 'derrotas': 7, 'gols_pro': 22, 'gols_contra': 20}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 8, 'derrotas': 6, 'gols_pro': 23, 'gols_contra': 19}; tabela, Al-Ahli de Hodeida: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 9, 'derrotas': 8, 'gols_pro': 22, 'gols_contra': 29}, jogos {'jogos': 22, 'vitorias': 4, 'empates': 9, 'derrotas': 9, 'gols_pro': 21, 'gols_contra': 30}.
- Artilheiro: Fekri Al-Hubaishi (Al-Sha'ab de Ibb), 13.

### 2003/04

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 3 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- 10 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Ahmad S. Amwas -> Ahmad Amwas; Fikri al-Habish -> Fikri al-Habishi; Ihad al-Nazili -> Ihab al-Nazili; Jamal al-Aulaki -> Jamal al-Awlaki; Jamal al-Ulaki -> Jamal al-Awlaki; Mahda al-Taweel -> Mahdi al-Taweel; Saeed A. al-Hamikani -> Saeed al-Hamikani; Salih bin Rabiya -> Salih Bin Rabia).
- tabela da Wikipédia: 12 linhas iguais à tabela da RSSSF, 0 diferentes.
- Artilheiro: Yordanos Abay (Al-Saqr), 15.

### 2005

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o 10º e o 11º (Al-Wahda de Sanaa e Al-Yarmuk Al-Rawda) jogaram a repescagem ("Relegation Playoff", 19/08/2005: Al-Yarmuk Al-Rawda 3-1 Al-Wahda de Sanaa), que fica de fora; o Al-Wahda de Sanaa caiu.
- 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- a Wikipédia chama a temporada de 2004–05.
- correção na página da RSSSF: 17ª rodada: "Shabab H" é o Al-Sha'ab Hadramaut ("Sha'ab H" nas outras rodadas); com o "Shabab", o Shabab Al-Jeel ficaria com 27 jogos e o Al-Sha'ab Hadramaut com 25, e com o Al-Sha'ab Hadramaut as duas linhas da tabela da RSSSF fecham (26 jogos cada).
- 18 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Abdul al-Idrisi -> Abdu al-Idrisi; Aziz al-Zuraki -> Aziz al-Zuraiki; Fuwad Ankad -> Fuad Ankad; Haitham al-Asbah -> Haitham al-Asbahi; Himiar al-Masri -> Hamiar al-Masri; Ihad al-Nazili -> Ihab al-Nazili; Jamil al-Surahi -> Jamil al-Suraihi; Mazin Abul Raqib -> Mazin Abdul Raqib; Muhammad Ramada -> Muhammad Ramadan; Nuhanad Rajih -> Muhanad Rajih; Sami Jaim -> Sami Juaim; Talal Muhmmad -> Talal Muhammad; Tarik Fauz -> Tarik Fawz; Walid Sawaid -> Walid Swaid).
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.
- Artilheiro: Yordanos Abay (Al-Saqr), 16.

### 2006

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- os 4 jogos da 1ª rodada em que um dos clubes não compareceu ("dns") foram dados (3-0 ou 0-3); o Al-Taawun x Shabab Al-Jeel tinha sido dado como 1-3 ("earlier reported 1-3").
- 4 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- a Wikipédia chama a temporada de 2005–06.
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.
- Artilheiro: Fekri Al-Hubaishi (Al-Sha'ab de Ibb), 26.

### 2007

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o 10º e o 11º (Al-Tilal e Al-Wahda de Sanaa) jogaram a repescagem ("Relegation Playoff", 04/08/2007: 1-1 e 1-3 nos pênaltis para o Al-Wahda de Sanaa), que fica de fora; o Al-Tilal caiu ("NB: Al-Tilal relegated").
- a tabela da Wikipédia difere em 1 gol em 4 linhas: fica a da RSSSF, que fecha com os jogos.
- a Wikipédia chama a temporada de 2006–07.
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; procurado em 30/12/2026 no national-football-teams.com, que não dá gols ao Al-Hilal de Hodeida de 2007).
- tabela da Wikipédia: 10 linhas iguais à tabela da RSSSF, 4 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Sha'ab Hadramaut: 26 11-4-11 27-27 x 26 11-4-11 27-28; tabela RSSSF x Wikipédia, Al-Tilal: 26 8-10-8 30-23 x 26 8-10-8 29-23; tabela RSSSF x Wikipédia, Al-Ittihad de Ibb: 26 8-9-9 27-28 x 26 8-9-9 27-27; tabela RSSSF x Wikipédia, Al-Shabab de Al-Bayda: 26 5-7-14 27-45 x 26 5-7-14 28-45.

### 2007/08

- Formato: pontos corridos, 14 clubes, com desempate do 2º lugar.
- Jogos: RSSSF.
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com dá 15 gols ao Ali Al-Nono em 2007/08, e não 11: as fontes não se conferem).
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2008/09

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Ahli de Sanaa de 2008/09 não tem o Lomi Antita).
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Saqr de 2009/10 não tem gols).
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Al-Rasheed de Taiz, o Al-Saqr e o Hassan Abyan foram excluídos ("excluded"): ficam no fim da classificação, sem posição e sem números, como rebaixados (não jogaram a 1ª divisão de 2011/12: o Al-Saqr e o Al-Rasheed de Taiz voltaram a subir da 2ª divisão no fim dela, "Promoted" na RSSSF yemen2012); a RSSSF só tem a tabela final, sem os jogos.
- a tabela da Wikipédia difere em 1 gol em 2 linhas (o Al-Ahli de Sanaa e o Al-Sha'ab de Ibb): fica a da RSSSF (sem jogos para decidir).
- fora da tabela: Al-Rasheed de Taiz (RSSSF: "excluded"; os jogos dele foram anulados).
- fora da tabela: Al-Saqr (RSSSF: "excluded"; os jogos dele foram anulados).
- fora da tabela: Hassan Abyan (RSSSF: "excluded"; os jogos dele foram anulados).
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada, com 14 gols ao Tesfaye Tafese; a tabela "Top scorers by season" do mesmo artigo e o national-football-teams.com dão 15: as fontes não se conferem).
- tabela da Wikipédia: 9 linhas iguais à tabela da RSSSF, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Ahli de Sanaa: 20 9-4-7 27-17 x 20 9-4-7 26-17; tabela RSSSF x Wikipédia, Al-Sha'ab de Ibb: 20 6-6-8 15-23 x 20 6-6-8 15-22.

### 2011/12

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- a RSSSF só tem a tabela final e o desempate do título entre o Al-Sha'ab de Ibb e o Al-Ittihad de Ibb (48 pontos), em 25/07/2012: 3-2 para o Al-Sha'ab; não houve liga em 2012 (a seguinte é a de 2013).
- artilheiro fora (D-75: só a lista de campeões da Wikipédia o dá; a RSSSF não tem a lista dessa temporada; o national-football-teams.com do Al-Urooba de 2011/12 não tem gols).
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2013

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- primeira temporada de ano civil depois da 2011/12.
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia difere em 7 linhas (de 1 a 2 resultados): fica a da RSSSF, que fecha com os jogos.
- correção na página da RSSSF: "[Mar301]" é a data 30 de março (erro de digitação): sem a troca, ela virava os autores do jogo de cima e o Al-Ahli de Sanaa 2-1 Al-Yarmuk Al-Rawda ficava com a data de 29 de março.
- tabela da Wikipédia: 7 linhas iguais à tabela da RSSSF, 7 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Tilal: 26 12-7-7 41-23 x 26 12-7-7 41-24; tabela RSSSF x Wikipédia, Al-Urooba de Zabid: 26 10-10-6 22-15 x 26 9-11-6 21-15; tabela RSSSF x Wikipédia, Al-Ittihad de Ibb: 26 10-10-6 31-30 x 26 11-9-6 32-30; tabela RSSSF x Wikipédia, Al-Yarmuk Al-Rawda: 26 10-8-8 38-28 x 26 10-7-9 38-29; tabela RSSSF x Wikipédia, Al-Sha'ab de Ibb: 26 9-6-11 29-30 x 26 8-7-11 28-30; tabela RSSSF x Wikipédia, Al-Ahli de Taiz: 26 3-8-15 17-36 x 26 3-8-15 18-36; tabela RSSSF x Wikipédia, 22 May: 26 3-5-18 22-54 x 26 3-7-16 22-52.

### 2014/15

- Formato: pontos corridos, 14 clubes (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- a liga parou em janeiro de 2015 pela guerra civil ("league interrupted in Jan 2015 due to civil unrest and subsequently abandoned"); a tabela é a do abandono (de 14 a 17 jogos por clube); de 2015 a 2019 não houve liga.
- 1 par(es) com o mesmo mandante nos dois jogos na lista da RSSSF (o mando fica o da lista).
- sem campeão: a liga parou em janeiro de 2015 pela guerra civil e foi abandonada (RSSSF: "abandoned due to civil war"; a Wikipédia: "Cancelled"); a classificação é a tabela no momento do abandono.
- tabela da Wikipédia: 14 linhas iguais à tabela da RSSSF, 0 diferentes.

### 2019/20

- Formato: fase classificatória regional em 8 grupos por cidade (só as tabelas; desempates do 1º lugar em três grupos) e a fase final em Seiyun: dois grupos de 4 (só as tabelas), as semifinais e a final.
- Jogos: RSSSF.
- YFA Tournament, o primeiro torneio nacional desde o começo da guerra civil (decisão do Guilherme de 23/12/2026: oficial, em duas fases); a fase classificatória regional (de 11/07 a 01/10/2019) só com as tabelas (com menos jogos que o turno completo em alguns grupos) e os 3 desempates do 1º lugar, sem a data; a fase final no Estádio Olímpico de Seiyun (12 a 26/01/2020): os grupos só com as tabelas, as semifinais e a final (0-0 na prorrogação, 3-2 nos pênaltis; público de 40.000); o ogol só tem a final.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- a Wikipédia chama a temporada de 2020.
- ogol: 1 placares iguais, 0 diferentes.

### 2021

- Formato: dois grupos (7 clubes em Seiyun, 7 em Ataq; os três de Áden excluídos) em turno e returno, as semifinais, a disputa do 3º lugar e a final, em Seiyun.
- Jogos: RSSSF.
- a liga voltou com os 14 clubes de 2014/15, em dois grupos (em Seiyun e em Ataq), de 15/09 a 17/11/2021; os três clubes de Áden (Al-Tilal, Al-Shula e Al-Wahda de Áden) faltaram aos dois primeiros jogos, foram excluídos e formaram uma liga local: os jogos deles ("n/p", anulados) ficam de fora (decisão do Guilherme); a repescagem Shabab Al-Jeel 2-2 Al-Sha'ab de Ibb (3-4 nos pênaltis, 11/11) fica de fora; o Fahman foi campeão nos pênaltis (0-0, 4-2) sobre o Al-Wahda de Sanaa; a página da RSSSF se chama 2021/22 e o ogol, 2020/21.
- Primeira fase: Al-Tilal fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados).
- Primeira fase: Al-Shula fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados).
- Primeira fase: Al-Wahda de Áden fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- a Wikipédia chama a temporada de 2021–22.
- ogol: 54 placares iguais, 0 diferentes.

### 2023/24

- Formato: dois grupos de 7 (um excluído em cada) em turno e returno e o "Golden Square" dos 2 primeiros de cada grupo: as semifinais em ida e volta, a disputa do 3º lugar e a final.
- Jogos: RSSSF.
- dois grupos (jogos em Sanaa e em Seiyun) de outubro de 2023 a janeiro de 2024; o Al-Saqr (grupo 1) e o Al-Taliya de Taiz (grupo 2) foram excluídos depois de faltar a dois jogos ("excluded after two no-shows"): os jogos deles ("n/p", anulados) ficam de fora (decisão do Guilherme), e eles ficam no fim da classificação, sem posição e sem números, como rebaixados; o "Golden Square" (Al-Murabae al-Dhahabi) dos 2 primeiros de cada grupo, em Mukalla e Sanaa, de 27/01 a 11/02/2024.
- o ogol dá 0-0 em quatro jogos que a RSSSF tem com outro placar (três da 12ª rodada, em 01/01/2024, e a volta da semifinal Al-Wahda de Sanaa x Al-Tadamun Hadramaut, 1-1 e pênaltis): fica a RSSSF, cujos placares fecham as tabelas dos dois grupos (o 0-0 do ogol parece o registro sem placar do jogo).
- Primeira fase: Al-Saqr fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados).
- Primeira fase: Al-Taliya de Taiz fora da tabela (RSSSF: "excluded after two no-shows"; os jogos dele foram anulados).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró, também no mesmo grupo (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- ogol: 48 placares iguais, 4 diferentes.
- Diferenças: 2024-01-01 Al-Ahli de Sanaa 6-0 Al-Hilal de Hodeida (ogol 0-0); 2024-01-01 Al-Sha'ab de Ibb 1-2 Al-Sha'ab Hadramaut (ogol 0-0); 2024-01-01 Fahman 1-2 Al-Wahda de Sanaa (ogol 0-0); 2024-02-07 Al-Wahda de Sanaa 1-1 Al-Tadamun Hadramaut (ogol 0-0).

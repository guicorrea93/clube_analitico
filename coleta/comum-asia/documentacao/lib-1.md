# Campeonato Libanês (`lib-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/lib-1/pacote/`, do código `coleta/lib-1/` e do relatório `docs/coleta/lib-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 66, de 1933/34 a 2025/26; 27 sem jogos.
- **Jogos:** 5119 (5119 com placar); **gols:** 13247; **gols com autor:** 3008 (23%); **cartões:** 0.
- **Clubes:** 42; **artilheiros:** 15 edições com artilheiro (16 linhas, com empates).
- **Classificação final:** 41 edições; **tabelas publicadas guardadas para conferência:** 563 linhas.
- **No banco:** sim; **último commit do pacote:** 4e610670.
- **Observação da competição:** liga nacional desde 1933/34 (a Edmond Rubeiz Cup, em mata-mata; depois Lebanese Premier League), com muitos anos sem campeonato (a guerra civil de 1975 a 1987); de 1934/35 a 1972/73 só os campeões; 2000/01 (anulada) e 2019/20 (cancelada) sem campeão

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 66. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1933/34 a 2025/26, as 64 edições com campeão da lista da RSSSF, "Number of Wins (64)", a mesma contagem da Wikipédia, e 2000/01 e 2019/20 sem campeão). A temporada é a da Wikipédia e do ogol, com dois anos (a RSSSF usa o ano final: 1934 é a 1933/34). Campeão: a lista da RSSSF (`lebchamp.html`). Títulos: Al-Ansar de Beirute 16, Nejmeh 9, Al-Ahed 9, Homenetmen de Beirute 7, Al-Nahda de Beirute 5, Homenmen de Beirute 4, AUB 3, DPHB 3, Racing Beirut 3, Safa 3, Shabiba Mazraa 1, Tripoli SC 1. Os 3 títulos da AUB (1934/35, 1936/37, 1937/38) e 2 do Nejmeh (1972/73, 1974/75) que a RSSSF marca como "apparently unofficial" ficam oficiais (decisão do Guilherme), com a observação.

**Fontes:** RSSSF (`data/coleta/lib-1/rsssf/`, pasta `tablesl/`: as 40 páginas de temporada que a lista de campeões liga, com a tabela e as rodadas com as datas); ogol (competição "liga-libano", id 826; jogos em 2009/10, 2015/16, 2017/18, 2018/19, 2019/20, 2020/21, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26, das 66 edições do escopo; `data/coleta/lib-1/ogol/` e `data/cache/ogol-lib-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões; os artigos das temporadas de 1974/75 e de 1987/88 em diante, com a tabela e, em 2009/10, 2010/11, 2011/12 e 2020/21, a matriz de resultados; os artigos dos clubes, em `data/coleta/lib-1/wikipedia/clubes/`).

**Clubes:** 42, todos do Líbano. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC"/"Club", com a cidade quando o nome já é de um clube de outro país ou é um nome árabe comum (Al-Ansar de Beirute, Al-Nahda de Beirute, Al-Tadamon de Tiro, de Beirute e de Trípoli (Líbano), Al-Ahli de Saida, de Sarba e de Nabatieh, Al-Rayyan de Sarafand, Al-Salam de Tiro, Al-Shaala de Tiro, Al-Shabab Al-Arabi de Beirute, Homenetmen de Beirute, Homenmen de Beirute). Identidade pela regra D-29 a (motivos no `coleta/lib-1/clubes_lib.py`): Tripoli SC = Olympic Beirut = Al-Majd (troca de nome em 2001; levado de Beirute para Trípoli em 2005, um clube só com o nome e a cidade de época na observação, D-318); Sagesse = Al-Hikma = Cercle de la Sagesse; Shabab Al-Bourj = Al-Irshad (troca de nome em 2017; a confirmar); Shabab Baalbek = Al-Nabi Sheet = Bekaa SC; Jwaya = Bint Jbeil; Shabiba Mazraa = a "Jeunesse sportive" de 1962/63 (a confirmar); separados: Salam Zgharta ≠ Salam Achrafieh (a vaga comprada em 1971), Homenetmen ≠ Homenmen, os três Al-Tadamon, os quatro Al-Ahli, Al-Bourj ≠ Shabab Al-Bourj.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (1987/88, os de quem desistiu; 1989/90, os do Riyada Wal Adab; 2021/22, os do Shabab Al-Bourj na fase do título) ficam de fora; os 6 jogos manipulados de 2000/01 ficam com a derrota por 0-2 dada aos dois clubes (no placar, 0-2 ao mandante; o placar de campo e os autores na observação). Jogos: a RSSSF; a matriz da Wikipédia em 2010/11 e 2011/12; o ogol em 2025/26 (com três correções que fecham a tabela da RSSSF). O mando: o da lista da RSSSF (ela às vezes põe o mesmo clube na frente nos dois jogos do par; onde a matriz da Wikipédia tem os dois jogos, o mando sai dela). Correções com prova em `coleta/lib-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o grupo do título, os do meio e o grupo do rebaixamento. Pontos por vitória tirados da tabela (2 até 1993/94, 3 de 1994/95 em diante). Rebaixado: o marcado na tabela (e o perdedor da repescagem em 1991/92 e 1992/93), conferido contra a temporada seguinte (quem caiu e voltou depois fica com a marca e a nota, D-319). Artilheiro só com duas fontes (D-75): o que a página da RSSSF publica (15 temporadas, `explicacoes.ARTILHEIRO_RSSSF`); sem ele, a soma dos gols com autor quando ao menos 95% dos gols têm autor (2004/05); as duas conferidas com a Wikipédia en. Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, apóstrofo, hífen; "Eerol" = Erol McPharlane).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 34.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2010/11.
- **Edições sem tabela para conferir** (31): 1933/34, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1940/41, 1941/42, 1942/43, 1943/44, 1944/45, 1945/46, 1946/47, 1947/48, 1948/49, 1950/51, 1953/54, 1954/55, 1955/56, 1956/57, 1960/61, 1962/63, 1964/65, 1966/67, 1968/69, 1969/70, 1972/73, 1974/75, 1997/98, 2011/12, 2025/26.
- **Edições com menos jogos que o esperado:** 1992/93 (274 de 272), 1997/98 (161 de 182), 2011/12 (123 de 132), 2025/26 (120 de 139).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 6 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 2 | 63 | 100% | 0% | 100% | 0% | 0% | 0% | 21% | 0.0 |
| 1990s | 10 | 1795 | 96% | 0% | 100% | 0% | 0% | 0% | 15% | 0.0 |
| 2000s | 10 | 1296 | 100% | 0% | 100% | 0% | 0% | 0% | 65% | 0.0 |
| 2010s | 10 | 1194 | 79% | 0% | 79% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 770 | 100% | 15% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1933/34: 2 clubes
- 1934/35 a 1960/61:  clubes
- 1962/63: 8 clubes
- 1964/65 a 1972/73:  clubes
- 1974/75: 12 clubes
- 1987/88: 6 clubes
- 1989/90: 7 clubes
- 1990/91: 14 clubes
- 1991/92: 20 clubes
- 1992/93: 17 clubes
- 1993/94 a 1997/98: 14 clubes
- 1998/99 a 2000/01: 12 clubes
- 2001/02: 14 clubes
- 2002/03 a 2003/04: 12 clubes
- 2004/05: 11 clubes
- 2005/06: 10 clubes
- 2006/07 a 2007/08: 12 clubes
- 2008/09: 11 clubes
- 2009/10 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1933/34 a 1960/61: 
- 1962/63: 2
- 1964/65 a 1972/73: 
- 1974/75 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1933/34: Edmond Rubeiz Cup <ano>
- 1934/35 a 2025/26: Lebanese Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1933/34: mata-mata (Edmond Rubeiz Cup; só a final é conhecida)
- 1934/35 a 1960/61: só o campeão (sem a tabela nem os jogos)
- 1962/63: pontos corridos, 8 clubes (só os jogos e os pontos da tabela final)
- 1964/65 a 1972/73: só o campeão (sem a tabela nem os jogos)
- 1974/75: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1987/88: pontos corridos, 6 clubes
- 1989/90: pontos corridos, 7 clubes
- 1990/91: pontos corridos, 14 clubes
- 1991/92: primeira fase (2 grupos), disputa do 3º lugar em ida e volta, repescagem do rebaixamento em ida e volta, final em ida e volta
- 1992/93: pontos corridos, 17 clubes, com desempate do rebaixamento (jogo e jogo extra)
- 1993/94 a 1996/97: pontos corridos, 14 clubes
- 1997/98: pontos corridos, 14 clubes (jogos incompletos)
- 1998/99 a 1999/00: pontos corridos, 12 clubes
- 2000/01: pontos corridos, 12 clubes (anulada)
- 2001/02: pontos corridos, 14 clubes
- 2002/03: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos (título, 4 clubes; rebaixamento, 4) em turno único, com os pontos da primeira
- 2003/04: pontos corridos, 12 clubes
- 2004/05: pontos corridos, 11 clubes
- 2005/06: pontos corridos, 10 clubes
- 2006/07 a 2007/08: pontos corridos, 12 clubes
- 2008/09: pontos corridos, 11 clubes
- 2009/10 a 2010/11: pontos corridos, 12 clubes
- 2011/12: pontos corridos, 12 clubes (jogos incompletos)
- 2012/13 a 2018/19: pontos corridos, 12 clubes
- 2019/20: pontos corridos, 12 clubes (abandonada)
- 2020/21 a 2021/22: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em turno único, com os pontos da primeira
- 2022/23: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em turno e returno, com a metade dos pontos da primeira (arredondada para cima)
- 2023/24 a 2024/25: primeira fase em turno único (12 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 6) em três turnos, com a metade dos pontos da primeira (arredondada para cima)
- 2025/26: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos (título, 4 clubes; rebaixamento, 3) em turno e returno, com a metade dos pontos da primeira (arredondada para cima)

**Fases e grupos de cada edição com mais de uma fase:**

- 1991/92: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, ida_volta); Repescagem do rebaixamento (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1992/93: Liga (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2002/03: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2020/21: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2021/22: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2022/23: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2023/24: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2024/25: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 41 edições

**Observações das edições:**

- 1933/34: primeira edição, a Edmond Rubeiz Cup, em mata-mata (RSSSF: "top level championship contested in knock-out format for the Edmund Rubeiz Cup"; a Wikipédia: "began in May 1934 as the Edmond Rubeiz Cup"); só a final é conhecida, sem a data
- 1934/35: a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026)
- 1936/37: a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026)
- 1937/38: a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026)
- 1962/63: a RSSSF só tem os jogos e os pontos de cada clube (2 pontos por vitória; fonte: o jornal Le Jour de 19/04/1963); "the F.L.F.A. committee decided to base the championship on a single round robin"
- 1972/73: a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026)
- 1974/75: a RSSSF só tem a tabela "reported" (a publicada na época), sem os jogos; a própria RSSSF avisa que os números da tabela "reported" não fecham: "10 more losses than wins; goal record of bottom-2 clubes cannot be correct (more losses than goals conceded) unless numerous matches were awarded 0-0 losses against them"; fica a tabela como publicada; a lista de campeões da RSSSF marca este título com "[*]": "3 titles of American University and 2 titles of Al-Nijmeh are apparently unofficial"; ela e a Wikipédia contam o título (oficial, decisão do Guilherme de 23/12/2026)
- 1987/88: primeira temporada depois de 13 anos de guerra, toda jogada em 1988 (de abril a outubro); o Nejmeh e o Tadamon Beirut desistiram no 1º turno e todos os jogos deles foram anulados; o Safa e o Shabiba Mazraa desistiram no 2º turno e só os jogos do 1º turno valeram; Safa, Salam Zgharta, Shabab Al-Sahel e Shabiba Mazraa perderam 4 pontos por brigas da torcida (RSSSF); Safa: -4 ponto(s) na tabela (RSSSF; punição ou bônus); Salam Zgharta: -4 ponto(s) na tabela (RSSSF; punição ou bônus); Shabab Al-Sahel: -4 ponto(s) na tabela (RSSSF; punição ou bônus); Shabiba Mazraa: -4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1989/90: nominalmente 1989/90, mas jogada toda em 1990 (RSSSF); o Riyada Wal Adab desistiu depois da 3ª rodada e os jogos dele foram anulados
- 1991/92: Al-Istiklal: -4 ponto(s) nas tabelas da RSSSF (punição); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os eliminados nos grupos, pelos pontos (por jogo só entre grupos de tamanhos diferentes), pelo saldo e pelos gols pró (D-263); os números são os dos grupos (sem o mata-mata)
- 1992/93: o Salam Zgharta e o Harakat Al-Shabab empataram em 12º (30 pontos): repescagem do rebaixamento em jogo único (0-0) e jogo extra (Salam 1-0 na prorrogação); o Harakat caiu. O Homenetmen perdeu 4 pontos por não comparecer à 8ª rodada; Homenetmen de Beirute: -4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1995/96: correção na página da RSSSF: 7ª rodada: a data do Safa 1-2 Al-Ansar, jogado depois da rodada (2 a 4/11), vem escrita "[Dce 13]" e era lida como autor do jogo de cima: é 13/12/1995
- 1997/98: a RSSSF dá as datas no formato dd/mm e não tem as datas das rodadas 19, 22 e 23 nem os jogos das rodadas 24 a 26; Al-Ansar de Beirute: -4 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: 17ª rodada: a página dá 13/12 ao Akha'a Al-Ahli 2-1 Safa, entre os jogos de 11 e 12/02 e antes da 18ª rodada (28/02); em 13/12/1997 (11ª rodada) os dois jogaram outros jogos (Borj 0-0 Akha'a Al-Ahli e Tadamon 2-0 Safa): é 13/02/1998
- 1998/99: Al-Bourj: -6 ponto(s) na tabela (RSSSF; punição ou bônus); correção na página da RSSSF: a tabela final da RSSSF dá ao Al-Ahli de Saida 5 vitórias, 6 empates e 10 derrotas (21, para 22 jogos); os 22 jogos da página dão 5-7-10, que fecham os 22 pontos (5x3+7), e a tabela da Wikipédia também dá 5-7-10; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 1999/00: correção na página da RSSSF: autores com aspas duplas no lugar do apóstrofo do minuto ("(47\")"): o 47º minuto; correção na página da RSSSF: autores com o parêntese dos minutos sem fechar ("(56'; 68' -"): os dois gols do Didier Tanboura; correção na página da RSSSF: 5ª rodada: a linha dos autores de Salam 1-2 Ansar não fecha o colchete, e a leitura engolia o jogo seguinte (Akha'a Al-Ahli 0-1 Tadamon); com o colchete a temporada tem os 132 jogos e a tabela fecha; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 2000/01: os jogos da temporada inteira e a tabela "revogada" da RSSSF ("Revoked Final Table"); os 6 jogos manipulados ficaram com a derrota por 0-2 dada aos dois clubes; a federação primeiro anulou os jogos dos 7 clubes envolvidos (a tabela oficial provisória, só com Ansar, Nejmeh, Sagesse, Racing e Homenetmen, deu o título ao Ansar) e em outubro de 2001 cancelou o campeonato: sem campeão, sem rebaixamento, e dois clubes subiram (Bourj e Ahed); sem campeão: temporada anulada pelo escândalo de manipulação de resultados (RSSSF: "withheld", "Season annulled"; Wikipédia: "Abandoned"): o título foi dado primeiro ao Tadamon, depois ao Nejmeh e ao Ansar, e em outubro de 2001 a federação cancelou o campeonato (sem campeão, sem rebaixamento); a classificação é a tabela revogada da RSSSF (a de todos os jogos)
- 2001/02: autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 2002/03: sem artilheiro (D-75, 30/12/2026): a RSSSF dá Ahmed Itani (Al-Ahed) com 16 e a Wikipédia en (lista dos artilheiros e artigo da temporada) dá Sílvio (Olympic Beirut) com 18; a soma dos gols com autor cobre só 140 dos 400 gols; Al-Bourj: -6 ponto(s) na tabela da RSSSF (punição); classificação: o grupo do título (1º ao 4º), os da fase regular que não jogaram a segunda fase (5º ao 8º), o grupo do rebaixamento (9º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; correção na página da RSSSF: 14ª rodada: o Olympic 3-0 Bourj abandonado aos 77 minutos (o Bourj abandonou o campo e perdeu 6 pontos) vale com o placar de campo ("result stood"); a página o marca "awd" sem o placar dado, e o jogo não era lido; com ele a tabela da fase regular fecha (Olympic Beirut 22 jogos, 39-12; Bourj 22 jogos, 21-46)
- 2003/04: correção na página da RSSSF: 1ª rodada: a linha dos autores de Homenetmen 1-1 Safa não fecha o colchete, e a leitura engolia a data seguinte ([Oct 26]): os jogos de 26/10 ficavam com a data de 25/10; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 2004/05: Al-Akha'a Al-Ahli: -6 ponto(s) na tabela (RSSSF; punição ou bônus); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 2006/07: Salam Zgharta: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2007/08: correção na página da RSSSF: 1ª rodada: a linha dos autores de Sahel 0-5 Nijmeh fecha com parêntese no lugar do colchete, e a leitura engolia a data seguinte ([Oct 21]): os jogos de 21/10 ficavam com a data de 20/10; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen, ou com prova (fica a mais usada)
- 2008/09: correção na página da RSSSF: a tabela final da RSSSF dá ao Safa 13 vitórias e 3 empates com 40 pontos (seriam 42); os jogos da página dão 12-4-4, que fecham os 40 pontos, e a tabela da Wikipédia também dá 12-4-4; correção na página da RSSSF: a tabela final da RSSSF dá ao Al-Ansar 9 vitórias e 7 empates com 36 pontos (seriam 34); os jogos da página dão 10-6-4, que fecham os 36 pontos, e a tabela da Wikipédia também dá 10-6-4
- 2009/10: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2010/11: a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data; os jogos da matriz da Wikipédia fecham a tabela da RSSSF, menos 1 gol: a RSSSF dá ao Safa 37 gols pró e ao Shabab Al-Ghazieh 36 contra; a matriz, com o Safa 3-0 Shabab Al-Ghazieh, dá 38 e 37 (a tabela da Wikipédia também dá 38 e 37); sem terceira fonte, fica a matriz; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2011/12: a RSSSF só tem a tabela; os jogos vêm da matriz de resultados da Wikipédia, sem a data; a matriz da Wikipédia tem 123 dos 132 jogos (sem a data); a tabela da Wikipédia difere da da RSSSF em 8 clubes, nos gols e, no Al-Ansar, nas vitórias e derrotas; os 9 jogos que faltam não são conhecidos; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2012/13: correção na página da RSSSF: 12ª rodada: a segunda data da rodada vem escrita "[Feb 910]" (depois de [Feb 9]) e era lida como autor do jogo de cima: os 4 jogos ficavam com 09/02; é 10/02/2013
- 2013/14: correção na página da RSSSF: o Ansar 1-1 Racing Beirut tem a nota "[later awarded 0-2?]", com a interrogação; a tabela final da RSSSF conta o 1-1 (Racing 11-5-6, 38-31; Ansar 7-9-6, 28-23; com o 0-2 seriam 12-4-6 e 7-8-7) e a da Wikipédia também conta o empate (Ansar 7-9-6): fica o placar de campo, com a nota
- 2015/16: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Shabab Baalbek: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: a liga parou em 21/01/2020 pelos protestos, depois de 3 rodadas, e foi cancelada em 28/05/2020 pela covid-19, com todos os resultados anulados; ficam os 15 jogos e a tabela do abandono; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; sem campeão: temporada parada em 21/01/2020 pelos protestos e cancelada em 28/05/2020 pela covid-19, com todos os resultados anulados (RSSSF: "abandoned"; Wikipédia: "Abandoned"); a classificação é a tabela no momento do abandono
- 2020/21: a matriz da Wikipédia dá Al-Tadamon de Tiro 0-3 Safa (01/11/2020); a RSSSF dá 0-2, que fecha a tabela dela: fica o 0-2; classificação: o grupo do título (1º ao 6º), o grupo do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2021/22: Nejmeh: -6 ponto(s) na tabela da RSSSF (punição); classificação: o grupo do título (1º ao 6º), o grupo do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; correção na página da RSSSF: grupo do rebaixamento, 12ª rodada: a nota do Safa 0-0 Hikma abandonado pela chuva continua na linha de baixo, ao lado da data seguinte, e o jogo ficava fora; o resultado foi mantido ("result apparently stood"), e com ele a tabela do grupo fecha (Sagesse e Safa com 21 jogos)
- 2022/23: classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos
- 2023/24: classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos
- 2024/25: classificação: o grupo do título, o grupo do rebaixamento; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos
- 2025/26: a RSSSF e a Wikipédia só têm as tabelas; os jogos da fase regular vêm do ogol (116 com placar dos 121) e, os 4 adiados das rodadas 5 e 6 que o ogol não tem, de outras fontes (explicacoes.JOGOS_EXTRA, 30/12/2026: Racing Beirut 1-6 Safa e Shabab Al-Sahel 1-1 Al-Ansar em 02/12/2025, Safa 1-0 Shabab Al-Sahel e Al-Ansar 4-1 Al-Bourj em 30/12/2025, os placares que a tabela da RSSSF pede); fica de fora o Racing Beirut x Al-Mabarra de 11/06/2026, sem placar no ogol ("ANU"; pela tabela da RSSSF, Al-Mabarra 1-0, sem fonte). O Al-Bourj desistiu em janeiro de 2026, depois de 11 jogos (RSSSF: "Withdrew"; os jogos que faltavam foram cancelados). A liga parou de março a maio de 2026 pelos ataques israelenses e acabou em julho; a segunda fase fica só com as tabelas; Al-Tadamon de Tiro 1-0 Jwaya (2026-02-27), no ogol: corrigido: o ogol dá Al-Tadamon de Tiro 1-0 Jwaya; a tabela da RSSSF dá ao Jwaya 11-5-5 e 31-14 e ao Tadamon 3-8-10 e 12-26 (o ogol, 10-5-6 e 30-15; 4-8-9 e 13-25): o placar está invertido, 0-1; Riyadi Al-Abbassieh 3-0 Shabab Al-Sahel (2026-06-24), no ogol: corrigido: o ogol põe o Riyadi Al-Abbassieh como mandante nos dois jogos do par (0-0 em 13/12/2025 e 3-0 em 24/06/2026); a tabela da RSSSF dá ao Riyadi 5-5-11 e 16-30 (o ogol, 6-5-10 e 19-27): o 3-0 foi do Shabab Al-Sahel, em casa; Al-Mabarra 4-2 Sagesse (2026-06-25), no ogol: corrigido: o ogol põe o Al-Mabarra como mandante nos dois jogos do par (2-1 em 14/12/2025 e 4-2 em 25/06/2026); a tabela da RSSSF dá ao Sagesse 9-3-9 e 29-27 (o ogol, 8-3-10 e 27-29): o 4-2 foi do Sagesse, em casa; Al-Tadamon de Tiro 0-0 Sagesse (2026-12-09), no ogol: corrigido: o ogol põe este jogo da 10ª rodada (os outros são de 19 a 21/12/2025) em 09/12/2026, depois do fim da temporada (julho de 2026): a data não é conhecida; fase regular: 120 dos 121 jogos; a tabela da RSSSF confere com os jogos nos 10 clubes que têm todos (Al-Ansar de Beirute, Nejmeh, Al-Ahed, Jwaya, Safa, Sagesse, Shabab Al-Sahel, Riyadi Al-Abbassieh, Al-Tadamon de Tiro, Al-Bourj); a segunda fase fica sem os jogos (a RSSSF, a Wikipédia e o ogol só têm as tabelas finais dos grupos); classificação: o grupo do título, os da fase regular que não jogaram a segunda fase, o grupo do rebaixamento e quem desistiu; os números são os da temporada inteira (fase regular + grupo) e os pontos, os oficiais (a tabela final do grupo, com a metade dos pontos da fase regular arredondada para cima): a diferença para 3 por vitória e 1 por empate fica em ajuste_pontos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Ansar de Beirute: 16
- Nejmeh: 9
- Al-Ahed: 9
- Homenetmen de Beirute: 7
- Al-Nahda de Beirute: 5
- Homenmen de Beirute: 4
- AUB: 3
- DPHB: 3
- Racing Beirut: 3
- Safa: 3
- Shabiba Mazraa: 1
- Tripoli SC: 1
- Sem campeão: 2000/01, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1933/34 | Al-Nahda de Beirute | DPHB |
| 1934/35 | AUB | — |
| 1935/36 | DPHB | — |
| 1936/37 | AUB | — |
| 1937/38 | AUB | — |
| 1938/39 | DPHB | — |
| 1940/41 | DPHB | — |
| 1941/42 | Al-Nahda de Beirute | — |
| 1942/43 | Al-Nahda de Beirute | — |
| 1943/44 | Homenetmen de Beirute | — |
| 1944/45 | Homenmen de Beirute | — |
| 1945/46 | Homenetmen de Beirute | — |
| 1946/47 | Al-Nahda de Beirute | — |
| 1947/48 | Homenetmen de Beirute | — |
| 1948/49 | Al-Nahda de Beirute | — |
| 1950/51 | Homenetmen de Beirute | — |
| 1953/54 | Homenmen de Beirute | — |
| 1954/55 | Homenetmen de Beirute | — |
| 1955/56 | Racing Beirut | — |
| 1956/57 | Homenmen de Beirute | — |
| 1960/61 | Homenmen de Beirute | — |
| 1962/63 | Homenetmen de Beirute | Racing Beirut |
| 1964/65 | Racing Beirut | — |
| 1966/67 | Shabiba Mazraa | — |
| 1968/69 | Homenetmen de Beirute | — |
| 1969/70 | Racing Beirut | — |
| 1972/73 | Nejmeh | — |
| 1974/75 | Nejmeh | Al-Ansar de Beirute |
| 1987/88 | Al-Ansar de Beirute | Riyada Wal Adab |
| 1989/90 | Al-Ansar de Beirute | Nejmeh |
| 1990/91 | Al-Ansar de Beirute | Safa |
| 1991/92 | Al-Ansar de Beirute | Al-Tadamon de Beirute |
| 1992/93 | Al-Ansar de Beirute | Safa |
| 1993/94 | Al-Ansar de Beirute | Safa |
| 1994/95 | Al-Ansar de Beirute | Nejmeh |
| 1995/96 | Al-Ansar de Beirute | Safa |
| 1996/97 | Al-Ansar de Beirute | Nejmeh |
| 1997/98 | Al-Ansar de Beirute | Nejmeh |
| 1998/99 | Al-Ansar de Beirute | Safa |
| 1999/00 | Nejmeh | Al-Ansar de Beirute |
| 2000/01 | — | — |
| 2001/02 | Nejmeh | Sagesse |
| 2002/03 | Tripoli SC | Nejmeh |
| 2003/04 | Nejmeh | Al-Ahed |
| 2004/05 | Nejmeh | Al-Ansar de Beirute |
| 2005/06 | Al-Ansar de Beirute | Nejmeh |
| 2006/07 | Al-Ansar de Beirute | Safa |
| 2007/08 | Al-Ahed | Nejmeh |
| 2008/09 | Nejmeh | Al-Ahed |
| 2009/10 | Al-Ahed | Nejmeh |
| 2010/11 | Al-Ahed | Safa |
| 2011/12 | Safa | Nejmeh |
| 2012/13 | Safa | Nejmeh |
| 2013/14 | Nejmeh | Safa |
| 2014/15 | Al-Ahed | Al-Ansar de Beirute |
| 2015/16 | Safa | Al-Ahed |
| 2016/17 | Al-Ahed | Salam Zgharta |
| 2017/18 | Al-Ahed | Nejmeh |
| 2018/19 | Al-Ahed | Al-Ansar de Beirute |
| 2019/20 | — | — |
| 2020/21 | Al-Ansar de Beirute | Nejmeh |
| 2021/22 | Al-Ahed | Al-Ansar de Beirute |
| 2022/23 | Al-Ahed | Nejmeh |
| 2023/24 | Nejmeh | Al-Ansar de Beirute |
| 2024/25 | Al-Ansar de Beirute | Safa |
| 2025/26 | Al-Ansar de Beirute | Nejmeh |

**Rebaixados marcados na classificação:** 79 em 35 edições (só onde a tabela publicada marca a queda); quem mais caiu: Salam Zgharta (8), Al-Ahli de Saida (7), Sagesse (5), Racing Beirut (5), Shabab Al-Ghazieh (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1987/88: Safa -4
- 1987/88: Salam Zgharta -4
- 1987/88: Shabab Al-Sahel -4
- 1987/88: Shabiba Mazraa -4
- 1991/92: Al-Istiklal -4
- 1992/93: Homenetmen de Beirute -4
- 1997/98: Al-Ansar de Beirute -4
- 1998/99: Al-Bourj -6
- 2002/03: Al-Bourj -6
- 2004/05: Al-Akha'a Al-Ahli -6
- 2006/07: Salam Zgharta -6
- 2015/16: Shabab Baalbek -6
- 2021/22: Nejmeh -6
- 2022/23: Al-Ahed -12
- 2022/23: Nejmeh -11
- 2022/23: Al-Ansar de Beirute -16
- 2022/23: Shabab Al-Sahel -12
- 2022/23: Al-Bourj -11
- 2022/23: Shabab Al-Ghazieh -6
- 2022/23: Al-Tadamon de Tiro -5
- 2022/23: Tripoli SC -2
- 2022/23: Sagesse -3
- 2022/23: Safa -5
- 2022/23: Salam Zgharta -3
- 2022/23: Al-Akha'a Al-Ahli -3
- 2023/24: Nejmeh -14
- 2023/24: Al-Ansar de Beirute -10
- 2023/24: Al-Ahed -14
- 2023/24: Safa -8
- 2023/24: Al-Bourj -10
- 2023/24: Racing Beirut -7
- 2023/24: Shabab Al-Sahel -7
- 2023/24: Al-Tadamon de Tiro -2
- 2023/24: Sagesse -3
- 2023/24: Shabab Al-Ghazieh -2
- 2023/24: Al-Ahli de Nabatieh -3
- 2023/24: Tripoli SC -6
- 2024/25: Al-Ansar de Beirute -15
- 2024/25: Safa -14
- 2024/25: Al-Ahed -14
- 2024/25: Nejmeh -8
- 2024/25: Sagesse -8
- 2024/25: Al-Tadamon de Tiro -7
- 2024/25: Al-Bourj -3
- 2024/25: Shabab Al-Sahel -6
- 2024/25: Racing Beirut -4
- 2024/25: Riyadi Al-Abbassieh -4
- 2024/25: Shabab Baalbek -2
- 2024/25: Shabab Al-Ghazieh -3
- 2025/26: Al-Ansar de Beirute -26
- 2025/26: Nejmeh -23
- 2025/26: Jwaya -19
- 2025/26: Al-Ahed -20
- 2025/26: Riyadi Al-Abbassieh -10
- 2025/26: Al-Tadamon de Tiro -8

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lib-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 14)

- **1995/96 · 1:** «[Dce 13]
Safa            1-2 Al-Ansar» → «[Dec 13]
Safa            1-2 Al-Ansar»: 7ª rodada: a data do Safa 1-2 Al-Ansar, jogado depois da rodada (2 a 4/11), vem escrita "[Dce 13]" e era lida como autor do jogo de cima: é 13/12/1995
- **1999/00 · 2:** «Tanios Merhej (47"), Didier Tanboura (55')]» → «Tanios Merhej (47'), Didier Tanboura (55')]»: autores com aspas duplas no lugar do apóstrofo do minuto ("(47\")"): o 47º minuto
- **1999/00 · 3:** «[Didier Tanboura (56'; 68' - Levon Khatshadorian (70' og)]» → «[Didier Tanboura (56'; 68') - Levon Khatshadorian (70' og)]»: autores com o parêntese dos minutos sem fechar ("(56'; 68' -"): os dois gols do Didier Tanboura
- **2003/04 · 1:** «Salomao Salha 68
[Oct 26]» → «Salomao Salha 68]
[Oct 26]»: 1ª rodada: a linha dos autores de Homenetmen 1-1 Safa não fecha o colchete, e a leitura engolia a data seguinte ([Oct 26]): os jogos de 26/10 ficavam com a data de 25/10
- **2007/08 · 1:** «Abbas Ahmad Atwi 71pen)
[Oct 21]» → «Abbas Ahmad Atwi 71pen]
[Oct 21]»: 1ª rodada: a linha dos autores de Sahel 0-5 Nijmeh fecha com parêntese no lugar do colchete, e a leitura engolia a data seguinte ([Oct 21]): os jogos de 21/10 ficavam com a data de 20/10
- **2012/13 · 1:** «[Feb 910]
Akha'a Ahli      3-0 Racing Beirut» → «[Feb 10]
Akha'a Ahli      3-0 Racing Beirut»: 12ª rodada: a segunda data da rodada vem escrita "[Feb 910]" (depois de [Feb 9]) e era lida como autor do jogo de cima: os 4 jogos ficavam com 09/02; é 10/02/2013
- **1997/98 · 1:** «13/12    al-Akha Ahli         v    Safa                 2-1» → «13/02    al-Akha Ahli         v    Safa                 2-1»: 17ª rodada: a página dá 13/12 ao Akha'a Al-Ahli 2-1 Safa, entre os jogos de 11 e 12/02 e antes da 18ª rodada (28/02); em 13/12/1997 (11ª rodada) os dois jogaram outros jogos (Borj 0-0 Akha'a Al-Ahli e Tadamon 2-0 Safa): é 13/02/1998
- **2013/14 · 1:** «Ansar            1-1 Racing Beirut    [later awarded 0-2?]» → «Ansar            1-1 Racing Beirut    [RSSSF: "later a. 0-2?"]»: o Ansar 1-1 Racing Beirut tem a nota "[later awarded 0-2?]", com a interrogação; a tabela final da RSSSF conta o 1-1 (Racing 11-5-6, 38-31; Ansar 7-9-6, 28-23; com o 0-2 seriam 12-4-6 e 7-8-7) e a da Wikipédia também conta o empate (Ansar 7-9-6): fica o placar de campo, com a nota
- **1998/99 · 1:** «11.Al-Ahly Sidon        22  5  6 10 25-38 22» → «11.Al-Ahly Sidon        22  5  7 10 25-38 22»: a tabela final da RSSSF dá ao Al-Ahli de Saida 5 vitórias, 6 empates e 10 derrotas (21, para 22 jogos); os 22 jogos da página dão 5-7-10, que fecham os 22 pontos (5x3+7), e a tabela da Wikipédia também dá 5-7-10
- **1999/00 · 1:** «Toninho Santos (77')
Akha-Ahly    0-1 Tadamon» → «Toninho Santos (77')]
Akha-Ahly    0-1 Tadamon»: 5ª rodada: a linha dos autores de Salam 1-2 Ansar não fecha o colchete, e a leitura engolia o jogo seguinte (Akha'a Al-Ahli 0-1 Tadamon); com o colchete a temporada tem os 132 jogos e a tabela fecha
- **2002/03 · 1:** «Olympic         awd Bourj         [abandoned at 3-0 in 77' after Bourj
                                   withdrew; result stood]» → «Olympic         3-0 Bourj         [abandoned at 3-0 in 77' after Bourj withdrew; result stood]»: 14ª rodada: o Olympic 3-0 Bourj abandonado aos 77 minutos (o Bourj abandonou o campo e perdeu 6 pontos) vale com o placar de campo ("result stood"); a página o marca "awd" sem o placar dado, e o jogo não era lido; com ele a tabela da fase regular fecha (Olympic Beirut 22 jogos, 39-12; Bourj 22 jogos, 21-46)
- **2008/09 · 1:** «3.Safa                 20 13  3  4 35-15 40» → «3.Safa                 20 12  4  4 35-15 40»: a tabela final da RSSSF dá ao Safa 13 vitórias e 3 empates com 40 pontos (seriam 42); os jogos da página dão 12-4-4, que fecham os 40 pontos, e a tabela da Wikipédia também dá 12-4-4
- **2008/09 · 2:** «4.Al-Ansar             20  9  7  4 25-17 36» → «4.Al-Ansar             20 10  6  4 25-17 36»: a tabela final da RSSSF dá ao Al-Ansar 9 vitórias e 7 empates com 36 pontos (seriam 34); os jogos da página dão 10-6-4, que fecham os 36 pontos, e a tabela da Wikipédia também dá 10-6-4
- **2021/22 · 1:** «Safa             0-0 Hikma            [abandoned at 0-0 due to heavy rain;
[Mar 11]                               result apparently stood]» → «Safa             0-0 Hikma            [abandoned at 0-0 due to heavy rain; result apparently stood]
[Mar 11]»: grupo do rebaixamento, 12ª rodada: a nota do Safa 0-0 Hikma abandonado pela chuva continua na linha de baixo, ao lado da data seguinte, e o jogo ficava fora; o resultado foi mantido ("result apparently stood"), e com ele a tabela do grupo fecha (Sagesse e Safa com 21 jogos)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **2002/03/artilheiro:** sem artilheiro (D-75, 30/12/2026): a RSSSF dá Ahmed Itani (Al-Ahed) com 16 e a Wikipédia en (lista dos artilheiros e artigo da temporada) dá Sílvio (Olympic Beirut) com 18; a soma dos gols com autor cobre só 140 dos 400 gols
- **1974/75:** a própria RSSSF avisa que os números da tabela "reported" não fecham: "10 more losses than wins; goal record of bottom-2 clubes cannot be correct (more losses than goals conceded) unless numerous matches were awarded 0-0 losses against them"; fica a tabela como publicada
- **2010/11:** os jogos da matriz da Wikipédia fecham a tabela da RSSSF, menos 1 gol: a RSSSF dá ao Safa 37 gols pró e ao Shabab Al-Ghazieh 36 contra; a matriz, com o Safa 3-0 Shabab Al-Ghazieh, dá 38 e 37 (a tabela da Wikipédia também dá 38 e 37); sem terceira fonte, fica a matriz
- **2011/12:** a matriz da Wikipédia tem 123 dos 132 jogos (sem a data); a tabela da Wikipédia difere da da RSSSF em 8 clubes, nos gols e, no Al-Ansar, nas vitórias e derrotas; os 9 jogos que faltam não são conhecidos
- **2020/21:** a matriz da Wikipédia dá Al-Tadamon de Tiro 0-3 Safa (01/11/2020); a RSSSF dá 0-2, que fecha a tabela dela: fica o 0-2

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 4)

- **2025/26 · 2026-06-24 · Riyadi Al-Abbassieh · Shabab Al-Sahel:** [mandante = Shabab Al-Sahel, visitante = Riyadi Al-Abbassieh] o ogol põe o Riyadi Al-Abbassieh como mandante nos dois jogos do par (0-0 em 13/12/2025 e 3-0 em 24/06/2026); a tabela da RSSSF dá ao Riyadi 5-5-11 e 16-30 (o ogol, 6-5-10 e 19-27): o 3-0 foi do Shabab Al-Sahel, em casa
- **2025/26 · 2026-06-25 · Al-Mabarra · Sagesse:** [mandante = Sagesse, visitante = Al-Mabarra] o ogol põe o Al-Mabarra como mandante nos dois jogos do par (2-1 em 14/12/2025 e 4-2 em 25/06/2026); a tabela da RSSSF dá ao Sagesse 9-3-9 e 29-27 (o ogol, 8-3-10 e 27-29): o 4-2 foi do Sagesse, em casa
- **2025/26 · 2026-02-27 · Al-Tadamon de Tiro · Jwaya:** [gm = 0, gv = 1] o ogol dá Al-Tadamon de Tiro 1-0 Jwaya; a tabela da RSSSF dá ao Jwaya 11-5-5 e 31-14 e ao Tadamon 3-8-10 e 12-26 (o ogol, 10-5-6 e 30-15; 4-8-9 e 13-25): o placar está invertido, 0-1
- **2025/26 · 2026-12-09 · Al-Tadamon de Tiro · Sagesse:** [data = None] o ogol põe este jogo da 10ª rodada (os outros são de 19 a 21/12/2025) em 09/12/2026, depois do fim da temporada (julho de 2026): a data não é conhecida

### Identidade dos clubes

Regras em `coleta/lib-1/clubes_lib.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Líbano: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC"/"Club", com o "Al-" e o hífen dos
nomes árabes (Al-Ahed, Al-Bourj, Al-Mabarra, Shabab Al-Sahel, Shabab Al-Ghazieh, Harakat Al-Shabab, Riyadi
Al-Abbassieh). Com a cidade quando o nome já é de um clube de outro país ou é um nome árabe comum: Al-Ansar de Beirute
(Al-Ansar de Medina), Al-Nahda de Beirute (Al-Nahda de Dammam, de Buraimi, de Sabha), Al-Tadamon de Tiro, de Beirute e
de Trípoli (Líbano) (Al-Tadamon de Farwaniya; "(Líbano)" porque os clubes de Trípoli da Líbia já estão no banco),
Al-Ahli de Saida, de Sarba e de Nabatieh (os Al-Ahli de Amman, Manama, Trípoli...), Al-Rayyan de Sarafand (o Al-Rayyan
do Catar), Al-Salam de Tiro, Al-Shaala de Tiro, Al-Shabab Al-Arabi de Beirute; Homenetmen de Beirute e Homenmen de
Beirute (o Homenetmen de Amman e o Erebuni-Homenmen da Armênia). Racing Beirut (os Racing da Argentina, da Bélgica...),
Tripoli SC e Sporting Club Beirut já têm a cidade no nome (o Tripoli SC, de Beirute até 2004/05, com o nome de época
na observação). AUB é o time da American University of
Beirut; DPHB, o da ferrovia Damas-Hama et Prolongements ("Sika (Railways)" na lista da RSSSF). A chave tira o "Al-",
os apóstrofos, os hífens e o "SC"/"FC"/"Club": "Al-Akha'a Ahli", "Akha-Ahly", "Al Akha Ahli" e "Akhaa Ahli Aley" são
o mesmo clube.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/lib-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da
RSSSF e pelas tabelas dos artigos das temporadas:
- troca de nome, o mesmo clube:
  - Tripoli SC = Olympic Beirut (2002/03 a 2004/05) = Al-Majd (1992/93, 1999/2000): "Founded as Al Majd Sports
    Association, the club was renamed Olympic Beirut Sporting Club on 4 April 2001" (a RSSSF de 2002/03: "promoted club
    Al-Majd were renamed Olympic Beirut on Jun 15, 2002"); "Prior to the 2005–06 season, Koleilat sold the club's
    license to former national team player Walid Kamareddine for $400,000, with the club being relocated to Tripoli" (a
    Wikipédia en tem um artigo só, e a ar dá o título de 2002/03 ao نادي طرابلس): a mudança de cidade do mesmo clube,
    um clube só, com o nome e a cidade de cada época na observação (D-29 a, item 1; D-318, decisão do Guilherme de
    02/01/2027; antes eram dois cadastros);
  - Sagesse = Al-Hikma = La Sagesse = Cercle de la Sagesse (1962/63): "Sagesse Sports Club, known as Hekmeh in Arabic
    ... founded in 1943 as Cercle de la Sagesse";
  - Shabab Al-Bourj = Al-Irshad (2007/08): "founded in 1967 as Al Irshad SC, and changed their name to Shabab El Bourj
    SC in 2017"; o artigo da temporada 2007/08 liga o "Al-Irshad" a ele. Confirmado em 24/12/2026: o outro Al-Irshad,
    o de Chehim, não pode ser o de 2007/08 (Wikipédia en "Al Irshad Club Chehim" e ar "الإرشاد شحيم": "receiving their
    official license on 9 November 2009", campeão da 5ª divisão em 2012/13); a Wikipédia ar "نادي شباب البرج" confirma
    "تأسس النادي عام 1967 تحت اسم الإرشاد". O Shabab Al-Bourj e o Al-Bourj (Bourj FC, de 1967, do mesmo bairro)
    são clubes diferentes;
  - Shabab Baalbek = Al-Nabi Sheet (2014/15 a 2017/18) = Bekaa SC (2018/19): "Founded in 1986 as Nabi Chit Sport Club,
    the club was known as Bekaa Sport Club between 2018 and 2020 ... changed its name to Shabab Baalbek SC on 7 June
    2022" (de Nabi Chit para Baalbek, no mesmo distrito do Bekaa);
  - Jwaya = Bint Jbeil ("Founded in 1963 as Bint Jbeil FC"; só joga a 1ª divisão em 2025/26);
  - Sporting Club Beirut = AC Sporting (a RSSSF de 2021/22 escreve "Sporting Club Beirut");
  - Al-Akha'a Al-Ahli = Akhaa Ahli Aley (a fusão de 1990 do Akhaa com o Ahli, de Aley, antes da 1ª participação);
  - Shabiba Mazraa = "Jeunesse sportive" da tabela de 1962/63 do jornal Le Jour (o artigo: "Al Shabiba Mazraa Beirut,
    also historically known as Cercle de la Jeunesse Catholique in French"; Shabiba é "juventude"). Confirmado em
    24/12/2026: o mesmo artigo dá o nome francês do clube, "Jeunesse Sportive de Mazraa";
  - Racing Beirut = Racing Club.
- vaga comprada ou transferida, clubes diferentes:
  - Salam Zgharta ≠ Salam Achrafieh (o "Salam" da tabela de 1962/63): "Salam Zgharta was founded in 1971, after a group
    of football enthusiasts bought the licence of former club Salam Achrafieh, based in the Achrafieh district of
    Beirut";
  - Al-Shabab Al-Arabi de Beirute (2017/18): "in 2005 Al Shabab Al Arabi Club Beirut bought the licence of the former
    club" (o Racing Hazmieh); em 2019 foi comprado, mudou para Trípoli e virou Ansar Al-Mawadda (fora do escopo).
- clubes diferentes com nomes parecidos (todos com artigo próprio): Homenetmen e Homenmen (os dois clubes armênios de
  Beirute); Al-Tadamon de Tiro (Tadamon Sour), Al-Tadamon de Beirute (fundado em 1961, dissolvido em 2014) e Al-Tadamon
  de Trípoli (Líbano) (1991/92); Salam Zgharta e Al-Salam de Tiro (Salam Sour); Al-Ahli de Saida, Al-Akha'a Al-Ahli
  (Aley), Al-Ahli de Sarba (Jounieh) e Al-Ahli de Nabatieh; Al-Bourj e Shabab Al-Bourj; Islah Burj Al-Shamali (Tiro;
  2008/09, 2009/10 e 2017/18, "Al Islah Bourg Shamaly" nos artigos das temporadas) e o Al-Irshad.
- nomes sem cidade na RSSSF, pela temporada (`_pela_temporada`): "Tadamon" de 1997/98 em diante é o de Tiro; "Shabab"
  (1998/99 a 2003/04) e "Sahel" são o Shabab Al-Sahel; "Salam" é o Salam Zgharta, menos em 1962/63 (Salam Achrafieh);
  "Al Ahli" de 1997/98 é o de Saida ("[Sidon]" na tabela).
- erro da Wikipédia: a tabela de 1990/91 tem o "Akhaa Ahli Aley" no lugar do Al-Ahli de Saida (com os mesmos números
  do Al-Ahli de Saida da RSSSF; o Akhaa Ahli Aley só subiu em 1993: "Promoted: Akhaa Ahli Aley, Al-Hikma", RSSSF
  1992/93).
```

## 8. O que não deu para coletar

- **Fora do pacote:** os anos sem campeonato (1939/40, 1949/50, 1951/52, 1952/53, 1957/58 a 1959/60, 1961/62, 1963/64, 1965/66, 1967/68, 1970/71, 1971/72, 1973/74, 1975/76 a 1986/87 pela guerra civil e 1988/89, cancelada); as copas (FA Cup, Federation Cup, Viceroy Cup, Prime Cup, Elite Cup, Challenge Cup, Super Cup, Beirut Cup); a 2ª e a 3ª divisão; o National Solidarity Tournament de 2026; 2026/27, em andamento.
- **Edições sem jogos:** 27 (1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1940/41, 1941/42, 1942/43, 1943/44, 1944/45, 1945/46, 1946/47, 1947/48, 1948/49, 1950/51, 1953/54, 1954/55, 1955/56, 1956/57, 1960/61, 1962/63, 1964/65, 1966/67, 1968/69, 1969/70, 1972/73, 1974/75).
- **Edições sem jogos** (27): 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1940/41, 1941/42, 1942/43, 1943/44, 1944/45, 1945/46, 1946/47, 1947/48, 1948/49, 1950/51, 1953/54, 1954/55, 1955/56, 1956/57, 1960/61, 1962/63, 1964/65, 1966/67, 1968/69, 1969/70, 1972/73, 1974/75.
- **Décadas com menos da metade dos gols com autor:** 1930s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1930s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 2025/26: falta o Racing x Mabarra (o ogol dá "ANU", sem placar; sem prova) e os cerca de 60 jogos da 2ª fase (só nos sites de placar ao vivo, jogo a jogo). Os outros 4 jogos que faltavam entraram em 30/12.
- 2010/11 e 2011/12 sem as datas (jogos da matriz da Wikipédia; a RSSSF só tem a tabela) e 2011/12 com 9 jogos a menos, mais 1997/98 sem as rodadas 24 a 26: Kooora ou os jornais da época (An-Nahar, As-Safir).
- Autores de gol só em 1987/88 e de 1998/99 a 2007/08; nas outras temporadas, só o artilheiro da RSSSF: Kooora ou a federação.
- De 1934/35 a 1972/73 só o campeão (e 1962/63 só jogos e pontos): as tabelas sairiam dos jornais Le Jour e L'Orient ou do livro de Sakr (1992), citado pela Wikipédia.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/lib-1.md`):

- LIB1-001 (baixa) E identidade do campeão (D-29 a) — 2002/03: Wikipédia ar (الدوري اللبناني الممتاز, سجل الأبطال): 2002–03 = نادي طرابلس (o Tripoli SC); a Wikipédia en tem um artigo só (citada pela coleta: "Prior to the 2005–06 season, Koleilat sold the club's license to ... Walid 
- LIB1-002 (baixa) B rebaixados de 1975 que voltaram sem nota — 1974/75: RSSSF leb75: "11.Riada Wal Adab ... Relegated", "12.Salam Zgharta ... Relegated"; leb88: "NB: first league season after 13 years of war" (a liga de 1987/88 foi montada de novo). Caíram no campo e voltaram pela retomada d
- LIB1-003 (baixa) C datas de cabeçalho (fonte nova) — 2012/13: transfermarkt (LIB1, saison_id 2012): os três da 22ª rodada em 02/06/2013 (os outros três da rodada em 16/06, como a RSSSF), o 0046 em 06/12/2012 e o 0045 em 07/12/2012; nos outros 127 jogos da temporada a data bate ou d
- LIB1-004 (baixa) D grafias do mesmo jogador — 1998/99 a 2007/08: a regra de juntar grafias no mesmo clube e temporada; nenhum muda artilheiro (os da lib-1 vêm das listas, com duas fontes) | SUGESTÃO: juntar os 12 pares e o "Eerol" (erro de digitação da página); lista em revisao/LIB1/g

## 10. Arquivos e comandos

Código em `coleta/lib-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Líbano no ogol ("liga-libano", id 826; as edições com o nome |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Líbano para data/coleta/lib-1/rsssf/: a lista de campeões (lebchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/lib-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Líbano pela lista da RSSSF (data/coleta/lib-1/rsssf/lebchamp.html, de Atsushi |
| `clubes_lib.py` | Identidade dos clubes da liga do Líbano: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga do Líbano, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Líbano, já com o nome de exibição dos clubes (clubes_lib.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Libanês (lib-1) em data/coleta/lib-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Líbano (data/coleta/lib-1/rsssf/, pasta tablesl/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga do Líbano em fases, pela página da RSSSF. Cópia adaptada do coleta/bhr-1/parte2.py (o mecanismo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/lib-1.md) a partir do pacote e de data/coleta/lib-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/lib-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-lib-1/`.
- Pacote: `data/coleta/lib-1/pacote/`; relatório: `docs/coleta/lib-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/lib-1/baixar_ogol.py
python coleta/lib-1/baixar_rsssf.py
python coleta/lib-1/baixar_wikipedia.py
python coleta/lib-1/importar.py
python coleta/lib-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py lib-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


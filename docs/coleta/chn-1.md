# Campeonato Chinês (1ª divisão) — coleta de dados

Gerado por `python coleta/chn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/chn-1/pacote/`.

**Edições:** 33. Parte 1 do escopo aprovado pelo Guilherme em 16/12/2026 (opção C, de 1951 a 2026, em duas partes):
a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante). A parte 2 (1951 a
1993, as eras amadora e semiprofissional) vem depois. Pontos corridos em turno e returno (vitória valendo 2 pontos em
1994); 2020 e 2021 (covid) com duas fases. Campeão: a lista da RSSSF (`chinachamp.html`); vice: o 2º da classificação.
2003 sem campeão: o título do Shanghai Shenhua foi cassado em 2013 por manipulação de resultados. Títulos: Dalian Shide 8, Guangzhou FC 8, Shandong Taishan 5, Shanghai Port 4, Shanghai Shenhua 1, Shenzhen FC 1, Changchun Yatai 1, Beijing Guoan 1, Jiangsu FC 1, Wuhan Three Towns 1, Dalian Yingbo 1.

**Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o
jogo das estrelas (2006).

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999
sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta
`tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos
gols de 2001 a 2010); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz
de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`).

**Clubes:** 47, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês. Os nomes de patrocínio
mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos
no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International =
Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F;
Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠
Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu,
excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica
de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não
separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da
Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha
a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou
põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar).
Correções com prova em `coleta/chn-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia em 2026),
com o campeão em cima; 2020 pelas disputas de colocação; 2021 pelas tabelas da segunda fase. Rebaixado: o marcado na
tabela ("Relegated", "Demoted"; 2026 pela Wikipédia). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols
têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 2020 e 2021, as dos grupos da primeira fase); a
tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da RSSSF e os que ficam contra a matriz da
Wikipédia.

**Edições sem jogos:** 0 ().

**Resumo:** 6891 jogos, 4930 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1994 | 12 | 132 | 354 | 0 | ogol | Dalian Shide | Guangzhou FC |
| 1995 | 12 | 132 | 337 | 0 | ogol | Shanghai Shenhua | Beijing Guoan |
| 1996 | 12 | 132 | 292 | 0 | ogol | Dalian Shide | Shanghai Shenhua |
| 1997 | 12 | 132 | 305 | 0 | ogol | Dalian Shide | Shanghai Shenhua |
| 1998 | 14 | 182 | 437 | 0 | ogol | Dalian Shide | Shanghai Shenhua |
| 1999 | 14 | 182 | 428 | 0 | ogol | Shandong Taishan | Liaoning Whowin |
| 2000 | 14 | 182 | 445 | 0 | ogol | Dalian Shide | Shanghai Shenhua |
| 2001 | 14 | 182 | 474 | 459 | ogol | Dalian Shide | Shanghai Shenhua |
| 2002 | 15 | 209 | 548 | 537 | RSSSF | Dalian Shide | Shenzhen FC |
| 2003 | 15 | 210 | 546 | 546 | RSSSF | — | — |
| 2004 | 12 | 132 | 363 | 353 | ogol | Shenzhen FC | Shandong Taishan |
| 2005 | 14 | 182 | 466 | 459 | ogol | Dalian Shide | Shanghai Shenhua |
| 2006 | 15 | 210 | 496 | 494 | ogol | Shandong Taishan | Shanghai Shenhua |
| 2007 | 15 | 210 | 468 | 454 | ogol | Changchun Yatai | Beijing Guoan |
| 2008 | 16 | 240 | 609 | 513 | ogol | Shandong Taishan | Shanghai Shenhua |
| 2009 | 16 | 240 | 536 | 534 | ogol | Beijing Guoan | Changchun Yatai |
| 2010 | 16 | 240 | 581 | 581 | ogol | Shandong Taishan | Tianjin Jinmen Tiger |
| 2011 | 16 | 240 | 564 | 0 | ogol | Guangzhou FC | Beijing Guoan |
| 2012 | 16 | 240 | 630 | 0 | ogol | Guangzhou FC | Jiangsu FC |
| 2013 | 16 | 240 | 632 | 0 | ogol | Guangzhou FC | Shandong Taishan |
| 2014 | 16 | 240 | 659 | 0 | ogol | Guangzhou FC | Beijing Guoan |
| 2015 | 16 | 240 | 672 | 0 | ogol | Guangzhou FC | Shanghai Port |
| 2016 | 16 | 240 | 640 | 0 | ogol | Guangzhou FC | Jiangsu FC |
| 2017 | 16 | 240 | 732 | 0 | ogol | Guangzhou FC | Shanghai Port |
| 2018 | 16 | 240 | 768 | 0 | ogol | Shanghai Port | Guangzhou FC |
| 2019 | 16 | 240 | 741 | 0 | ogol | Guangzhou FC | Beijing Guoan |
| 2020 | 16 | 160 | 451 | 0 | RSSSF | Jiangsu FC | Guangzhou FC |
| 2021 | 16 | 176 | 447 | 0 | RSSSF | Shandong Taishan | Shanghai Port |
| 2022 | 18 | 306 | 875 | 0 | ogol | Wuhan Three Towns | Shandong Taishan |
| 2023 | 16 | 240 | 666 | 0 | ogol | Shanghai Port | Shandong Taishan |
| 2024 | 16 | 240 | 750 | 0 | ogol | Shanghai Port | Shanghai Shenhua |
| 2025 | 16 | 240 | 771 | 0 | ogol | Shanghai Port | Shanghai Shenhua |
| 2026 | 16 | 240 | 762 | 0 | ogol | Dalian Yingbo | Chengdu Rongcheng |

## Conferência e observações, edição a edição

### 1994

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- primeira temporada profissional (Jia-A); vitória valia 2 pontos.
- RSSSF: 132 placares iguais, 0 diferentes.

### 1995

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 1996

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- RSSSF: 132 placares iguais, 0 diferentes.

### 1997

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Yanbian Funde x Bayi: placar da RSSSF (o ogol dá 2-0).
- 11 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 131 placares iguais, 0 diferentes.

### 1998

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 182 data(s) da RSSSF (o ogol não tem as datas da temporada).
- RSSSF: 182 placares iguais, 0 diferentes.

### 1999

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Tianjin Jinmen Tiger x Yanbian Funde: placar da RSSSF (o ogol dá 4-0).
- 172 data(s) da RSSSF (o ogol não tem as datas da temporada).
- RSSSF: 172 placares iguais, 1 diferentes.
- Diferenças: None Chongqing Liangjiang Athletic 0-0 Shandong Taishan (RSSSF 0-1).

### 2000

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.

### 2001

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Guangzhou City x Bayi: placar da RSSSF (o ogol dá 2-1).
- RSSSF: 180 placares iguais, 0 diferentes.
- Artilheiro: Hao Haidong (Dalian Shide), 15.

### 2002

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.
- jogos pela RSSSF (o ogol não tem os jogos da temporada).
- Artilheiro: Li Jinyu (Liaoning Whowin), 14.

### 2003

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (o ogol não tem os jogos da temporada).
- sem campeão: título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: "the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing"; a federação não deu o título a outro clube).
- Artilheiro: Ayew (Guangzhou City), 14; Martinez (Shanghai Shenhua), 14; Li Yi (Shenzhen FC), 14.

### 2004

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- Dalian Shide: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Beijing Guoan: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 129 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Dalian Shide: 22 10-6-6 33-26 x 22 10-6-6 33-29.
- Artilheiro: Ayew (Beijing Chengfeng), 17.

### 2005

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 179 placares iguais, 2 diferentes.
- Diferenças: 2005-04-30 Beijing Chengfeng 2-3 Wuhan Optics Valley (RSSSF 0-0); 2005-08-31 Wuhan Optics Valley 0-0 Beijing Chengfeng (RSSSF 3-2); tabela RSSSF x Wikipédia, Qingdao Hainiu: 26 9-7-10 26-31 x 26 8-8-10 25-31; tabela RSSSF x Wikipédia, Guangzhou City: 26 4-6-16 19-43 x 26 4-7-15 19-43.
- Artilheiro: Jelic (Beijing Guoan), 20.

### 2006

- Formato: pontos corridos, 15 clubes.
- Jogos: ogol.
- RSSSF: 210 placares iguais, 0 diferentes.
- Artilheiro: Li Jinyu (Shandong Taishan), 26.

### 2007

- Formato: pontos corridos, 15 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 206 placares iguais, 2 diferentes.
- Diferenças: 2007-04-11 Dalian Shide 1-1 Zhejiang FC (RSSSF 1-3); 2007-06-16 Zhejiang FC 3-1 Dalian Shide (RSSSF 1-1).
- Artilheiro: Li Jinyu (Shandong Taishan), 15.

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Wuhan Optics Valley: o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: "all their matches (both those played and those till scheduled) are awarded 0-3 against them"; tabela 0-0-30, 0-90).
- Zhejiang FC x Guangzhou FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 3-1).
- Qingdao Hainiu x Henan FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 0-2).
- Guangzhou FC x Zhejiang FC (2008-05-17): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- Henan FC x Qingdao Hainiu (2008-05-18): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 3 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 209 placares iguais, 0 diferentes.
- Wikipédia: 210 placares iguais, 0 diferentes.

### 2009

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- Shenzhen FC: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- Artilheiro: Barcos (Shenzhen FC), 17; Ramirez (Guangzhou FC), 17.

### 2010

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- Artilheiro: Riascos (Shanghai Shenhua), 20.

### 2011

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Wikipédia: 239 placares iguais, 1 diferentes.
- Diferenças: 2011-04-02 Changchun Yatai 1-0 Henan FC (Wikipédia 0-0).

### 2012

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 2013

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Tianjin Jinmen Tiger: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 2015

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- Diferenças: 2015-08-16 Liaoning Whowin 1-0 Guangzhou City (Wikipédia 0-0).

### 2016

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- Diferenças: 2016-06-19 Changchun Yatai 0-2 Liaoning Whowin (Wikipédia 0-1).

### 2017

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 2018

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 231 placares iguais, 0 diferentes.

### 2019

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 232 placares iguais, 0 diferentes.

### 2020

- Formato: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título e rebaixamento, com as disputas de colocação).
- Jogos: RSSSF.
- temporada da covid, em sede única: primeira fase em dois grupos de 8 (turno e returno) e segunda fase em mata-mata de ida e volta, o do título (1º a 8º) e o do rebaixamento (9º a 16º), com as disputas de colocação; a classificação sai das disputas; o Jiangsu Suning, campeão, foi desfeito em fevereiro de 2021.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).
- jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases).
- classificação pelas disputas de colocação da segunda fase; o Shijiazhuang Ever Bright (16º) caiu, mas ficou na 1ª divisão de 2021 (já como Cangzhou Mighty Lions) porque o Jiangsu Suning foi desfeito.
- Wikipédia: 54 placares iguais, 0 diferentes.

### 2021

- Formato: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento).
- Jogos: RSSSF.
- temporada da covid, terminada em janeiro de 2022 (RSSSF: "2021/22"): primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase.
- jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases).
- Wikipédia: 54 placares iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Shanghai Shenhua x Cangzhou Mighty Lions (2022-12-23): corrigido: o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par.
- 6 jogo(s) sem placar no ogol entraram pela RSSSF.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wuhan Yangtze River: -9 ponto(s) na tabela (RSSSF; punição ou bônus).
- Hebei FC: -9 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 297 placares iguais, 0 diferentes.
- Wikipédia: 293 placares iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Shandong Taishan x Chengdu Rongcheng (2023-08-08): placar da RSSSF e da Wikipédia (o ogol dá 2-2).
- Chengdu Rongcheng x Shandong Taishan (2023-05-10): placar da RSSSF e da Wikipédia (o ogol dá 1-0).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 238 placares iguais, 0 diferentes.

### 2024

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 236 placares iguais, 0 diferentes.

### 2025

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Wikipédia: 236 placares iguais, 0 diferentes.

### 2026

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).
- Wikipédia: 236 placares iguais, 0 diferentes.

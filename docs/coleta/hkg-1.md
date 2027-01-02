# Campeonato Honconguês (1ª divisão) — coleta de dados

Gerado por `python coleta/hkg-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/hkg-1/pacote/`.

**Edições:** 115. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1908/09 a 2025/26, as 115 edições da
lista de campeões da RSSSF e da Wikipédia: a First Division de 1908/09 a 2013/14 e a Premier League de 2014/15 em
diante; de 1942 a 1945 não houve campeonato). Campeão e vice: a lista da RSSSF (`hkchamp.html`; o vice de 1993/94 pela
tabela). Títulos: South China 40, Kitchee 13, Seiko 9, Happy Valley 6, Royal Garrison Artillery 5, Eastern (Hong Kong) 5, Chinese AA 3, Sun Hei 3, The Buffs 2, Royal Navy (Hong Kong) 2, Kowloon Motor Bus 2, Double Flower 2, Tai Po 2, King's Own Yorkshire Light Infantry 1, Duke of Cornwall's Light Infantry 1, Royal Engineers (Hong Kong) 1, Hong Kong FC 1, Wiltshire Regiment 1, HMS Curlew 1, The King's Liverpool Regiment 1, East Surrey Regiment 1, Kowloon FC 1, Clube de Recreio 1, South Wales Borderers 1, Royal Ulster Rifles 1, South China B 1, Royal Air Force (Hong Kong) 1, Sing Tao 1, Yuen Long 1, Jardines 1, Rangers (Hong Kong) 1, Lee Man 1.

Decisões do Guilherme (23/12/2026): os anos de antes da guerra (1908/09 a 1941/42) entram como oficiais, com a nota da
RSSSF ("the Hongkong FA only recognises trophy winners since its own reconstruction in 1945") na observação; o "South
China B", campeão de 1937/38, é um clube à parte do South China (os dois jogaram a mesma 1ª divisão), e a Wikipédia e o
clube contam o título para o South China (41); 1941/42 (sem terminar, sem dados) e 2021/22 (abandonada, com a tabela do
abandono) ficam sem campeão; 2019/20 com a tabela oficial (6 clubes, Kitchee campeão), sem os jogos anulados dos quatro
que desistiram.

O que há em cada período: só o campeão (e o vice, quando a lista tem) em 1910/11, 1911/12, 1913/14, 1915/16 a 1917/18,
1919/20, 1920/21, 1922/23, 1927/28, 1931/32, 1937/38 a 1939/40, 1945/46 e 1946/47; 1941/42 sem dados; só a tabela nos
outros anos até 1994/95 (1921/22 só com os dois primeiros e o desempate do título; 1926/27 pela tabela da Wikipédia;
1963/64 com os jogos da tabela de confrontos, sem data; os desempates do título de 1921/22, 1928/29 e 1933/34; alguns
resultados soltos); em fases de 1995/96 a 2000/01 (duas fases ou primeira fase e grupos do título e do rebaixamento com
a metade dos pontos, e a final) e em 2020/21 e 2025/26 (fase regular e grupos com os pontos acumulados); jogos de 1995/96
em diante.

**Fora do pacote:** a guerra (1942 a 1945), a Senior Challenge Shield, a Viceroy Cup, a FA Cup, a League Cup, a 2ª e a 3ª
divisões, o "Season Playoff" das vagas da Ásia (2013/14 e 2014/15), os jogos de exibição e 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/hkg-1/rsssf/`, pasta `tablesh/`: as 98 páginas de temporada que a lista de campeões liga;
a tabela, as tabelas de confrontos de 1963/64 e de 1995/96 a 1999/2000 e as rodadas com as datas de 2000/01 em diante;
sem autores de gols na liga); ogol (competição "premier-league-hong-kong", id 535, jogos de 2008/09 em diante, menos
2010/11, `data/coleta/hkg-1/ogol/` e `data/cache/ogol-hkg-1/`); Wikipédia em inglês (a lista de campeões; os artigos das
temporadas: a tabela, a matriz de resultados de 2008/09 em diante e as caixas de jogo, "football box", com os autores dos
gols, o estádio e o público, de 2004/05 em diante, em parte; os artigos dos clubes, em `data/coleta/hkg-1/wikipedia/clubes/`).

**Clubes:** 122. Nome sem o patrocinador, com "(Hong Kong)" quando o nome é genérico ou já é de um clube de outro país
(Police, Army, Rangers, Royal Navy, Royal Air Force, Royal Engineers, Eastern, Citizen...). Antes da guerra cada
regimento e cada navio é um clube. Identidade pela regra D-29 a (motivos no `coleta/hkg-1/clubes_hkg.py`): Sun Hei =
Michelotti = Voicelink = Golden (o Michelotti confirmado na Wikipédia zh); Double Flower = Instant-Dict; Sea Bee = Ernest
Borel; Po Chai Pills = Lai Sun; Rangers (Hong Kong) = Buler/Bulova/Biu Chun Rangers (o clube de 1958); Fourway Rangers
(Fourway Athletics, 2008/09 a 2011/12) ≠ Rangers; Metro Gallery (Yokohama FC Hong Kong, YFCMD, Dreams Metro Gallery; a
compra da vaga do Fourway em 2012) ≠ Fourway Rangers; Hong Kong Pegasus = TSW/Sun Pegasus; Tai Po = Wofoo Tai Po;
Southern District = Royal/KC Southern; Resources Capital = Tai Chung; Dreams (Hong Kong) = Biu Chun Glory Sky ≠ Hong
Kong Sapling (2011/12); os três times chineses "Xiangxue Pharmaceutical" (2001/02, 2002/03 e 2003/04, 2004/05) são
clubes à parte. Os times de clubes da China continental levam o país CHN.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados ficam de fora (2009/10, 2013/14 e 2019/20,
os de quem foi excluído ou desistiu); jogo abandonado e jogado de novo: fica o novo. Jogos: a RSSSF; o ogol em 2011/12
(conferido com as caixas de jogo da Wikipédia); a matriz da Wikipédia em 2010/11, com a data e a rodada do
transfermarkt (e o Tuen Mun 0-3 Tai Po dele, que fecha a tabela da RSSSF). Correções com prova em
`coleta/hkg-1/explicacoes.py` (placares virados nas tabelas de confrontos de 1997/98 e 1999/2000 e na rodada 7 de
2000/01, que fecham as tabelas da RSSSF). Classificação: a tabela final da RSSSF, com o campeão e o vice da lista em
cima; nas temporadas em fases, a final e os grupos (parte2.py). Pontos por vitória tirados da tabela (2 até 1986/87, 3
de 1987/88 em diante; em 1987/88 e 1988/89 o empate decidido nos pênaltis valia 2 pontos ao vencedor, que ficam em
`ajuste_pontos`). Rebaixado: o marcado na página, conferido contra a temporada seguinte (quem caiu e ficou pela vaga de
outro clube fica com a marca e a nota, D-319; o salvo pela ampliação da liga fica sem a marca, com a nota). Artilheiro só
com duas fontes que batem no nome e nos gols (D-75): a soma dos gols com autor (ao menos 95% dos gols com autor)
conferida com a Wikipédia zh, ou as listas das Wikipédias en e zh (D-312). Grafias do mesmo autor no mesmo clube e
temporada juntas (acento, caixa, apóstrofo, hífen, a sobra "*" da página).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol, os da matriz da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** 76 (1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1929/30, 1930/31, 1931/32, 1932/33, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1939/40, 1940/41, 1941/42, 1945/46, 1946/47, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1991/92, 1992/93, 1993/94, 1994/95).

**Resumo:** 2707 jogos, 4055 gols com autor (das caixas de jogo da Wikipédia); sem cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1908/09 | 8 | 0 | 0 | 0 | nenhuma | The Buffs | Royal Garrison Artillery |
| 1909/10 | 6 | 0 | 0 | 0 | nenhuma | Royal Garrison Artillery | The Buffs |
| 1910/11 |  | 0 | 0 | 0 | nenhuma | The Buffs | — |
| 1911/12 |  | 0 | 0 | 0 | nenhuma | King's Own Yorkshire Light Infantry | — |
| 1912/13 | 5 | 0 | 0 | 0 | nenhuma | Royal Garrison Artillery | King's Own Yorkshire Light Infantry |
| 1913/14 |  | 0 | 0 | 0 | nenhuma | Duke of Cornwall's Light Infantry | Royal Engineers (Hong Kong) |
| 1914/15 | 4 | 0 | 0 | 0 | nenhuma | Royal Garrison Artillery | Police (Hong Kong) |
| 1915/16 |  | 0 | 0 | 0 | nenhuma | Royal Garrison Artillery | — |
| 1916/17 |  | 0 | 0 | 0 | nenhuma | Royal Engineers (Hong Kong) | — |
| 1917/18 |  | 0 | 0 | 0 | nenhuma | Royal Garrison Artillery | — |
| 1918/19 | 5 | 0 | 0 | 0 | nenhuma | Royal Navy (Hong Kong) | Hong Kong FC |
| 1919/20 |  | 0 | 0 | 0 | nenhuma | Hong Kong FC | — |
| 1920/21 |  | 0 | 0 | 0 | nenhuma | Wiltshire Regiment | Royal Garrison Artillery |
| 1921/22 |  | 1 | 1 | 0 | RSSSF | HMS Curlew | Hong Kong FC |
| 1922/23 |  | 0 | 0 | 0 | nenhuma | The King's Liverpool Regiment | HMS Ambrose |
| 1923/24 | 12 | 0 | 0 | 0 | nenhuma | South China | East Surrey Regiment |
| 1924/25 | 8 | 0 | 0 | 0 | nenhuma | East Surrey Regiment | South China |
| 1925/26 | 8 | 0 | 0 | 0 | nenhuma | Kowloon FC | East Surrey Regiment |
| 1926/27 | 9 | 0 | 0 | 0 | nenhuma | Clube de Recreio | Chinese AA |
| 1927/28 |  | 0 | 0 | 0 | nenhuma | Chinese AA | — |
| 1928/29 | 11 | 2 | 5 | 0 | RSSSF | Chinese AA | Somerset Light Infantry |
| 1929/30 | 11 | 0 | 0 | 0 | nenhuma | Chinese AA | Royal Navy (Hong Kong) |
| 1930/31 | 11 | 0 | 0 | 0 | nenhuma | South China | Kowloon FC |
| 1931/32 |  | 0 | 0 | 0 | nenhuma | Royal Navy (Hong Kong) | — |
| 1932/33 | 11 | 0 | 0 | 0 | nenhuma | South China | South Wales Borderers |
| 1933/34 | 12 | 1 | 3 | 0 | RSSSF | South Wales Borderers | St. Joseph's |
| 1934/35 | 13 | 0 | 0 | 0 | nenhuma | South China | Police (Hong Kong) |
| 1935/36 | 14 | 0 | 0 | 0 | nenhuma | South China | Chinese AA |
| 1936/37 | 14 | 0 | 0 | 0 | nenhuma | Royal Ulster Rifles | South China |
| 1937/38 |  | 0 | 0 | 0 | nenhuma | South China B | Middlesex Regiment |
| 1938/39 |  | 0 | 0 | 0 | nenhuma | South China | — |
| 1939/40 |  | 0 | 0 | 0 | nenhuma | South China | Eastern (Hong Kong) |
| 1940/41 | 11 | 0 | 0 | 0 | nenhuma | South China | Eastern (Hong Kong) |
| 1941/42 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1945/46 |  | 0 | 0 | 0 | nenhuma | Royal Air Force (Hong Kong) | 44 Commandos |
| 1946/47 |  | 0 | 0 | 0 | nenhuma | Sing Tao | South China |
| 1947/48 | 15 | 1 | 6 | 0 | RSSSF | Kitchee | Sing Tao |
| 1948/49 | 13 | 0 | 0 | 0 | nenhuma | South China | Kowloon Motor Bus |
| 1949/50 | 12 | 0 | 0 | 0 | nenhuma | Kitchee | Kowloon Motor Bus |
| 1950/51 | 12 | 0 | 0 | 0 | nenhuma | South China | Kowloon Motor Bus |
| 1951/52 | 13 | 0 | 0 | 0 | nenhuma | South China | Army (Hong Kong) |
| 1952/53 | 13 | 0 | 0 | 0 | nenhuma | South China | Kitchee |
| 1953/54 | 13 | 0 | 0 | 0 | nenhuma | Kowloon Motor Bus | South China |
| 1954/55 | 13 | 0 | 0 | 0 | nenhuma | South China | Kitchee |
| 1955/56 | 13 | 0 | 0 | 0 | nenhuma | Eastern (Hong Kong) | South China |
| 1956/57 | 13 | 0 | 0 | 0 | nenhuma | South China | Kitchee |
| 1957/58 | 13 | 0 | 0 | 0 | nenhuma | South China | Kowloon Motor Bus |
| 1958/59 | 12 | 0 | 0 | 0 | nenhuma | South China | Kowloon Motor Bus |
| 1959/60 | 12 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1960/61 | 13 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1961/62 | 13 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1962/63 | 12 | 0 | 0 | 0 | nenhuma | Yuen Long | Tung Wah |
| 1963/64 | 12 | 132 | 674 | 0 | RSSSF | Kitchee | Happy Valley |
| 1964/65 | 12 | 0 | 0 | 0 | nenhuma | Happy Valley | South China |
| 1965/66 | 12 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1966/67 | 12 | 0 | 0 | 0 | nenhuma | Kowloon Motor Bus | South China |
| 1967/68 | 12 | 0 | 0 | 0 | nenhuma | South China | Sing Tao |
| 1968/69 | 12 | 0 | 0 | 0 | nenhuma | South China | Sing Tao |
| 1969/70 | 12 | 0 | 0 | 0 | nenhuma | Jardines | Sing Tao |
| 1970/71 | 14 | 0 | 0 | 0 | nenhuma | Rangers (Hong Kong) | Jardines |
| 1971/72 | 14 | 0 | 0 | 0 | nenhuma | South China | Caroline Hill |
| 1972/73 | 14 | 0 | 0 | 0 | nenhuma | Seiko | South China |
| 1973/74 | 14 | 0 | 0 | 0 | nenhuma | South China | Seiko |
| 1974/75 | 13 | 0 | 0 | 0 | nenhuma | Seiko | Happy Valley |
| 1975/76 | 12 | 0 | 0 | 0 | nenhuma | South China | Seiko |
| 1976/77 | 12 | 0 | 0 | 0 | nenhuma | South China | Seiko |
| 1977/78 | 12 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1978/79 | 12 | 0 | 0 | 0 | nenhuma | Seiko | Happy Valley |
| 1979/80 | 12 | 0 | 0 | 0 | nenhuma | Seiko | Happy Valley |
| 1980/81 | 11 | 0 | 0 | 0 | nenhuma | Seiko | South China |
| 1981/82 | 11 | 0 | 0 | 0 | nenhuma | Seiko | Happy Valley |
| 1982/83 | 10 | 1 | 0 | 0 | RSSSF | Seiko | Bulova |
| 1983/84 | 9 | 0 | 0 | 0 | nenhuma | Seiko | Bulova |
| 1984/85 | 9 | 0 | 0 | 0 | nenhuma | Seiko | South China |
| 1985/86 | 10 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1986/87 | 8 | 0 | 0 | 0 | nenhuma | South China | Eastern (Hong Kong) |
| 1987/88 | 9 | 0 | 0 | 0 | nenhuma | South China | Happy Valley |
| 1988/89 | 10 | 0 | 0 | 0 | nenhuma | Happy Valley | South China |
| 1989/90 | 9 | 1 | 4 | 0 | RSSSF | South China | Po Chai Pills |
| 1990/91 | 10 | 2 | 5 | 0 | RSSSF | South China | Happy Valley |
| 1991/92 | 10 | 0 | 0 | 0 | nenhuma | South China | Eastern (Hong Kong) |
| 1992/93 | 10 | 0 | 0 | 0 | nenhuma | Eastern (Hong Kong) | South China |
| 1993/94 | 10 | 0 | 0 | 0 | nenhuma | Eastern (Hong Kong) | Double Flower |
| 1994/95 | 10 | 0 | 0 | 0 | nenhuma | Eastern (Hong Kong) | South China |
| 1995/96 | 10 | 91 | 293 | 1 | RSSSF | Double Flower | South China |
| 1996/97 | 7 | 85 | 284 | 0 | RSSSF | South China | Double Flower |
| 1997/98 | 8 | 80 | 276 | 0 | RSSSF | Double Flower | South China |
| 1998/99 | 8 | 81 | 280 | 2 | RSSSF | Happy Valley | South China |
| 1999/00 | 8 | 81 | 268 | 0 | RSSSF | South China | Happy Valley |
| 2000/01 | 8 | 81 | 259 | 1 | RSSSF | Happy Valley | Double Flower |
| 2001/02 | 7 | 42 | 164 | 0 | RSSSF | Sun Hei | Happy Valley |
| 2002/03 | 8 | 56 | 190 | 0 | RSSSF | Happy Valley | Sun Hei |
| 2003/04 | 10 | 90 | 286 | 0 | RSSSF | Sun Hei | Kitchee |
| 2004/05 | 9 | 72 | 224 | 118 | RSSSF | Sun Hei | Happy Valley |
| 2005/06 | 8 | 56 | 172 | 0 | RSSSF | Happy Valley | Sun Hei |
| 2006/07 | 10 | 90 | 295 | 253 | RSSSF | South China | Kitchee |
| 2007/08 | 10 | 90 | 282 | 282 | RSSSF | South China | Citizen (Hong Kong) |
| 2008/09 | 13 | 156 | 516 | 502 | RSSSF | South China | Kitchee |
| 2009/10 | 10 | 90 | 277 | 275 | RSSSF | South China | Hong Kong Pegasus |
| 2010/11 | 10 | 90 | 331 | 0 | Wikipédia | Kitchee | South China |
| 2011/12 | 10 | 90 | 305 | 191 | ogol | Kitchee | Hong Kong Pegasus |
| 2012/13 | 10 | 90 | 321 | 317 | RSSSF | South China | Kitchee |
| 2013/14 | 10 | 90 | 311 | 264 | RSSSF | Kitchee | Hong Kong Pegasus |
| 2014/15 | 9 | 72 | 240 | 228 | RSSSF | Kitchee | Eastern (Hong Kong) |
| 2015/16 | 9 | 72 | 213 | 213 | RSSSF | Eastern (Hong Kong) | Kitchee |
| 2016/17 | 11 | 110 | 377 | 0 | RSSSF | Kitchee | Eastern (Hong Kong) |
| 2017/18 | 10 | 90 | 302 | 302 | RSSSF | Kitchee | Tai Po |
| 2018/19 | 10 | 90 | 330 | 325 | RSSSF | Tai Po | R&F (Hong Kong) |
| 2019/20 | 6 | 30 | 99 | 99 | RSSSF | Kitchee | Eastern (Hong Kong) |
| 2020/21 | 8 | 68 | 221 | 221 | RSSSF | Kitchee | Eastern (Hong Kong) |
| 2021/22 | 8 | 15 | 65 | 65 | RSSSF | — | — |
| 2022/23 | 10 | 90 | 286 | 286 | RSSSF | Kitchee | Lee Man |
| 2023/24 | 11 | 110 | 376 | 110 | RSSSF | Lee Man | Tai Po |
| 2024/25 | 9 | 108 | 391 | 0 | RSSSF | Tai Po | Lee Man |
| 2025/26 | 10 | 110 | 362 | 0 | RSSSF | Kitchee | Tai Po |

## Conferência e observações, edição a edição

### 1908/09

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1909/10

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "unclear whether final match was played; total goal difference -9").

### 1910/11

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1911/12

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a lista de campeões da Wikipédia dá "King's Own Rifles"; fica o King's Own Yorkshire Light Infantry da RSSSF.

### 1912/13

- Formato: pontos corridos, 5 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- o King's Own Yorkshire Light Infantry foi transferido para Singapura em janeiro de 1913 (RSSSF).

### 1913/14

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1914/15

- Formato: pontos corridos, 4 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1915/16

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- o vice não é conhecido (RSSSF: "runners-up not known but Hong Kong West were relegated").

### 1916/17

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1917/18

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1918/19

- Formato: pontos corridos, 5 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "unclear whether remaining 3 matches RGA were played"); o Manchester Regiment desistiu (RSSSF: "withdrew") e fica fora da tabela.

### 1919/20

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1920/21

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1921/22

- Formato: pontos corridos (só os dois primeiros da tabela), com desempate do título.
- Jogos: RSSSF.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1922/23

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a lista de campeões e o artigo da temporada na Wikipédia dão "King's Own Rifiles"; fica The King's Liverpool Regiment da RSSSF.

### 1923/24

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a RSSSF tem a tabela de 2 de maio ("Table (May 2)"), com os clubes entre 10 e 22 jogos; a Wikipédia só tem o campeão.

### 1924/25

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "unclear whether final match was played; total goal difference -1").

### 1925/26

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1926/27

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a tabela é a da Wikipédia (a da RSSSF, "published 14th April 1927", vem sem as posições e com dois jogos por fazer, HKFC x Kowloon e HKFC x South China); o HMS Tamar desistiu depois de 9 jogos ("results annulled").
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1927/28

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1928/29

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "unclear whether remaining 2 matches of Recreio were played; total goal difference +1"); Somerset Light Infantry e Chinese AA empataram em pontos e o título foi decidido no desempate (1-1 na prorrogação e 2-1 no segundo jogo).

### 1929/30

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- Chinese AA e Royal Navy empataram em pontos; a RSSSF diz "Chinese AA champions, presumably after a playoff against Royal Navy" (o jogo não é conhecido).

### 1930/31

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1931/32

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a lista de campeões da Wikipédia dá o South Wales Borderers; o artigo da temporada na Wikipédia e a RSSSF dão o Royal Navy, que fica.

### 1932/33

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1933/34

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "total goal difference -7"); South Wales Borderers e St. Joseph's empataram em pontos e o título foi decidido no desempate (3-0, 04/05/1934).
- caixas da Wikipédia: 0 placares iguais, 0 diferentes.

### 1934/35

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "total goal difference -1"); o último jogo, RGA x St. Joseph's, foi dado ao RGA porque o St. Joseph's se apresentou com menos jogadores, e a tabela não conta os gols dele.

### 1935/36

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a RSSSF dá os nomes curtos ("Athletic", "Club", "Rifles", "Fusiliers", "RA (Lyemun)"), ligados pela tabela da Wikipédia com os mesmos números; "no guaranteed promotion or relegation between divisions".
- Diferenças: tabela RSSSF x Wikipédia, Police (Hong Kong): 26 13-9-4 58-31 x 24 13-8-3 58-31.

### 1936/37

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- tabela "reported" (RSSSF: "total goal difference +20").
- a RSSSF dá ao Police 26 jogos com 2 vitórias, 5 empates e 18 derrotas (somam 25; os pontos, 9, fecham com eles); a Wikipédia dá 25 jogos; fica a linha da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Police (Hong Kong): 26 2-5-18 25-68 x 25 2-5-18 25-68.

### 1937/38

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- o campeão é o South China B, o segundo time do South China, que jogava a mesma 1ª divisão (decisão do Guilherme de 23/12/2026: clube à parte, como na RSSSF); a Wikipédia e o South China contam o título para o South China (41 títulos).

### 1938/39

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1939/40

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).

### 1940/41

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- a última temporada completa antes da ocupação japonesa (dezembro de 1941).

### 1941/42

- Formato: pontos corridos (não terminou; sem dados).
- Jogos: nenhuma.
- antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial).
- sem campeão: a temporada não terminou (a ocupação japonesa, em dezembro de 1941; RSSSF: "unfinished"); sem tabela.

### 1945/46

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- a primeira temporada depois da guerra, a da reconstrução da federação; só o campeão e o vice são conhecidos.

### 1946/47

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.

### 1947/48

- Formato: pontos corridos, 15 clubes (jogos incompletos).
- Jogos: RSSSF.
- um jogo não foi disputado (RSSSF: "one match not played"); a RSSSF tem só um resultado solto (Sing Tao 6-0 South China, sem a data).

### 1948/49

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1949/50

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1950/51

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1951/52

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1952/53

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1953/54

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Sing Tao: 24 13-3-8 69-45 x 24 11-3-10 47-53; tabela RSSSF x Wikipédia, Kwong Wah: 24 11-3-10 47-53 x 24 13-3-8 69-45.

### 1954/55

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Police (Hong Kong): 24 7-3-14 41-69 x 24 8-0-16 47-70; tabela RSSSF x Wikipédia, Royal Air Force (Hong Kong): 24 8-0-16 47-70 x 24 7-3-14 41-69.

### 1955/56

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1956/57

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1957/58

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1958/59

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF cita outra fonte com os gols um pouco diferentes em três clubes (Tung Wah 52-41, Kitchee 69-49, Caroline Hill 40-105).

### 1959/60

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1960/61

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1961/62

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1962/63

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1963/64

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos da tabela de confrontos da RSSSF (sem a data); a RSSSF avisa que Kitchee x Kwong Wah e Caroline Hill x Kwong Wah também aparecem como 1-3, e não 0-3, mas isso não fecha a tabela.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela RSSSF x Wikipédia, Kitchee: 22 17-3-2 107-34 x 22 17-3-2 108-34; tabela RSSSF x Wikipédia, Kwong Wah: 22 13-3-6 55-26 x 22 13-3-6 55-28; tabela RSSSF x Wikipédia, Caroline Hill: 22 3-3-16 30-82 x 22 3-3-16 31-82.

### 1964/65

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1965/66

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1966/67

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1967/68

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1968/69

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1969/70

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1970/71

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, South China: 26 11-7-8 55-41 x 26 11-8-7 55-41.

### 1971/72

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Police (Hong Kong): 26 10-5-11 43-53 x 26 10-5-11 45-53.

### 1972/73

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1973/74

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF dá ao Telephone 26 jogos com 4 vitórias, 7 empates e 17 derrotas (somam 28; os 15 pontos fecham com 4 e 7); a Wikipédia dá 4-6-16; fica a linha da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Yuen Long: 26 9-6-11 32-34 x 26 10-5-11 32-34; tabela RSSSF x Wikipédia, Telephone (Hong Kong): 26 4-7-17 20-50 x 26 4-6-16 20-50.

### 1974/75

- Formato: pontos corridos, 13 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1975/76

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1976/77

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1977/78

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1978/79

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Seiko: 22 19-3-0 60-13 x 22 19-3-0 60-14; tabela RSSSF x Wikipédia, Blake Garden: 22 0-7-15 10-45 x 22 0-7-15 11-45.

### 1979/80

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1980/81

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1981/82

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Bulova: 20 7-9-4 32-18 x 20 7-9-4 33-19; tabela RSSSF x Wikipédia, Eastern (Hong Kong): 20 8-4-8 24-23 x 20 8-4-8 25-24; tabela RSSSF x Wikipédia, Sea Bee: 20 7-5-8 28-30 x 20 7-5-8 28-31; tabela RSSSF x Wikipédia, South China: 20 6-5-9 21-24 x 20 6-5-9 22-24.

### 1982/83

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem um resultado solto (rodada 18, Bulova 0-0 Sea Bee); o South China não caiu porque o Police recusou o acesso.
- Diferenças: tabela RSSSF x Wikipédia, Sea Bee: 18 6-5-7 16-20 x 18 6-5-7 24-28; tabela RSSSF x Wikipédia, Happy Valley: 18 5-7-6 26-31 x 18 5-7-6 18-22; tabela RSSSF x Wikipédia, Tung Sing: 18 7-3-8 24-29 x 18 7-3-8 25-31; tabela RSSSF x Wikipédia, Tsuen Wan: 18 4-4-10 17-23 x 18 4-4-10 19-25.

### 1983/84

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Bulova e Zindabad deixaram a liga depois da temporada (o limite de 3 estrangeiros), e ninguém caiu.
- Diferenças: tabela RSSSF x Wikipédia, Seiko: 16 10-5-1 40-19 x 16 10-5-1 39-19; tabela RSSSF x Wikipédia, Tung Sing: 16 4-5-7 14-21 x 16 4-5-7 14-20.

### 1984/85

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1985/86

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1986/87

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1987/88

- Formato: pontos corridos, 9 clubes, com o empate decidido nos pênaltis (2 pontos para o vencedor, 1 para o perdedor).
- Jogos: nenhuma.
- os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os empates; o número de cada um na observação da linha).

### 1988/89

- Formato: pontos corridos, 10 clubes, com o empate decidido nos pênaltis (2 pontos para o vencedor, 1 para o perdedor).
- Jogos: nenhuma.
- os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os empates; o número de cada um na observação da linha).

### 1989/90

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem um resultado solto ("Known score": Sea Bee 2-2 Eastern).
- a lista de campeões da Wikipédia dá o Eastern em 2º; a tabela da RSSSF e a da Wikipédia dão o Lai Sun (Po Chai Pills), 31 pontos, que fica.

### 1990/91

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem dois resultados soltos ("Known Results").

### 1991/92

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Diferenças: tabela RSSSF x Wikipédia, Kui Tan: 18 5-5-8 22-24 x 18 5-5-8 23-25.

### 1992/93

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- vice: a lista da RSSSF dá o South China, mas a tabela final da própria RSSSF e a lista de campeões da Wikipédia dão o Instant-Dict em 2º (39 pontos; o South China fez 30, em 3º).

### 1994/95

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1995/96

- Formato: duas fases em turno único (10 clubes), e final entre os vencedores.
- Jogos: RSSSF.
- a tabela da primeira fase da RSSSF dá 16 gols contra ao Golden (Sun Hei); a metade de cima da tabela de confrontos soma 14, e a tabela só fecha com 14 (com 16, os gols contra da fase somam 162 e os pró, 160).
- classificação: o campeão e o vice pela final; depois a soma das duas fases; os números somam os jogos das fases (sem a final).
- caixas da Wikipédia: 0 placares iguais, 0 diferentes.
- Diferenças: tabela, Primeira fase, Sun Hei: RSSSF {'jogos': 9, 'vitorias': 4, 'empates': 4, 'derrotas': 1, 'gols_pro': 16, 'gols_contra': 16}, jogos {'jogos': 9, 'vitorias': 4, 'empates': 4, 'derrotas': 1, 'gols_pro': 16, 'gols_contra': 14}.

### 1996/97

- Formato: duas fases em turno e returno (7 clubes), e final entre os vencedores.
- Jogos: RSSSF.
- na primeira fase a tabela da RSSSF dá ao Instant-Dict 36 gols pró e ao Golden 30 contra; a tabela de confrontos dá 35 e 29 (um gol a menos num dos dois Instant-Dict x Golden, 4-0 e 2-1; não se sabe qual); na segunda fase a RSSSF dá ao Sing Tao 1 empate em 12 jogos (3-1-6, somam 10; os 12 pontos e a tabela de confrontos dão 3 empates); três datas da tabela de confrontos põem um clube em dois jogos no mesmo dia (Instant-Dict em 20/10/1996, South China e Rangers em 15/04/1997): ficam como estão.
- classificação: o campeão e o vice pela final; depois a soma das duas fases; os números somam os jogos das fases (sem a final).
- caixas da Wikipédia: 0 placares iguais, 0 diferentes.
- Diferenças: tabela, Primeira fase, Double Flower: RSSSF {'jogos': 12, 'vitorias': 10, 'empates': 1, 'derrotas': 1, 'gols_pro': 36, 'gols_contra': 9}, jogos {'jogos': 12, 'vitorias': 10, 'empates': 1, 'derrotas': 1, 'gols_pro': 35, 'gols_contra': 9}; tabela, Primeira fase, Sun Hei: RSSSF {'jogos': 12, 'vitorias': 5, 'empates': 0, 'derrotas': 7, 'gols_pro': 20, 'gols_contra': 30}, jogos {'jogos': 12, 'vitorias': 5, 'empates': 0, 'derrotas': 7, 'gols_pro': 20, 'gols_contra': 29}; tabela, Segunda fase, Sing Tao: RSSSF {'jogos': 12, 'vitorias': 3, 'empates': 1, 'derrotas': 6, 'gols_pro': 16, 'gols_contra': 19}, jogos {'jogos': 12, 'vitorias': 3, 'empates': 3, 'derrotas': 6, 'gols_pro': 16, 'gols_contra': 19}.

### 1997/98

- Formato: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira; sem final (o mesmo clube venceu as duas fases).
- Jogos: RSSSF.
- a tabela da primeira fase da RSSSF dá ao Golden (Sun Hei) 3 vitórias, 2 empates e 8 derrotas em 14 jogos (somam 13; os 11 pontos fecham com 3 e 2); a tabela de confrontos dá 9 derrotas.
- classificação: o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase).
- correção na página da RSSSF: primeira fase, Yee Hope x Sing Tao (26/12/1997): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Sing Tao 8-2-4, 28-12; Yee Hope 4-3-7, 13-18; com o 4-0, 7-2-5, 24-16 e 5-3-6, 17-14).
- Diferenças: tabela, Primeira fase, Sun Hei: RSSSF {'jogos': 14, 'vitorias': 3, 'empates': 2, 'derrotas': 8, 'gols_pro': 15, 'gols_contra': 24}, jogos {'jogos': 14, 'vitorias': 3, 'empates': 2, 'derrotas': 9, 'gols_pro': 15, 'gols_contra': 24}.

### 1998/99

- Formato: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira, e final entre os vencedores.
- Jogos: RSSSF.
- a tabela da primeira fase da RSSSF dá ao South China 6-4-4, 24-15, e ao Instant-Dict 4-4-6, 22-28; a tabela de confrontos dá 5-5-4, 23-17, e 4-5-5, 24-27: a diferença é o Instant-Dict x South China de 30/08/1998, 2-2 na tabela de confrontos, que a tabela conta como vitória do South China por 3-0 (talvez um jogo dado, sem a marca); fica o 2-2.
- classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase).
- caixas da Wikipédia: 1 placares iguais, 0 diferentes.
- Diferenças: tabela, Primeira fase, South China: RSSSF {'jogos': 14, 'vitorias': 6, 'empates': 4, 'derrotas': 4, 'gols_pro': 24, 'gols_contra': 15}, jogos {'jogos': 14, 'vitorias': 5, 'empates': 5, 'derrotas': 4, 'gols_pro': 23, 'gols_contra': 17}; tabela, Primeira fase, Double Flower: RSSSF {'jogos': 14, 'vitorias': 4, 'empates': 4, 'derrotas': 6, 'gols_pro': 22, 'gols_contra': 28}, jogos {'jogos': 14, 'vitorias': 4, 'empates': 5, 'derrotas': 5, 'gols_pro': 24, 'gols_contra': 27}.

### 1999/00

- Formato: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira, e final entre os vencedores.
- Jogos: RSSSF.
- grupo do título: o Happy Valley deixou o campo aos 87 minutos com 2-2 contra o Sun Hei (04/05/2000), e o jogo foi dado ao Sun Hei por 3-0 (RSSSF: "awarded"); o Happy Valley perdeu 3 pontos ("3 points deducted").
- classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase).
- correção na página da RSSSF: grupo do rebaixamento, Kitchee x Instant-Dict (30/04/2000): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Instant-Dict 6-0-0 e 29-13 com o bônus de 10-10, ou seja, 19-3 nos jogos; Kitchee 3-0-3; com o 4-0, 5-0-1 e 4-0-2).
- a lista de campeões da Wikipédia dá o Sun Hei em 2º (o 2º do grupo do título); fica o Happy Valley, que perdeu a final, como na RSSSF.
- caixas da Wikipédia: 1 placares iguais, 0 diferentes.

### 2000/01

- Formato: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira, e final entre os vencedores.
- Jogos: RSSSF.
- na primeira fase a lista da RSSSF põe o mesmo mandante nos dois jogos do Instant-Dict com o Orient & Yee Hope Union e nos dois do South China com o Orient & Yee Hope Union; fica a lista (a Wikipédia não tem a matriz de resultados).
- autores dos gols de 1 jogo(s) pelas caixas de jogo do artigo da Wikipédia (1 gols).
- classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase).
- correção na página da RSSSF: primeira fase, rodada 7, South China x Happy Valley (28/09/2000): a página dá 3-0, com o placar virado; a tabela da RSSSF só fecha com 0-3 (Happy Valley 9-4-1, 49-15; South China 8-4-2, 27-20; com o 3-0, 8-4-2, 46-18 e 9-4-1, 30-17).
- correção na página da RSSSF: primeira fase, rodada 11: "nstant-Dict" sem o I.
- caixas da Wikipédia: 1 placares iguais, 0 diferentes.

### 2001/02

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Xiangxue Pharmaceutical de Zhaoqing: 12 2-4-6 18-36 x 12 2-4-6 18-33.

### 2002/03

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Fukien x Happy Valley (0-1 em campo) foi dado ao Fukien por 3-0 (o Happy Valley usou um jogador sem registro).

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Nancheng Real Estate x Buler Rangers foi abandonado aos 31 minutos com 0-1, por violência, e a derrota por 0-3 foi dada aos dois ("awarded 0-3 loss to both").
- a lista da RSSSF põe o Nancheng Real Estate como mandante nos dois jogos com o Sunray Cave (0-0 e 3-0); fica a lista.

### 2004/05

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- autores dos gols de 44 jogo(s) pelas caixas de jogo do artigo da Wikipédia (118 gols).
- caixas da Wikipédia: 68 placares iguais, 1 diferentes.
- Diferenças: 2004-11-28 Sunray Cave 1-1 Citizen (Hong Kong) (caixa da Wikipédia 0-0).

### 2005/06

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.

### 2006/07

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- autores dos gols de 74 jogo(s) pelas caixas de jogo do artigo da Wikipédia (246 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 a uma letra, a letra trocada (fica a mais usada).
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 85 placares iguais, 0 diferentes.
- Artilheiro: Tales Schutz (South China), 17.

### 2007/08

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- autores dos gols de 77 jogo(s) pelas caixas de jogo do artigo da Wikipédia (282 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Detinho (South China), 19.

### 2008/09

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- autores dos gols de 137 jogo(s) pelas caixas de jogo do artigo da Wikipédia (502 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- ogol: 149 placares iguais, 0 diferentes.
- Wikipédia: 155 placares iguais, 0 diferentes.
- caixas da Wikipédia: 154 placares iguais, 0 diferentes.
- Artilheiro: Giovane (Sun Hei), 18; Detinho (South China), 18.

### 2009/10

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Tuen Mun Progoal foi desclassificado em novembro de 2009 e os jogos dele foram anulados (RSSSF: "disqualified; all results annulled"): fica fora da tabela e dos jogos.
- a tabela e a caixa de jogo da Wikipédia dão Tai Chung (Resources Capital) 0-3 South China em 16/05/2010 (South China 13-3-2, 51-21; Tai Chung 4-6-8, 14-27); o transfermarkt também dá 0-3 (20ª rodada); a RSSSF, o ogol, a matriz de resultados da Wikipédia e o Soccerway (int.soccerway.com, premier-league-2009-2010) dão 1-1, que fica (a tabela da RSSSF fecha com ele; talvez um jogo dado depois; nenhuma fonte diz).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (275 gols).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 89 placares iguais, 1 diferentes.
- Diferenças: 2010-05-16 Resources Capital 1-1 South China (caixa da Wikipédia 0-3); tabela RSSSF x Wikipédia, South China: 18 12-4-2 49-22 x 18 13-3-2 51-21; tabela RSSSF x Wikipédia, Resources Capital: 18 4-7-7 15-25 x 18 4-6-8 14-27.
- Artilheiro: Cahê (Sun Hei), 14.

### 2010/11

- Formato: pontos corridos, 10 clubes.
- Jogos: Wikipédia.
- jogos da matriz de resultados da Wikipédia, com a data e a rodada do transfermarkt (HKG1-004); o Tuen Mun x Tai Po de 25/09/2010 é 0-3 pelo transfermarkt (a matriz dá 1-2), e com ele os jogos fecham a tabela da RSSSF (Tai Po 37-21, Tuen Mun 16-30; HKG1-003); o Tai Po x Hong Kong FC é 0-0 no transfermarkt, mas o 1-1 da matriz fecha a tabela da RSSSF e fica.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data.
- 90 jogo(s) com a data e a rodada do transfermarkt (a matriz da Wikipédia não tem a data).
- Artilheiro: Jordi Tarrés (Kitchee), 12; Makhosonke Bhengu (Fourway Rangers), 12.

### 2011/12

- Formato: pontos corridos, 10 clubes.
- Jogos: ogol.
- Hong Kong Sapling x Hong Kong Pegasus: placar da Wikipédia (o ogol dá 2-0).
- Tai Po x South China: placar da Wikipédia (o ogol dá 0-0).
- autores dos gols de 54 jogo(s) pelas caixas de jogo do artigo da Wikipédia (191 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.

### 2012/13

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (317 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 1 a uma letra, a letra trocada (fica a mais usada).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: McKee (Hong Kong Pegasus), 16.

### 2013/14

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Tuen Mun e o Happy Valley foram excluídos em janeiro de 2014 e os jogos deles foram anulados (RSSSF: "excluded; all results annulled"): ficam fora da tabela e dos jogos; o "Season Playoff" das vagas da Ásia fica fora.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 73 jogo(s) pelas caixas de jogo do artigo da Wikipédia (264 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 a uma letra, a letra trocada (fica a mais usada).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 89 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o "Season Playoff" das vagas da Ásia fica fora.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 65 jogo(s) pelas caixas de jogo do artigo da Wikipédia (228 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- ogol: 72 placares iguais, 0 diferentes.
- Wikipédia: 72 placares iguais, 0 diferentes.
- caixas da Wikipédia: 68 placares iguais, 0 diferentes.
- Artilheiro: Giovane (Eastern (Hong Kong)), 17.

### 2015/16

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 68 jogo(s) pelas caixas de jogo do artigo da Wikipédia (213 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- ogol: 50 placares iguais, 0 diferentes.
- Wikipédia: 70 placares iguais, 0 diferentes.
- caixas da Wikipédia: 72 placares iguais, 0 diferentes.
- Artilheiro: Adrović (Hong Kong Pegasus), 10; Giovane (Eastern (Hong Kong)), 10.

### 2016/17

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 110 placares iguais, 0 diferentes.
- Wikipédia: 110 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 90 jogo(s) pelas caixas de jogo do artigo da Wikipédia (302 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Lucas (Kitchee), 15.

### 2018/19

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 85 jogo(s) pelas caixas de jogo do artigo da Wikipédia (325 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 1 a uma letra, a letra trocada (fica a mais usada).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Bleda (Eastern (Hong Kong)), 12; Lucas Silva (Kitchee), 12.

### 2019/20

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- a liga parou em março de 2020 pela covid-19 e voltou em 19/09/2020; Wofoo Tai Po, HK Pegasus, Yuen Long e BC Rangers desistiram (Tai Po em 29/05, os outros em 30/04) e os jogos deles foram anulados (RSSSF: "all their results were annulled"): a tabela oficial tem 6 clubes e 10 jogos cada, e o Kitchee é o campeão.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 28 jogo(s) pelas caixas de jogo do artigo da Wikipédia (99 gols).
- ogol: 30 placares iguais, 0 diferentes.
- Wikipédia: 30 placares iguais, 0 diferentes.
- caixas da Wikipédia: 30 placares iguais, 0 diferentes.
- Artilheiro: Déblé (R&F (Hong Kong)), 6; Sartori (R&F (Hong Kong)), 6.

### 2020/21

- Formato: primeira fase em turno e returno (8 clubes), segunda fase em dois grupos em turno único (título, 4 clubes; de baixo, 4) com os pontos da primeira.
- Jogos: RSSSF.
- autores dos gols de 64 jogo(s) pelas caixas de jogo do artigo da Wikipédia (221 gols).
- classificação: o grupo do título (1º ao 4º) e o de baixo (5º ao 8º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 68 placares iguais, 0 diferentes.
- caixas da Wikipédia: 68 placares iguais, 0 diferentes.
- Artilheiro: Damjanović (Kitchee), 17.

### 2021/22

- Formato: pontos corridos, 8 clubes (abandonada).
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 15 jogo(s) pelas caixas de jogo do artigo da Wikipédia (65 gols).
- sem campeão: abandonada em 25/02/2022 pela covid-19 depois de 4 rodadas (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono.
- ogol: 15 placares iguais, 0 diferentes.
- Wikipédia: 15 placares iguais, 0 diferentes.
- caixas da Wikipédia: 15 placares iguais, 0 diferentes.
- Artilheiro: Pereira (Southern District), 7; Bazán (Rangers (Hong Kong)), 7.

### 2022/23

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 85 jogo(s) pelas caixas de jogo do artigo da Wikipédia (286 gols).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 a uma letra, a letra trocada (fica a mais usada).
- autores: 10 gols com o "*" do começo do nome tirado (o marcador de lista das caixas de jogo da Wikipédia).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Artilheiro: Damjanović (Kitchee), 17; Everton (Lee Man), 17; Mingazov (Kitchee), 17.

### 2023/24

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 31 jogo(s) pelas caixas de jogo do artigo da Wikipédia (110 gols).
- autores: 51 gols com o "*" do começo do nome tirado (o marcador de lista das caixas de jogo da Wikipédia).
- ogol: 109 placares iguais, 0 diferentes.
- Wikipédia: 109 placares iguais, 0 diferentes.
- caixas da Wikipédia: 32 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 placares iguais, 0 diferentes.

### 2025/26

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos em turno único (título, 5 clubes; de baixo, 5) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 5º) e o de baixo (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 109 placares iguais, 0 diferentes.

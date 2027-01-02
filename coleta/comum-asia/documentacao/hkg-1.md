# Campeonato Honconguês (`hkg-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/hkg-1/pacote/`, do código `coleta/hkg-1/` e do relatório `docs/coleta/hkg-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 115, de 1908/09 a 2025/26; 76 sem jogos.
- **Jogos:** 2707 (2707 com placar); **gols:** 9294; **gols com autor:** 4055 (44%); **cartões:** 0.
- **Clubes:** 122; **artilheiros:** 14 edições com artilheiro (22 linhas, com empates).
- **Classificação final:** 98 edições; **tabelas publicadas guardadas para conferência:** 1091 linhas.
- **No banco:** sim; **último commit do pacote:** c7d97a96.
- **Observação da competição:** liga desde 1908/09 (Hong Kong First Division League até 2013/14; Hong Kong Premier League de 2014/15 em diante); de 1942 a 1945 não houve campeonato (a guerra); antes de 1995/96 só as tabelas (e o campeão nos anos sem tabela); a federação só reconhece os títulos desde 1945 (RSSSF), mas os de antes da guerra entram, como na Wikipédia e no South China

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 115. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1908/09 a 2025/26, as 115 edições da lista de campeões da RSSSF e da Wikipédia: a First Division de 1908/09 a 2013/14 e a Premier League de 2014/15 em diante; de 1942 a 1945 não houve campeonato). Campeão e vice: a lista da RSSSF (`hkchamp.html`; o vice de 1993/94 pela tabela). Títulos: South China 40, Kitchee 13, Seiko 9, Happy Valley 6, Royal Garrison Artillery 5, Eastern (Hong Kong) 5, Chinese AA 3, Sun Hei 3, The Buffs 2, Royal Navy (Hong Kong) 2, Kowloon Motor Bus 2, Double Flower 2, Tai Po 2, King's Own Yorkshire Light Infantry 1, Duke of Cornwall's Light Infantry 1, Royal Engineers (Hong Kong) 1, Hong Kong FC 1, Wiltshire Regiment 1, HMS Curlew 1, The King's Liverpool Regiment 1, East Surrey Regiment 1, Kowloon FC 1, Clube de Recreio 1, South Wales Borderers 1, Royal Ulster Rifles 1, South China B 1, Royal Air Force (Hong Kong) 1, Sing Tao 1, Yuen Long 1, Jardines 1, Rangers (Hong Kong) 1, Lee Man 1.

**Fontes:** RSSSF (`data/coleta/hkg-1/rsssf/`, pasta `tablesh/`: as 98 páginas de temporada que a lista de campeões liga; a tabela, as tabelas de confrontos de 1963/64 e de 1995/96 a 1999/2000 e as rodadas com as datas de 2000/01 em diante; sem autores de gols na liga); ogol (competição "premier-league-hong-kong", id 535, jogos de 2008/09 em diante, menos 2010/11, `data/coleta/hkg-1/ogol/` e `data/cache/ogol-hkg-1/`); Wikipédia em inglês (a lista de campeões; os artigos das temporadas: a tabela, a matriz de resultados de 2008/09 em diante e as caixas de jogo, "football box", com os autores dos gols, o estádio e o público, de 2004/05 em diante, em parte; os artigos dos clubes, em `data/coleta/hkg-1/wikipedia/clubes/`).

**Clubes:** 122. Nome sem o patrocinador, com "(Hong Kong)" quando o nome é genérico ou já é de um clube de outro país (Police, Army, Rangers, Royal Navy, Royal Air Force, Royal Engineers, Eastern, Citizen...). Antes da guerra cada regimento e cada navio é um clube. Identidade pela regra D-29 a (motivos no `coleta/hkg-1/clubes_hkg.py`): Sun Hei = Michelotti = Voicelink = Golden (o Michelotti confirmado na Wikipédia zh); Double Flower = Instant-Dict; Sea Bee = Ernest Borel; Po Chai Pills = Lai Sun; Rangers (Hong Kong) = Buler/Bulova/Biu Chun Rangers (o clube de 1958); Fourway Rangers (Fourway Athletics, 2008/09 a 2011/12) ≠ Rangers; Metro Gallery (Yokohama FC Hong Kong, YFCMD, Dreams Metro Gallery; a compra da vaga do Fourway em 2012) ≠ Fourway Rangers; Hong Kong Pegasus = TSW/Sun Pegasus; Tai Po = Wofoo Tai Po; Southern District = Royal/KC Southern; Resources Capital = Tai Chung; Dreams (Hong Kong) = Biu Chun Glory Sky ≠ Hong Kong Sapling (2011/12); os três times chineses "Xiangxue Pharmaceutical" (2001/02, 2002/03 e 2003/04, 2004/05) são clubes à parte. Os times de clubes da China continental levam o país CHN.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados ficam de fora (2009/10, 2013/14 e 2019/20, os de quem foi excluído ou desistiu); jogo abandonado e jogado de novo: fica o novo. Jogos: a RSSSF; o ogol em 2011/12 (conferido com as caixas de jogo da Wikipédia); a matriz da Wikipédia em 2010/11, com a data e a rodada do transfermarkt (e o Tuen Mun 0-3 Tai Po dele, que fecha a tabela da RSSSF). Correções com prova em `coleta/hkg-1/explicacoes.py` (placares virados nas tabelas de confrontos de 1997/98 e 1999/2000 e na rodada 7 de 2000/01, que fecham as tabelas da RSSSF). Classificação: a tabela final da RSSSF, com o campeão e o vice da lista em cima; nas temporadas em fases, a final e os grupos (parte2.py). Pontos por vitória tirados da tabela (2 até 1986/87, 3 de 1987/88 em diante; em 1987/88 e 1988/89 o empate decidido nos pênaltis valia 2 pontos ao vencedor, que ficam em `ajuste_pontos`). Rebaixado: o marcado na página, conferido contra a temporada seguinte (quem caiu e ficou pela vaga de outro clube fica com a marca e a nota, D-319; o salvo pela ampliação da liga fica sem a marca, com a nota). Artilheiro só com duas fontes que batem no nome e nos gols (D-75): a soma dos gols com autor (ao menos 95% dos gols com autor) conferida com a Wikipédia zh, ou as listas das Wikipédias en e zh (D-312). Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, apóstrofo, hífen, a sobra "*" da página).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 28.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1995/96, 1996/97, 1997/98, 1998/99.
- **Edições sem tabela para conferir** (83): 1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1921/22, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1928/29, 1929/30, 1930/31, 1931/32, 1932/33, 1933/34, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1939/40, 1940/41, 1941/42, 1945/46, 1946/47, 1947/48, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95.
- **Edições com menos jogos que o esperado:** 1947/48 (1 de 209), 1982/83 (1 de 90), 1989/90 (1 de 72), 1990/91 (2 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1910s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1920s | 10 | 3 | 67% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 10 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 7 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 132 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 2 | 0% | 0% | 50% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 420 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 823 | 100% | 0% | 73% | 59% | 0% | 54% | 54% | 0.0 |
| 2010s | 10 | 824 | 100% | 4% | 100% | 75% | 0% | 71% | 69% | 0.0 |
| 2020s | 6 | 501 | 100% | 0% | 100% | 41% | 0% | 41% | 40% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1908/09: 8 clubes
- 1909/10: 6 clubes
- 1910/11 a 1911/12:  clubes
- 1912/13: 5 clubes
- 1913/14:  clubes
- 1914/15: 4 clubes
- 1915/16 a 1917/18:  clubes
- 1918/19: 5 clubes
- 1919/20 a 1922/23:  clubes
- 1923/24: 12 clubes
- 1924/25 a 1925/26: 8 clubes
- 1926/27: 9 clubes
- 1927/28:  clubes
- 1928/29 a 1930/31: 11 clubes
- 1931/32:  clubes
- 1932/33: 11 clubes
- 1933/34: 12 clubes
- 1934/35: 13 clubes
- 1935/36 a 1936/37: 14 clubes
- 1937/38 a 1939/40:  clubes
- 1940/41: 11 clubes
- 1941/42 a 1946/47:  clubes
- 1947/48: 15 clubes
- 1948/49: 13 clubes
- 1949/50 a 1950/51: 12 clubes
- 1951/52 a 1957/58: 13 clubes
- 1958/59 a 1959/60: 12 clubes
- 1960/61 a 1961/62: 13 clubes
- 1962/63 a 1969/70: 12 clubes
- 1970/71 a 1973/74: 14 clubes
- 1974/75: 13 clubes
- 1975/76 a 1979/80: 12 clubes
- 1980/81 a 1981/82: 11 clubes
- 1982/83: 10 clubes
- 1983/84 a 1984/85: 9 clubes
- 1985/86: 10 clubes
- 1986/87: 8 clubes
- 1987/88: 9 clubes
- 1988/89: 10 clubes
- 1989/90: 9 clubes
- 1990/91 a 1995/96: 10 clubes
- 1996/97: 7 clubes
- 1997/98 a 2000/01: 8 clubes
- 2001/02: 7 clubes
- 2002/03: 8 clubes
- 2003/04: 10 clubes
- 2004/05: 9 clubes
- 2005/06: 8 clubes
- 2006/07 a 2007/08: 10 clubes
- 2008/09: 13 clubes
- 2009/10 a 2013/14: 10 clubes
- 2014/15 a 2015/16: 9 clubes
- 2016/17: 11 clubes
- 2017/18 a 2018/19: 10 clubes
- 2019/20: 6 clubes
- 2020/21 a 2021/22: 8 clubes
- 2022/23: 10 clubes
- 2023/24: 11 clubes
- 2024/25: 9 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1908/09 a 1909/10: 2
- 1910/11 a 1911/12: 
- 1912/13: 2
- 1913/14: 
- 1914/15: 2
- 1915/16 a 1917/18: 
- 1918/19: 2
- 1919/20 a 1920/21: 
- 1921/22: 2
- 1922/23: 
- 1923/24 a 1926/27: 2
- 1927/28: 
- 1928/29 a 1930/31: 2
- 1931/32: 
- 1932/33 a 1936/37: 2
- 1937/38 a 1939/40: 
- 1940/41: 2
- 1941/42 a 1946/47: 
- 1947/48 a 1986/87: 2
- 1987/88 a 2025/26: 3

**Nome oficial:**

- 1908/09 a 2013/14: Hong Kong First Division League <ano>
- 2014/15 a 2025/26: Hong Kong Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1908/09: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1909/10: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1910/11 a 1911/12: pontos corridos (sem a tabela: só o campeão)
- 1912/13: pontos corridos, 5 clubes (sem jogos: só a tabela final)
- 1913/14: pontos corridos (sem a tabela: só o campeão e o vice)
- 1914/15: pontos corridos, 4 clubes (sem jogos: só a tabela final)
- 1915/16 a 1917/18: pontos corridos (sem a tabela: só o campeão)
- 1918/19: pontos corridos, 5 clubes (sem jogos: só a tabela final)
- 1919/20: pontos corridos (sem a tabela: só o campeão)
- 1920/21: pontos corridos (sem a tabela: só o campeão e o vice)
- 1921/22: pontos corridos (só os dois primeiros da tabela), com desempate do título
- 1922/23: pontos corridos (sem a tabela: só o campeão e o vice)
- 1923/24: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1924/25 a 1925/26: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1926/27: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1927/28: pontos corridos (sem a tabela: só o campeão)
- 1928/29: pontos corridos, 11 clubes (sem jogos: só a tabela final), com desempate do título
- 1929/30 a 1930/31: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 1931/32: pontos corridos (sem a tabela: só o campeão)
- 1932/33: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 1933/34: pontos corridos, 12 clubes (sem jogos: só a tabela final), com desempate do título
- 1934/35: pontos corridos, 13 clubes (sem jogos: só a tabela final)
- 1935/36 a 1936/37: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1937/38: pontos corridos (sem a tabela: só o campeão e o vice)
- 1938/39: pontos corridos (sem a tabela: só o campeão)
- 1939/40: pontos corridos (sem a tabela: só o campeão e o vice)
- 1940/41: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 1941/42: pontos corridos (não terminou; sem dados)
- 1945/46 a 1946/47: pontos corridos (sem a tabela: só o campeão e o vice)
- 1947/48: pontos corridos, 15 clubes (jogos incompletos)
- 1948/49: pontos corridos, 13 clubes (sem jogos: só a tabela final)
- 1949/50 a 1950/51: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1951/52 a 1957/58: pontos corridos, 13 clubes (sem jogos: só a tabela final)
- 1958/59 a 1959/60: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1960/61 a 1961/62: pontos corridos, 13 clubes (sem jogos: só a tabela final)
- 1962/63: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1963/64: pontos corridos, 12 clubes
- 1964/65 a 1969/70: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1970/71 a 1973/74: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1974/75: pontos corridos, 13 clubes (sem jogos: só a tabela final)
- 1975/76 a 1979/80: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1980/81 a 1981/82: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 1982/83: pontos corridos, 10 clubes (jogos incompletos)
- 1983/84 a 1984/85: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1985/86: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1986/87: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1987/88: pontos corridos, 9 clubes, com o empate decidido nos pênaltis (2 pontos para o vencedor, 1 para o perdedor)
- 1988/89: pontos corridos, 10 clubes, com o empate decidido nos pênaltis (2 pontos para o vencedor, 1 para o perdedor)
- 1989/90: pontos corridos, 9 clubes (jogos incompletos)
- 1990/91: pontos corridos, 10 clubes (jogos incompletos)
- 1991/92 a 1994/95: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1995/96: duas fases em turno único (10 clubes), e final entre os vencedores
- 1996/97: duas fases em turno e returno (7 clubes), e final entre os vencedores
- 1997/98: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira; sem final (o mesmo clube venceu as duas fases)
- 1998/99 a 2000/01: primeira fase em turno e returno (8 clubes) e segunda fase em dois grupos de 4 em turno e returno (título e rebaixamento) com a metade dos pontos e gols da primeira, e final entre os vencedores
- 2001/02: pontos corridos, 7 clubes
- 2002/03: pontos corridos, 8 clubes
- 2003/04: pontos corridos, 10 clubes
- 2004/05: pontos corridos, 9 clubes
- 2005/06: pontos corridos, 8 clubes
- 2006/07 a 2007/08: pontos corridos, 10 clubes
- 2008/09: pontos corridos, 13 clubes
- 2009/10 a 2013/14: pontos corridos, 10 clubes
- 2014/15 a 2015/16: pontos corridos, 9 clubes
- 2016/17: pontos corridos, 11 clubes
- 2017/18 a 2018/19: pontos corridos, 10 clubes
- 2019/20: pontos corridos, 6 clubes
- 2020/21: primeira fase em turno e returno (8 clubes), segunda fase em dois grupos em turno único (título, 4 clubes; de baixo, 4) com os pontos da primeira
- 2021/22: pontos corridos, 8 clubes (abandonada)
- 2022/23: pontos corridos, 10 clubes
- 2023/24: pontos corridos, 11 clubes
- 2024/25: pontos corridos, 9 clubes
- 2025/26: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos em turno único (título, 5 clubes; de baixo, 5) com os pontos da primeira

**Fases e grupos de cada edição com mais de uma fase:**

- 1921/22: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1928/29: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1933/34: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1995/96: Primeira fase (liga); Segunda fase (liga); Final (mata_mata, jogo_unico)
- 1996/97: Primeira fase (liga); Segunda fase (liga); Final (mata_mata, jogo_unico)
- 1997/98: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 1998/99: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1999/00: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2000/01: Primeira fase (liga); Segunda fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2020/21: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2025/26: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 97 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1908/09: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1909/10: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "unclear whether final match was played; total goal difference -9")
- 1910/11: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1911/12: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a lista de campeões da Wikipédia dá "King's Own Rifles"; fica o King's Own Yorkshire Light Infantry da RSSSF
- 1912/13: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); o King's Own Yorkshire Light Infantry foi transferido para Singapura em janeiro de 1913 (RSSSF)
- 1913/14: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1914/15: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1915/16: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); o vice não é conhecido (RSSSF: "runners-up not known but Hong Kong West were relegated")
- 1916/17: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1917/18: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1918/19: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "unclear whether remaining 3 matches RGA were played"); o Manchester Regiment desistiu (RSSSF: "withdrew") e fica fora da tabela
- 1919/20: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1920/21: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1921/22: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1922/23: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a lista de campeões e o artigo da temporada na Wikipédia dão "King's Own Rifiles"; fica The King's Liverpool Regiment da RSSSF
- 1923/24: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a RSSSF tem a tabela de 2 de maio ("Table (May 2)"), com os clubes entre 10 e 22 jogos; a Wikipédia só tem o campeão
- 1924/25: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "unclear whether final match was played; total goal difference -1")
- 1925/26: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1926/27: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a tabela é a da Wikipédia (a da RSSSF, "published 14th April 1927", vem sem as posições e com dois jogos por fazer, HKFC x Kowloon e HKFC x South China); o HMS Tamar desistiu depois de 9 jogos ("results annulled"); tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1927/28: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1928/29: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "unclear whether remaining 2 matches of Recreio were played; total goal difference +1"); Somerset Light Infantry e Chinese AA empataram em pontos e o título foi decidido no desempate (1-1 na prorrogação e 2-1 no segundo jogo)
- 1929/30: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); Chinese AA e Royal Navy empataram em pontos; a RSSSF diz "Chinese AA champions, presumably after a playoff against Royal Navy" (o jogo não é conhecido)
- 1930/31: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1931/32: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a lista de campeões da Wikipédia dá o South Wales Borderers; o artigo da temporada na Wikipédia e a RSSSF dão o Royal Navy, que fica
- 1932/33: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1933/34: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "total goal difference -7"); South Wales Borderers e St. Joseph's empataram em pontos e o título foi decidido no desempate (3-0, 04/05/1934)
- 1934/35: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "total goal difference -1"); o último jogo, RGA x St. Joseph's, foi dado ao RGA porque o St. Joseph's se apresentou com menos jogadores, e a tabela não conta os gols dele
- 1935/36: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a RSSSF dá os nomes curtos ("Athletic", "Club", "Rifles", "Fusiliers", "RA (Lyemun)"), ligados pela tabela da Wikipédia com os mesmos números; "no guaranteed promotion or relegation between divisions"
- 1936/37: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); tabela "reported" (RSSSF: "total goal difference +20"); a RSSSF dá ao Police 26 jogos com 2 vitórias, 5 empates e 18 derrotas (somam 25; os pontos, 9, fecham com eles); a Wikipédia dá 25 jogos; fica a linha da RSSSF
- 1937/38: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); o campeão é o South China B, o segundo time do South China, que jogava a mesma 1ª divisão (decisão do Guilherme de 23/12/2026: clube à parte, como na RSSSF); a Wikipédia e o South China contam o título para o South China (41 títulos)
- 1938/39: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1939/40: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial)
- 1940/41: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); a última temporada completa antes da ocupação japonesa (dezembro de 1941)
- 1941/42: antes da guerra: a RSSSF avisa que "the Hongkong FA only recognises trophy winners since its own reconstruction in 1945"; a Wikipédia e o South China contam o título (decisão do Guilherme de 23/12/2026: edição oficial); sem campeão: a temporada não terminou (a ocupação japonesa, em dezembro de 1941; RSSSF: "unfinished"); sem tabela
- 1945/46: a primeira temporada depois da guerra, a da reconstrução da federação; só o campeão e o vice são conhecidos
- 1947/48: um jogo não foi disputado (RSSSF: "one match not played"); a RSSSF tem só um resultado solto (Sing Tao 6-0 South China, sem a data)
- 1958/59: a RSSSF cita outra fonte com os gols um pouco diferentes em três clubes (Tung Wah 52-41, Kitchee 69-49, Caroline Hill 40-105)
- 1963/64: jogos da tabela de confrontos da RSSSF (sem a data); a RSSSF avisa que Kitchee x Kwong Wah e Caroline Hill x Kwong Wah também aparecem como 1-3, e não 0-3, mas isso não fecha a tabela; 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1973/74: a RSSSF dá ao Telephone 26 jogos com 4 vitórias, 7 empates e 17 derrotas (somam 28; os 15 pontos fecham com 4 e 7); a Wikipédia dá 4-6-16; fica a linha da RSSSF
- 1982/83: a RSSSF só tem um resultado solto (rodada 18, Bulova 0-0 Sea Bee); o South China não caiu porque o Police recusou o acesso
- 1983/84: Bulova e Zindabad deixaram a liga depois da temporada (o limite de 3 estrangeiros), e ninguém caiu
- 1987/88: os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os empates; o número de cada um na observação da linha)
- 1988/89: os empates foram decididos nos pênaltis: 2 pontos para o vencedor e 1 para o perdedor (a tabela fica com os empates; o número de cada um na observação da linha)
- 1989/90: a RSSSF só tem um resultado solto ("Known score": Sea Bee 2-2 Eastern); a lista de campeões da Wikipédia dá o Eastern em 2º; a tabela da RSSSF e a da Wikipédia dão o Lai Sun (Po Chai Pills), 31 pontos, que fica
- 1990/91: a RSSSF só tem dois resultados soltos ("Known Results")
- 1993/94: vice: a lista da RSSSF dá o South China, mas a tabela final da própria RSSSF e a lista de campeões da Wikipédia dão o Instant-Dict em 2º (39 pontos; o South China fez 30, em 3º)
- 1995/96: a tabela da primeira fase da RSSSF dá 16 gols contra ao Golden (Sun Hei); a metade de cima da tabela de confrontos soma 14, e a tabela só fecha com 14 (com 16, os gols contra da fase somam 162 e os pró, 160); classificação: o campeão e o vice pela final; depois a soma das duas fases; os números somam os jogos das fases (sem a final)
- 1996/97: na primeira fase a tabela da RSSSF dá ao Instant-Dict 36 gols pró e ao Golden 30 contra; a tabela de confrontos dá 35 e 29 (um gol a menos num dos dois Instant-Dict x Golden, 4-0 e 2-1; não se sabe qual); na segunda fase a RSSSF dá ao Sing Tao 1 empate em 12 jogos (3-1-6, somam 10; os 12 pontos e a tabela de confrontos dão 3 empates); três datas da tabela de confrontos põem um clube em dois jogos no mesmo dia (Instant-Dict em 20/10/1996, South China e Rangers em 15/04/1997): ficam como estão; classificação: o campeão e o vice pela final; depois a soma das duas fases; os números somam os jogos das fases (sem a final)
- 1997/98: a tabela da primeira fase da RSSSF dá ao Golden (Sun Hei) 3 vitórias, 2 empates e 8 derrotas em 14 jogos (somam 13; os 11 pontos fecham com 3 e 2); a tabela de confrontos dá 9 derrotas; classificação: o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase); correção na página da RSSSF: primeira fase, Yee Hope x Sing Tao (26/12/1997): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Sing Tao 8-2-4, 28-12; Yee Hope 4-3-7, 13-18; com o 4-0, 7-2-5, 24-16 e 5-3-6, 17-14)
- 1998/99: a tabela da primeira fase da RSSSF dá ao South China 6-4-4, 24-15, e ao Instant-Dict 4-4-6, 22-28; a tabela de confrontos dá 5-5-4, 23-17, e 4-5-5, 24-27: a diferença é o Instant-Dict x South China de 30/08/1998, 2-2 na tabela de confrontos, que a tabela conta como vitória do South China por 3-0 (talvez um jogo dado, sem a marca); fica o 2-2; classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase)
- 1999/00: grupo do título: o Happy Valley deixou o campo aos 87 minutos com 2-2 contra o Sun Hei (04/05/2000), e o jogo foi dado ao Sun Hei por 3-0 (RSSSF: "awarded"); o Happy Valley perdeu 3 pontos ("3 points deducted"); classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase); correção na página da RSSSF: grupo do rebaixamento, Kitchee x Instant-Dict (30/04/2000): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Instant-Dict 6-0-0 e 29-13 com o bônus de 10-10, ou seja, 19-3 nos jogos; Kitchee 3-0-3; com o 4-0, 5-0-1 e 4-0-2); a lista de campeões da Wikipédia dá o Sun Hei em 2º (o 2º do grupo do título); fica o Happy Valley, que perdeu a final, como na RSSSF
- 2000/01: na primeira fase a lista da RSSSF põe o mesmo mandante nos dois jogos do Instant-Dict com o Orient & Yee Hope Union e nos dois do South China com o Orient & Yee Hope Union; fica a lista (a Wikipédia não tem a matriz de resultados); autores dos gols de 1 jogo(s) pelas caixas de jogo do artigo da Wikipédia (1 gols); classificação: o campeão e o vice pela final; depois o grupo do título e o do rebaixamento, pela posição; os números somam os jogos das fases (sem a final; os pontos sem a metade levada da primeira fase); correção na página da RSSSF: primeira fase, rodada 7, South China x Happy Valley (28/09/2000): a página dá 3-0, com o placar virado; a tabela da RSSSF só fecha com 0-3 (Happy Valley 9-4-1, 49-15; South China 8-4-2, 27-20; com o 3-0, 8-4-2, 46-18 e 9-4-1, 30-17); correção na página da RSSSF: primeira fase, rodada 11: "nstant-Dict" sem o I
- 2002/03: o Fukien x Happy Valley (0-1 em campo) foi dado ao Fukien por 3-0 (o Happy Valley usou um jogador sem registro)
- 2003/04: Nancheng Real Estate x Buler Rangers foi abandonado aos 31 minutos com 0-1, por violência, e a derrota por 0-3 foi dada aos dois ("awarded 0-3 loss to both"); a lista da RSSSF põe o Nancheng Real Estate como mandante nos dois jogos com o Sunray Cave (0-0 e 3-0); fica a lista
- 2004/05: autores dos gols de 44 jogo(s) pelas caixas de jogo do artigo da Wikipédia (118 gols)
- 2006/07: autores dos gols de 74 jogo(s) pelas caixas de jogo do artigo da Wikipédia (246 gols)
- 2007/08: autores dos gols de 77 jogo(s) pelas caixas de jogo do artigo da Wikipédia (282 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2008/09: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); autores dos gols de 137 jogo(s) pelas caixas de jogo do artigo da Wikipédia (502 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2009/10: o Tuen Mun Progoal foi desclassificado em novembro de 2009 e os jogos dele foram anulados (RSSSF: "disqualified; all results annulled"): fica fora da tabela e dos jogos; a tabela e a caixa de jogo da Wikipédia dão Tai Chung (Resources Capital) 0-3 South China em 16/05/2010 (South China 13-3-2, 51-21; Tai Chung 4-6-8, 14-27); o transfermarkt também dá 0-3 (20ª rodada); a RSSSF, o ogol, a matriz de resultados da Wikipédia e o Soccerway (int.soccerway.com, premier-league-2009-2010) dão 1-1, que fica (a tabela da RSSSF fecha com ele; talvez um jogo dado depois; nenhuma fonte diz); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (275 gols)
- 2010/11: jogos da matriz de resultados da Wikipédia, com a data e a rodada do transfermarkt (HKG1-004); o Tuen Mun x Tai Po de 25/09/2010 é 0-3 pelo transfermarkt (a matriz dá 1-2), e com ele os jogos fecham a tabela da RSSSF (Tai Po 37-21, Tuen Mun 16-30; HKG1-003); o Tai Po x Hong Kong FC é 0-0 no transfermarkt, mas o 1-1 da matriz fecha a tabela da RSSSF e fica; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data; 90 jogo(s) com a data e a rodada do transfermarkt (a matriz da Wikipédia não tem a data)
- 2011/12: Hong Kong Sapling x Hong Kong Pegasus: placar da Wikipédia (o ogol dá 2-0); Tai Po x South China: placar da Wikipédia (o ogol dá 0-0); autores dos gols de 54 jogo(s) pelas caixas de jogo do artigo da Wikipédia (191 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2012/13: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (317 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2013/14: o Tuen Mun e o Happy Valley foram excluídos em janeiro de 2014 e os jogos deles foram anulados (RSSSF: "excluded; all results annulled"): ficam fora da tabela e dos jogos; o "Season Playoff" das vagas da Ásia fica fora; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 73 jogo(s) pelas caixas de jogo do artigo da Wikipédia (264 gols)
- 2014/15: o "Season Playoff" das vagas da Ásia fica fora; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 65 jogo(s) pelas caixas de jogo do artigo da Wikipédia (228 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2015/16: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 68 jogo(s) pelas caixas de jogo do artigo da Wikipédia (213 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2016/17: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 90 jogo(s) pelas caixas de jogo do artigo da Wikipédia (302 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 85 jogo(s) pelas caixas de jogo do artigo da Wikipédia (325 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2019/20: a liga parou em março de 2020 pela covid-19 e voltou em 19/09/2020; Wofoo Tai Po, HK Pegasus, Yuen Long e BC Rangers desistiram (Tai Po em 29/05, os outros em 30/04) e os jogos deles foram anulados (RSSSF: "all their results were annulled"): a tabela oficial tem 6 clubes e 10 jogos cada, e o Kitchee é o campeão; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 28 jogo(s) pelas caixas de jogo do artigo da Wikipédia (99 gols)
- 2020/21: autores dos gols de 64 jogo(s) pelas caixas de jogo do artigo da Wikipédia (221 gols); classificação: o grupo do título (1º ao 4º) e o de baixo (5º ao 8º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 15 jogo(s) pelas caixas de jogo do artigo da Wikipédia (65 gols); sem campeão: abandonada em 25/02/2022 pela covid-19 depois de 4 rodadas (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 85 jogo(s) pelas caixas de jogo do artigo da Wikipédia (286 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 5 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 31 jogo(s) pelas caixas de jogo do artigo da Wikipédia (110 gols); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 11 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: classificação: o grupo do título (1º ao 5º) e o de baixo (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- South China: 40
- Kitchee: 13
- Seiko: 9
- Happy Valley: 6
- Royal Garrison Artillery: 5
- Eastern (Hong Kong): 5
- Chinese AA: 3
- Sun Hei: 3
- The Buffs: 2
- Royal Navy (Hong Kong): 2
- Kowloon Motor Bus: 2
- Double Flower: 2
- Tai Po: 2
- King's Own Yorkshire Light Infantry: 1
- Duke of Cornwall's Light Infantry: 1
- Royal Engineers (Hong Kong): 1
- Hong Kong FC: 1
- Wiltshire Regiment: 1
- HMS Curlew: 1
- The King's Liverpool Regiment: 1
- East Surrey Regiment: 1
- Kowloon FC: 1
- Clube de Recreio: 1
- South Wales Borderers: 1
- Royal Ulster Rifles: 1
- South China B: 1
- Royal Air Force (Hong Kong): 1
- Sing Tao: 1
- Yuen Long: 1
- Jardines: 1
- Rangers (Hong Kong): 1
- Lee Man: 1
- Sem campeão: 1941/42, 2021/22

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1908/09 | The Buffs | Royal Garrison Artillery |
| 1909/10 | Royal Garrison Artillery | The Buffs |
| 1910/11 | The Buffs | — |
| 1911/12 | King's Own Yorkshire Light Infantry | — |
| 1912/13 | Royal Garrison Artillery | King's Own Yorkshire Light Infantry |
| 1913/14 | Duke of Cornwall's Light Infantry | Royal Engineers (Hong Kong) |
| 1914/15 | Royal Garrison Artillery | Police (Hong Kong) |
| 1915/16 | Royal Garrison Artillery | — |
| 1916/17 | Royal Engineers (Hong Kong) | — |
| 1917/18 | Royal Garrison Artillery | — |
| 1918/19 | Royal Navy (Hong Kong) | Hong Kong FC |
| 1919/20 | Hong Kong FC | — |
| 1920/21 | Wiltshire Regiment | Royal Garrison Artillery |
| 1921/22 | HMS Curlew | Hong Kong FC |
| 1922/23 | The King's Liverpool Regiment | HMS Ambrose |
| 1923/24 | South China | East Surrey Regiment |
| 1924/25 | East Surrey Regiment | South China |
| 1925/26 | Kowloon FC | East Surrey Regiment |
| 1926/27 | Clube de Recreio | Chinese AA |
| 1927/28 | Chinese AA | — |
| 1928/29 | Chinese AA | Somerset Light Infantry |
| 1929/30 | Chinese AA | Royal Navy (Hong Kong) |
| 1930/31 | South China | Kowloon FC |
| 1931/32 | Royal Navy (Hong Kong) | — |
| 1932/33 | South China | South Wales Borderers |
| 1933/34 | South Wales Borderers | St. Joseph's |
| 1934/35 | South China | Police (Hong Kong) |
| 1935/36 | South China | Chinese AA |
| 1936/37 | Royal Ulster Rifles | South China |
| 1937/38 | South China B | Middlesex Regiment |
| 1938/39 | South China | — |
| 1939/40 | South China | Eastern (Hong Kong) |
| 1940/41 | South China | Eastern (Hong Kong) |
| 1941/42 | — | — |
| 1945/46 | Royal Air Force (Hong Kong) | 44 Commandos |
| 1946/47 | Sing Tao | South China |
| 1947/48 | Kitchee | Sing Tao |
| 1948/49 | South China | Kowloon Motor Bus |
| 1949/50 | Kitchee | Kowloon Motor Bus |
| 1950/51 | South China | Kowloon Motor Bus |
| 1951/52 | South China | Army (Hong Kong) |
| 1952/53 | South China | Kitchee |
| 1953/54 | Kowloon Motor Bus | South China |
| 1954/55 | South China | Kitchee |
| 1955/56 | Eastern (Hong Kong) | South China |
| 1956/57 | South China | Kitchee |
| 1957/58 | South China | Kowloon Motor Bus |
| 1958/59 | South China | Kowloon Motor Bus |
| 1959/60 | South China | Happy Valley |
| 1960/61 | South China | Happy Valley |
| 1961/62 | South China | Happy Valley |
| 1962/63 | Yuen Long | Tung Wah |
| 1963/64 | Kitchee | Happy Valley |
| 1964/65 | Happy Valley | South China |
| 1965/66 | South China | Happy Valley |
| 1966/67 | Kowloon Motor Bus | South China |
| 1967/68 | South China | Sing Tao |
| 1968/69 | South China | Sing Tao |
| 1969/70 | Jardines | Sing Tao |
| 1970/71 | Rangers (Hong Kong) | Jardines |
| 1971/72 | South China | Caroline Hill |
| 1972/73 | Seiko | South China |
| 1973/74 | South China | Seiko |
| 1974/75 | Seiko | Happy Valley |
| 1975/76 | South China | Seiko |
| 1976/77 | South China | Seiko |
| 1977/78 | South China | Happy Valley |
| 1978/79 | Seiko | Happy Valley |
| 1979/80 | Seiko | Happy Valley |
| 1980/81 | Seiko | South China |
| 1981/82 | Seiko | Happy Valley |
| 1982/83 | Seiko | Bulova |
| 1983/84 | Seiko | Bulova |
| 1984/85 | Seiko | South China |
| 1985/86 | South China | Happy Valley |
| 1986/87 | South China | Eastern (Hong Kong) |
| 1987/88 | South China | Happy Valley |
| 1988/89 | Happy Valley | South China |
| 1989/90 | South China | Po Chai Pills |
| 1990/91 | South China | Happy Valley |
| 1991/92 | South China | Eastern (Hong Kong) |
| 1992/93 | Eastern (Hong Kong) | South China |
| 1993/94 | Eastern (Hong Kong) | Double Flower |
| 1994/95 | Eastern (Hong Kong) | South China |
| 1995/96 | Double Flower | South China |
| 1996/97 | South China | Double Flower |
| 1997/98 | Double Flower | South China |
| 1998/99 | Happy Valley | South China |
| 1999/00 | South China | Happy Valley |
| 2000/01 | Happy Valley | Double Flower |
| 2001/02 | Sun Hei | Happy Valley |
| 2002/03 | Happy Valley | Sun Hei |
| 2003/04 | Sun Hei | Kitchee |
| 2004/05 | Sun Hei | Happy Valley |
| 2005/06 | Happy Valley | Sun Hei |
| 2006/07 | South China | Kitchee |
| 2007/08 | South China | Citizen (Hong Kong) |
| 2008/09 | South China | Kitchee |
| 2009/10 | South China | Hong Kong Pegasus |
| 2010/11 | Kitchee | South China |
| 2011/12 | Kitchee | Hong Kong Pegasus |
| 2012/13 | South China | Kitchee |
| 2013/14 | Kitchee | Hong Kong Pegasus |
| 2014/15 | Kitchee | Eastern (Hong Kong) |
| 2015/16 | Eastern (Hong Kong) | Kitchee |
| 2016/17 | Kitchee | Eastern (Hong Kong) |
| 2017/18 | Kitchee | Tai Po |
| 2018/19 | Tai Po | R&F (Hong Kong) |
| 2019/20 | Kitchee | Eastern (Hong Kong) |
| 2020/21 | Kitchee | Eastern (Hong Kong) |
| 2021/22 | — | — |
| 2022/23 | Kitchee | Lee Man |
| 2023/24 | Lee Man | Tai Po |
| 2024/25 | Tai Po | Lee Man |
| 2025/26 | Kitchee | Tai Po |

**Rebaixados marcados na classificação:** 100 em 56 edições (só onde a tabela publicada marca a queda); quem mais caiu: Hong Kong FC (15), Police (Hong Kong) (7), Caroline Hill (5), Army (Hong Kong) (4), Rangers (Hong Kong) (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1987/88: South China +2
- 1987/88: Happy Valley +5
- 1987/88: Sing Tao +5
- 1987/88: Sea Bee +1
- 1987/88: Double Flower +5
- 1987/88: Eastern (Hong Kong) +3
- 1987/88: Tsuen Wan +6
- 1987/88: Po Chai Pills +2
- 1987/88: May Ching +2
- 1988/89: Happy Valley +5
- 1988/89: Double Flower +6
- 1988/89: Sing Tao +8
- 1988/89: Tin Tin +4
- 1988/89: Eastern (Hong Kong) +7
- 1988/89: Tsuen Wan +3
- 1988/89: Sea Bee +4
- 1988/89: Police (Hong Kong) +4
- 1988/89: Hong Kong FC +4

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/hkg-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **1997/98 · 1:** «4-0 (26/12)	1-2 (24/11)» → «0-4 (26/12)	1-2 (24/11)»: primeira fase, Yee Hope x Sing Tao (26/12/1997): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Sing Tao 8-2-4, 28-12; Yee Hope 4-3-7, 13-18; com o 4-0, 7-2-5, 24-16 e 5-3-6, 17-14)
- **1999/00 · 1:** «Kitchee 	4-0 (30/4)» → «Kitchee 	0-4 (30/4)»: grupo do rebaixamento, Kitchee x Instant-Dict (30/04/2000): a tabela de confrontos dá 4-0, com o placar virado; a tabela da RSSSF só fecha com 0-4 (Instant-Dict 6-0-0 e 29-13 com o bônus de 10-10, ou seja, 19-3 nos jogos; Kitchee 3-0-3; com o 4-0, 5-0-1 e 4-0-2)
- **2000/01 · 1:** «South China   3-0 Happy Valley» → «South China   0-3 Happy Valley»: primeira fase, rodada 7, South China x Happy Valley (28/09/2000): a página dá 3-0, com o placar virado; a tabela da RSSSF só fecha com 0-3 (Happy Valley 9-4-1, 49-15; South China 8-4-2, 27-20; com o 3-0, 8-4-2, 46-18 e 9-4-1, 30-17)
- **2000/01 · 2:** «nstant-Dict   2-0 Kitchee» → «Instant-Dict  2-0 Kitchee»: primeira fase, rodada 11: "nstant-Dict" sem o I

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 10)

- **1936/37:** a RSSSF dá ao Police 26 jogos com 2 vitórias, 5 empates e 18 derrotas (somam 25; os pontos, 9, fecham com eles); a Wikipédia dá 25 jogos; fica a linha da RSSSF
- **1973/74:** a RSSSF dá ao Telephone 26 jogos com 4 vitórias, 7 empates e 17 derrotas (somam 28; os 15 pontos fecham com 4 e 7); a Wikipédia dá 4-6-16; fica a linha da RSSSF
- **1995/96:** a tabela da primeira fase da RSSSF dá 16 gols contra ao Golden (Sun Hei); a metade de cima da tabela de confrontos soma 14, e a tabela só fecha com 14 (com 16, os gols contra da fase somam 162 e os pró, 160)
- **1996/97:** na primeira fase a tabela da RSSSF dá ao Instant-Dict 36 gols pró e ao Golden 30 contra; a tabela de confrontos dá 35 e 29 (um gol a menos num dos dois Instant-Dict x Golden, 4-0 e 2-1; não se sabe qual); na segunda fase a RSSSF dá ao Sing Tao 1 empate em 12 jogos (3-1-6, somam 10; os 12 pontos e a tabela de confrontos dão 3 empates); três datas da tabela de confrontos põem um clube em dois jogos no mesmo dia (Instant-Dict em 20/10/1996, South China e Rangers em 15/04/1997): ficam como estão
- **1997/98:** a tabela da primeira fase da RSSSF dá ao Golden (Sun Hei) 3 vitórias, 2 empates e 8 derrotas em 14 jogos (somam 13; os 11 pontos fecham com 3 e 2); a tabela de confrontos dá 9 derrotas
- **1998/99:** a tabela da primeira fase da RSSSF dá ao South China 6-4-4, 24-15, e ao Instant-Dict 4-4-6, 22-28; a tabela de confrontos dá 5-5-4, 23-17, e 4-5-5, 24-27: a diferença é o Instant-Dict x South China de 30/08/1998, 2-2 na tabela de confrontos, que a tabela conta como vitória do South China por 3-0 (talvez um jogo dado, sem a marca); fica o 2-2
- **2000/01:** na primeira fase a lista da RSSSF põe o mesmo mandante nos dois jogos do Instant-Dict com o Orient & Yee Hope Union e nos dois do South China com o Orient & Yee Hope Union; fica a lista (a Wikipédia não tem a matriz de resultados)
- **2003/04:** a lista da RSSSF põe o Nancheng Real Estate como mandante nos dois jogos com o Sunray Cave (0-0 e 3-0); fica a lista
- **2009/10:** a tabela e a caixa de jogo da Wikipédia dão Tai Chung (Resources Capital) 0-3 South China em 16/05/2010 (South China 13-3-2, 51-21; Tai Chung 4-6-8, 14-27); o transfermarkt também dá 0-3 (20ª rodada); a RSSSF, o ogol, a matriz de resultados da Wikipédia e o Soccerway (int.soccerway.com, premier-league-2009-2010) dão 1-1, que fica (a tabela da RSSSF fecha com ele; talvez um jogo dado depois; nenhuma fonte diz)
- **2010/11:** jogos da matriz de resultados da Wikipédia, com a data e a rodada do transfermarkt (HKG1-004); o Tuen Mun x Tai Po de 25/09/2010 é 0-3 pelo transfermarkt (a matriz dá 1-2), e com ele os jogos fecham a tabela da RSSSF (Tai Po 37-21, Tuen Mun 16-30; HKG1-003); o Tai Po x Hong Kong FC é 0-0 no transfermarkt, mas o 1-1 da matriz fecha a tabela da RSSSF e fica

### Identidade dos clubes

Regras em `coleta/hkg-1/clubes_hkg.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Hong Kong: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube sem o patrocinador, na grafia da RSSSF ou do artigo da Wikipédia em inglês (South
China, Kitchee, Happy Valley, Seiko, Sing Tao, Tai Po, Lee Man...). Com "(Hong Kong)" quando o nome é genérico ou já é
de um clube de outro país no banco ou nos pacotes (Police (Hong Kong), Army (Hong Kong), Rangers (Hong Kong), Royal
Navy (Hong Kong), Royal Air Force (Hong Kong), Royal Engineers (Hong Kong), Eastern (Hong Kong), Citizen (Hong Kong),
Fire Services (Hong Kong), Telephone (Hong Kong), Mutual (Hong Kong), YMCA (Hong Kong), Dreams (Hong Kong), Sheffield
United (Hong Kong)). Antes da guerra quase todos os times são de regimentos e navios britânicos: cada regimento e cada
navio é um clube, com o nome por extenso (a RSSSF usa siglas: "R.G.A." = Royal Garrison Artillery, "K.O.Y.L.I." = King's
Own Yorkshire Light Infantry, "R.A.M.C." = Royal Army Medical Corps; nas tabelas de 1935/36, nomes curtos: "Athletic" =
Chinese AA, "Club" = Hong Kong FC, "Rifles" = Royal Ulster Rifles, "Fusiliers" = Royal Welch Fusiliers, pela tabela da
Wikipédia com os mesmos números).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF ("Name change for 1990/91: Sea Bee become Ernest Borel"), pelos artigos dos clubes na Wikipédia em
inglês (data/coleta/hkg-1/wikipedia/clubes/, consulta de 23/12/2026) e pelas tabelas casadas pelos números:
- troca de nome, o mesmo clube:
  - South China = South China AA = South China A = South China Athletics; Hong Kong FC = HKFC = Hong Kong Football Club;
    Chinese AA = Chinese Athletic Association; Eastern (Hong Kong) = Eastern AA = Eastern Salon = Eastern LL = Eastern SC;
    Kowloon Motor Bus = KMB; Jardines = Jardine;
  - Sea Bee = Ernest Borel (1990/91 a 1992/93; RSSSF: "Sea Bee become Ernest Borel");
  - Double Flower = Lai Sun Double Flower (1988/89) = Instant-Dict (1991/92 a 2000/01; RSSSF: "Double Flower become
    Instant-Dict"; o artigo do Double Flower: "very successful in the 1990s under the name Instant-Dict") = Double
    Flower (2001/02 e 2002/03; "Instant-Dict replaced by Double Flower");
  - Po Chai Pills = Lai Sun (1989/90 e 1990/91; RSSSF: "Po Chai Pills become Lai Sun"); o Po Chai Pills de 2000/01 fica o
    mesmo clube (a confirmar: nenhuma fonte diz se é o dos anos 80);
  - Sun Hei = Michelotti (1991/92 e 1992/93) = Voicelink (1993/94) = Golden (1994/95 a 1998/99) = Xiangxue Sun Hei =
    Convoy Sun Hei = Sunray Cave JC Sun Hei (a RSSSF: "Michelotti become Voicelink", "Voicelink become Golden"; o artigo
    do Sun Hei: "Sun Hei entered the Hong Kong First Division under the name Golden in the 1994–95 season"). A ligação
    com o Michelotti foi confirmada em 24/12/2026: a Wikipédia em chinês de 1993/94 diz "依波路宣佈退出甲組 ... 米芝路易名聲控通"
    (o Ernest Borel saiu da 1ª divisão; o Michelotti passou a se chamar Voicelink), e a de 1994/95, "聲控通易名好易通" (o
    Voicelink virou Golden). O artigo do Sea Bee, que dá o Voicelink na vaga do Ernest Borel, fica contra as duas fontes
    (data/cache/ident-hkg-1/);
  - Rangers (Hong Kong) = Uhlsport Rangers = Buler Rangers = Bulova Rangers = Biu Chun Rangers / BC Rangers (de 2012/13
    em diante) = Lee Man Rangers (2016/17) (o artigo: o clube de 1958, com os nomes de cada época; de 2009/10 a 2011/12 o
    Rangers jogou a 2ª divisão como Ongood, Biu Chun e Kam Fung);
  - Hong Kong Pegasus = TSW Pegasus = Sun Pegasus = HK Pegasus (o artigo: "In July 2012, the club was renamed as Sun
    Pegasus ... renamed Hong Kong Pegasus following a takeover ... renamed back to TSW Pegasus");
  - Tai Po = Wofoo Tai Po = NT Realty Wofoo Tai Po; Southern District = Royal Southern = KC Southern; Yuen Long = I-Sky
    Yuen Long = KMB Yuen Long; Lee Man = Lee Man Warriors; North District = Crownity North District; Kowloon City =
    Kowloon City District; Kui Tan; Yee Hope = Orient & Yee Hope Union; Sai Kung Friends = Sai Kung;
  - Resources Capital = Tai Chung (o artigo: "formerly known as Tai Chung Football Club ... before rebranding in 2016";
    o clube foi comprado, não a vaga);
  - Workable = Shek Kip Mei (RSSSF 2007/08: "newly promoted Shek Kip Mei were renamed Workable");
  - Dreams (Hong Kong) = Biu Chun Glory Sky (2016/17) = Dreams (o artigo do Hong Kong Sapling: o clube refeito em 2016
    jogou como Biu Chun Glory Sky e, depois da compra do clube em 2017, como Dreams FC);
- outro clube:
  - Fourway Rangers (o Fourway Athletics de 2008/09 = Fourway Rangers de 2009/10 e 2010/11 = Biu Chun Rangers de
    2011/12): o artigo do Metro Gallery diz que o Fourway "merged with Rangers in the Hong Kong Second Division", mas o do
    Rangers mostra o Rangers na 2ª divisão de 2009/10 a 2011/12 com outros nomes: o Fourway Rangers não continua o
    Rangers;
  - Metro Gallery (Yokohama FC Hong Kong, 2012/13 e 2013/14; YFCMD, 2014/15; Dreams Metro Gallery, 2015/16): "Yokohama
    F.C. purchased the Hong Kong Football Association membership of the team" (compra da vaga do Fourway Rangers: outro
    clube). Confirmado em 24/12/2026 pela Wikipédia em chinês (騰翱足球會): o Yokohama FC comprou a vaga que sobrou do Biu
    Chun Rangers e a "借用" (alugou) sem prazo por 400 mil dólares de Hong Kong, com uma empresa nova e o elenco do Sham
    Shui Po; a vaga do Rangers original voltou ao Rangers;
  - Hong Kong Sapling (2011/12; "dissolved in 2012") ≠ Dreams (Hong Kong) (o Sapling refeito em 2016: refundação);
  - Tuen Mun Progoal (2008/09 e 2009/10; "borrowed the entities of Shek Kip Mei") ≠ Workable ≠ Tuen Mun (2010/11 a
    2012/13, o Tuen Mun SA);
  - os três times chineses com o nome do patrocinador Xiangxue Pharmaceutical (o artigo: "the name of several teams
    from mainland China"): o clube juvenil de Zhaoqing de 2001/02, o time B do Guangzhou de 2002/03 e 2003/04 e o time B
    do Hunan Shoking de 2004/05; o Xiangxue Eisiti de 2008/09 (o time B do Shenzhen) é outro. Confirmado em 24/12/2026:
    o artigo descreve os três ("Guangdong Mingfeng, a youth football club from Zhaoqing ... replaced by the reserve team
    of Guangzhou F.C. ... the reserve team of another Chinese football club Hunan Shoking"), e a Wikipédia em chinês do
    广东名峰 diz que o clube de Zhaoqing jogou 2001/02 com o nome "香雪制葯";
  - Sunray Cave (2003/04 e 2004/05, o time B do Guangzhou Rizhiquan) ≠ Lanwa (2005/06 a 2007/08, "a direct replacement
    for Sunray Cave", clube de Dongguan) ≠ Sun Hei (que só usou o patrocinador Sunray Cave de 2011/12 a 2013/14);
  - Seiko ≠ Bulova; Eastern (Hong Kong) ≠ Eastern District; South China ≠ South China B (decisão do Guilherme de
    23/12/2026: os dois jogaram a mesma 1ª divisão, 1924/25 e 1934/35 a 1948/49); HMS Tamar (1912/13 e 1923/24 a
    1926/27) ≠ Royal Navy (Hong Kong); os dois times da artilharia de 1935/36 (Lyemun e Stonecutters) ≠ Royal Garrison
    Artillery; Little Sai Wan (a RSSSF: "aka R.A.F. Sai Wan") ≠ Royal Air Force (Hong Kong); Army (Hong Kong) (1948/49
    em diante, "all regimental teams combined into Army") ≠ os regimentos.
- País: os times de clubes da China continental levam o país CHN (Xiangxue Pharmaceutical, Nancheng Real Estate, Lanwa,
  Sunray Cave, Xiangxue Eisiti e R&F (Hong Kong), o time satélite do Guangzhou, baseado em Guangzhou); os times de
  seleção (Hong Kong 08, a olímpica; Hong Kong U-23) e os outros, HKG. O R&F foi confirmado em 24/12/2026: o artigo
  ("based in Guangzhou, China ... a satellite team of Chinese Super League side Guangzhou City") e a Wikipédia em chinês
  (富力R&F: "唯一一支在港超作賽的香港境外球隊", o único time de fora de Hong Kong na liga, e "中國足球協會旗下球隊", filiado à
  federação chinesa). Os outros têm a mesma prova nos artigos: Lanwa ("Chinese ... club located in Dongguan"), Nancheng
  ("founded ... by the Dongguan City Sports Bureau ... as a foreign team"), Xiangxue Eisiti ("a Chinese football team").
```

## 8. O que não deu para coletar

- **Fora do pacote:** a guerra (1942 a 1945), a Senior Challenge Shield, a Viceroy Cup, a FA Cup, a League Cup, a 2ª e a 3ª divisões, o "Season Playoff" das vagas da Ásia (2013/14 e 2014/15), os jogos de exibição e 2026/27, em andamento.
- **Edições sem jogos:** 76 (1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1929/30, 1930/31, 1931/32, 1932/33, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1939/40, 1940/41, 1941/42, 1945/46, 1946/47, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1991/92, 1992/93, 1993/94, 1994/95).
- **Edições sem jogos** (76): 1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1929/30, 1930/31, 1931/32, 1932/33, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1939/40, 1940/41, 1941/42, 1945/46, 1946/47, 1948/49, 1949/50, 1950/51, 1951/52, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1991/92, 1992/93, 1993/94, 1994/95.
- **Décadas com menos da metade dos gols com autor:** 1920s, 1930s, 1940s, 1960s, 1980s, 1990s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1920s, 1930s, 1940s, 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Faltam os autores dos gols antes de 2004/05 e em parte de 2004/05, 2006/07, 2011/12, 2013/14 e 2023/24. 2016/17, 2024/25 e 2025/26 ficam sem nenhum, porque a Wikipédia não tem caixas de jogo. As súmulas da HKFA (hkfa.com) resolveriam, e trariam os cartões.
- Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Po Chai Pills; Lai Sun.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/hkg-1.md`):

- HKG1-001 (media) D artilheiro (grafia) — 2012/13: Wikipédia zh (香港甲組足球聯賽, 歷屆神射手): 2012－13 麥基 (McKee), 太陽飛馬 (Sun Pegasus), 16 gols; juntando as duas grafias, a soma do pacote também dá 16 | SUGESTÃO: juntar "Mckee" em "McKee" (os 2 gols) e o artilheiro de 2012/13 = McKee
- HKG1-002 (baixa) D artilheiros de uma fonte só (D-75) — 2007/08 a 2022/23 (12 edições): Wikipédia zh (a lista 歷屆神射手 até 2012/13 e o 射手榜 de cada temporada da Premier League, com a referência do hkfa.com): confere nome e número em 13 das 15 linhas (2007/08 Detinho 19; 2008/09 Giovane 18; 2009/10 Cahê 14; 2015
- HKG1-003 (media) C placar (fonte nova) — 2010/11: transfermarkt (gesamtspielplan, saison_id 2010): Tuen Mun 0-3 Tai Po em 25/09/2010; com o 0-3 o Tai Po fica 37-21 e o Tuen Mun 16-30, exatamente a tabela da RSSSF (hk2011). O transfermarkt não foi tentado | SUGESTÃO: 201
- HKG1-004 (baixa) C datas (fonte nova) — 2010/11: transfermarkt (saison_id 2010): os 90 jogos com data e rodada (de 04/09/2010 a 23/05/2011); 72 casados pelo par de clubes e pelo placar, 70 com o mesmo placar (o 201011-0086 é a HKG1-003; o Tai Po 1-1 Hong Kong FC da mat
- HKG1-005 (baixa) C placar em aberto (4ª fonte) — 2009/10: transfermarkt (saison_id 2009, 20ª rodada): Tai Chung 0-3 South China em 16/05/2010. Ficam 3 fontes para cada lado; a RSSSF fecha a tabela dela com o 1-1 e a Wikipédia fecha a dela com o 0-3. Não muda campeão nem rebaixa
- HKG1-006 (baixa) B rebaixado no campo que ficou (D-269) — 1982/83; 1990/91: RSSSF hk83: "NB: South China not relegated after Police refused promotion"; hk91: "9.Sing Tao ... Relegated" e "NB: Lai Sun withdrew for 1991/92". Os dois caíram no campo e ficaram pela vaga de outro clube (recusa do ace
- HKG1-007 (baixa) B salvo pela ampliação, sem nota — 2005/06; 2012/13: RSSSF hk06: "South China were originally relegated (Hong Kong 08 being exempt from relegation) but reprieved due to the extension"; hk2013: linha de corte depois do 8º e "NB: Yokohama FC not relegated as top level extend
- HKG1-008 (baixa) D grafias do mesmo jogador — 2007/08 a 2025/26: a regra de juntar grafias no mesmo clube e temporada (e a D-313 entre temporadas); o caso do McKee muda o artilheiro (HKG1-001) | SUGESTÃO: juntar os 27 pares (fica a grafia mais usada); os 20 "nome dentro do outro" só c

## 10. Arquivos e comandos

Código em `coleta/hkg-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga de Hong Kong no ogol ("premier-league-hong-kong", id 535; o ogol junta a |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Hong Kong para data/coleta/hkg-1/rsssf/: a lista de campeões (hkchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/hkg-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga de Hong Kong pela lista da RSSSF (data/coleta/hkg-1/rsssf/hkchamp.html, de |
| `clubes_hkg.py` | Identidade dos clubes da liga de Hong Kong: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga de Hong Kong, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Hong Kong, já com o nome de exibição dos clubes (clubes_hkg.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Honconguês (hkg-1) em data/coleta/hkg-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Hong Kong (data/coleta/hkg-1/rsssf/, pasta tablesh/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga de Hong Kong em fases, pela página da RSSSF (mecanismo copiado do coleta/sgp-1/parte2.py, que veio |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/hkg-1.md) a partir do pacote e de data/coleta/hkg-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/hkg-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-hkg-1/`.
- Pacote: `data/coleta/hkg-1/pacote/`; relatório: `docs/coleta/hkg-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/hkg-1/baixar_ogol.py
python coleta/hkg-1/baixar_rsssf.py
python coleta/hkg-1/baixar_wikipedia.py
python coleta/hkg-1/importar.py
python coleta/hkg-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py hkg-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


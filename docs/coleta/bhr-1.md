# Campeonato Bareinita (1ª divisão) — coleta de dados

Gerado por `python coleta/bhr-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bhr-1/pacote/`.

**Edições:** 70. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1956/57 a 2025/26, as 70 edições da
lista de campeões da RSSSF, "Number of Titles (70, since 1957)", a mesma contagem da Wikipédia e do ogol; 2026/27, em
andamento, fica de fora). A temporada é a da lista, com dois anos (a RSSSF usa o ano final: 1957 é a 1956/57; a liga de
classificação de fevereiro a maio de 2002 é a 2001/02). Campeão: a lista da RSSSF (`bahchamp.html`). Títulos: Al-Muharraq 36, Al-Riffa 14, Bahrain Club 5, Al-Ahli de Manama 5, Al-Hidd 2, Al-Khaldiya 2, Al-Nasr (Bahrein) 1, Al-Najma de Manama 1, Al-Hala 1, East Riffa 1, Busaiteen 1, Malkiya 1.

O que há em cada período: só o campeão em 36 edições (1956/57 a 1982/83, 1985/86 a 1987/88, 1989/90 a 1993/94 e
1996/97); só a tabela em 1983/84 (só os jogos e os pontos), 1984/85, 1988/89 (só a tabela do meio do turno e o
campeão), 1994/95 (com 6 resultados soltos), 1995/96 (só o quadrangular final) e 1997/98; tabela e jogos de 1998/99 a
2025/26, com 1999/00 em fases (dois grupos, segunda fase em dois grupos, semifinais, 3º lugar, final e grupo do
rebaixamento) e 2000/01 só com o 1º turno.

**Fora do pacote:** a Amir Cup / King's Cup, a FA Cup, a Crown Prince Cup, a Super Cup, a Federation Cup, a Elite Cup,
a 2ª divisão, a repescagem ("Promotion/Relegation Playoff", "Playoff Against Ninth Place") e a liga de empresas; o
torneio de 1931 (Muharraq) e o de 1951 (BAPCO), com a Força Aérea e empresas, que a RSSSF não conta; 2026/27.

**Fontes:** RSSSF (`data/coleta/bhr-1/rsssf/`, pasta `tablesb/`: as 34 páginas de temporada que a lista de campeões liga,
com a tabela e as rodadas com as datas; autores só em 2003/04 e 2005/06); ogol (competição "liga-barenita", id 821,
jogos em 2009/10, 2012/13, 2013/14 e de 2015/16 em diante, `data/coleta/bhr-1/ogol/` e `data/cache/ogol-bhr-1/`);
Wikipédia em inglês (artigos das temporadas: tabela de 1983/84 em diante e a matriz de resultados em 2009/10, 2011/12,
2019/20 e de 2022/23 em diante; os artigos dos clubes, em `data/coleta/bhr-1/wikipedia/clubes/`) e em árabe (os artigos
do Al-Najma, do Al-Shabab e do Al-Ittihad, em `wikipedia/clubes_ar/`). Pendências de fonte de 26/12/2026: Soccerway
(`coleta/bhr-1/soccerway.py`, cache `data/cache/sw-bhr-1/`): os 55 jogos de 2010/11 (fecham a tabela da RSSSF nos 8
clubes), a data de 85 jogos de 2011/12 e 2 jogos que a matriz não tem, e a data do jogo de 2025/26 que o ogol copiou;
kooora (notícia de 11/02/2012, `data/cache/kooora-bhr-1/`): os outros 2 jogos de 2011/12, que passa a ter os 90 e fecha
a tabela da RSSSF nos 10 clubes.

**Clubes:** 25, todos do Bahrein. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club" (menos Bahrain Club e
Manama Club), com a cidade quando o nome já é de um clube de outro país (Al-Ahli de Manama, Al-Najma de Manama,
Al-Shabab de Manama, Al-Ittihad de Manama, Al-Qadisiya de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri) e com o
país quando nem a cidade se sabe (Al-Nasr (Bahrein), o campeão de 1958/59; Al-Khaleej (Bahrein), de 1988/89).
Identidade pela regra D-29 a (motivos no `coleta/bhr-1/clubes_bhr.py`): Al-Riffa = West Riffa (troca de nome em 2001;
a RSSSF: "Riffa (includes West Riffa)"); Bahrain Club = Bahrain (+ Al-Khaleej em 2002); Al-Hidd = Al-Sahel (fusão de
2002 do Qalali e do Hidd, rebatizada Al-Hadd em 2006/07; o clube guarda a fundação do Hidd, 1945); Al-Najma de Manama =
Al-Hilal (1996-2001) = Al-Wehda (1977-1996) = Al-Arabi, o campeão de 1974/75 (a linhagem do artigo em árabe do Al-Najma,
com a fonte do jornal Al-Ayam, e do artigo da liga na Wikipédia em inglês, "Al-Arabi (Al-Najma SC now)"; o "Al-Arabi"
da fusão do Al-Ittifaq de 2002 é outro, o de Daraz, de 1984; confirmado pelas conquistas do Al-Najma no Al-Ayam); separados: Al-Qadisiya de Manama, Qalali,
Jidhafs (no Al-Shabab de 2001), Al-Ittifaq de Maqaba e Al-Tadamun de Buri (fusões de 2002), East Riffa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (2010/11: o Al-Shabab e o Malkiya, que desistiram) ficam de fora. Jogos: a RSSSF; o ogol em 2025/26 (a
RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF fecha com ele; a
matriz da Wikipédia em 2011/12 (com o Soccerway e o kooora); o Soccerway em 2010/11. O mando: o da lista da RSSSF (quase todos os jogos no Estádio Nacional; a
lista às vezes põe o mesmo clube na frente nos dois jogos do par); onde a matriz da Wikipédia tem os dois jogos do par,
o mando sai dela. Correções com prova em `coleta/bhr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o
campeão em cima; em 1999/00, o mata-mata e depois cada fase. Pontos por vitória tirados da tabela (2 até 1994/95, 3 de
1995/96 em diante). Rebaixado: o marcado na tabela e os de `explicacoes.REBAIXADO` (repescagem perdida e abaixo da linha
cheia: 2003/04, 2004/05, 2006/07, 2008/09, 2023/24); sem a marca os readmitidos (1998/99 e 2005/06, rebaixamento
anulado); conferido com a temporada seguinte. Mando do Soccerway em 5 jogos (`explicacoes.MANDO_SW`). Artilheiro: a soma
dos gols com autor quando ao menos 95% dos gols têm autor e a temporada tem todos os jogos (nenhuma temporada); e, pela D-312, a Wikipédia en e a ar quando batem (2006/07 Rico, 2019/20 Kamil Al-Aswad, 2020/21 e 2021/22 Mahdi Abduljabbar). Hora (só em 2025/26): a do Bahrein (o ogol dá a de Brasília; conferida com o Soccerway,
96 de 96 iguais em UTC). Data (D-228, 25/12/2026): o jogo de um cabeçalho com vários dias ("Round 2 [Dec 2-4]") fica
sem data, com "data entre 2 e 4/12 (a página dá só o intervalo)" na observação: 82 jogos, todos de 1998/99 (os
outros cabeçalhos de vários dias das páginas são de copas).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 41 (1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1996/97, 1997/98).

**Resumo:** 2875 jogos, 306 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1956/57 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1957/58 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1958/59 |  | 0 | 0 | 0 | nenhuma | Al-Nasr (Bahrein) | — |
| 1959/60 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1960/61 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1961/62 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1962/63 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1963/64 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1964/65 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1965/66 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1966/67 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1967/68 |  | 0 | 0 | 0 | nenhuma | Bahrain Club | — |
| 1968/69 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Manama | — |
| 1969/70 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1970/71 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1971/72 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Manama | — |
| 1972/73 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1973/74 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1974/75 |  | 0 | 0 | 0 | nenhuma | Al-Najma de Manama | — |
| 1975/76 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1976/77 |  | 0 | 0 | 0 | nenhuma | Al-Ahli de Manama | — |
| 1977/78 |  | 0 | 0 | 0 | nenhuma | Bahrain Club | — |
| 1978/79 |  | 0 | 0 | 0 | nenhuma | Al-Hala | — |
| 1979/80 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1980/81 |  | 0 | 0 | 0 | nenhuma | Bahrain Club | — |
| 1981/82 |  | 0 | 0 | 0 | nenhuma | Al-Riffa | — |
| 1982/83 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1983/84 | 9 | 0 | 0 | 0 | nenhuma | Al-Muharraq | Bahrain Club |
| 1984/85 | 9 | 0 | 0 | 0 | nenhuma | Bahrain Club | Al-Muharraq |
| 1985/86 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1986/87 |  | 0 | 0 | 0 | nenhuma | Al-Riffa | — |
| 1987/88 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1988/89 | 10 | 0 | 0 | 0 | nenhuma | Bahrain Club | — |
| 1989/90 |  | 0 | 0 | 0 | nenhuma | Al-Riffa | — |
| 1990/91 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1991/92 |  | 0 | 0 | 0 | nenhuma | Al-Muharraq | — |
| 1992/93 |  | 0 | 0 | 0 | nenhuma | Al-Riffa | — |
| 1993/94 |  | 0 | 0 | 0 | nenhuma | East Riffa | — |
| 1994/95 | 10 | 6 | 16 | 0 | RSSSF | Al-Muharraq | Al-Riffa |
| 1995/96 | 4 | 0 | 0 | 0 | RSSSF | Al-Ahli de Manama | Al-Muharraq |
| 1996/97 |  | 0 | 0 | 0 | nenhuma | Al-Riffa | — |
| 1997/98 | 10 | 0 | 0 | 0 | nenhuma | Al-Riffa | Al-Muharraq |
| 1998/99 | 10 | 90 | 261 | 0 | RSSSF | Al-Muharraq | Al-Ahli de Manama |
| 1999/00 | 12 | 102 | 326 | 0 | RSSSF | Al-Riffa | East Riffa |
| 2000/01 | 12 | 66 | 224 | 0 | RSSSF | Al-Muharraq | Busaiteen |
| 2001/02 | 18 | 153 | 512 | 0 | RSSSF | Al-Muharraq | Al-Ahli de Manama |
| 2002/03 | 10 | 90 | 323 | 0 | RSSSF | Al-Riffa | Al-Muharraq |
| 2003/04 | 10 | 90 | 293 | 52 | RSSSF | Al-Muharraq | Al-Riffa |
| 2004/05 | 10 | 90 | 282 | 0 | RSSSF | Al-Riffa | Al-Muharraq |
| 2005/06 | 10 | 90 | 278 | 254 | RSSSF | Al-Muharraq | Al-Ahli de Manama |
| 2006/07 | 12 | 132 | 374 | 0 | RSSSF | Al-Muharraq | Al-Riffa |
| 2007/08 | 12 | 132 | 398 | 0 | RSSSF | Al-Muharraq | Busaiteen |
| 2008/09 | 19 | 171 | 534 | 0 | RSSSF | Al-Muharraq | Al-Riffa |
| 2009/10 | 10 | 90 | 263 | 0 | RSSSF | Al-Ahli de Manama | Al-Muharraq |
| 2010/11 | 8 | 55 | 179 | 0 | Soccerway | Al-Muharraq | Al-Riffa |
| 2011/12 | 10 | 90 | 264 | 0 | Wikipédia | Al-Riffa | Al-Muharraq |
| 2012/13 | 10 | 90 | 299 | 0 | RSSSF | Busaiteen | Al-Muharraq |
| 2013/14 | 10 | 90 | 228 | 0 | RSSSF | Al-Riffa | Manama Club |
| 2014/15 | 10 | 90 | 247 | 0 | RSSSF | Al-Muharraq | Al-Hidd |
| 2015/16 | 10 | 90 | 235 | 0 | RSSSF | Al-Hidd | Al-Muharraq |
| 2016/17 | 10 | 90 | 230 | 0 | RSSSF | Malkiya | Al-Riffa |
| 2017/18 | 10 | 90 | 264 | 0 | RSSSF | Al-Muharraq | Al-Najma de Manama |
| 2018/19 | 10 | 90 | 259 | 0 | RSSSF | Al-Riffa | Manama Club |
| 2019/20 | 10 | 90 | 240 | 0 | RSSSF | Al-Hidd | Al-Muharraq |
| 2020/21 | 10 | 90 | 212 | 0 | RSSSF | Al-Riffa | East Riffa |
| 2021/22 | 10 | 90 | 216 | 0 | RSSSF | Al-Riffa | Manama Club |
| 2022/23 | 12 | 132 | 333 | 0 | RSSSF | Al-Khaldiya | Manama Club |
| 2023/24 | 12 | 132 | 376 | 0 | RSSSF | Al-Khaldiya | Al-Riffa |
| 2024/25 | 12 | 132 | 362 | 0 | RSSSF | Al-Muharraq | Al-Khaldiya |
| 2025/26 | 12 | 132 | 317 | 0 | ogol | Al-Muharraq | Al-Khaldiya |

## Conferência e observações, edição a edição

### 1956/57

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1957/58

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1958/59

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1959/60

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1960/61

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1961/62

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1962/63

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1963/64

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1964/65

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1965/66

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1966/67

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1967/68

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1968/69

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1969/70

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1970/71

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1971/72

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1972/73

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1973/74

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1974/75

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1975/76

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1976/77

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1977/78

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1978/79

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1979/80

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1980/81

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1981/82

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1982/83

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1983/84

- Formato: pontos corridos, 9 clubes (só os jogos e os pontos da tabela final).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia só têm os jogos e os pontos de cada clube (2 pontos por vitória).

### 1984/85

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- na última rodada o Muharraq perdeu por W.O. o jogo com o Al-Ahli, por indisciplina (RSSSF: "had they won the match, they would have won the championship").

### 1985/86

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1986/87

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1987/88

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1988/89

- Formato: pontos corridos, 10 clubes (só a tabela do meio do turno e o campeão).
- Jogos: nenhuma.
- a RSSSF só tem a tabela do meio do turno (9 rodadas, "Table at half-way stage") e o campeão ("Champions at end of season: Bahrain"); a classificação final só tem o campeão.

### 1989/90

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1990/91

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1991/92

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1992/93

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1993/94

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1994/95

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final e só 6 resultados soltos ("Known results", sem a data).

### 1995/96

- Formato: quadrangular final, 4 clubes em turno único (só a fase final, sem os jogos; a primeira fase não é conhecida).
- Jogos: RSSSF.
- a RSSSF e a Wikipédia só têm o quadrangular final ("Championship Playoff", 4 clubes, sem os jogos); a primeira fase não é conhecida.
- classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da campanha toda (D-295: todos os jogos da edição; por jogo só quando vêm de grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela).

### 1996/97

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1997/98

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1998/99

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a RSSSF dá a data só de alguns jogos; nos outros, só o intervalo dos dias da rodada ("Round 2 [Dec 2-4]"): pela D-228, o jogo fica sem a data, com "data entre ..." na observação.

### 1999/00

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), grupo do rebaixamento, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- depois da 1ª fase a RSSSF diz que o Al-Hilal não caiu e o Qalali também subiu: 12 clubes em dois grupos.
- a tabela da 1ª fase da RSSSF dá 11 pontos ao Qalali com 2 vitórias, 4 empates e 4 derrotas (seriam 10; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "1 bonus point?"; fica o número da RSSSF, sem explicação.
- Qalali: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da campanha toda (D-295: todos os jogos da edição; por jogo só quando vêm de grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- correção na página da RSSSF: Championship Playoff, grupo A, 6ª rodada: o jogo abandonado aos 77 minutos com 0-2 conta na tabela da RSSSF com esse placar (Muharraq 6 jogos, 4-2-0, 15-8; East Riffa 6 jogos, 3-1-2, 11-8; sem ele os dois ficam com 5 jogos e 2 gols a menos): o resultado foi mantido.

### 2000/01

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem os jogos do 1º turno (11 rodadas).
- Malkiya: -3 ponto(s) na tabela (RSSSF; punição ou bônus).

### 2001/02

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- liga de classificação de fevereiro a maio de 2002, turno único com 18 clubes, depois das fusões de clubes da reforma de 2001/02 (RSSSF: "top-10 will build Premier Division 2002/03, bottom-8 will form First Division 2002/03"); Al-Muharraq e Al-Ahli empataram nos pontos (46): título do Muharraq pelo saldo.

### 2002/03

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2004/05

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2005/06

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2006/07

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Rico (Al-Muharraq), 25.

### 2007/08

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- a RSSSF dá 56 pontos ao Al-Muharraq com 16 vitórias, 4 empates e 2 derrotas (seriam 52; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "+4?"; fica o número da RSSSF, sem explicação (o título não muda: o 2º tem 42).
- Al-Muharraq: +4 ponto(s) na tabela (RSSSF; punição ou bônus).

### 2008/09

- Formato: pontos corridos, 19 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Al-Ahli de Manama: 18 13-3-2 35-10 x 18 13-3-2 34-9; tabela RSSSF x Wikipédia, Budaiya: 18 5-3-10 15-26 x 18 5-3-10 14-25.

### 2009/10

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 89 placares iguais, 1 diferentes.
- Diferenças: 2010-04-10 Al-Shabab de Manama 0-4 Al-Hala (Wikipédia 1-4); tabela RSSSF x Wikipédia, Al-Najma de Manama: 18 10-2-6 27-18 x 18 10-2-6 26-17; tabela RSSSF x Wikipédia, Manama Club: 18 4-6-8 23-33 x 18 4-6-8 22-32; tabela RSSSF x Wikipédia, Al-Shabab de Manama: 18 5-2-11 18-35 x 18 5-2-11 19-35; tabela RSSSF x Wikipédia, Al-Hala: 18 4-4-10 27-30 x 18 4-4-10 27-31.

### 2010/11

- Formato: pontos corridos, 8 clubes.
- Jogos: Soccerway.
- o Al-Shabab e o Malkiya desistiram e os jogos deles foram anulados (RSSSF: "withdrew, results annulled"): ficam fora da tabela e dos jogos; os jogos são os do Soccerway (a RSSSF só tem a tabela), com a data e a rodada dele.
- o Soccerway (e a tabela da Wikipédia, copiada dele) tem Al-Hala 1-0 Al-Najma de Manama em 24/05/2011 (14ª rodada), que a tabela da RSSSF não conta (13 jogos para os dois; sem ele os 8 clubes fecham, com ele o Al-Hala e o Al-Najma não fecham): fica de fora.
- jogos do Soccerway (55; a RSSSF só tem a tabela); 11 jogo(s) do Al-Shabab e do Malkiya (anulados) ficam de fora.
- Diferenças: tabela RSSSF x Wikipédia, Al-Najma de Manama: 13 1-5-7 15-24 x 14 1-5-8 15-25; tabela RSSSF x Wikipédia, Al-Hala: 13 0-7-6 13-28 x 14 1-7-6 14-28.

### 2011/12

- Formato: pontos corridos, 10 clubes.
- Jogos: Wikipédia.
- a RSSSF só tem a tabela; a matriz de resultados da Wikipédia tem 86 dos 90 jogos. Os 4 que faltam: Al-Hidd 0-0 Al-Ahli de Manama e Al-Hala 1-2 East Riffa (Soccerway, 17/03/2012), Al-Hala 3-1 Al-Ahli de Manama e Al-Hidd 1-0 Manama Club (kooora, 11/02/2012, abertura da 10ª rodada). East Riffa x Busaiteen fica 0-0 (Soccerway; a matriz dá 1-1). Com os 90 jogos, a tabela da RSSSF fecha nos 10 clubes. A data vem do Soccerway (o mesmo par e placar).
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos).
- East Riffa x Busaiteen: placar do Soccerway (0-0, 13/02/2012, com o Busaiteen na frente; a matriz da Wikipédia dá East Riffa 1-1 Busaiteen): com o 0-0 a tabela da RSSSF fecha no East Riffa e no Busaiteen (com o 1-1, os dois têm 1 gol pró e 1 contra a mais); o mando é o da matriz, que tem os dois jogos do par (o outro, Busaiteen 2-2 East Riffa, 02/12/2011, também no Soccerway).
- 4 jogo(s) que a matriz da Wikipédia não tem: Al-Hidd 0-0 Al-Ahli de Manama (Soccerway); Al-Hala 1-2 East Riffa (Soccerway); Al-Hala 3-1 Al-Ahli de Manama (kooora); Al-Hidd 1-0 Manama Club (kooora).
- 85 data(s) do Soccerway nos jogos da matriz (o mesmo par e placar).
- Diferenças: o Soccerway tem Al-Najma de Manama 0-0 Bahrain Club em 2012-02-13 (o 2º jogo do par, com o mando trocado); a matriz dá Bahrain Club 2-0 Al-Najma de Manama, que fecha a tabela da RSSSF: fica o da matriz, sem a data; tabela RSSSF x Wikipédia, Busaiteen: 18 10-4-4 34-28 x 18 10-4-4 34-25; tabela RSSSF x Wikipédia, Bahrain Club: 18 6-3-9 25-29 x 18 5-4-9 23-29; tabela RSSSF x Wikipédia, Al-Najma de Manama: 18 6-2-10 24-26 x 18 6-3-9 24-24; tabela RSSSF x Wikipédia, Al-Ahli de Manama: 18 5-3-10 15-28 x 18 5-3-10 16-28.

### 2012/13

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Najma de Manama: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 90 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Muharraq: 18 13-3-2 48-17 x 18 13-3-2 41-11; tabela RSSSF x Wikipédia, Al-Riffa: 18 8-4-6 25-25 x 18 8-4-6 24-24.

### 2013/14

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Muharraq: 18 9-7-2 26-14 x 18 9-7-2 26-15.

### 2014/15

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2015/16

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 89 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 87 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Ahli de Manama: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 89 placares iguais, 1 diferentes.
- Diferenças: 2017-09-09 Al-Riffa 3-0 Al-Ahli de Manama (ogol 3-1).

### 2018/19

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 82 placares iguais, 2 diferentes.
- Diferenças: 2019-01-28 East Riffa 0-1 Al-Najma de Manama (ogol 2-0); 2019-02-02 East Riffa 2-0 Al-Najma de Manama (ogol 0-1).

### 2019/20

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a temporada parou em março de 2020 pela covid-19; as rodadas 12 a 18 foram de agosto a outubro de 2020 (explicacoes.RETOMADA).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 43 placares iguais, 1 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- Diferenças: 2020-02-29 Al-Muharraq 4-0 Manama Club (ogol 1-0).
- Artilheiro: Kamil Al-Aswad (Al-Riffa), 14.

### 2020/21

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 67 placares iguais, 0 diferentes.
- Artilheiro: Mahdi Abduljabbar (Manama Club), 12.

### 2021/22

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 74 placares iguais, 1 diferentes.
- Diferenças: 2022-01-08 Al-Hala 1-2 Al-Muharraq (ogol 0-2).
- Artilheiro: Mahdi Abduljabbar (Manama Club), 17.

### 2022/23

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 9 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 130 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2023-02-18 East Riffa 2-1 Budaiya (Wikipédia 3-0); tabela RSSSF x Wikipédia, East Riffa: 22 5-9-8 23-27 x 22 5-9-8 24-26; tabela RSSSF x Wikipédia, Budaiya: 22 1-2-19 11-64 x 22 1-2-19 10-65.

### 2023/24

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 130 placares iguais, 2 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- Diferenças: 2023-09-22 Al-Hidd 1-2 Al-Muharraq (ogol 2-1); 2023-09-22 Al-Shabab de Manama 0-2 Manama Club (ogol 2-0).

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 131 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 2 diferentes.
- Diferenças: 2025-03-29 Al-Riffa 1-3 Sitra (Wikipédia 0-2); 2025-04-04 Al-Shabab de Manama 0-3 A'Ali (Wikipédia 0-0); tabela RSSSF x Wikipédia, Al-Khaldiya: 22 13-3-6 40-26 x 22 14-3-5 41-25; tabela RSSSF x Wikipédia, Malkiya: 22 6-10-6 23-27 x 22 5-10-7 22-28; tabela RSSSF x Wikipédia, A'Ali: 22 6-5-11 26-37 x 22 5-6-11 23-37; tabela RSSSF x Wikipédia, Manama Club: 22 2-7-13 15-48 x 22 2-8-12 16-46.

### 2025/26

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Al-Khaldiya x Al-Najma de Manama (2025-10-05): corrigido: o ogol põe o jogo da 11ª rodada (os outros dessa rodada são de 8 a 10/01/2026) em 05/10/2025, às 13:00 e com 1-3, o dia, a hora e o placar do Al-Khaldiya 1-3 Malkiya da 4ª rodada (cópia); a matriz de resultados da Wikipédia dá 3-0, que fecha a tabela da RSSSF; a data do ogol não serve.
- Al-Khaldiya x Al-Najma de Manama: data e hora do Soccerway (2026-01-09, 16:25).
- Wikipédia: 132 placares iguais, 0 diferentes.

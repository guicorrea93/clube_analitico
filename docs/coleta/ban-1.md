# Campeonato Bangladês (1ª divisão) — coleta de dados

Gerado por `python coleta/ban-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ban-1/pacote/`.

**Edições:** 71. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1948 a 2025/26, a contagem oficial de 69
títulos da RSSSF e da Wikipédia): a liga de Dhaka de 1948 a 2005 (53 edições, contada como a 1ª divisão do país,
com os anos do Paquistão Oriental, 1948 a 1970; First Division até 1991/92, Premier Division de 1993 em diante) e a
liga nacional de 2007 a 2025/26 (18 edições: B.League, Bangladesh League, Bangladesh Premier League e Bangladesh
Football League). 1972 e 2020 (abandonadas) entram sem campeão. A temporada é a da lista de campeões da RSSSF
(`bangchamp.html`): um ano quando a liga coube num ano civil ("2012", "2019"...), dois quando passou a virada; a
"2004/05" da lista é a 2005 (jogada de maio a setembro de 2005). Campeão e vice: a lista da RSSSF (o vice de 1962 pela
tabela). Títulos: Mohammedan de Dhaka 20, Abahani de Dhaka 17, Dhaka Wanderers 7, Bashundhara Kings 6, Team BJMC 5, Victoria SC 3, Dhanmondi SC 3, Muktijoddha Sangsad KC 2, Brothers Union 2, EP Gymkhana 1, BG Press 1, Azad SC 1, Sheikh Russel KC 1.

O que há em cada período: só o campeão em 1949 a 1961, 1967, 1968, 1970 e 1973 a 1983 (1948 com os participantes);
só a tabela em 1984 a 1996 (1987 com o jogo extra do título; 1991/92 com um resultado solto); todos os jogos em 1962 a
1966 e 1969 (as fichas da Wikipédia, com os autores, do Pakistan Observer;
1964 a 1966 sem tabela publicada), na liga de Dhaka de 1997/98 a 2005 (1997/98 a 2002 em fases: primeira fase, grupos
do título e do rebaixamento com os pontos acumulados e, em 2000, fase final nas duas pontas) e na liga nacional de
2007 a 2025/26 (2012 pelo calendário do transfermarkt, que fecha a tabela da RSSSF; 2010/11 com o 2º turno pelo ogol,
conferido com o transfermarkt; 2020 até a parada). A liga de Dhaka de 2001 está no fim da página "Bangladesh 2001/02"
da RSSSF (bang01), com os jogos.

**Fora do pacote:** o Campeonato Nacional (2000 a 2005/06, uma copa em paralelo, que a federação não contava como 1º
nível), a Federation Cup, a Independence Cup, a Super Cup, a Sher-e-Bangla Cup, as divisões de baixo de Dhaka, a
Championship League (2ª divisão nacional), as ligas de Chittagong e das outras cidades, os campeonatos de Dhaka antes
de 1948 (não reconhecidos) e a 2026/27 (em andamento).

**Fontes:** RSSSF (`data/coleta/ban-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas das temporadas, com a
tabela e as rodadas com as datas; autores em 2008/09 e 2009/10); ogol (competição "liga-bangladexe", jogos de 2008/09
em diante, menos 2011/12 e 2016; `data/coleta/ban-1/ogol/` e `data/cache/ogol-ban-1/`); Wikipédia em inglês (a lista de
campeões, os artigos das temporadas da liga nacional, em `wikipedia/temporadas/`, e da liga de Dhaka, em
`wikipedia/dhaka/`, com as fichas dos jogos de 1962 a 1966 e 1969 e a matriz de resultados de 1997/98, 2003/04, 2005
e de 2016 em diante; os artigos dos clubes, em `wikipedia/clubes/`).

**Clubes:** 55, todos de Bangladesh. Nome do artigo da Wikipédia em inglês, sem o "Limited" e sem o patrocinador;
os de mesmo nome em cidades diferentes levam a cidade: Abahani de Dhaka, Abahani de Chittagong e Abahani de Khulna;
Mohammedan de Dhaka e Mohammedan de Chittagong (o Mohammedan de Calcutá, da Índia, é outro). Identidade pela regra D-29
a (motivos no `coleta/ban-1/clubes_ban.py`): Abahani de Dhaka = Abahani Krira Chakra (1972, a reorganização do Iqbal SC)
= Abahani Ltd.; Dhanmondi SC = Dhanmondi Club (1962) = Lt. Sheikh Jamal Dhanmondi Club (2010) = Dhanmondi Sports Club
(2026); Team BJMC = EPIDC = BIDC/BJIC (a RSSSF soma os 5 títulos); Bangladesh Police = Police AC; PWD SC = B.P.W.D.;
BG Press = Bengal Government Press = EGP Press; Bangladesh Railway = East Bengal Railway = P.E. Railway; Border Guard
Bangladesh = East Pakistan Rifles; Adamjee SSC = Adamjee Jute Mills; Fakirerpool YMC = Fakirerpool SC; Mirpur
Chalantika = Chalantika KC; AFC Uttara = Azampur FC Uttara.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; vitória sem o placar ("bt": `vit_m`, sem gols; 2002 e
2003/04), empate sem o placar ("drw", "draw": `emp`; 2000 e 1997/98) e W.O. das fichas da Wikipédia (o adversário não
compareceu: `wo_m`; 1962 a 1964), sem placar, contando na tabela (regra comum de 02/01/2027); jogo abandonado e repetido: fica o repetido; jogos do clube que desistiu e saiu
da tabela (1962, 1963) ficam de fora; a derrota dada aos dois (2001) fica sem placar. Jogos: a RSSSF; o ogol confere
e completa o 2º turno de 2010/11 (conferido com o transfermarkt) (o ogol junta os
dois Mohammedan num clube só de 2008/09 a 2010/11: qual é qual sai da RSSSF, `fontes._mohammedan`); a Wikipédia nas
fichas dos anos 60 e na 1ª fase de 1997/98. O mando: o da lista da RSSSF; onde a matriz da Wikipédia tem os dois jogos
do par, o mando sai dela. Classificação: a tabela final da RSSSF (ou da Wikipédia), com o campeão em cima; nas
temporadas em fases, cada clube com a linha da última fase em que jogou, na ordem da posição da RSSSF; em 1964 a 1966,
a tabela calculada dos jogos. Pontos por vitória tirados da tabela: 2 até 1983 e de 1987 a 1994, 3 de 1984 a 1986 e de
1995 em diante; de 2000 a 2002 o empate era decidido nos pênaltis (3, 2 e 1 pontos; o ponto a mais da vitória nos
pênaltis fica em `ajuste_pontos`). Artilheiro: a soma dos gols com autor quando todos os jogos estão e ao menos 95% dos
gols têm autor e a Wikipédia confere (2008/09 e 2009/10; D-75); nas outras, a lista quando a RSSSF e a Wikipédia dão o
mesmo nome e os mesmos gols (`explicacoes.ARTILHEIRO`: 1987, 1989/90, 1993, 1995, 1997/98, 2001, 2002, 2003/04 e 2007).
As grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR` e `GRAFIA_AUTOR_ED`: no mesmo clube e temporada, e
entre temporadas seguidas no mesmo clube, D-313). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte e
corrigido por prova (`explicacoes.REBAIXAMENTO`: 1999 Fakirerpool e Mirpur Chalantika, pela nota da RSSSF depois da
repescagem; 2016 Feni e Uttar Baridhara, rebaixados pela BFF; 1991/92, os 10 de baixo, pela reforma de 1993, D-113 e
D-290; 1989/90 Dhaka Wanderers sem a marca, salvo pela ampliação da liga, D-319). Em 1999, o Fakirerpool fica em 9º e o
Brothers Union em 8º pela posição final da RSSSF (`explicacoes.POSICAO_FINAL`).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** a rodada só com o intervalo dos dias na página (1999,
grupo do rebaixamento, 9 jogos) fica sem data, com "data entre 4 e 7/08 (a página dá só o intervalo)" (D-228; nenhuma
outra fonte tem o dia); o dia com "?" da página fica, com "data incerta (a página: 24/11?)" (D-246), ou sem data quando
daria a um clube dois jogos no mesmo dia (2000, Badda Jagoroni x Brothers Union); o jogo abandonado e completado depois
do minuto em que parou ("[remaining 83']") é um jogo só, com o placar final, a data do início e "suspenso em ... e
completado em ..." (D-259; 2015, dois jogos, e 2024/25, um); o jogo abandonado e jogado de novo fica com o de novo. A
ordem das temporadas em fases já é a da página (a numeração seguida da RSSSF nos grupos do título e do rebaixamento):
não mudou.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (ou a da Wikipédia); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 38 (1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1967, 1968, 1970, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988/89, 1989/90, 1993, 1994, 1995, 1996).

**Resumo:** 3421 jogos, 2878 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1948 | 9 | 0 | 0 | 0 | nenhuma | Victoria SC | Wari Club |
| 1949 |  | 0 | 0 | 0 | nenhuma | EP Gymkhana | Dhaka Wanderers |
| 1950 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | EP Gymkhana |
| 1951 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | — |
| 1952 |  | 0 | 0 | 0 | nenhuma | BG Press | Dhaka Wanderers |
| 1953 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | — |
| 1954 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | — |
| 1955 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | — |
| 1956 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | Mohammedan de Dhaka |
| 1957 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Dhaka Wanderers |
| 1958 |  | 0 | 0 | 0 | nenhuma | Azad SC | Central Printing Press |
| 1959 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Dhaka Wanderers |
| 1960 |  | 0 | 0 | 0 | nenhuma | Dhaka Wanderers | Victoria SC |
| 1961 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Victoria SC |
| 1962 | 13 | 148 | 505 | 388 | Wikipédia | Victoria SC | Dhaka Wanderers |
| 1963 | 12 | 119 | 324 | 259 | Wikipédia | Mohammedan de Dhaka | Dhaka Wanderers |
| 1964 | 12 | 118 | 450 | 356 | Wikipédia | Victoria SC | Mohammedan de Dhaka |
| 1965 | 12 | 127 | 429 | 396 | Wikipédia | Mohammedan de Dhaka | Victoria SC |
| 1966 | 13 | 145 | 531 | 436 | Wikipédia | Mohammedan de Dhaka | Dhaka Wanderers |
| 1967 |  | 0 | 0 | 0 | nenhuma | Team BJMC | Mohammedan de Dhaka |
| 1968 |  | 0 | 0 | 0 | nenhuma | Team BJMC | Mohammedan de Dhaka |
| 1969 | 12 | 121 | 476 | 368 | Wikipédia | Mohammedan de Dhaka | Dilkusha SC |
| 1970 |  | 0 | 0 | 0 | nenhuma | Team BJMC | Dhaka Wanderers |
| 1972 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1973 |  | 0 | 0 | 0 | nenhuma | Team BJMC | — |
| 1974 |  | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Dilkusha SC |
| 1975 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Team BJMC |
| 1976 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1977 |  | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Rahmatganj MFS |
| 1978 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Brothers Union |
| 1979 |  | 0 | 0 | 0 | nenhuma | Team BJMC | Abahani de Dhaka |
| 1980 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Team BJMC |
| 1981 |  | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | — |
| 1982 |  | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1983 |  | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Mohammedan de Dhaka |
| 1984 | 17 | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Mohammedan de Dhaka |
| 1985 | 16 | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Brothers Union |
| 1986 | 16 | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1987 | 16 | 1 | 2 | 2 | RSSSF | Mohammedan de Dhaka | Abahani de Dhaka |
| 1988/89 | 16 | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1989/90 | 18 | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Mohammedan de Dhaka |
| 1991/92 | 20 | 1 | 2 | 0 | RSSSF | Abahani de Dhaka | Mohammedan de Dhaka |
| 1993 | 10 | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1994 | 10 | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Muktijoddha Sangsad KC |
| 1995 | 10 | 0 | 0 | 0 | nenhuma | Abahani de Dhaka | Mohammedan de Dhaka |
| 1996 | 10 | 0 | 0 | 0 | nenhuma | Mohammedan de Dhaka | Abahani de Dhaka |
| 1997/98 | 10 | 106 | 200 | 0 | RSSSF e Wikipédia | Muktijoddha Sangsad KC | Mohammedan de Dhaka |
| 1999 | 10 | 74 | 207 | 0 | RSSSF | Mohammedan de Dhaka | Abahani de Dhaka |
| 2000 | 10 | 78 | 234 | 0 | RSSSF | Muktijoddha Sangsad KC | Abahani de Dhaka |
| 2001 | 10 | 78 | 214 | 0 | RSSSF | Abahani de Dhaka | Mohammedan de Dhaka |
| 2002 | 10 | 65 | 162 | 1 | RSSSF | Mohammedan de Dhaka | Abahani de Dhaka |
| 2003/04 | 10 | 90 | 219 | 0 | RSSSF | Brothers Union | Sheikh Russel KC |
| 2005 | 10 | 91 | 280 | 1 | RSSSF | Brothers Union | Mohammedan de Dhaka |
| 2007 | 11 | 110 | 273 | 0 | RSSSF | Abahani de Dhaka | Mohammedan de Dhaka |
| 2008/09 | 11 | 110 | 280 | 280 | RSSSF | Abahani de Dhaka | Mohammedan de Dhaka |
| 2009/10 | 13 | 156 | 391 | 391 | RSSSF | Abahani de Dhaka | Mohammedan de Dhaka |
| 2010/11 | 12 | 132 | 337 | 0 | ogol | Dhanmondi SC | Muktijoddha Sangsad KC |
| 2012 | 11 | 110 | 295 | 0 | transfermarkt | Abahani de Dhaka | Muktijoddha Sangsad KC |
| 2012/13 | 9 | 72 | 162 | 0 | RSSSF | Sheikh Russel KC | Dhanmondi SC |
| 2013/14 | 10 | 135 | 382 | 0 | RSSSF | Dhanmondi SC | Abahani de Dhaka |
| 2015 | 11 | 110 | 332 | 0 | RSSSF | Dhanmondi SC | Sheikh Russel KC |
| 2016 | 12 | 132 | 342 | 0 | RSSSF | Abahani de Dhaka | Abahani de Chittagong |
| 2017/18 | 12 | 132 | 302 | 0 | RSSSF | Abahani de Dhaka | Dhanmondi SC |
| 2019 | 13 | 156 | 439 | 0 | RSSSF | Bashundhara Kings | Abahani de Dhaka |
| 2020 | 13 | 36 | 95 | 0 | RSSSF | — | — |
| 2021 | 13 | 156 | 472 | 0 | RSSSF | Bashundhara Kings | Dhanmondi SC |
| 2022 | 12 | 132 | 447 | 0 | RSSSF | Bashundhara Kings | Abahani de Dhaka |
| 2022/23 | 11 | 110 | 324 | 0 | RSSSF | Bashundhara Kings | Abahani de Dhaka |
| 2023/24 | 10 | 90 | 263 | 0 | RSSSF | Bashundhara Kings | Mohammedan de Dhaka |
| 2024/25 | 10 | 90 | 281 | 0 | RSSSF | Mohammedan de Dhaka | Abahani de Dhaka |
| 2025/26 | 10 | 90 | 235 | 0 | RSSSF | Bashundhara Kings | Abahani de Dhaka |

## Conferência e observações, edição a edição

### 1948

- Formato: pontos corridos, 9 clubes (só a lista dos clubes e o campeão).
- Jogos: nenhuma.
- a RSSSF só tem a lista dos 9 participantes; o campeão (Victoria) e o vice (Wari Club) pela lista de campeões.

### 1949

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1950

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1951

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1952

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1953

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- sem vice: a lista de campeões da Wikipédia en dá o Azad como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1953; a Wikipédia bn só lista os campeões).

### 1954

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- sem vice: a lista de campeões da Wikipédia en dá o EBG Press como vice, mas é uma fonte só (a lista da RSSSF não tem o vice de 1954; a Wikipédia bn só lista os campeões).

### 1955

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1956

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1957

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1958

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1959

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1960

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- vice: o Victoria, pela lista da RSSSF; a lista de campeões da Wikipédia en dá o Mohammedan, e não há uma 3ª fonte (a Wikipédia bn só lista os campeões).

### 1961

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1962

- Formato: pontos corridos, 13 clubes.
- Jogos: Wikipédia.
- jogos de 60 minutos (Wikipédia); o East Pakistan Rifles desistiu depois de 8 jogos.
- Border Guard Bangladesh desistiu no meio da liga e não está na tabela da Wikipédia: os 10 jogos dele ficam de fora (anulados).
- 1 ficha(s) sem placar nem vencedor ficam de fora: 1962-06-19 Azad SC x PWD SC.
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.
- vice: a lista da RSSSF dá o Mohammedan, mas a tabela da Wikipédia (do Pakistan Observer, que fecha com as fichas dos jogos) tem o Dhaka Wanderers em 2º com 35 pontos e o Mohammedan em 3º com 34, e a lista de campeões da Wikipédia também dá o Dhaka Wanderers.

### 1963

- Formato: pontos corridos, 12 clubes.
- Jogos: Wikipédia.
- Victoria SC desistiu no meio da liga e não está na tabela da Wikipédia: os 19 jogos dele ficam de fora (anulados).
- a ficha de 1963-06-05 (Victoria 1–0 Rest XI) fica de fora: o jogo beneficente do campeão contra uma seleção dos outros clubes.
- a ficha de 1963-06-05 (Victoria 1–0 Rest XI) fica de fora: o jogo beneficente do campeão contra uma seleção dos outros clubes.
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.

### 1964

- Formato: pontos corridos, 12 clubes.
- Jogos: Wikipédia.
- nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima.
- 4 ficha(s) sem placar nem vencedor ficam de fora: 1964-06-03 Wari Club x Dhaka Central Jail (W.O.); 1964-07-11 Fire Service AC x Bangladesh Police (abandonado); 1964-07-17 Dhaka Wanderers x PWD SC (abandonado); 1964-07-22 PWD SC x Azad SC (abandonado).
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.

### 1965

- Formato: pontos corridos, 12 clubes.
- Jogos: Wikipédia.
- nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima.
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.

### 1966

- Formato: pontos corridos, 13 clubes.
- Jogos: Wikipédia.
- nem a RSSSF nem a Wikipédia têm a tabela: a classificação é a tabela calculada dos jogos das fichas (2 pontos por vitória), com o campeão e o vice da lista em cima.
- 2 ficha(s) sem placar nem vencedor ficam de fora: 1966-09-08 Team BJMC x BG Press (abandonado); ? Mohammedan de Dhaka x Victoria SC (W.O.).
- 4 jogo(s) abandonado(s) e repetido(s) depois: fica o jogo repetido.
- a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário.
- a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário.
- a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário.
- a ficha de 1966-06-20 (Azad Sporting 0–0 ?) fica de fora: a Wikipédia não dá o adversário.
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.

### 1967

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1968

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1969

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: Wikipédia.
- a tabela da Wikipédia (124 jogos) não fecha com as 121 fichas do mesmo artigo: faltam fichas de alguns jogos e há diferenças de placar em 11 clubes (o Mohammedan, 19-1-0 e 107-15 na tabela, 18-2-0 e 101-14 nas fichas); ficam as duas como estão, a classificação pela tabela.
- jogos das fichas do artigo da temporada na Wikipédia (tiradas do Pakistan Observer e do Morning News), com a data e os autores.

### 1970

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1972

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- sem campeão: abandonada (RSSSF: "abandoned"; nenhuma fonte tem a tabela nem os jogos); a classificação é a tabela no momento do abandono.

### 1973

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a lista da RSSSF dá três vices empatados (Abahani, Mohammedan e Dhaka Wanderers): o vice fica vazio.

### 1974

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1975

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1976

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1977

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1978

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1979

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1980

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1981

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a lista da RSSSF não tem o vice ("not decided").

### 1982

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1983

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1984

- Formato: primeira fase em turno único (17 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases).
- Jogos: nenhuma.
- a 1ª fase em turno único (16 rodadas, 17 clubes) e depois os 8 primeiros num turno único pelo título ("Super Eight") e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final, com as três partes.

### 1985

- Formato: primeira fase em turno único (16 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases).
- Jogos: nenhuma.
- a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final.

### 1986

- Formato: primeira fase em turno único (16 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases).
- Jogos: nenhuma.
- a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros num turno único pelo título e os 4 últimos no grupo do rebaixamento, com os pontos acumulados; a RSSSF só tem a tabela final.
- o Brothers Union perdeu 1 ponto por indisciplina (RSSSF: "1 point deducted for disciplinary reasons").
- Brothers Union: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: a posição do Dhanmondi Club na tabela está como "19." (é a 10ª: a "Single Round League" vai do 9º ao 12º).
- correção na página da RSSSF: a posição do East End Club na tabela está como "10." (é a 16ª, a última da "Relegation League", do 13º ao 16º).

### 1987

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final), com desempate do título.
- Jogos: RSSSF.
- turno único (15 rodadas, 16 clubes, de 13/05 a 10/09/1987); Abahani e Mohammedan empataram em 27 pontos e jogaram o desempate do título: o jogo do título de 09/09/1987 (0-0) foi anulado: os dois clubes se recusaram a jogar a prorrogação e se declararam campeões juntos; a federação e o comitê da liga não aceitaram, suspenderam os dois capitães por um ano e mandaram repetir o jogo de portões fechados (RSSSF); fica só o jogo extra de 26/10/1987.
- correção na página da RSSSF: o colchete dos autores do jogo extra do título abre com "{".
- Artilheiro: Sheikh Mohammad Aslam (Abahani de Dhaka), 14.

### 1988/89

- Formato: primeira fase em turno único (16 clubes) e depois grupos do título e do rebaixamento com os pontos acumulados (sem jogos: só a tabela final, que soma as fases).
- Jogos: nenhuma.
- a 1ª fase em turno único (15 rodadas, 16 clubes) e depois os 8 primeiros no grupo do título, com os pontos acumulados; os 8 últimos pararam (RSSSF: "the bottom-8 were finished after the regular season"; ninguém caiu); a RSSSF só tem a tabela final.

### 1989/90

- Formato: pontos corridos, 18 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- turno único (17 rodadas, 18 clubes), jogado de 26/01 a 19/04/1990 (Wikipédia).
- o Dhaka Wanderers e o Sadharan Bima perderam 1 ponto cada por combinar o resultado (2-2) do jogo entre eles (RSSSF: "1 point deducted for fixing the result").
- Sadharan Bima CSC: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Dhaka Wanderers: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Sheikh Mohammad Aslam (Abahani de Dhaka), 11.

### 1991/92

- Formato: pontos corridos, 20 clubes (jogos incompletos).
- Jogos: RSSSF.
- turno único (19 rodadas, 20 clubes); a RSSSF tem a tabela final e só um resultado solto (Abahani 1-1 Mohammedan, da 18ª rodada).

### 1993

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Oleg Zhivotnikov (Mohammedan de Dhaka), 13.

### 1994

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- correção na página da RSSSF: os gols sofridos do Wari Club estão como 29; a própria RSSSF avisa "[total GD -9]" (a soma dos saldos dá -9), e a Wikipédia dá 16-20, que zera a soma.

### 1995

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Imtiaz Ahmed Nakib (Muktijoddha Sangsad KC), 12.

### 1996

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF dá 33 pontos ao Muktijoddha com 10 vitórias e 2 empates (seriam 32); a Wikipédia também; fica o número da fonte, sem explicação.
- Muktijoddha Sangsad KC: +1 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: os gols do Mohammedan estão como 30-6 e os do Abahani como 31-11; a própria RSSSF avisa "7 more goals conceded than scored", e a Wikipédia dá 36-9 e 36-12, que fecham a soma (205 a 205).
- correção na página da RSSSF: os gols do Abahani (ver a correção anterior).

### 1997/98

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira.
- Jogos: RSSSF e Wikipédia.
- a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias e 60 derrotas): o Abahani tem 11-6-1, com a vitória do jogo repetido contra o Agrani Bank (13/12/1997), e o Agrani 2-8-8, com o empate do jogo abandonado (10/12/1997); os jogos ficam com o repetido. Brothers Union, Rahmatganj e Fakirerpool têm 1 ou 2 gols de diferença entre a matriz da Wikipédia e a tabela. Na 2ª fase, a RSSSF avisa que os gols do Brothers Union e do Farashganj não batem com a 1ª fase ("[17-24]", "[18-33]"), e o grupo do rebaixamento só tem 6 dos 10 jogos (o "Fakirerpool draw Agrani Bank" entra como empate sem placar, regra comum de 02/01/2027; o "Rahmatganj - Victoria", sem resultado, fica de fora).
- a RSSSF dá 36 pontos ao Abahani na 1ª fase com 11 vitórias e 6 empates (seriam 39) e 42 na tabela final (seriam 45); a Wikipédia também; sem explicação (talvez uma punição).
- a primeira fase pela matriz de resultados da Wikipédia (a RSSSF só tem parte dos jogos, os "Known results", que dão as datas); as fases finais pela RSSSF.
- Abahani de Dhaka: -3 ponto(s) na tabela (RSSSF; punição, bônus ou erro da fonte).
- Diferenças: tabela, Primeira fase, Abahani de Dhaka: RSSSF {'jogos': 18, 'vitorias': 11, 'empates': 6, 'derrotas': 1, 'gols_pro': 19, 'gols_contra': 7}, jogos {'jogos': 18, 'vitorias': 11, 'empates': 6, 'derrotas': 1, 'gols_pro': 20, 'gols_contra': 7}; tabela, Primeira fase, Brothers Union: RSSSF {'jogos': 18, 'vitorias': 6, 'empates': 5, 'derrotas': 7, 'gols_pro': 13, 'gols_contra': 16}, jogos {'jogos': 18, 'vitorias': 6, 'empates': 5, 'derrotas': 7, 'gols_pro': 14, 'gols_contra': 16}; tabela, Primeira fase, Rahmatganj MFS: RSSSF {'jogos': 18, 'vitorias': 3, 'empates': 8, 'derrotas': 7, 'gols_pro': 16, 'gols_contra': 21}, jogos {'jogos': 18, 'vitorias': 3, 'empates': 8, 'derrotas': 7, 'gols_pro': 15, 'gols_contra': 23}; tabela, Primeira fase, Fakirerpool YMC: RSSSF {'jogos': 18, 'vitorias': 4, 'empates': 4, 'derrotas': 10, 'gols_pro': 15, 'gols_contra': 22}, jogos {'jogos': 18, 'vitorias': 4, 'empates': 4, 'derrotas': 10, 'gols_pro': 15, 'gols_contra': 21}; tabela, Primeira fase, Agrani Bank SC: RSSSF {'jogos': 18, 'vitorias': 2, 'empates': 8, 'derrotas': 8, 'gols_pro': 12, 'gols_contra': 20}, jogos {'jogos': 18, 'vitorias': 2, 'empates': 7, 'derrotas': 9, 'gols_pro': 12, 'gols_contra': 21}; tabela, Segunda fase Grupo do título, Abahani de Dhaka: RSSSF {'jogos': 22, 'vitorias': 13, 'empates': 6, 'derrotas': 3, 'gols_pro': 25, 'gols_contra': 11}, jogos {'jogos': 22, 'vitorias': 13, 'empates': 6, 'derrotas': 3, 'gols_pro': 26, 'gols_contra': 11}; tabela, Segunda fase Grupo do título, Farashganj SC: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 5, 'derrotas': 12, 'gols_pro': 18, 'gols_contra': 37}, jogos {'jogos': 22, 'vitorias': 5, 'empates': 5, 'derrotas': 12, 'gols_pro': 18, 'gols_contra': 33}; Segunda fase Grupo do rebaixamento: 6 jogos para 10 esperados; tabela, Segunda fase Grupo do rebaixamento, Rahmatganj MFS: RSSSF {'jogos': 22, 'vitorias': 4, 'empates': 10, 'derrotas': 8, 'gols_pro': 17, 'gols_contra': 24}, jogos {'jogos': 19, 'vitorias': 3, 'empates': 9, 'derrotas': 7, 'gols_pro': 16, 'gols_contra': 24}; tabela, Segunda fase Grupo do rebaixamento, Fakirerpool YMC: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 7, 'derrotas': 10, 'gols_pro': 14, 'gols_contra': 22}, jogos {'jogos': 20, 'vitorias': 4, 'empates': 6, 'derrotas': 10, 'gols_pro': 16, 'gols_contra': 22}; tabela, Segunda fase Grupo do rebaixamento, Arambagh KS: RSSSF {'jogos': 22, 'vitorias': 4, 'empates': 10, 'derrotas': 8, 'gols_pro': 10, 'gols_contra': 19}, jogos {'jogos': 20, 'vitorias': 3, 'empates': 10, 'derrotas': 7, 'gols_pro': 9, 'gols_contra': 18}; tabela, Segunda fase Grupo do rebaixamento, Agrani Bank SC: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 11, 'derrotas': 8, 'gols_pro': 17, 'gols_contra': 22}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 10, 'derrotas': 9, 'gols_pro': 17, 'gols_contra': 23}; tabela, Segunda fase Grupo do rebaixamento, Victoria SC: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 9, 'derrotas': 10, 'gols_pro': 13, 'gols_contra': 25}, jogos {'jogos': 21, 'vitorias': 3, 'empates': 9, 'derrotas': 9, 'gols_pro': 14, 'gols_contra': 24}.
- Artilheiro: Imtiaz Ahmed Nakib (Muktijoddha Sangsad KC), 13.

### 1999

- Formato: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira.
- Jogos: RSSSF.
- o grupo do rebaixamento: a RSSSF tem a tabela depois da 12ª rodada e mais dois jogos de 18/09/1999 (Rahmatganj 3-1 Fakirerpool e Mirpur Chalantika 3-2 Fakirerpool, os dois no mesmo dia), com os pontos finais de só três clubes ("Rahmatganj MFS 17 23", "Fakirerpool SC 17 14", "Mirpur Chalantika SC 17 4"); a classificação do 5º ao 10º é a da tabela da 12ª rodada.
- correção na página da RSSSF: grupo do rebaixamento, 12ª rodada: o jogo repetido do Badda Jagarani com o Rahmatganj (o primeiro foi abandonado com 1-1 pela chuva) está numa linha só com "Replay 2-2", sem os clubes.
- Diferenças: Segunda fase Grupo do rebaixamento: 11 jogos para 9 esperados; tabela, Segunda fase Grupo do rebaixamento, Rahmatganj MFS: RSSSF {'jogos': 12, 'vitorias': 2, 'empates': 7, 'derrotas': 3, 'gols_pro': 17, 'gols_contra': 16}, jogos {'jogos': 13, 'vitorias': 3, 'empates': 7, 'derrotas': 3, 'gols_pro': 20, 'gols_contra': 17}; tabela, Segunda fase Grupo do rebaixamento, Fakirerpool YMC: RSSSF {'jogos': 12, 'vitorias': 3, 'empates': 4, 'derrotas': 5, 'gols_pro': 15, 'gols_contra': 22}, jogos {'jogos': 14, 'vitorias': 3, 'empates': 4, 'derrotas': 7, 'gols_pro': 18, 'gols_contra': 28}; tabela, Segunda fase Grupo do rebaixamento, Mirpur Chalantika: RSSSF {'jogos': 12, 'vitorias': 0, 'empates': 1, 'derrotas': 11, 'gols_pro': 12, 'gols_contra': 35}, jogos {'jogos': 13, 'vitorias': 1, 'empates': 1, 'derrotas': 11, 'gols_pro': 15, 'gols_contra': 37}.

### 2000

- Formato: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira, e fase final nas duas pontas, de novo com os pontos acumulados.
- Jogos: RSSSF.
- a RSSSF põe dois jogos do Rahmatganj em 06/09/2000 (a 2ª rodada contra o Abahani e a 3ª contra o Mohammedan; a 3ª rodada vai de 6 a 11/09) e dois do Brothers Union em 24/11/2000 ("[Nov 24]" e "[Nov 24?]" na fase final do rebaixamento); as datas ficam como estão. O jogo da 12ª rodada Farashganj x Arambagh ("drw", "Farashganj on pen") entra sem placar: a tabela conta o empate sem os gols ("[*12] w/o goals rd 12").
- empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis).

### 2001

- Formato: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira, e fase final nas duas pontas, de novo com os pontos acumulados.
- Jogos: RSSSF.
- a liga de Dhaka de 2001 está no fim da página "Bangladesh 2001/02" da RSSSF (bang01), depois do Campeonato Nacional de 2001/02: os jogos e as tabelas são os dela (as tabelas são as mesmas do artigo da Wikipédia, que era a fonte até a pendência de 30/12/2026).
- empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis).
- correção na página da RSSSF: o cabeçalho da data do Abahani 1-0 Mohammedan do grupo do título está sem o colchete de abrir ("Sep 3]"): sem a correção, o jogo herdava a data de cima (31/08, a do jogo repetido).
- correção na página da RSSSF: o último jogo da repescagem, Farashganj 1-1 Agrani Bank, tem só o mês ("[Sep ?]"): fica sem a data (em setembro, depois de 10/09), em vez de herdar a do jogo de cima.
- Artilheiro: Emeka Ochilifu (Muktijoddha Sangsad KC), 10; Rezaul Karim Liton (Arambagh KS), 10.

### 2002

- Formato: primeira fase em turno único (10 clubes), segunda fase em dois grupos (título e rebaixamento) com os pontos da primeira.
- Jogos: RSSSF.
- empate decidido nos pênaltis: 3 pontos pela vitória, 2 pela vitória nos pênaltis e 1 pela derrota nos pênaltis ("empates" na tabela = as vitórias e as derrotas nos pênaltis).
- Artilheiro: Colly Barnes (Abahani de Dhaka), 12.

### 2003/04

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a vitória do Arambagh sobre o Dhaka Wanderers na 8ª rodada é uma vitória sem placar conhecido ("bt", "[*] w/o goals rd 8"; vit_m, não W.O.): a tabela da RSSSF não conta gols e a da Wikipédia conta 1-0.
- o Mohammedan perdeu 1 ponto além do jogo dado ao Muktijoddha, por abandonar o campo na 8ª rodada (RSSSF: "with an additional 1-point deduction for Mohammedan").
- 5 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Mohammedan de Dhaka: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: 8ª rodada: o placar dado ("awarded 0-2") está na 2ª linha da nota do jogo abandonado; juntadas numa linha só para o leitor achar o placar dado.
- Wikipédia: 85 placares iguais, 3 diferentes.
- Diferenças: 2004-01-19 Arambagh KS 1-0 Victoria SC (Wikipédia 2-0); 2004-01-26 Sheikh Russel KC 2-0 Badda Jagoroni Sangsad (Wikipédia 1-0); 2004-01-27 Abahani de Dhaka 2-1 Mohammedan de Dhaka (Wikipédia 0-1); tabela RSSSF x Wikipédia, Arambagh KS: 18 7-5-6 16-20 x 18 7-5-6 17-20; tabela RSSSF x Wikipédia, Dhaka Wanderers: 18 6-4-8 15-26 x 18 6-4-8 15-27.
- Artilheiro: Etigo (Mohammedan de Dhaka), 16.

### 2005

- Formato: pontos corridos, 10 clubes, com desempate do título.
- Jogos: RSSSF.
- 21 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- correção na página da RSSSF: a data da 18ª rodada está como "[Sep m6]".
- Wikipédia: 89 placares iguais, 1 diferentes.
- Diferenças: 2005-09-05 Muktijoddha Sangsad KC 6-1 Dhaka Wanderers (Wikipédia 2-1).

### 2007

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: a posição do Abahani de Chittagong está como "11." (é o 10º; o Rahmatganj é o 11º).
- Artilheiro: Junior Obagbemiro (Brothers Union), 16.

### 2008/09

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 109 placares iguais, 1 diferentes.
- Diferenças: 2009-01-11 Abahani de Khulna 1-4 Rahmatganj MFS (ogol 0-1).
- Artilheiro: Alamu Bukola Olalekan (Mohammedan de Dhaka), 18.

### 2009/10

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 155 placares iguais, 1 diferentes.
- Diferenças: 2010-06-03 Farashganj SC 0-0 Arambagh KS (ogol 1-1).
- Artilheiro: Enamul Haque (Abahani de Dhaka), 21.

### 2010/11

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- a RSSSF só tem os jogos do 1º turno (11 rodadas, 66 dos 132 jogos); o 2º turno vem do ogol, conferido com o calendário do transfermarkt (os 132 jogos com o mesmo placar e a mesma data).
- transfermarkt: 132 placares iguais, 0 diferentes.
- RSSSF: 66 placares iguais, 0 diferentes.

### 2012

- Formato: pontos corridos, 11 clubes.
- Jogos: transfermarkt.
- a RSSSF e a Wikipédia só têm a tabela final; os jogos são os do transfermarkt.
- jogos do calendário do transfermarkt (os 110 fecham a tabela final da RSSSF em todas as linhas), com a data e a rodada, sem a hora e sem os autores.

### 2012/13

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 72 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- três turnos (27 rodadas, cada par se enfrenta três vezes): o mesmo mando aparece duas vezes em cada par.
- os 4 placares do ogol diferentes da RSSSF são de pares que se enfrentam três vezes, com os placares trocados entre os jogos; a RSSSF fecha a tabela final.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 121 placares iguais, 4 diferentes.
- Diferenças: 2014-02-09 Abahani de Dhaka 1-1 Abahani de Chittagong (ogol 0-0); 2014-05-26 Abahani de Chittagong 0-0 Abahani de Dhaka (ogol 1-1); 2014-05-29 Team BJMC 1-2 Brothers Union (ogol 2-1); 2014-07-23 Brothers Union 1-2 Team BJMC (ogol 2-1).

### 2015

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 106 placares iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 132 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Mohammedan e o Sheikh Russel perderam 3 pontos cada depois do fim da temporada, por ordem da FIFA (RSSSF: "3 points deducted after the end of the season due to directions from FIFA").
- os 10 placares do ogol diferentes da RSSSF são de jogos de ida e volta com os placares trocados entre os dois turnos (Muktijoddha x Rahmatganj 3-2 em agosto e 2-2 em novembro; o ogol dá 2-2 e 2-3); a RSSSF fecha a tabela final.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Mohammedan de Dhaka: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Sheikh Russel KC: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 119 placares iguais, 10 diferentes.
- Diferenças: 2017-08-04 Muktijoddha Sangsad KC 3-2 Rahmatganj MFS (ogol 2-2); 2017-08-20 Abahani de Chittagong 2-0 Rahmatganj MFS (ogol 1-0); 2017-08-25 Abahani de Chittagong 0-0 Arambagh KS (ogol 1-0); 2017-10-08 Abahani de Chittagong 0-0 Saif SC (ogol 0-3); 2017-10-13 Abahani de Chittagong 0-1 Abahani de Dhaka (ogol 0-0); 2017-11-20 Rahmatganj MFS 2-2 Muktijoddha Sangsad KC (ogol 2-3); 2017-12-11 Rahmatganj MFS 0-1 Abahani de Chittagong (ogol 0-2); 2017-12-14 Arambagh KS 0-1 Abahani de Chittagong (ogol 0-0); 2018-01-07 Saif SC 3-0 Abahani de Chittagong (ogol 0-0); 2018-01-11 Abahani de Dhaka 0-0 Abahani de Chittagong (ogol 1-0).

### 2019

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 placares iguais, 0 diferentes.
- Wikipédia: 156 placares iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 13 clubes (abandonada).
- Jogos: RSSSF.
- a temporada parou em 15/03/2020 pela covid-19 e foi anulada em 17/05/2020 ("null and void"); a tabela e os 36 jogos são os do momento da parada.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- sem campeão: abandonada pela covid-19 em 17/05/2020 (a federação anulou a temporada, "null and void"); a classificação é a tabela no momento do abandono.
- ogol: 36 placares iguais, 0 diferentes.
- Wikipédia: 36 placares iguais, 0 diferentes.

### 2021

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 placares iguais, 0 diferentes.
- Wikipédia: 156 placares iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 123 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 1 diferentes.
- Diferenças: 2022-07-27 Rahmatganj MFS 2-3 Sheikh Russel KC (Wikipédia 3-2).

### 2022/23

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 110 placares iguais, 0 diferentes.
- Wikipédia: 107 placares iguais, 1 diferentes.
- Diferenças: 2023-05-26 Sheikh Russel KC 4-6 Bashundhara Kings (Wikipédia 6-4).

### 2023/24

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 86 placares iguais, 2 diferentes.
- Diferenças: 2024-04-06 Sheikh Russel KC 1-3 Mohammedan de Dhaka (Wikipédia 1-4); 2024-05-29 Fortis FC 3-1 Abahani de Chittagong (Wikipédia 1-3).

### 2024/25

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 88 placares iguais, 0 diferentes.
- Wikipédia: 86 placares iguais, 2 diferentes.
- Diferenças: 2025-05-09 Abahani de Chittagong 1-2 Dhaka Wanderers (Wikipédia 0-2); 2025-05-17 Abahani de Dhaka 1-2 Fortis FC (Wikipédia 0-1).

### 2025/26

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 88 placares iguais, 0 diferentes.

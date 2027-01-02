# Campeonato Nepalês (1ª divisão) — coleta de dados

Gerado por `python coleta/nep-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/nep-1/pacote/`.

**Edições:** 45. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a Martyr's Memorial A-Division League, a
liga de Kathmandu (a "Kathmandu league championship", a 1ª divisão de fato, como em Bangladesh e no Butão), de 1954/55
a 2023, as 45 edições da lista de campeões da RSSSF (`nepalchamp.html`, "Number of Titles (45)", atualizada em
04/07/2026); a Wikipédia também conta 45. Os anos "not held" não têm edição (1958-60, 1961/62, 1964-66, 1988, 1990-94,
1996, 1999, 2001, 2002, 2007/08, 2008/09, 2014-17, 2020/21, 2024-25). Títulos: Manang Marshyangdi Club 8, Nepal Police Club 5, New Road Team 5, Ranipokhari Corner Team 5, Three Star Club 4, Mahabir Club 3, Sankata Club 3, Deurali Club 2, Annapurna Club 2, Machhindra FC 2, Tribhuvan Army Club 1, Bidya Byama 1, Friends Union 1, Boys Union Club 1, Sunakhari Athletic Club 1, Church Boys United 1.

Decisões do Guilherme (23/12/2026): (1) 1974 com o New Road Team campeão (RSSSF); a Wikipédia dá o "1973–74" ao
Ranipokhari Corner Team (na observação); (2) 2023 com a tabela do campo (1-0 para o Three Star contra o Jawalakhel, em
10/06/2023; a tabela de 11/06/2023 da RSSSF), com a nota das duas decisões (o 3-0 dado ao Jawalakhel pela ANFA em
17/06/2025 e a revogação pelo Tribunal Superior de Patan em 25/02/2026); o campeão (Church Boys United) não muda; (3) a
National League (2011/12, 2015 e 2026) e a Nepal Super League (franquias) ficam fora.

O que há em cada período: só o campeão em 29 edições (de 1954/55 a 1980, de 1982 a 1984, de 1986 a 1995 e 1998); o
campeão e o vice com os pontos em 1981/82; a ordem dos 4 primeiros em 1985; só a tabela em 1997 (12 clubes) e em 2011
(18 clubes); tabela e todos os jogos em 2000, 2003, 2005/06, 2006/07, 2010, 2018/19, 2019/20, 2021/22 e 2023; em fases
(a primeira fase e a Super League dos primeiros, com os pontos levados) em 2004, 2012/13 e 2013/14. Autores dos gols
em 2000, 2003, 2004 e 2010.

**Fora do pacote:** os torneios de antes da liga (1934, 1947, o Ram Janaki de 1951); a National League (2011/12, 2015,
2026) e a Nepal Super League (2021, 2023, 2025); a B e a C Division; as copas (National League Cup, Tribhuvan Challenge
Shield, Khukuri Gold Cup, Budha Subba Gold Cup, Aaha Rara Gold Cup e outras); a 2026/27 (começou em 18/12/2026).

**Fontes:** RSSSF (`data/coleta/nep-1/rsssf/`, pasta `tablesn/`: a lista de campeões, as páginas de temporada que ela
liga e a lista de datas de fundação dos clubes, `nepalfound.html`); a temporada de cada página vem do rótulo da lista
("Nepal 2003/04" é a liga de 2003; "Nepal 1996/97" é a de 1997; ver `ler_rsssf.ARQUIVO`); ogol (competição
"liga-nepal", id 2036: jogos só de 2018/19 em diante, com os rótulos deslocados, "2017/18" = 2018/19; `fontes.OGOL_EDICAO`;
`data/coleta/nep-1/ogol/` e `data/cache/ogol-nep-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões e
os artilheiros; os artigos das temporadas, com a tabela, de 2005/06, 2010, 2011, 2012/13, 2013/14, 2018/19, 2019/20,
2021/22 e 2023, e a matriz de resultados de 2021/22 e 2023; os artigos dos clubes em `data/coleta/nep-1/wikipedia/clubes/`).

**Clubes:** 34, todos do Nepal (país novo: NEP). Nome atual sem o patrocínio (Yeti, Iceberg, Mahindra, Nabil, NIB,
Samsung, Kathmandu Mall). Identidade pela regra D-29 a (motivos no `coleta/nep-1/clubes_nep.py`): Nepal Police Club =
Mahendra Police Club = "Police Force" (1955/56 e 1956/57; a confirmar: a RSSSF conta à parte, a Wikipédia junta, e o
clube fica com 5 títulos); Tribhuvan Army Club = Nepal Army Club = "Army XI" (1957/58; "founded as Army XI Club", lista
de fundação da RSSSF); Sankata Club = Sankata Boys (Sports) Club = Sankata Kathmandu Mall; APF FC = Nepal
Armed Police Force = Gyanendra APF Team; Himalayan Sherpa Club = Yeti Himalayan Sherpa; Madhyapur Youth Association =
Iceberg MYA; Bansbari Club = Mahindra Bansbari; FC Khumaltar = Khumaltar Youth Club; Naxal Yuwa Mandal = Naxal Youth
Alliance. À parte: o Annapurna Club (campeão de 1977 e 1982) do Ranipokhari; o Friends Union (1967/68) do Friends Club
(de 1972); o Brigade Boys Club do Boys Sports Club.

**Regras:** placar oficial; o jogo dado de 2023 com o placar de campo (decisão do Guilherme); o jogo interrompido e
completado depois (2010, Friends Club x New Road Team; 2023, dois jogos) entra uma vez, com o placar final, a data do
início e "suspenso em ... e completado em ..." (D-259); jogos abandonados e
jogados de novo ("abd") fora, na observação. Jogos: a RSSSF, com a data (em 2000 só o intervalo de cada rodada; os jogos
ficam sem a data, com "data entre ... (a página dá só o intervalo)", D-228). O mando: o da lista da RSSSF (a liga é jogada no Dasharath, e a lista às vezes põe o mesmo clube na
frente nos dois jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, a
Super League e depois os outros pela primeira fase. Pontos por vitória: 3 em todas as edições com a tabela (a de 1981/82
não diz). Artilheiro: o publicado (a lista "Topscorers" da RSSSF de 2000 a 2005/06; a lista de campeões da Wikipédia
depois), só com duas fontes que se conferem (D-75); em 2010 a soma dos autores da RSSSF (todos os gols) e a Wikipédia
confirmam o Santosh Saukhala com 20 e 19: fica o da soma (D-253, D-324); os empatados entram todos (2005/06, 2021/22). As grafias do mesmo
autor no mesmo clube e temporada ficam juntas (`explicacoes.NOME_JOGADOR`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com jogos); a tabela da RSSSF
contra a da Wikipédia; os placares da RSSSF contra os do ogol (de 2018/19 em diante) e contra a matriz de resultados da
Wikipédia (2021/22 e 2023).

**Edições sem jogos:** 33 (1954/55, 1955/56, 1956/57, 1957/58, 1960/61, 1962/63, 1963/64, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981/82, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1995, 1997, 1998, 2011).

**Resumo:** 1445 jogos, 1119 gols com autor; sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1954/55 |  | 0 | 0 | 0 | nenhuma | Mahabir Club | — |
| 1955/56 |  | 0 | 0 | 0 | nenhuma | Nepal Police Club | — |
| 1956/57 |  | 0 | 0 | 0 | nenhuma | Nepal Police Club | — |
| 1957/58 |  | 0 | 0 | 0 | nenhuma | Tribhuvan Army Club | — |
| 1960/61 |  | 0 | 0 | 0 | nenhuma | New Road Team | — |
| 1962/63 |  | 0 | 0 | 0 | nenhuma | New Road Team | — |
| 1963/64 |  | 0 | 0 | 0 | nenhuma | Bidya Byama | — |
| 1966/67 |  | 0 | 0 | 0 | nenhuma | Mahabir Club | — |
| 1967/68 |  | 0 | 0 | 0 | nenhuma | Friends Union | — |
| 1968/69 |  | 0 | 0 | 0 | nenhuma | Deurali Club | — |
| 1969/70 |  | 0 | 0 | 0 | nenhuma | Mahabir Club | — |
| 1970/71 |  | 0 | 0 | 0 | nenhuma | Deurali Club | — |
| 1971/72 |  | 0 | 0 | 0 | nenhuma | Ranipokhari Corner Team | — |
| 1972/73 |  | 0 | 0 | 0 | nenhuma | Ranipokhari Corner Team | — |
| 1974 |  | 0 | 0 | 0 | nenhuma | New Road Team | — |
| 1975 |  | 0 | 0 | 0 | nenhuma | Boys Union Club | — |
| 1976 |  | 0 | 0 | 0 | nenhuma | Sunakhari Athletic Club | — |
| 1977 |  | 0 | 0 | 0 | nenhuma | Annapurna Club | — |
| 1978 |  | 0 | 0 | 0 | nenhuma | New Road Team | — |
| 1979 |  | 0 | 0 | 0 | nenhuma | Ranipokhari Corner Team | — |
| 1980 |  | 0 | 0 | 0 | nenhuma | Sankata Club | — |
| 1981/82 |  | 0 | 0 | 0 | nenhuma | Ranipokhari Corner Team | New Road Team |
| 1982 |  | 0 | 0 | 0 | nenhuma | Annapurna Club | — |
| 1983 |  | 0 | 0 | 0 | nenhuma | Sankata Club | — |
| 1984 |  | 0 | 0 | 0 | nenhuma | Ranipokhari Corner Team | — |
| 1985 |  | 0 | 0 | 0 | nenhuma | Sankata Club | New Road Team |
| 1986 |  | 0 | 0 | 0 | nenhuma | Manang Marshyangdi Club | — |
| 1987 |  | 0 | 0 | 0 | nenhuma | Manang Marshyangdi Club | — |
| 1989 |  | 0 | 0 | 0 | nenhuma | Manang Marshyangdi Club | — |
| 1995 |  | 0 | 0 | 0 | nenhuma | New Road Team | — |
| 1997 | 12 | 0 | 0 | 0 | nenhuma | Three Star Club | New Road Team |
| 1998 |  | 0 | 0 | 0 | nenhuma | Three Star Club | — |
| 2000 | 12 | 66 | 281 | 227 | RSSSF | Manang Marshyangdi Club | Ranipokhari Corner Team |
| 2003 | 12 | 66 | 277 | 268 | RSSSF | Manang Marshyangdi Club | Nepal Police Club |
| 2004 | 13 | 93 | 256 | 250 | RSSSF | Three Star Club | Nepal Police Club |
| 2005/06 | 15 | 210 | 711 | 17 | RSSSF | Manang Marshyangdi Club | Three Star Club |
| 2006/07 | 14 | 182 | 588 | 0 | RSSSF | Nepal Police Club | Tribhuvan Army Club |
| 2010 | 12 | 132 | 357 | 357 | RSSSF | Nepal Police Club | Three Star Club |
| 2011 | 18 | 0 | 0 | 0 | nenhuma | Nepal Police Club | Manang Marshyangdi Club |
| 2012/13 | 16 | 148 | 366 | 0 | RSSSF | Three Star Club | Manang Marshyangdi Club |
| 2013/14 | 13 | 93 | 224 | 0 | RSSSF | Manang Marshyangdi Club | Machhindra FC |
| 2018/19 | 14 | 91 | 228 | 0 | RSSSF | Manang Marshyangdi Club | Sankata Club |
| 2019/20 | 14 | 91 | 210 | 0 | RSSSF | Machhindra FC | Tribhuvan Army Club |
| 2021/22 | 14 | 91 | 190 | 0 | RSSSF | Machhindra FC | Tribhuvan Army Club |
| 2023 | 14 | 182 | 437 | 0 | RSSSF | Church Boys United | Machhindra FC |

## Conferência e observações, edição a edição

### 1954/55

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a primeira edição (2011 BS), continuação do Ram Janaki Football Tournament, cujo troféu a Nepal Police Force entregou à ANFA (RSSSF).
- só o campeão (lista de campeões da RSSSF, 2011 BS, e a da Wikipédia).

### 1955/56

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- o campeão é a "Police Force" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; a RSSSF conta os títulos à parte, a Wikipédia junta; clubes_nep.py).
- só o campeão (lista de campeões da RSSSF, 2012 BS, e a da Wikipédia).

### 1956/57

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- o campeão é a "Police Force" da lista da RSSSF, o time da polícia (hoje Nepal Police Club; clubes_nep.py).
- só o campeão (lista de campeões da RSSSF, 2013 BS, e a da Wikipédia).

### 1957/58

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- o campeão é o "Army XI" da lista da RSSSF, o time do exército (hoje Tribhuvan Army Club, "founded as Army XI Club" na lista de fundação da RSSSF; clubes_nep.py).
- só o campeão (lista de campeões da RSSSF, 2014 BS, e a da Wikipédia).

### 1960/61

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2017 BS, e a da Wikipédia).

### 1962/63

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2019 BS, e a da Wikipédia).

### 1963/64

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2020 BS, e a da Wikipédia).

### 1966/67

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2023 BS, e a da Wikipédia).

### 1967/68

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2024 BS, e a da Wikipédia).

### 1968/69

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2025 BS, e a da Wikipédia).

### 1969/70

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2026 BS, e a da Wikipédia).

### 1970/71

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2027 BS, e a da Wikipédia).

### 1971/72

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2028 BS, e a da Wikipédia).

### 1972/73

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2029 BS, e a da Wikipédia).

### 1974

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- o campeão é o New Road Team, como a lista da RSSSF (2031 BS), decisão do Guilherme de 23/12/2026; a Wikipédia não tem 1974 e dá o título de "1973–74" (2030 BS) ao Ranipokhari Corner Team, sem fonte (por isso conta 6 títulos ao Ranipokhari e 4 ao New Road Team; a RSSSF, 5 e 5).
- só o campeão (lista de campeões da RSSSF, 2031 BS).

### 1975

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2032 BS, e a da Wikipédia).

### 1976

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2033 BS, e a da Wikipédia).

### 1977

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2034 BS, e a da Wikipédia).

### 1978

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2035 BS, e a da Wikipédia).

### 1979

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2036 BS, e a da Wikipédia).

### 1980

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2037 BS, e a da Wikipédia).

### 1981/82

- Formato: pontos corridos (só o campeão e o vice, com os pontos).
- Jogos: nenhuma.
- a RSSSF (página "Nepal 1982", "Martyr's Memorial Cup 1981/82") só dá o campeão e o vice da "Division A", com os pontos: Rani Pokhari Corner 19 e New Road Team 16.

### 1982

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a edição de 2039 BS, a seguinte à 1981/82 (2038 BS), as duas na lista da RSSSF e na da Wikipédia.
- só o campeão (lista de campeões da RSSSF, 2039 BS, e a da Wikipédia).

### 1983

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2040 BS, e a da Wikipédia).

### 1984

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (RSSSF, página "Nepal 1984": "Kathmandu Martyr's Memorial League 1984. Winners: Rani Pokhari Corner Team").
- só o campeão (lista de campeões da RSSSF, 2041 BS, e a da Wikipédia).

### 1985

- Formato: pontos corridos (só a ordem dos 4 primeiros).
- Jogos: nenhuma.
- a RSSSF (página "Nepal 1985") só dá os 4 primeiros ("Final Top Placings": SBSC Sankata, New Road Team, Annapurna, Boys Sports Club), que foram à National League Cup.

### 1986

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a edição de 2042/43 BS; o Manang Marshyangdi, fundado em 1982, ganhou a 3ª, a 2ª e a 1ª divisão em anos seguidos (RSSSF, página de 2023).
- só o campeão (lista de campeões da RSSSF, 2042/43 BS, e a da Wikipédia).

### 1987

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2043/44 BS, e a da Wikipédia).

### 1989

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF, 2046 BS, e a da Wikipédia).

### 1995

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a edição de 2052 BS; a página da RSSSF de 1996/97 diz "1996 winners: New Road Team" (o ano de 2052 BS vai de abril de 1995 a abril de 1996); a lista dá 1996 como não disputado.
- só o campeão (lista de campeões da RSSSF, 2052 BS, e a da Wikipédia).

### 1997

- Formato: pontos corridos, 12 clubes, turno único (só a tabela).
- Jogos: nenhuma.
- só a tabela final (RSSSF, página "Nepal 1996/97", "Kathmandu Martyr's Memorial League", 2054 BS); Three Star e New Road Team empatados em 24 pontos, o Three Star campeão (sem derrota).
- a tabela da RSSSF ("Kathmandu Martyr's Memorial League", página 1996/97) não fecha nos pontos de dois clubes: o Three Star tem 8-3-0 e 24 pontos (seriam 27 com 3 por vitória) e o Friends Club 7-1-3 e 15 pontos (seriam 22); os outros 10 fecham com 3 por vitória, e as somas de vitórias, derrotas e gols batem; ficam os números da RSSSF, com a diferença em ajuste_pontos (a causa não é conhecida).

### 1998

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (RSSSF, página "Nepal 1997/98": "Martyr's Memorial League (the Kathmandu league championship) 1998: winners: Three Star Club. Qualified for 1998/99 Asian Champions' Cup").
- só o campeão (lista de campeões da RSSSF, 2055 BS, e a da Wikipédia).

### 2000

- Formato: pontos corridos, 12 clubes, turno único.
- Jogos: RSSSF.
- a RSSSF dá a data de cada rodada só como intervalo ("Round 1 [May 3-5]"): os jogos ficam sem a data.
- sem artilheiro (não há duas fontes que se conferem, D-75): a RSSSF (nepal00, "Topscorers (incomplete)") dá o Niranjan Rayamajhi com 23 e a Wikipédia com 15.

### 2003

- Formato: pontos corridos, 12 clubes, turno único.
- Jogos: RSSSF.
- a página da RSSSF se chama "Nepal 2003/04" e a Wikipédia diz "2003–04", mas a liga ("Martyr's Memorial San Miguel League 2003", 2060 BS) foi de 3 de junho a 12 de agosto de 2003; a lista de campeões dá "2003".
- Nepal Police Club: +1 ponto(s) na tabela da RSSSF.
- Artilheiro: Surendra Tamang (Three Star Club), 15.

### 2004

- Formato: primeira fase (13 clubes, turno único) e Super League (6 clubes, turno único, com os pontos levados).
- Jogos: RSSSF.
- primeira fase com 13 clubes em turno único (o Boys Sports Club boicotou a liga; o Sahara Club, de Pokhara, e o Biratnagar FC foram convidados e não entraram) e Super League dos 6 primeiros, em turno único, com os pontos e os números da primeira fase; o último da primeira fase (Kathmandu Club) caiu; todos os jogos no Dasharath, em Kathmandu.
- jogo sem placar na RSSSF, fora dos jogos: Jawalakhel Youth Club "abd" Kathmandu Club (2004-06-05) [abandoned due to rain] (abandonado e jogado de novo).
- Artilheiro: Basanta Thapa (Manang Marshyangdi Club), 20.

### 2005/06

- Formato: pontos corridos, 15 clubes, turno e returno.
- Jogos: RSSSF.
- 15 clubes em turno e returno; o jogo Ranipokhari 8-9 Machhindra (13/02/2006) ficou "under investigation" (RSSSF "[sic!]"; o Rishi Rai fez os 8 do Ranipokhari, e a ANFA tirou o prêmio de artilheiro); o placar fica, como a tabela da RSSSF.
- a tabela da Wikipédia dá 46-46 de gols ao Friends Club (a RSSSF 27-46, que os 210 jogos da RSSSF confirmam; a soma dos gols pró da Wikipédia passa a soma dos gols contra em 19); fica a RSSSF.
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 77 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07).
- Wikipédia: 14 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Friends Club: (28, 6, 8, 14, 27, 46) x (28, 6, 8, 14, 46, 46).
- Artilheiro: Junior Obagbemiro (Brigade Boys Club), 27; Rishi Rai (Ranipokhari Corner Team), 27.

### 2006/07

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- 14 clubes de Kathmandu em turno e returno, todos os jogos no Dasharath; depois a liga parou até 2010 (o conflito entre a ANFA e os clubes; 2007/08 e 2008/09 não disputados).
- jogo sem placar na RSSSF, fora dos jogos: Three Star Club "abd" New Road Team (2006-12-12) [abandoned at 0-0 at half-time] (abandonado e jogado de novo).
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 59 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07).
- sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia dá o Anil Gurung com 31 no quadro da liga e com 32 no artigo do jogador; nenhuma outra fonte.

### 2010

- Formato: pontos corridos, 12 clubes, turno e returno.
- Jogos: RSSSF.
- 12 clubes em turno e returno (2066/67 BS), a primeira liga desde 2006/07; a liga parou por muito tempo depois da rodada 18 (greve, a AFC President's Cup do Nepal Police e "technical reasons").
- Friends Club x New Road Team (2010-04-29): a linha de 29/04 ("2-3 [abandoned at 0-2 in 38' due to bad weather]") é o começo do jogo que foi completado em 30/04 ("2-3 [remaining 52']"): fica um jogo só, o de 30/04, com a data de 29/04.
- Friends Club x New Road Team: corrigido: suspenso em 29/04/2010 e completado em 30/04/2010: o jogo foi interrompido aos 38', com 0-2, pelo mau tempo, e os 52 minutos restantes foram jogados em 30/04 (RSSSF: "[remaining 52']"); o 2-3 é o placar final, e os autores são os da linha de 30/04.
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 27 pares: o mandante é só a designação da RSSSF (a liga é jogada no Dasharath, em Kathmandu: "all matches at Dasrath stadium", RSSSF 2004 e 2006/07).
- correção na página da RSSSF: Tribhuvan Army 1-2 APF (rodada 20): o segundo ";" dos autores é vírgula; o 1-2 dá um gol ao Army e dois ao APF, e o Ganesh Lawati e o Top Bahadur Bista marcaram pelo APF em outros jogos da página (rodada 3: "Ganesh Lawati 87"; rodada 18: "Top Bahadur Bista 90").
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Artilheiro: Santosh Saukhala (Three Star Club), 20.

### 2011

- Formato: pontos corridos, 18 clubes, turno único (só a tabela).
- Jogos: nenhuma.
- só a tabela final (RSSSF e Wikipédia, 18 clubes em turno único); Nepal Police e Manang Marshyangdi empataram em 44 pontos, e o título foi pelo saldo (47 x 35); os 8 primeiros foram à National League 2011/12.
- sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia dá o Ju Manu Rai com 21 no quadro da liga e com 20 no artigo da temporada; nenhuma outra fonte.
- Wikipédia: 18 linhas da tabela iguais às da RSSSF.

### 2012/13

- Formato: primeira fase (16 clubes, turno único) e Super League (8 clubes, turno único, com os pontos levados).
- Jogos: RSSSF.
- primeira fase ("Regular Stage") com 16 clubes em turno único e Super League dos 8 primeiros, em turno único, com os números da primeira fase levados; os 3 últimos caíram.
- a tabela final da Super League da RSSSF não está na ordem dos pontos (Ranipokhari Corner Team (30 pontos) em 7º, Nepal Police Club (32 pontos) em 8º); a classificação segue os pontos, como a Wikipédia.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (Santosh Sahukhala, 17); o blog nepali-football (05/2013) o chama só de "highest Nepali scorer".
- Wikipédia: 24 linhas da tabela iguais às da RSSSF.

### 2013/14

- Formato: primeira fase (13 clubes, turno único) e Super League (6 clubes, turno único, com os pontos levados).
- Jogos: RSSSF.
- primeira fase ("Regular Stage") com 13 clubes em turno único e Super League dos 6 primeiros, em turno único, com os números da primeira fase levados; os 2 últimos caíram (o Ranipokhari perdeu 3 pontos por não jogar a Ncell Cup).
- Ranipokhari Corner Team: -3 ponto(s) na tabela da RSSSF.
- Wikipédia: 19 linhas da tabela iguais às da RSSSF.
- Artilheiro: Karna Limbu (Machhindra FC), 11.

### 2018/19

- Formato: pontos corridos, 14 clubes, turno único.
- Jogos: RSSSF.
- anunciada com 16 clubes em turno e returno, foi jogada em turno único com os 14 de Kathmandu: os 4 dos distritos (Jhapa XI, Far Western FC, Jagadamba Lumbini FC e Morang FC) foram excluídos sem jogar; ninguém caiu (o último e o 13º perderam 2 e 1 pontos na temporada seguinte).
- o ogol tem os 91 jogos com os mesmos placares, mas dá aos jogos de cada rodada uma data só (62 datas diferentes: 60 com 1 ou 2 dias de diferença, e os 2 jogos da 1ª rodada jogados em 29 e 30/09 com a data do resto da rodada, 10/10); fica a data da RSSSF.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (Afeez Olawale Oladipo, Bharat Khawas e Ranjit Dhimal, 7 cada); o national-football-teams dá 7 ao Bharat Khawas, mas não a lista.
- ogol: 91 jogos; 91 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 62 datas diferentes.
- Wikipédia: 14 linhas da tabela iguais às da RSSSF.

### 2019/20

- Formato: pontos corridos, 14 clubes, turno único.
- Jogos: RSSSF.
- 14 clubes em turno único; o Machhindra perdeu 1 ponto e o New Road Team 2 (13º e 14º de 2018/19); os 6 primeiros foram à National League.
- o ogol tem os 91 jogos com os mesmos placares, mas dá a todos os jogos de cada rodada a data do primeiro dela (66 datas diferentes, até 4 dias antes); fica a data da RSSSF.
- Machhindra FC: -1 ponto(s) na tabela da RSSSF.
- New Road Team: -2 ponto(s) na tabela da RSSSF.
- ogol: 91 jogos; 91 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 66 datas diferentes.
- Wikipédia: 14 linhas da tabela iguais às da RSSSF.
- Artilheiro: Aashish Lama (APF FC), 9.

### 2021/22

- Formato: pontos corridos, 14 clubes, turno único.
- Jogos: RSSSF.
- 14 clubes em turno único, todos no Dasharath; o Nepal Army Club voltou ao nome Tribhuvan Army Club.
- ogol: 91 jogos; 91 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 14 linhas da tabela iguais às da RSSSF.
- Matriz de resultados da Wikipédia: 91 jogos iguais, 0 diferentes, 0 par com as duas casas diferentes.
- Artilheiro: Jomoul Francois (Friends Club), 7; Messouke Oloumou (New Road Team), 7.

### 2023

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- 14 clubes em turno e returno (2079/80 BS), de 3 de março a 10 de junho de 2023; a tabela é a do campo (11/06/2023), decisão do Guilherme de 23/12/2026: a RSSSF dá também a tabela de 18/06/2025, com o 3-0 dado ao Jawalakhel (o Jawalakhel 40 pontos, o Three Star rebaixado no lugar do APF), que a Wikipédia segue; a decisão foi revogada pelo Tribunal Superior de Patan em 25/02/2026, que mandou julgar de novo; o campeão (Church Boys United) não muda.
- o ogol dá outro placar em 3 jogos (Nepal Police 0-0 Tribhuvan Army, 21/04: ogol 1-0; Sankata 1-1 New Road Team, 10/06: ogol 0-0; Machhindra 3-1 Manang Marshyangdi, 10/06: ogol 0-1) e o resultado invertido em 3 (Three Star 1-0 Satdobato, 13/03; Friends 2-1 Jawalakhel, 14/03; APF 1-0 Tribhuvan Army, 15/03: o ogol dá a vitória ao outro clube); a matriz de resultados da Wikipédia confirma a RSSSF nos 6, e os placares da RSSSF fecham a tabela; em outros 18 jogos o ogol só põe o outro clube como mandante (todos os jogos no Dasharath; fica o mando da RSSSF); a matriz da Wikipédia dá Khumaltar 3-1 Tribhuvan Army no 1º turno (RSSSF e ogol Tribhuvan Army 2-3 Khumaltar, 15/04) e tem as duas casas de Khumaltar x Sankata do 2º turno diferentes (3-0 e 0-3; a RSSSF e o ogol 0-3, 04/06); a tabela da Wikipédia é a da decisão de 2025 (Jawalakhel 11-7-8, 40-32; Three Star 6-11-9, 17-19); fica a RSSSF.
- ogol: 182 jogos; 158 placares iguais, 3 diferentes, 21 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Matriz de resultados da Wikipédia: 180 jogos iguais, 1 diferentes, 1 par com as duas casas diferentes.
- Diferenças: 2023-03-13 Three Star Club 1-0 Satdobato Youth Club (ogol, com o mando trocado: Satdobato Youth Club 1-0 Three Star Club); 2023-03-14 Friends Club 2-1 Jawalakhel Youth Club (ogol, com o mando trocado: Jawalakhel Youth Club 2-1 Friends Club); 2023-03-15 APF FC 1-0 Tribhuvan Army Club (ogol, com o mando trocado: Tribhuvan Army Club 1-0 APF FC); 2023-04-21 Nepal Police Club 0-0 Tribhuvan Army Club (ogol 1-0); 2023-06-10 Sankata Club 1-1 New Road Team (ogol 0-0); 2023-06-10 Machhindra FC 3-1 Manang Marshyangdi Club (ogol 0-1); tabela RSSSF x Wikipédia, Jawalakhel Youth Club: (26, 10, 7, 9, 39, 33) x (26, 11, 7, 8, 40, 32); tabela RSSSF x Wikipédia, Three Star Club: (26, 7, 11, 8, 18, 18) x (26, 6, 11, 9, 17, 19); matriz da Wikipédia FC Khumaltar 3-1 Tribhuvan Army Club, sem jogo do par com esse placar na RSSSF (jogos: Tribhuvan Army Club 2-3 FC Khumaltar, FC Khumaltar 2-2 Tribhuvan Army Club); matriz da Wikipédia com as duas casas diferentes: FC Khumaltar x Sankata Club: a casa do FC Khumaltar dá 3-0 e a do Sankata Club dá 0-3 (do ponto de vista do FC Khumaltar).
- Artilheiro: Afeez Olawale Oladipo (Machhindra FC), 23.

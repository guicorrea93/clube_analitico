# Campeonato Franco-Guianense (Ligue de Football de la Guyane, 1ª divisão da Guiana Francesa) — coleta de dados

Gerado por `python coleta/guf-1/importar.py`. Pacote em `data/coleta/guf-1/pacote/`.

**Edições:** 63, uma por título da Ligue de Guyane, como a lista de campeões da RSSSF (`frguychamp.html`, 61 títulos de 1962/63 a 2024/25), e 2020/21 e 2021/22, abandonados sem campeão. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a era da liga, criada em 1962 (a Division d'Honneur até 2016/17 e a Régional 1 desde 2017/18). 2019/20 entra como título (Olympique de Cayenne, o 1º da tabela da parada). Ficam de fora os 5 títulos de antes da liga (1936/37? a 1957/58, todos do ASL Le Sport Guyanais, com o ano incerto), as copas (Coupe de Guyane, Coupe de France, UNAF, Coupe des Savanes, Coupe Municipale de Cayenne), a 2ª divisão (Promotion d'Honneur / Régional 2, e a "Première Division" de 1972/73 e 1988/89), a Régional 3, a repescagem contra o clube da 2ª divisão e a 2025/26, que não está na RSSSF.

**Edições sem jogos (38) e com parte dos jogos (4):** 28 só com o campeão (26 sem página; 1964/65 e 2001/02 com página só com o campeão); 1984/85 e 1994/95 só com o campeão e o vice (os dois primeiros da tabela); 1985/86, 1988/89 (os seis primeiros), 1990/91, 1992/93, 2000/01, 2019/20 e 2020/21 só com a tabela; 2024/25 com a tabela da RSSSF e os 112 jogos do ogol (D-220); 1981/82 (a tabela e as duas últimas rodadas), 1996/97, 1997/98 e 1998/99 com parte dos jogos. Das 21 edições com todos os jogos, 18 fecham com as tabelas da página; 2002/03, 2005/06 e 2008/09 têm uma diferença da própria página (explicada abaixo).

**Fonte:** RSSSF (`data/coleta/guf-1/rsssf/`). A ESPN não cobre a liga; o ogol fica para os escudos e para os jogos de 2024/25 (`data/cache/ogol-guf-1/189053.json`, rodadas 1 a 16; D-220).

**Clubes:** nomes e identidades no começo de `coleta/guf-1/clubes_guf.py` (CSC de Cayenne = AS Club Colonial = CSCC, renomeado em 2006/07; ASL Sport Guyanais = ASL Le Sport Guyanais; ASC Le Geldar = Geldar; SC Kouroucien = SC Kourou; AS Javouhey = AS Jahouvey (a grafia da RSSSF) = ASJ Mana = AOJ Mana, pela D-219; o AS Etoile Matoury, o Kourou FC, o AS Oyapock e o FC Oyapock separados...).

**Pontos:** 4 por vitória, 2 por empate e 1 por derrota ("4-2-1 points system") de 1996/97 em diante; 3-2-1 em 1992/93 (a conta da tabela); nos outros anos antigos não se sabe (vazio no pacote).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1962/63 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (Guiana Francesa) | lista de campeões da RSSSF (frguychamp.html) |
| 1963/64 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1964/65 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AJ Saint-Georges | lista de campeões da RSSSF (frguychamp.html) |
| 1965/66 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1966/67 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1968/69 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1970/71 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1972/73 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1973/74 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1974/75 | 0 | 0 (0) | 0 | 0 | 0 / 0 | USL Montjoly | lista de campeões da RSSSF (frguychamp.html) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | USL Montjoly | lista de campeões da RSSSF (frguychamp.html) |
| 1976/77 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | lista de campeões da RSSSF (frguychamp.html) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | lista de campeões da RSSSF (frguychamp.html) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | lista de campeões da RSSSF (frguychamp.html) |
| 1979/80 | 0 | 0 (0) | 0 | 0 | 0 / 0 | USL Montjoly | lista de campeões da RSSSF (frguychamp.html) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | USL Montjoly | lista de campeões da RSSSF (frguychamp.html) |
| 1981/82 | 12 | 12 (12) | 44 | 0 | 0 / 0 | USL Montjoly | RSSSF (frguy82, tabela parcial) |
| 1982/83 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AJ Saint-Georges | lista de campeões da RSSSF (frguychamp.html) |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AJ Saint-Georges | lista de campeões da RSSSF (frguychamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASC Le Geldar | lista de campeões da RSSSF (frguychamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | RSSSF (frguy86, tabela parcial) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASL Sport Guyanais | lista de campeões da RSSSF (frguychamp.html) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASC Le Geldar | lista de campeões da RSSSF (frguychamp.html) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASC Le Geldar | RSSSF (frguy89, tabela parcial) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | SC Kouroucien | lista de campeões da RSSSF (frguychamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | RSSSF (frguy91, tabela parcial) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | lista de campeões da RSSSF (frguychamp.html) |
| 1992/93 | 12 | 0 (0) | 0 | 0 | 0 / 0 | US Sinnamary | RSSSF (frguy93) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | US Sinnamary | lista de campeões da RSSSF (frguychamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AS Javouhey | lista de campeões da RSSSF (frguychamp.html) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CSC de Cayenne | lista de campeões da RSSSF (frguychamp.html) |
| 1996/97 | 12 | 127 (127) | 461 | 0 | 0 / 0 | US Sinnamary | RSSSF (frguy97, tabela parcial) |
| 1997/98 | 12 | 120 (120) | 365 | 0 | 0 / 0 | AS Javouhey | RSSSF (frguy98) |
| 1998/99 | 12 | 124 (124) | 422 | 0 | 0 / 0 | AJ Saint-Georges | RSSSF (frguy99) |
| 1999/00 | 12 | 130 (130) | 415 | 0 | 1 / 0 | AJ Saint-Georges | RSSSF (frguy00) |
| 2000/01 | 0 | 0 (0) | 0 | 0 | 0 / 0 | ASC Le Geldar | RSSSF (frguy01, tabela parcial) |
| 2001/02 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AJ Saint-Georges | lista de campeões da RSSSF (frguychamp.html) |
| 2002/03 | 12 | 132 (132) | 442 | 0 | 0 / 1 | US Matoury | RSSSF (frguy03) |
| 2003/04 | 10 | 92 (90) | 262 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy04) |
| 2004/05 | 10 | 92 (90) | 328 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy05) |
| 2005/06 | 11 | 110 (110) | 356 | 0 | 0 / 1 | US Matoury | RSSSF (frguy06) |
| 2006/07 | 12 | 132 (132) | 379 | 0 | 1 / 0 | US Macouria | RSSSF (frguy07) |
| 2007/08 | 12 | 134 (132) | 312 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy08) |
| 2008/09 | 12 | 132 (132) | 333 | 0 | 0 / 1 | ASC Le Geldar | RSSSF (frguy09) |
| 2009/10 | 12 | 132 (132) | 334 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy2010) |
| 2010/11 | 12 | 133 (132) | 377 | 0 | 1 / 0 | US Matoury | RSSSF (frguy2011) |
| 2011/12 | 12 | 132 (132) | 337 | 0 | 1 / 0 | US Matoury | RSSSF (frguy2012) |
| 2012/13 | 12 | 132 (132) | 322 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy2013) |
| 2013/14 | 12 | 133 (132) | 346 | 0 | 1 / 0 | US Matoury | RSSSF (frguy2014) |
| 2014/15 | 12 | 133 (132) | 358 | 0 | 1 / 0 | CSC de Cayenne | RSSSF (frguy2015) |
| 2015/16 | 12 | 132 (132) | 418 | 0 | 1 / 0 | US Matoury | RSSSF (frguy2016) |
| 2016/17 | 12 | 132 (132) | 473 | 0 | 1 / 0 | US Matoury | RSSSF (frguy2017) |
| 2017/18 | 13 | 156 (156) | 482 | 0 | 1 / 0 | ASC Le Geldar | RSSSF (frguy2018) |
| 2018/19 | 12 | 132 (132) | 417 | 0 | 1 / 0 | ASC Agouado | RSSSF (frguy2019) |
| 2019/20 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Olympique de Cayenne | RSSSF (frguy2020) |
| 2020/21 | 15 | 0 (0) | 0 | 0 | 0 / 0 | None | RSSSF (frguy2021) |
| 2021/22 | 17 | 84 (84) | 304 | 0 | 2 / 0 | None | RSSSF (frguy2022) |
| 2022/23 | 19 | 164 (164) | 574 | 0 | 2 / 0 | AS Etoile Matoury | RSSSF (frguy2023 + jogos da fase final) |
| 2023/24 | 14 | 182 (182) | 608 | 0 | 1 / 0 | AS Etoile Matoury | RSSSF (frguy2024) |
| 2024/25 | 14 | 112 (112) | 427 | 0 | 0 / 0 | US Sinnamary | RSSSF (frguy2025) |

## Conferência e correções, edição a edição

### 1962/63

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1963/64

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1964/65

- só o campeão (lista da RSSSF): a página da temporada (frguy65) tem só o campeão ("Champions: Saint-Georges (may refer to 1964 season)") e a final da copa

### 1965/66

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1966/67

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1967/68

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1968/69

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1969/70

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1970/71

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1971/72

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1972/73

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1973/74

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1974/75

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1975/76

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1976/77

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1977/78

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1978/79

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1979/80

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1980/81

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1981/82

- a página tem só a tabela final, com os jogos e os pontos (sem vitórias, empates, derrotas e gols), e os jogos das duas últimas rodadas (21 e 22), sem data; a pontuação não se sabe (o campeão fez 56 pontos em 22 jogos); o "Transit" é o Transit Macouria e o "KC Kourou" fica à parte (não se sabe qual clube de Kourou é)

### 1982/83

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1983/84

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão e o vice: a página da temporada (frguy85) tem só os dois primeiros da tabela final ("Top Final Table")

### 1985/86

- a classificação é a tabela da página, só com os pontos, que a própria página não sabe se é a final ("Table (unclear whether final)", da fonte [Par 88]); o topo da tabela final ("Top Final Table": Sport Guyanais e Geldar) bate com ela; o AS Sinnamary, o Mana SMA, o AS Matoury, o AC Macouria e o FC Montsinery ficam à parte (sem fonte que os ligue a outro clube)
- só a tabela: a página da RSSSF não tem os jogos

### 1986/87

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1987/88

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1988/89

- a página tem só os seis primeiros da tabela final ("Top Final Table"), com os jogos e os pontos; a "Première Division" da mesma página (campeão US Sinnamary) é a 2ª divisão e fica fora
- só a tabela: a página da RSSSF não tem os jogos

### 1989/90

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- a página tem só a tabela final, com os jogos e os pontos; o "Maroni" e o "Saint-Laurent" ficam como na página (não se sabe o nome completo)
- só a tabela: a página da RSSSF não tem os jogos

### 1991/92

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1992/93

- a página tem só a tabela final, completa; pela conta dela a pontuação era de 3 por vitória, 2 por empate e 1 por derrota; o ED Matoury e o Régina ficam à parte
- só a tabela: a página da RSSSF não tem os jogos

### 1993/94

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão e o vice: a página da temporada (frguy95) tem só os dois primeiros da tabela final ("Top of Final Table")

### 1995/96

- só o campeão (lista da RSSSF, frguychamp.html): a RSSSF não tem os jogos desta temporada

### 1996/97

- a página não tem datas; faltam quatro jogos da 14ª rodada (Spatial x Mana, Montjoly x Club Colonial e Matoury x Sinnamary adiados; Saint-Georges x Kouroucien sem resultado); a tabela final, só com os pontos, põe o Geldar em 1º (67), mas a própria página diz que ela não está certa ("apparently the above table is not correct, as Sinnamary won the championship"): o Sinnamary, campeão pela lista, fica em 1º e o Geldar em 2º; a conta dos jogos da página com 4-2-1 dá os pontos da tabela de 7 dos 12 clubes (os outros 5 têm jogos faltando)

### 1997/98

- a tabela da página não é a final (18 a 21 jogos por clube; "Champions: probably ASJ Mana") e fecha com os jogos da página; as rodadas 17 a 21 não têm data; o ASJ Mana é o AS Jahouvey da lista (o AS Javouhey, D-219)

### 1998/99

- faltam a 21ª rodada ("missing") e dois jogos adiados ("ppd"); a tabela é a dos jogos conhecidos (fecha com eles, menos os gols sofridos do Red Star: 46 na tabela, 43 nos jogos) e traz entre colchetes o que seriam os pontos finais ("[69?]"), que dão a ordem da página; dois jogos "played later" ficam sem data

### 1999/00

- dois jogos da 12ª rodada não têm resultado (SC Kouroucien x ASJ Mana; Iracoubo x Club Colonial, "[home win?]") e ficam de fora: a tabela também não os conta (21 jogos para os quatro clubes), e entre colchetes traz os pontos da France Football; dois jogos adiados da 19ª rodada estão em 7 de maio, o mesmo dia da 20ª (Sinnamary, Agouado, Balata e Matoury com dois jogos no dia): fica como a página
- decidido fora de campo — AS Javouhey Red Star (Guiana Francesa) (2000-05-14): awarded 3-0, forfait Red Star
- decidido fora de campo — Red Star (Guiana Francesa) SC Kouroucien (2000-05-28): awarded 0-3, forfait Red Star

### 2000/01

- a página tem só a tabela final, com os jogos e os pontos, sem os resultados; pontuação 4-2-1 presumida (a das páginas de antes e de depois)
- só a tabela: a página da RSSSF não tem os jogos

### 2001/02

- só o campeão (lista da RSSSF): a página da temporada (frguy02) tem só o campeão ("No further data available")

### 2002/03

- Kouroucien x Cosma Foot (21ª rodada) vem só como empate ("drw"), sem placar: entra como empate sem placar conhecido, e a tabela conta o empate sem gols ("w/o goals"); Olympique x Sinnamary e Saint-Elie x Olympique vêm só com o vencedor ("lt", "bt"), sem placar; os gols do Sinnamary na tabela (43-26) têm um a mais pró e contra que os jogos (42-25), e a página não diz em qual jogo; quatro clubes caíram
- tabela publicada x jogos — frguy03:15: US Sinnamary tabela [22, 12, 5, 5, 43, 26] jogos [22, 12, 5, 5, 42, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- vitória do visitante sem placar conhecido — Olympique de Cayenne US Sinnamary (s/d)
- empate sem placar conhecido — SC Kouroucien Cosma Foot (s/d)
- vitória do mandante sem placar conhecido — US Saint-Élie Olympique de Cayenne (s/d)

### 2003/04

- Club Colonial x Saint-Georges (rodada 1) foi dado ao Saint-Georges, sem gols na tabela; Iracoubo x Matoury e Matoury x Geldar foram dados a um lado e depois jogados de novo: ficam anulados, e valem os jogos refeitos; várias rodadas em dois dias ("[Jan 17,18]") e jogos "played later" ficam sem data
- corrigido — CSC de Cayenne x AJ Saint-Georges (None): vitória dada ao AJ Saint-Georges ("reported 1-0 but apparently awarded win for St.-Georges"), sem gols na tabela ("w/o goals awarded match round 1")
- corrigido — EF Iracoubo x US Matoury (None): resultado anulado e jogo refeito ("temporarily awarded win for Iracoubo but later replayed"): vale o 0-2 do jogo refeito
- W.O./pontos para o visitante — CSC de Cayenne AJ Saint-Georges (s/d): reported 1-0 but apparently awarded win for St.-Georges
- anulado — EF Iracoubo US Matoury (s/d): originally 1-2; temporarily awarded win for Iracoubo but later replayed
- não jogado — US Matoury ASC Le Geldar (2003-10-11): originally 0-0; temporarily awarded win for Le Geldar but later replayed

### 2004/05

- Iracoubo x Sinnamary (18ª rodada, 1-3) foi anulado e jogado de novo (3-1, em setembro?): por isso só um clube caiu, e a liga seguinte teve 11 clubes; Agouado x Matoury foi abandonado aos 48' (campo impraticável) e jogado de novo
- abandonado/suspenso, sem valer — ASC Agouado US Matoury (2005-04-02): abandoned in 48' due to unplayable pitch
- anulado — EF Iracoubo 1-3 US Sinnamary (2005-05-14): annulled

### 2005/06

- a tabela dá ao Cosma Foot 8 vitórias, 6 empates e 6 derrotas (50 pontos); os jogos da página dão 7, 8 e 5, com os mesmos gols, e os adversários fecham: a página não diz em qual jogo está a diferença; depois da temporada a 1ª divisão passou a 12 clubes, e o Iracoubo e o Saint-Georges escaparam do rebaixamento
- tabela publicada x jogos — frguy06:14: Cosma Foot tabela [20, 8, 6, 6, 29, 26] jogos [20, 7, 8, 5, 29, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — US Macouria US Sinnamary (2005-12-03): awarded 3-0, abandoned at 2-1 in 76'
- decidido fora de campo — US Sinnamary US Matoury (2006-05-06): awarded 0-3

### 2006/07

- a tabela traz entre parênteses gols de outra fonte ("differently reported goal records"): ficam os da tabela, que fecham com os jogos; o Club Colonial passou a se chamar CSCC (Club Sportif et Culturel de Cayenne)
- decidido fora de campo — ASC Agouado AJ Saint-Georges (2006-12-23): awarded 3-0, St-Georges dns
- decidido fora de campo — AJ Saint-Georges EF Iracoubo (2007-01-06): awarded 3-0, originally 1-3

### 2007/08

- abandonado/suspenso, sem valer — Cosma Foot Olympique de Cayenne (2007-12-08)
- anulado — US Matoury 1-2 US Macouria (2008-01-05): annulled; replay ordered
- decidido fora de campo — SC Kouroucien US Macouria (2008-02-23): awarded 0-3; Kouroucien players attacked referee

### 2008/09

- a tabela dá um gol a mais ao Cosma Foot e um sofrido a mais ao AS Oyapock que os dois jogos entre eles na página (Oyapock 1-3 Cosma e Cosma 3-0 Oyapock); a página não sabe por que o Saint-Georges e o Oyapock ficaram na 1ª divisão e o Iracoubo caiu: fica o rebaixamento que a tabela marca (o Iracoubo)
- tabela publicada x jogos — frguy09:18: Cosma Foot tabela [22, 5, 6, 11, 33, 43] jogos [22, 5, 6, 11, 32, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — frguy09:18: AS Oyapock tabela [22, 3, 4, 15, 10, 36] jogos [22, 3, 4, 15, 10, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — EF Iracoubo AS Oyapock (2009-05-24): awarded 3-0

### 2009/10

- a tabela marca o Cosma Foot e o Olympique como rebaixados, mas a página diz que no fim caiu o AS Oyapock no lugar do Olympique ("eventually Oyapock were relegated instead of Olympique")
- decidido fora de campo — CSC de Cayenne ASC Remire (2010-01-09): awarded 0-3; originally 1-0, CSCC used suspended player

### 2010/11

- abandonado/suspenso, sem valer — ASC Remire ASC Le Geldar (2011-04-08)

### 2011/12

- decidido fora de campo — CSC de Cayenne AJ Saint-Georges (2011-12-14): awarded 0-3, originally 4-0
- decidido fora de campo — ASC Remire AS Oyapock (2012-04-14): awarded 3-0

### 2012/13

- decidido fora de campo — US Sinnamary US Macouria (2013-05-08): awarded 0-3, forfeit Sinnamary

### 2013/14

- o ASC Agouado ficou em último por não manter as categorias de base ("ranked last for failing to maintain enough youth teams"); o AJ Saint-Georges perdeu a repescagem com o SC Kouroucien, da 2ª divisão (fica fora), e caiu
- não jogado — EF Iracoubo ASC Le Geldar (2013-12-07): result of 0-1 annulled after protest
- decidido fora de campo — US Sinnamary AJ Saint-Georges (2014-01-11): awarded 0-3, originally 1-2
- decidido fora de campo — EF Iracoubo USL Montjoly (2014-05-25): awarded 3-0, originally 0-0

### 2014/15

- dois jogos foram dados como derrota aos dois clubes ("awarded loss to both"): Grand Santi x Matoury e Kourou FC x Sinnamary; a tabela conta as duas derrotas ("4 more losses than wins"); o Kourou FC ficou em último por não manter as categorias de base
- corrigido — ASU Grand Santi x US Matoury (2015-05-14): derrota dada aos dois clubes ("awarded loss to both; 0-3 against Grand Santi and 1-4 against Matoury; originally 1-2"): a tabela conta 0-3 para os dois ("4 more losses than wins")
- corrigido — Kourou FC x US Sinnamary (2015-05-03): derrota dada aos dois clubes ("awarded loss to both; 0-4 against Sinnamary and 1-2 against Kourou"), como a tabela conta
- não jogado — USL Montjoly EF Iracoubo (2014-10-16): award of 3-0 revoked; to be replayed
- decidido fora de campo — ASU Grand Santi US Matoury (2015-05-14): awarded loss to both; 0-3 against Grand Santi and 1-4 against Matoury; originally 1-2
- decidido fora de campo — Kourou FC US Sinnamary (2015-05-03): awarded loss to both; 0-4 against Sinnamary and 1-2 against Kourou

### 2015/16

- a tabela de cima da página marca o EF Iracoubo como rebaixado, e a de baixo, o Cosma Foot; a nota diz que o Cosma ficou e o Iracoubo caiu ("it is unclear why Cosma Foot remained at the top level and EF Iracoubo were relegated"): fica assim
- decidido fora de campo — ASU Grand Santi SC Kouroucien (2016-01-09): awarded 0-3, originally 1-0

### 2016/17

- a repescagem foi cancelada e a 1ª divisão de 2017/18 passou a 13 clubes ("unforeseen 2-month interruption of league")
- decidido fora de campo — US Macouria US Matoury (2017-05-27): awarded 0-3, Macouria forfeited
- decidido fora de campo — AS Etoile Matoury Cosma Foot (2017-05-27): awarded 3-0, Cosma forfeited
- decidido fora de campo — ASU Grand Santi US Macouria (2017-06-03): awarded 3-0, Macouria forfeited
- decidido fora de campo — ASC Remire SC Kouroucien (2017-06-03): awarded 3-0, SC Kouroucien forfeited

### 2017/18

- decidido fora de campo — ASC Le Geldar US Matoury (2017-10-19): awarded 3-0, Matoury forfeited
- decidido fora de campo — ASU Grand Santi ASC Agouado (2017-12-03): awarded 0-3, originally 3-1
- decidido fora de campo — ASC Remire US Sinnamary (2018-02-01): awarded 3-0, originally 1-1
- decidido fora de campo — ASC Agouado EF Iracoubo (2018-02-24): awarded 3-0, Iracoubo forfeited

### 2018/19

- decidido fora de campo — ASU Grand Santi US Sinnamary (2018-10-06): awarded 0-3, Grand Santi forfeited
- decidido fora de campo — FC Oyapock US Sinnamary (2018-11-10): awarded 3-0, Sinnamary forfeited
- decidido fora de campo — US Matoury Kourou FC (2019-01-08): awarded 0-3, originally 6-1
- decidido fora de campo — FC Oyapock 3-0 ASC Ouest (2019-05-11): awarded 3-0, Ouest forfeited
- decidido fora de campo — US Matoury ASC Ouest (2019-05-25): awarded 3-0, Ouest forfeited

### 2019/20

- só a tabela da parada ("Table at abandonment"; pandemia de covid-19): o campeão é o 1º dela (lista da RSSSF)

### 2020/21

- só as tabelas dos dois grupos na parada ("Tables at abandonment"): a página da RSSSF não tem os jogos

### 2021/22

- dois grupos (A e B); o campeonato foi abandonado ("league appears to have been abandoned"); os jogos sem resultado (a marcar, "tba", ou sob protesto) ficam de fora; Geldar x Agouado não foi jogado ("n/p")
- decidido fora de campo — FC Oyapock AJ Saint-Georges (2022-02-05): awarded 0-3
- não jogado — ASC Le Geldar ASC Agouado (2022-05-07)

### 2022/23

- dois grupos (A e B) e o playoff do título entre os primeiros (AS Etoile Matoury 3-0 ASC Le Geldar); dois jogos do grupo B foram dados como derrota aos dois clubes ("awarded losses against both"), como a tabela conta
- corrigido — ASC Agouado x AJ Saint-Georges (2023-05-06): o jogo refeito (5-0) valeu para o AJ Saint-Georges, que perdeu, e foi dado como derrota por 0-0 ao Agouado ("awarded 0-0 loss to Agouado; result stood for St.-Georges"): a tabela conta as duas derrotas
- corrigido — ASC Agouado x USL Montjoly (2023-02-18): derrota por 0-0 dada aos dois clubes ("awarded 0-0 loss against both"), como a tabela conta
- decidido fora de campo — FC Charvein Olympique de Cayenne (2022-11-26): awarded 0-3; abandoned at 0-2
- decidido fora de campo — Loyola OC AJ Saint-Georges (2022-09-28): awarded 3-0, originally 2-0
- decidido fora de campo — ASC Agouado EF Iracoubo (2022-10-01): awarded 0-3, originally 4-0
- anulado — ASC Agouado 3-0 AJ Saint-Georges (2022-12-10): annulled
- decidido fora de campo — ASC Agouado 5-0 AJ Saint-Georges (2023-05-06): replay; awarded  0-0 loss to Agouado; result stood for St.-Georges
- decidido fora de campo — ASC Agouado USL Montjoly (2023-02-18): awarded 0-0 loss against both
- decidido fora de campo — AS Etoile Matoury EF Iracoubo (2023-04-08): awarded 3-0, Iracoubo forfeited
- decidido fora de campo — USL Montjoly AJ Saint-Georges (2023-04-01): awarded 0-3; abandoned at 0-2

### 2023/24

- decidido fora de campo — ASC Karib Loyola OC (2023-11-12): awarded 0-3
- decidido fora de campo — USC Montsinery ASC Remire (2024-01-27): awarded 0-3
- decidido fora de campo — AJ Saint-Georges CSC de Cayenne (2024-02-10): awarded 0-3
- decidido fora de campo — ASC Remire ASC Karib (2024-02-24): awarded 3-0, originally 0-1
- decidido fora de campo — Olympique de Cayenne ASL Sport Guyanais (2024-03-17): awarded 0-3, originally 4-2
- decidido fora de campo — ASU Grand Santi USC Montsinery (2024-03-30): awarded 0-3
- decidido fora de campo — SC Kouroucien Loyola OC (2024-04-28): awarded 0-3, originally 3-1

### 2024/25

- as 10 últimas rodadas foram canceladas: a tabela é a de 16 rodadas; o AJ Saint-Georges e o USC Montsinery foram excluídos ("Excluded") e ficam no fim; o SC Kouroucien perdeu a repescagem com o Cosma Foot, da 2ª divisão (fica fora), e caiu
- os jogos são os 112 das rodadas 1 a 16 do ogol (data/cache/ogol-guf-1/189053.json; D-220, GUF1-002), com o placar de campo; a RSSSF não tem os jogos, e a classificação continua a tabela dela (frguy2025), com os pontos tirados e os jogos dados pela liga; ficam de fora as rodadas 17 a 26 ("ANU" no ogol), inclusive 3 jogos da 20ª rodada que o ogol traz com placar em 23/06/2025, depois do cancelamento (a tabela da RSSSF dá 16 jogos a todos); a soma dos jogos dá a tabela da RSSSF em vitórias, empates e derrotas em 9 dos 14 clubes; as diferenças maiores são do SC Kouroucien (-13 pontos na tabela) e do USC Montsinery (-4), punidos pela liga
- a página da RSSSF tem só a tabela: os jogos das rodadas 1 a 16 vêm do ogol (D-220); as 10 últimas rodadas foram canceladas ("the remaining 10 rounds were cancelled") e o campeão é o 1º da tabela


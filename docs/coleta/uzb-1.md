# Campeonato Uzbeque (1ª divisão) — coleta de dados

Gerado por `python coleta/uzb-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/uzb-1/pacote/`.

**Edições:** 35, de 1992 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026): Oliy Liga (1992-2017) e Super Liga
(2018 em diante), desde a independência. Pontos corridos em turno e returno; 2018 com uma segunda fase em dois grupos
(título e rebaixamento). Campeão: a lista da RSSSF (`oezchamp.html`); vice: o 2º da tabela. 1992: título dividido entre
Pakhtakor e Neftchi (51 pontos cada): o Pakhtakor (1º da tabela, pelo saldo) em campeão, o Neftchi em co-campeão e o vice
vazio (D-07). Títulos: Pakhtakor 16, Neftchi Fergana 6, Bunyodkor 5, Lokomotiv Tashkent 3, Dustlik 2, Navbahor Namangan 1, MHSK 1, Nasaf 1.

**Fora do pacote:** o campeonato da república soviética (1926 a 1991; os clubes grandes jogavam o campeonato da URSS),
a copa, a supercopa, a 2ª e a 3ª divisão (Pro Liga, Birinchi Liga) e a repescagem contra a 2ª divisão.

**Fontes:** RSSSF (`data/coleta/uzb-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oez92.html` a `oez09.html`
e `oez2010.html` em diante, de 2022 em diante em UTF-16; a lista de campeões, a de trocas de nome `oez-names.html` e a de
datas de fundação `oezfound.html`; jogos de todas as temporadas menos 2011 e 2012, com autores dos gols e público em
muitas); ogol (competição "liga-usbequistao", jogos de 2008 em diante: `data/coleta/uzb-1/ogol/` e
`data/cache/ogol-uzb-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em várias, a matriz de
resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`).

**Clubes:** 41, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no
`coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand =
Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. =
Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011)
e o Kokand 1912 (revivido em 2012) são dois clubes (refundação). A confirmar: o Guliston de 2000, Kimyogar Chirchiq =
Chirchiq FK, Kimyogar Olmaliq ≠ OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0; "+:-" sem placar também fica 3-0); em 2017 os
jogos do Obod depois da desistência ("awarded 0-0 loss") ficam sem placar, com o vencedor na observação; jogo abandonado
sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de
2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do
ogol é a do dia seguinte ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos
do ogol (mesmo placar). Correções com prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF,
com o campeão em cima; em 2018, a dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3
de 1995 em diante). Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95%
dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 1992, 1994 e 1995 com os jogos dados sem gols, como
a RSSSF conta; em 2018, a da primeira fase); a tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da
RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 0 (). **Jogos que faltam:** 1997 (as rodadas 1 a 7, 63 jogos e mais 1), 1996 (3), 1999
(1), 2000 (10) e 2001 (11), que nenhuma fonte acessível tem.

**Resumo:** 7813 jogos, 10030 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1992 | 17 | 272 | 788 | 758 | RSSSF | Pakhtakor e Neftchi Fergana | — |
| 1993 | 16 | 240 | 714 | 711 | RSSSF | Neftchi Fergana | Pakhtakor |
| 1994 | 16 | 240 | 715 | 0 | RSSSF | Neftchi Fergana | Bukhara |
| 1995 | 16 | 240 | 703 | 0 | RSSSF | Neftchi Fergana | MHSK |
| 1996 | 16 | 237 | 770 | 677 | RSSSF | Navbahor Namangan | Neftchi Fergana |
| 1997 | 18 | 242 | 926 | 0 | RSSSF | MHSK | Neftchi Fergana |
| 1998 | 16 | 240 | 826 | 0 | RSSSF | Pakhtakor | Neftchi Fergana |
| 1999 | 16 | 239 | 790 | 487 | RSSSF | Dustlik | Neftchi Fergana |
| 2000 | 20 | 370 | 1244 | 1021 | RSSSF | Dustlik | Neftchi Fergana |
| 2001 | 18 | 295 | 1003 | 0 | RSSSF | Neftchi Fergana | Pakhtakor |
| 2002 | 16 | 240 | 742 | 456 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2003 | 16 | 240 | 779 | 90 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2004 | 14 | 182 | 582 | 571 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2005 | 14 | 182 | 543 | 519 | RSSSF | Pakhtakor | Mash'al Mubarek |
| 2006 | 16 | 240 | 727 | 719 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2007 | 16 | 240 | 682 | 682 | RSSSF | Pakhtakor | Bunyodkor |
| 2008 | 16 | 240 | 571 | 568 | RSSSF | Bunyodkor | Pakhtakor |
| 2009 | 16 | 240 | 672 | 484 | ogol | Bunyodkor | Pakhtakor |
| 2010 | 14 | 182 | 424 | 0 | ogol | Bunyodkor | Pakhtakor |
| 2011 | 14 | 182 | 451 | 0 | ogol | Bunyodkor | Nasaf |
| 2012 | 14 | 182 | 459 | 0 | ogol | Pakhtakor | Bunyodkor |
| 2013 | 14 | 182 | 544 | 0 | ogol | Bunyodkor | Lokomotiv Tashkent |
| 2014 | 14 | 182 | 493 | 0 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2015 | 16 | 240 | 665 | 0 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2016 | 16 | 240 | 644 | 0 | ogol | Lokomotiv Tashkent | Bunyodkor |
| 2017 | 16 | 240 | 599 | 0 | ogol | Lokomotiv Tashkent | Nasaf |
| 2018 | 12 | 192 | 449 | 0 | ogol | Lokomotiv Tashkent | Pakhtakor |
| 2019 | 14 | 182 | 457 | 1 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2020 | 14 | 182 | 450 | 0 | ogol | Pakhtakor | Nasaf |
| 2021 | 14 | 182 | 419 | 0 | ogol | Pakhtakor | Sogdiana Jizzakh |
| 2022 | 14 | 182 | 428 | 425 | ogol | Pakhtakor | Navbahor Namangan |
| 2023 | 14 | 182 | 408 | 406 | ogol | Pakhtakor | Nasaf |
| 2024 | 14 | 182 | 457 | 226 | ogol | Nasaf | OKMK |
| 2025 | 16 | 240 | 605 | 601 | ogol | Neftchi Fergana | Pakhtakor |
| 2026 | 16 | 240 | 631 | 628 | ogol | Neftchi Fergana | Pakhtakor |

## Conferência e observações, edição a edição

### 1992

- Formato: pontos corridos, 17 clubes.
- Jogos: RSSSF.
- título dividido entre Pakhtakor e Neftchi Farg'ona, os dois com 51 pontos (RSSSF: "Champions" nos dois; sem jogo extra); o Pakhtakor fica em campeão por ser o 1º da tabela da RSSSF (saldo de gols) e o Neftchi em co-campeão (D-07).
- a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (10 jogos dados).
- Artilheiro: Valeriy Kechinov (Pakhtakor), 24.

### 1993

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Artilheiro: Rustam Do'rmonov (Neftchi Fergana), 24.

### 1994

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (1 jogo dado, Orol 3-0 Guliston).

### 1995

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) tem a mesma data do Neftchi 3-1 Politotdel (28/10, rodada 24), como na RSSSF; os jogos com "[?]" na página ficam sem data.
- Diferenças: tabela, Bukhara: RSSSF {'jogos': 30, 'vitorias': 13, 'empates': 1, 'derrotas': 16, 'gols_pro': 39, 'gols_contra': 26}, jogos {'jogos': 30, 'vitorias': 13, 'empates': 1, 'derrotas': 16, 'gols_pro': 39, 'gols_contra': 23}.

### 1996

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF não tem 3 jogos (Neftchi x Kosonsoy, MHSK x Neftchi e Andijon x Navbahor).

### 1997

- Formato: pontos corridos, 18 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF não tem as rodadas 1 a 7 (a página começa na rodada 8) e o ogol não tem os jogos: faltam 63 jogos.
- Diferenças: tabela RSSSF x Wikipédia, Khorazm: 34 13-3-19 58-77 x 35 13-3-19 58-77; tabela RSSSF x Wikipédia, Atlaschi: 34 6-2-25 37-112 x 33 6-2-25 37-112.

### 1998

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.

### 1999

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF não tem o Yangiyer x Metallurg.

### 2000

- Formato: pontos corridos, 20 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF não tem 10 jogos ("other matches still to be played" na rodada 32 e "Zarafshon lt. Traktor", derrota sem placar).

### 2001

- Formato: pontos corridos, 18 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF não tem 11 jogos (adiados, "ppd", sem o jogo depois, e "Traktor ??? Sugdiyona"); 4 pares têm o mesmo mando duas vezes, e o Academia (rodada 33) e o Neftchi (rodada 34) têm dois jogos cada um na mesma rodada, com a data dela (um deles é jogo adiado); "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0.

### 2002

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.

### 2003

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.

### 2004

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Bukhara: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Surkhon Termez: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Shuhrat Mirxoldirshoyev (Navbahor Namangan), 29.

### 2005

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (sem outra fonte com os jogos; fica a lista de jogos).
- Diferenças: tabela, Traktor Tashkent: RSSSF {'jogos': 26, 'vitorias': 13, 'empates': 2, 'derrotas': 11, 'gols_pro': 48, 'gols_contra': 43}, jogos {'jogos': 26, 'vitorias': 13, 'empates': 2, 'derrotas': 11, 'gols_pro': 48, 'gols_contra': 44}; tabela, Navbahor Namangan: RSSSF {'jogos': 26, 'vitorias': 12, 'empates': 3, 'derrotas': 11, 'gols_pro': 31, 'gols_contra': 31}, jogos {'jogos': 26, 'vitorias': 12, 'empates': 3, 'derrotas': 11, 'gols_pro': 31, 'gols_contra': 30}; tabela, To'palang Sariosiyo: RSSSF {'jogos': 26, 'vitorias': 11, 'empates': 2, 'derrotas': 13, 'gols_pro': 33, 'gols_contra': 45}, jogos {'jogos': 26, 'vitorias': 11, 'empates': 2, 'derrotas': 13, 'gols_pro': 34, 'gols_contra': 45}; tabela, Lokomotiv Tashkent: RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 3, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 46}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 3, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 47}.
- Artilheiro: Anvar Soliyev (Pakhtakor), 16.

### 2006

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Artilheiro: Pavel Solomin (Traktor Tashkent), 21.

### 2007

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Artilheiro: Ilhom Mo'minjonov (Bunyodkor), 21.

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Dinamo Samarqand: 30 12-6-12 40-39 x 30 12-6-12 40-30.
- Artilheiro: Server Jeparov (Bunyodkor), 19.

### 2009

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Bunyodkor x Metallurg Bekabad: placar da RSSSF (o ogol dá 3-1).
- Shurtan Guzar x Lokomotiv Tashkent: placar da RSSSF (o ogol dá 2-2).
- Neftchi Fergana x Navbahor Namangan: placar da RSSSF (o ogol dá 1-0).
- Shurtan Guzar x Mash'al Mubarek: placar da RSSSF (o ogol dá 1-1).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 239 placares iguais, 0 diferentes.

### 2010

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 180 placares iguais, 2 diferentes.
- Diferenças: 2010-08-26 Lokomotiv Tashkent 0-2 Mash'al Mubarek (Wikipédia 1-0); 2010-08-26 Metallurg Bekabad 3-1 Pakhtakor (Wikipédia 1-1).

### 2011

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- a tabela da RSSSF dá 1 gol a mais ao Bunyodkor e 1 a menos ao Qizilqum que os jogos do ogol e a matriz de resultados da Wikipédia (Qizilqum 1-3 Bunyodkor e Bunyodkor 3-1 Qizilqum nas duas): ficam os jogos.
- Metallurg Bekabad x Bunyodkor: placar da Wikipédia (o ogol dá 3-1).
- Neftchi Fergana x Dinamo Samarqand: placar da Wikipédia (o ogol dá 0-0).
- Andijon x Neftchi Fergana: placar da Wikipédia (o ogol dá 2-1).
- Bunyodkor x Metallurg Bekabad: placar da Wikipédia (o ogol dá 1-2).
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela, Bunyodkor: RSSSF {'jogos': 26, 'vitorias': 19, 'empates': 4, 'derrotas': 3, 'gols_pro': 51, 'gols_contra': 14}, jogos {'jogos': 26, 'vitorias': 19, 'empates': 4, 'derrotas': 3, 'gols_pro': 50, 'gols_contra': 14}; tabela, Qizilqum: RSSSF {'jogos': 26, 'vitorias': 6, 'empates': 6, 'derrotas': 14, 'gols_pro': 23, 'gols_contra': 40}, jogos {'jogos': 26, 'vitorias': 6, 'empates': 6, 'derrotas': 14, 'gols_pro': 23, 'gols_contra': 39}.

### 2012

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- a tabela da RSSSF dá 1 gol a mais ao Buxoro contra o Andijon que os jogos do ogol e a matriz da Wikipédia (Andijon 1-2 Buxoro e Buxoro 1-0 Andijon nas duas): ficam os jogos.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2012-11-21 Andijon 4-3 Metallurg Bekabad (Wikipédia 3-3); tabela, Bukhara: RSSSF {'jogos': 26, 'vitorias': 10, 'empates': 5, 'derrotas': 11, 'gols_pro': 25, 'gols_contra': 31}, jogos {'jogos': 26, 'vitorias': 10, 'empates': 5, 'derrotas': 11, 'gols_pro': 24, 'gols_contra': 31}; tabela, Andijon: RSSSF {'jogos': 26, 'vitorias': 5, 'empates': 3, 'derrotas': 18, 'gols_pro': 29, 'gols_contra': 53}, jogos {'jogos': 26, 'vitorias': 5, 'empates': 3, 'derrotas': 18, 'gols_pro': 29, 'gols_contra': 52}; tabela RSSSF x Wikipédia, Bukhara: 26 10-5-11 25-31 x 26 10-5-11 24-31; tabela RSSSF x Wikipédia, Metallurg Bekabad: 26 8-4-14 32-47 x 26 8-5-13 32-46; tabela RSSSF x Wikipédia, Andijon: 26 5-3-18 29-53 x 26 4-4-18 28-52.

### 2013

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Metallurg Bekabad x Qizilqum: placar da RSSSF (o ogol dá 2-0).
- Sogdiana Jizzakh x Dinamo Samarqand: placar da RSSSF (o ogol dá 4-2).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2013-08-04 Metallurg Bekabad 2-1 Navbahor Namangan (Wikipédia 2-0); tabela RSSSF x Wikipédia, Metallurg Bekabad: 26 10-3-13 36-45 x 26 10-3-13 36-44; tabela RSSSF x Wikipédia, Navbahor Namangan: 26 7-6-13 30-48 x 26 7-6-13 29-48.

### 2014

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Lokomotiv Tashkent: 26 20-4-2 58-22 x 26 20-4-2 58-21; tabela RSSSF x Wikipédia, Navbahor Namangan: 26 9-3-14 38-41 x 26 9-3-14 38-40; tabela RSSSF x Wikipédia, Bukhara: 26 6-7-13 23-43 x 26 6-7-13 22-42.

### 2015

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Shurtan Guzar: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 240 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Bunyodkor: 30 18-9-3 46-13 x 30 19-6-5 60-24; tabela RSSSF x Wikipédia, Nasaf: 30 19-6-5 60-24 x 30 18-9-3 46-13; tabela RSSSF x Wikipédia, OKMK: 30 8-2-20 40-57 x 30 8-2-20 40-54.

### 2017

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Metallurg Bekabad x Lokomotiv Tashkent (2017-06-30): corrigido: o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma.
- Shurtan Guzar x Nasaf (2017-11-09): corrigido: o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma.
- 7 jogo(s) sem placar no ogol entraram pela RSSSF.
- Lokomotiv Tashkent x Qizilqum: placar da RSSSF (o ogol dá 5-0).
- Dinamo Samarqand x Mash'al Mubarek: placar da RSSSF (o ogol dá 0-1).
- Lokomotiv Tashkent x Bunyodkor: placar da RSSSF (o ogol dá 1-0).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 233 placares iguais, 0 diferentes.

### 2018

- Formato: primeira fase em pontos corridos (12 clubes) e segunda fase em dois grupos de 6 (título e rebaixamento).
- Jogos: ogol.
- primeira fase em turno e returno (12 clubes, 22 rodadas) e segunda fase em dois grupos de 6 (título e rebaixamento), em turno e returno, com os jogos da primeira fase entre os 6 contando na tabela do grupo; a classificação é a das tabelas finais dos grupos (RSSSF).
- OKMK x Nasaf: placar da RSSSF (o ogol dá 2-1).
- 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 132 placares iguais, 0 diferentes.

### 2019

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Bunyodkor x Bukhara (2019-04-26): corrigido: o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma.
- Kokand 1912 x Lokomotiv Tashkent (2019-05-02): corrigido: o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma.
- Kokand 1912 x Nasaf: placar da RSSSF (o ogol dá 0-2).
- Pakhtakor x Andijon: placar da RSSSF (o ogol dá 5-0).
- Nasaf x Kokand 1912: placar da RSSSF (o ogol dá 1-0).
- Bunyodkor x Bukhara: placar da RSSSF (o ogol dá 2-1).
- Andijon x Qizilqum: placar da RSSSF (o ogol dá 0-0).
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2019-05-10 Sogdiana Jizzakh 2-1 Andijon (Wikipédia 2-2).

### 2020

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 68 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 2020-03-12 Mash'al Mubarek 1-1 Qizilqum (Wikipédia 1-2).

### 2021

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Artilheiro: Dragan Ćeran (Pakhtakor), 20.

### 2023

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Artilheiro: Dragan Ćeran (Pakhtakor), 13.

### 2024

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 157 placares iguais, 0 diferentes.

### 2025

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 3 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- Diferenças: 2025-10-17 Mash'al Mubarek 0-3 Khorazm (Wikipédia 1-0).
- Artilheiro: Igor Sergeyev (Pakhtakor), 20.

### 2026

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- RSSSF: 239 placares iguais, 0 diferentes.
- Wikipédia: 236 placares iguais, 4 diferentes.
- Diferenças: 2026-02-27 Pakhtakor 2-0 Qizilqum (Wikipédia 2-1); 2026-03-01 OKMK 0-1 Bunyodkor (Wikipédia 3-2); 2026-03-10 Pakhtakor 0-2 Navbahor Namangan (Wikipédia 1-2); 2026-04-17 OKMK 3-2 Bukhara (Wikipédia 0-1).
- Artilheiro: Ljupčo Doriev (Sogdiana Jizzakh), 16; Temurxo'ja Abduxoliqov (Lokomotiv Tashkent), 16.

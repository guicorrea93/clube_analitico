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
resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`); fontes novas da 1ª revisão (16/12/2026),
usadas nas correções de 24/12: Wikipédia em russo (artigos das temporadas, com a matriz de resultados, a lista de jogos,
a tabela e os artilheiros, em `data/coleta/uzb-1/wikipedia/ru/`) e o calendário do transfermarkt (2007 a 2026,
`data/coleta/uzb-1/transfermarkt/`, extraído das páginas de `data/cache/tm-uzb-1/`). Fontes novas das pendências de
fonte de 25/12/2026: o site da liga (PFL, `pfl.uz`, API `api.pfl.uz/v1/web`: 2016 e 2018 a 2026, com estádio, público,
hora de início, gols e cartões; `coleta/uzb-1/baixar_pfl.py`, resumo em `data/coleta/uzb-1/pfl/`, respostas em
`data/cache/pfl-uzb-1/`); as rodadas do transfermarkt com os autores dos gols (2007 a 2026;
`coleta/uzb-1/baixar_tm_gols.py`, `transfermarkt/gols_<ano - 1>.json`, páginas em `data/cache/tm-uzb-1/`); a lista de
artilheiros da RSSSF (`rsssf/oeztops.html`) e as páginas de temporada do Bunyodkor e do Pakhtakor na Wikipédia en
(`wikipedia/clubes/*_season.txt`: a data do Lokomotiv x Bunyodkor de 2017 e a conferência da hora do site,
`coleta/uzb-1/conferir_hora.py`).

**Clubes:** 42, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no
`coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand =
Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. =
Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011)
e o Kokand 1912 (revivido em 2012) são dois clubes (refundação; a nota vai na classificação dos dois). Decididos pelo
Guilherme (D-135, 16/12): Kokand e Kokand 1912 separados; o Chirchiq FK (1992-1995) separado do Kimyogar Chirchiq
(2000-2001); o Guliston de 2000 no Guliston (com a nota da RSSSF); Kimyogar Olmaliq separado do OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0); o jogo dado sem placar com vencedor é W.O.
(`wo_m`/`wo_v`, sem gols; código comum a, D-229; RC5-658): o "+:-" de 2001 e os 7 jogos do Obod depois da desistência
em 2017 ("awarded 0-0 loss"); jogo abandonado
sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de
2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; data do ogol x data da RSSSF:
vale a que o transfermarkt confirma, e sem ele a da RSSSF quando a do ogol é a do dia seguinte ou põe um clube em dois
jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Em 1996, 1997, 1999, 2000
e 2001 os jogos que a RSSSF não tem vêm da matriz de resultados da Wikipédia ru, sem data (D-136). Rodada com
cabeçalho de vários dias na RSSSF (1997 e 1998, inclusive o "[Sep 30, Oct 1]" da rodada 27 de 1997, achado em 25/12): o
jogo fica sem data, com "data entre ..." na observação (D-228, 25/12/2026). Autores dos gols: os da RSSSF; nos jogos sem
eles, os do site da liga (2016 e 2018 a 2026) e depois os do transfermarkt (2007 a 2026), só com o mesmo placar e quando
os gols somam o placar lado a lado (no transfermarkt, passo a passo). Estádio, público e cartões: o site da liga, nos jogos
de mesmo placar (o público da RSSSF fica onde já havia). Correções com
prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 2018, a dos
dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3 de 1995 em diante). Rebaixado:
"Relegated" na tabela da RSSSF; "Relegation Playoff" só quando o clube não está na edição seguinte; quem caiu em campo e
ficou pela desistência, exclusão ou licença negada de outro fica com a marca e a nota (D-319); licença negada, desistências e exclusões com a nota da RSSSF. Artilheiro: a lista da RSSSF
conferida com a Wikipédia ru (D-75) em 1995, 2000, 2004, 2005 e 2024, e em 2003 a lista de artilheiros da RSSSF
(`oeztops`), a ru e a en (Idiatullin e Mirxoldirshoyev, 26; a página da temporada dá 25 e 21); em 2017 as Wikipédias ru e
en (Bikmaev, 27; a soma do transfermarkt dá 26; RC5-316); nas outras, a soma dos gols com autor quando ao menos 95% dos
gols têm autor, com a 2ª fonte (a `oeztops` da RSSSF e as Wikipédias ru/en) em todas: 1992, 1993, 2006 a 2010, 2013,
2014, 2015, 2019 a 2023, 2025 e 2026 (explicacoes.SEGUNDA_FONTE; D-324: nenhum artilheiro de uma fonte só; em 1993 a
soma, que cobre 711 de 714 gols, dá 24 como a ru, e a oeztops 26: fica 24, D-253; uma grafia só por jogador: Dragan
Ćeran, Igor Sergeyev; RC5-318).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 1992, 1994 e 1995 com os jogos dados sem gols, como
a RSSSF conta; em 2018, a da primeira fase); a tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da
RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 0 (). **Jogos sem data:** os 90 da matriz da Wikipédia ru (1996 3, 1997 64, 1999 1,
2000 10, 2001 12: os 11 que a RSSSF não tinha e o que ocupa o lugar da linha repetida da rodada 2), os 224 das
rodadas de vários dias da RSSSF (D-228) e alguns da RSSSF ("[?]" em 1995, o jogo dado Nurafshon 0-3 Neftchi e o
Academia 2-1 Pakhtakor de 2001, adiado, que a página põe no dia de outro jogo do Academia: RC5-319).

**Hora:** 1415 jogos, de 2018 a 2026, pela hora de início do site da liga (pfl.uz, em UTC, passada para a de Tashkent,
UTC+5), só onde o calendário do transfermarkt dá a mesma hora (D-251, 26/12/2026; `coleta/uzb-1/extrair_tm_hora.py`,
`data/coleta/uzb-1/transfermarkt/hora_<ano - 1>.json`; a conferência da revisão é `revisao/RC6/AS7/hora_pfl_tm.py`). Nos
outros jogos com hora no site, sem hora, com a nota "hora: o site da liga e o transfermarkt discordam" (ou "o
transfermarkt não tem a hora do jogo", nos da segunda fase de 2018, que a página dele não tem); com a hora do site fora
de 12:00-23:00 (a de lançamento do resultado, 2020), sempre sem hora. A do ogol não é a hora local (UZB1-020) e saiu por
decisão do Guilherme de 24/12/2026.

**Resumo:** 7902 jogos, 16264 gols com autor (RSSSF 10030, transfermarkt 4746, site da liga (pfl.uz) 1488); 6095 cartões (site da liga); estádio em 1531 jogos.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1992 | 17 | 272 | 788 | 758 | RSSSF | Pakhtakor e Neftchi Fergana | — |
| 1993 | 16 | 240 | 714 | 711 | RSSSF | Neftchi Fergana | Pakhtakor |
| 1994 | 16 | 240 | 715 | 0 | RSSSF | Neftchi Fergana | Bukhara |
| 1995 | 16 | 240 | 703 | 0 | RSSSF | Neftchi Fergana | MHSK |
| 1996 | 16 | 240 | 778 | 677 | RSSSF e Wikipédia ru | Navbahor Namangan | Neftchi Fergana |
| 1997 | 18 | 306 | 1095 | 0 | RSSSF e Wikipédia ru | MHSK | Neftchi Fergana |
| 1998 | 16 | 240 | 826 | 0 | RSSSF | Pakhtakor | Neftchi Fergana |
| 1999 | 16 | 240 | 791 | 487 | RSSSF e Wikipédia ru | Dustlik | Neftchi Fergana |
| 2000 | 20 | 380 | 1281 | 1021 | RSSSF e Wikipédia ru | Dustlik | Neftchi Fergana |
| 2001 | 18 | 306 | 1041 | 0 | RSSSF e Wikipédia ru | Neftchi Fergana | Pakhtakor |
| 2002 | 16 | 240 | 742 | 456 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2003 | 16 | 240 | 779 | 90 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2004 | 14 | 182 | 582 | 571 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2005 | 14 | 182 | 543 | 519 | RSSSF | Pakhtakor | Mash'al Mubarek |
| 2006 | 16 | 240 | 727 | 719 | RSSSF | Pakhtakor | Neftchi Fergana |
| 2007 | 16 | 240 | 682 | 682 | RSSSF | Pakhtakor | Bunyodkor |
| 2008 | 16 | 240 | 571 | 571 | RSSSF | Bunyodkor | Pakhtakor |
| 2009 | 16 | 240 | 672 | 672 | ogol | Bunyodkor | Pakhtakor |
| 2010 | 14 | 182 | 424 | 424 | ogol | Bunyodkor | Pakhtakor |
| 2011 | 14 | 182 | 452 | 445 | ogol | Bunyodkor | Nasaf |
| 2012 | 14 | 182 | 460 | 455 | ogol | Pakhtakor | Bunyodkor |
| 2013 | 14 | 182 | 544 | 544 | ogol | Bunyodkor | Lokomotiv Tashkent |
| 2014 | 14 | 182 | 493 | 479 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2015 | 16 | 240 | 665 | 660 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2016 | 16 | 240 | 644 | 573 | ogol | Lokomotiv Tashkent | Bunyodkor |
| 2017 | 16 | 240 | 599 | 599 | ogol | Lokomotiv Tashkent | Nasaf |
| 2018 | 12 | 192 | 449 | 299 | ogol | Lokomotiv Tashkent | Pakhtakor |
| 2019 | 14 | 182 | 457 | 457 | ogol | Pakhtakor | Lokomotiv Tashkent |
| 2020 | 14 | 182 | 450 | 450 | ogol | Pakhtakor | Nasaf |
| 2021 | 14 | 182 | 419 | 419 | ogol | Pakhtakor | Sogdiana Jizzakh |
| 2022 | 14 | 182 | 428 | 428 | ogol | Pakhtakor | Navbahor Namangan |
| 2023 | 14 | 182 | 408 | 408 | ogol | Pakhtakor | Nasaf |
| 2024 | 14 | 182 | 457 | 457 | ogol | Nasaf | OKMK |
| 2025 | 16 | 240 | 605 | 605 | ogol | Neftchi Fergana | Pakhtakor |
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
- Pakhtakor x Neftchi Fergana (1994-10-29): divergência: a matriz e a tabela da Wikipédia ru dão 1:1 (Neftchi 21-9-0); fica o 2-0 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte.

### 1995

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) fica sem data (RSSSF_JOGO); os jogos com "[?]" na página ficam sem data.
- Bukhara x Neftchi Fergana (1995-10-28): corrigido: a RSSSF põe o Nurafshon 0-3 Neftchi dado (rodada 29) em 28/10, o mesmo dia do Neftchi 3-1 Politotdel (rodada 24, jogado depois): o Neftchi teria dois jogos no dia; o dia do jogo dado não é conhecido (a Wikipédia ru não tem as datas de 1995).
- Diferenças: tabela, Bukhara: RSSSF {'jogos': 30, 'vitorias': 13, 'empates': 1, 'derrotas': 16, 'gols_pro': 39, 'gols_contra': 26}, jogos {'jogos': 30, 'vitorias': 13, 'empates': 1, 'derrotas': 16, 'gols_pro': 39, 'gols_contra': 23}.
- Artilheiro: Oleg Shatskix (Navbahor Namangan), 26.

### 1996

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF e Wikipédia ru.
- 3 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles a tabela dos jogos fecha com a da RSSSF nos 16 clubes.

### 1997

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF e Wikipédia ru.
- a RSSSF não tem as rodadas 1 a 7 (a página começa na rodada 8) e o ogol não tem os jogos: os 64 jogos que faltam vêm da matriz de resultados da Wikipédia ru, sem data (D-136).
- Atlaschi: d = 26 na classificação (a RSSSF dá 6-2-25 em 34 jogos (soma 33); a tabela e a matriz de resultados da Wikipédia ru dão 26 derrotas (pontos e gols iguais)).
- Khorazm: d = 18 na classificação (a RSSSF dá 13-3-19 em 34 jogos (soma 35); 34 jogos e 42 pontos só fecham com 13-3-18, que é o que dá a matriz de resultados da Wikipédia ru (a tabela da ru repete o 19)).
- 64 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): as rodadas 1 a 7, que a página da RSSSF não tem; com eles a tabela dos jogos fecha com a da RSSSF nos 18 clubes (com as derrotas do Khorazm e do Atlaschi corrigidas, TABELA_CORRIGE).
- Diferenças: tabela RSSSF x Wikipédia, Khorazm: 34 13-3-19 58-77 x 35 13-3-19 58-77; tabela RSSSF x Wikipédia, Atlaschi: 34 6-2-25 37-112 x 33 6-2-25 37-112.

### 1998

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.

### 1999

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF e Wikipédia ru.
- nenhum rebaixado (RSSSF oez99: "No teams were relegated"); a liga passou a 20 clubes em 2000.
- 1 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com ele a tabela dos jogos fecha com a da RSSSF nos 16 clubes.
- grafias do mesmo jogador juntadas (RC5-611, D-313): Chichelnitsky -> Chichel'nitsky (1), G. Sharipov -> G.Sharipov (1), Shulga -> Shul'ga (1).

### 2000

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF e Wikipédia ru.
- página da RSSSF corrigida: "Sogdiana 3-2 Bukhoro [Alikulov" vira "Sogdiana 3-2 Zarafshon [Alikulov" (rodada 26: a RSSSF dá "Sogdiana 3-2 Bukhoro", o 3º Sogdiana x Bukhoro (os outros são 0-1 na rodada 16 e Bukhoro 3-2 Sogdiana na 23); o Kasymov, que marca no jogo, é do Zarafshon (rodadas 20, 24 e 30 da página) e a matriz de resultados da Wikipédia ru tem Sogdiana 3:2 Zarafshon).
- 10 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles a tabela dos jogos fecha com a da RSSSF em pontos, vitórias, empates e derrotas nos 20 clubes; ficam 5 diferenças de 1 gol (Bukhara, Pakhtakor, Andijon, Khorazm e Kokand) entre a tabela da RSSSF e os jogos da própria RSSSF, que a matriz da Wikipédia ru também tem.
- grafias do mesmo jogador juntadas (RC5-611, D-313): Kel'dyyev -> Keldyyev (1).
- Diferenças: tabela, Bukhara: RSSSF {'jogos': 38, 'vitorias': 20, 'empates': 5, 'derrotas': 13, 'gols_pro': 73, 'gols_contra': 60}, jogos {'jogos': 38, 'vitorias': 20, 'empates': 5, 'derrotas': 13, 'gols_pro': 74, 'gols_contra': 60}; tabela, Pakhtakor: RSSSF {'jogos': 38, 'vitorias': 17, 'empates': 9, 'derrotas': 12, 'gols_pro': 67, 'gols_contra': 51}, jogos {'jogos': 38, 'vitorias': 17, 'empates': 9, 'derrotas': 12, 'gols_pro': 68, 'gols_contra': 52}; tabela, Andijon: RSSSF {'jogos': 38, 'vitorias': 15, 'empates': 10, 'derrotas': 13, 'gols_pro': 82, 'gols_contra': 62}, jogos {'jogos': 38, 'vitorias': 15, 'empates': 10, 'derrotas': 13, 'gols_pro': 82, 'gols_contra': 63}; tabela, Khorazm: RSSSF {'jogos': 38, 'vitorias': 8, 'empates': 6, 'derrotas': 24, 'gols_pro': 38, 'gols_contra': 67}, jogos {'jogos': 38, 'vitorias': 8, 'empates': 6, 'derrotas': 24, 'gols_pro': 37, 'gols_contra': 67}; tabela, Kokand: RSSSF {'jogos': 38, 'vitorias': 8, 'empates': 5, 'derrotas': 25, 'gols_pro': 53, 'gols_contra': 104}, jogos {'jogos': 38, 'vitorias': 8, 'empates': 5, 'derrotas': 25, 'gols_pro': 54, 'gols_contra': 104}.
- Artilheiro: Ja'far Irismetov (Dustlik), 45.

### 2001

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF e Wikipédia ru.
- "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0; a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols; o Academia tem dois jogos na rodada 33 [Nov 7] (Academia 2-1 Pakhtakor e Bukhoro 0-2 Academia): o Bukhoro x Academia fica em 07/11 (a Wikipédia ru dá o mesmo dia) e o Academia x Pakhtakor, adiado da rodada 26, sem data (RSSSF_JOGO).
- página da RSSSF corrigida: "Zarafshon 0.2 Pakhtakor" vira "Zarafshon 0-2 Pakhtakor" (a RSSSF (oez01, rodada 17) escreve o placar com ponto ("0.2"); com 0-2 a tabela da RSSSF fecha para os dois clubes).
- página da RSSSF corrigida: "Semurg 0-2 Nawbahor / Traktor ???" vira "Traktor ???" (a RSSSF repete na rodada 2 o "Semurg 0-2 Nawbahor" da rodada 1 (a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt): um Angren 0:2 Navbahor só; o outro jogo do par é Navbahor 6:1 Angren, na rodada 36): a linha repetida sai).
- página da RSSSF corrigida: "Pakhtakor 3-1 Nawbahor" vira "Traktor 3-1 Nawbahor" (rodada 10: a RSSSF dá "Pakhtakor 3-1 Nawbahor", mas o Pakhtakor tem o "Turon ppd Pakhtakor" na mesma rodada e o Pakhtakor 2-1 Nawbahor na 34, e o Traktor não joga na rodada 10; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Traktor 3:1 Navbahor).
- página da RSSSF corrigida: "Dustlik 3-4 Neftchi" vira "Dustlik 3-4 Nasaf" (rodada 34: a RSSSF dá "Dustlik 3-4 Neftchi", mas o Neftchi joga o "Academia 1-0 Neftchi" na mesma rodada e o Dustlik 2-1 Neftchi é da 19; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Dustlik 3:4 Nasaf).
- página da RSSSF corrigida: "Zarafshon 3-2 Kimyogar" vira "Zarafshon 2-3 Kimyogar" (rodada 26: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 2:3 Kimyogar, e a tabela da RSSSF fecha com 2-3 para os dois).
- página da RSSSF corrigida: "Dustlik 3-2 Turon" vira "Turon 4-3 Dustlik" (rodada 26: a RSSSF dá "Dustlik 3-2 Turon", o 2º Dustlik x Turon em casa (o 1º é o 4-1 da rodada 12); a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Orol 4:3 Dustlik, e com ele a tabela da RSSSF fecha para os dois).
- página da RSSSF corrigida: "Zarafshon 0-3 Nasaf" vira "Zarafshon 1-3 Nasaf" (rodada 6: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 1:3 Nasaf (o Nasaf 3:0 Zarafshon é o do returno); com 1-3 a tabela da RSSSF fecha para o Zarafshon).
- Akademiya Tashkent x Pakhtakor (2001-11-07): corrigido: jogo adiado da rodada 26 [Sep 11] (RSSSF oez01: "Pakhtakor ppd Academia"), que a página põe na rodada 33 [Nov 7], com o Bukhoro 0-2 Academia no mesmo dia; a lista de jogos da Wikipédia ru 2001 dá o Bukhara 0:2 Akademiya em 07/11 e não tem este jogo: fica sem data (a página põe os dois em 07/11).
- 12 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles e os jogos trocados corrigidos (CONSERTA_TEXTO) a tabela dos jogos fecha com a da RSSSF em 17 dos 18 clubes; o Nasaf fica com 80-45 (a RSSSF dá 82-47; a matriz da Wikipédia ru também dá 80-45).
- Diferenças: tabela, Nasaf: RSSSF {'jogos': 34, 'vitorias': 22, 'empates': 5, 'derrotas': 7, 'gols_pro': 82, 'gols_contra': 47}, jogos {'jogos': 34, 'vitorias': 22, 'empates': 5, 'derrotas': 7, 'gols_pro': 80, 'gols_contra': 45}.

### 2002

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- página da RSSSF corrigida: "Pakhtakor 6-0 Zarafshon" vira "Zarafshon 0-6 Pakhtakor" (rodada 9 (jogada depois): a RSSSF dá "Pakhtakor 6-0 Zarafshon" e "Pakhtakor 4-2 Zarafshon" na 22; a matriz de resultados da Wikipédia ru tem Zarafshon 0:6 Pakhtakor).
- página da RSSSF corrigida: "Qyzylqum 1-2 Qoqon" vira "Qoqon 2-1 Qyzylqum" (rodada 30: a RSSSF dá "Qyzylqum 1-2 Qoqon" e "Qyzylqum 3-0 Temiryulchi" na rodada 1; a matriz de resultados da Wikipédia ru tem Kokand 2:1 Qizilqum).
- Mash'al Mubarek x Zarafshon Navoiy (2002-04-06): divergência: a matriz e a tabela da Wikipédia ru dão 1:0; fica o 0-1 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte.
- Nasaf x Traktor Tashkent (2002-04-27): divergência: a matriz e a tabela da Wikipédia ru dão 3:0; fica o 2-0 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte.
- grafias do mesmo jogador juntadas (RC5-611, D-313): G.Ochkuliyev -> Gochkuliyev (1).

### 2003

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- Artilheiro: Marsel Idiatullin (Qizilqum), 26; Shuhrat Mirxoldirshoyev (Navbahor Namangan), 26.

### 2004

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- Bukhara: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por não pagar a taxa de participação (RSSSF oez04: "3 points deducted for non-payment of participation fees"; Wikipédia ru 2004)).
- Surkhon Termez: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por não pagar a taxa de participação (RSSSF oez04: "3 points deducted for non-payment of participation fees"; Wikipédia ru 2004)).
- Artilheiro: Shuhrat Mirxoldirshoyev (Navbahor Namangan), 31.

### 2005

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (a matriz de resultados da Wikipédia ru tem os mesmos jogos; fica a lista de jogos).
- página da RSSSF corrigida: "Mash'al 2-0 Metallurg" vira "Metallurg 0-2 Mash'al" (rodada 20: a RSSSF dá "Mash'al 2-0 Metallurg" e "Mash'al 3-1 Metallurg" na rodada 7; a matriz de resultados da Wikipédia ru tem Metallurg 0:2 Mash'al (os dois gols são do Mirjalol Qosimov, do Mash'al)).
- Diferenças: tabela, Traktor Tashkent: RSSSF {'jogos': 26, 'vitorias': 13, 'empates': 2, 'derrotas': 11, 'gols_pro': 48, 'gols_contra': 43}, jogos {'jogos': 26, 'vitorias': 13, 'empates': 2, 'derrotas': 11, 'gols_pro': 48, 'gols_contra': 44}; tabela, Navbahor Namangan: RSSSF {'jogos': 26, 'vitorias': 12, 'empates': 3, 'derrotas': 11, 'gols_pro': 31, 'gols_contra': 31}, jogos {'jogos': 26, 'vitorias': 12, 'empates': 3, 'derrotas': 11, 'gols_pro': 31, 'gols_contra': 30}; tabela, To'palang Sariosiyo: RSSSF {'jogos': 26, 'vitorias': 11, 'empates': 2, 'derrotas': 13, 'gols_pro': 33, 'gols_contra': 45}, jogos {'jogos': 26, 'vitorias': 11, 'empates': 2, 'derrotas': 13, 'gols_pro': 34, 'gols_contra': 45}; tabela, Lokomotiv Tashkent: RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 3, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 46}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 3, 'derrotas': 14, 'gols_pro': 39, 'gols_contra': 47}.
- Artilheiro: Anvar Soliyev (Pakhtakor), 29.

### 2006

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- grafias do mesmo jogador juntadas (RC5-611, D-313): Arif Mirzoýew -> Arif Mirzoyew (1), Witaliy Alekperow -> Witaliý Alekperow (6).
- Artilheiro: Pavel Solomin (Traktor Tashkent), 21.

### 2007

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- transfermarkt: 238 placares iguais, 0 diferentes.
- Artilheiro: Ilhom Mo'minjonov (Bunyodkor), 21.

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 2 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols.
- autores dos gols de 1 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- transfermarkt: 240 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Dinamo Samarqand: 30 12-6-12 40-39 x 30 12-6-12 40-30.
- Artilheiro: Server Jeparov (Bunyodkor), 19.

### 2009

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Bunyodkor x Metallurg Bekabad: placar da RSSSF (o ogol dá 3-1).
- Shurtan Guzar x Lokomotiv Tashkent: placar da RSSSF (o ogol dá 2-2).
- Neftchi Fergana x Navbahor Namangan: placar da RSSSF (o ogol dá 1-0).
- Shurtan Guzar x Mash'al Mubarek: placar da RSSSF (o ogol dá 1-1).
- 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- 113 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols.
- autores dos gols de 59 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- RSSSF: 239 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Rivaldo (Bunyodkor), 20.

### 2010

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 12 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- autores dos gols de 162 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 180 placares iguais, 2 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Diferenças: 2010-08-26 Lokomotiv Tashkent 0-2 Mash'al Mubarek (Wikipédia 1-0); 2010-08-26 Metallurg Bekabad 3-1 Pakhtakor (Wikipédia 1-1).
- Artilheiro: Nosir Otakuziev (OKMK), 13; Alisher Kholikov (Neftchi Fergana), 13.

### 2011

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Metallurg Bekabad x Bunyodkor (2011-03-20): corrigido: o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1.
- Qizilqum x Bunyodkor (2011-05-15): corrigido: o ogol e a matriz da Wikipédia en dão 1-3; o transfermarkt (15/05/2011) e a matriz da Wikipédia ru dão 1-4, e com 1-4 a tabela da RSSSF (Bunyodkor 51-14, Qizilqum 23-40) fecha com os jogos.
- Bunyodkor x Metallurg Bekabad (2011-10-22): corrigido: o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1; a data fica a do ogol (22/10: o transfermarkt dá 23/10, sem outra fonte).
- Neftchi Fergana x Dinamo Samarqand: placar da Wikipédia (o ogol dá 0-0).
- Andijon x Neftchi Fergana: placar da Wikipédia (o ogol dá 2-1).
- autores dos gols de 160 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- sem artilheiro: a soma dos gols com autor (445 de 452) dá Milos Trifunovic com 16; a lista de campeões da Wikipédia en dá 17 e a ru não tem a lista.
- Wikipédia: 181 placares iguais, 1 diferentes.
- transfermarkt: 180 placares iguais, 1 diferentes.
- Diferenças: 2011-05-15 Qizilqum 1-4 Bunyodkor (Wikipédia 1-3); 2011-05-28 Qizilqum 2-1 Dinamo Samarqand (transfermarkt 2-0).

### 2012

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Bukhara x Andijon (2012-11-17): corrigido: o ogol e as matrizes da Wikipédia en e ru dão 1-0; o transfermarkt (17/11/2012) e a lista de jogos da Wikipédia ru dão 2-0, e com 2-0 a tabela da RSSSF (Buxoro 25-31, Andijon 29-53) fecha com os jogos.
- autores dos gols de 168 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- sem artilheiro: a soma dos gols com autor (455 de 460) dá Anvar Berdiev com 18; a lista de campeões da Wikipédia en dá 19 e a ru não tem a lista.
- Wikipédia: 180 placares iguais, 2 diferentes.
- transfermarkt: 181 placares iguais, 0 diferentes.
- Diferenças: 2012-11-17 Bukhara 2-0 Andijon (Wikipédia 1-0); 2012-11-21 Andijon 4-3 Metallurg Bekabad (Wikipédia 3-3); tabela RSSSF x Wikipédia, Bukhara: 26 10-5-11 25-31 x 26 10-5-11 24-31; tabela RSSSF x Wikipédia, Metallurg Bekabad: 26 8-4-14 32-47 x 26 8-5-13 32-46; tabela RSSSF x Wikipédia, Andijon: 26 5-3-18 29-53 x 26 4-4-18 28-52.

### 2013

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Metallurg Bekabad x Qizilqum: placar da RSSSF (o ogol dá 2-0).
- Sogdiana Jizzakh x Dinamo Samarqand: placar da RSSSF (o ogol dá 4-2).
- autores dos gols de 173 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (5).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Diferenças: 2013-08-04 Metallurg Bekabad 2-1 Navbahor Namangan (Wikipédia 2-0); tabela RSSSF x Wikipédia, Metallurg Bekabad: 26 10-3-13 36-45 x 26 10-3-13 36-44; tabela RSSSF x Wikipédia, Navbahor Namangan: 26 7-6-13 30-48 x 26 7-6-13 29-48.
- Artilheiro: Oleksandr Pyshchur (Bunyodkor), 19.

### 2014

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- nenhum rebaixado: a liga passou a 16 clubes em 2015 (RSSSF oez2014: "no clubs relegated as league was extended to 16 clubs for 2015").
- autores dos gols de 165 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (10).
- RSSSF: 182 placares iguais, 0 diferentes.
- transfermarkt: 180 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Lokomotiv Tashkent: 26 20-4-2 58-22 x 26 20-4-2 58-21; tabela RSSSF x Wikipédia, Navbahor Namangan: 26 9-3-14 38-41 x 26 9-3-14 38-40; tabela RSSSF x Wikipédia, Bukhara: 26 6-7-13 23-43 x 26 6-7-13 22-42.
- Artilheiro: Artur Gevorkyan (Nasaf), 18.

### 2015

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- autores dos gols de 226 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (24).
- RSSSF: 240 placares iguais, 0 diferentes.
- transfermarkt: 239 placares iguais, 1 diferentes.
- Diferenças: 2015-09-12 Kokand 1912 2-1 Mash'al Mubarek (transfermarkt 2-2).
- Artilheiro: Igor Sergeyev (Pakhtakor), 24.

### 2016

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- autores dos gols de 200 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (11), Igor Sergeev -> Igor Sergeyev (11).
- Shurtan Guzar: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados, motivo não informado (RSSSF oez2016: "Sho'rtan 3 points deducted"; a Wikipédia ru também só diz "снято 3 очка")).
- RSSSF: 240 placares iguais, 0 diferentes.
- transfermarkt: 223 placares iguais, 14 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Bunyodkor: 30 18-9-3 46-13 x 30 19-6-5 60-24; tabela RSSSF x Wikipédia, Nasaf: 30 19-6-5 60-24 x 30 18-9-3 46-13; tabela RSSSF x Wikipédia, OKMK: 30 8-2-20 40-57 x 30 8-2-20 40-54; 2016-04-16 Navbahor Namangan 3-1 Shurtan Guzar (transfermarkt 0-0); 2016-05-28 Qizilqum 1-1 Metallurg Bekabad (transfermarkt 0-0); 2016-05-29 Bukhara 3-2 Navbahor Namangan (transfermarkt 0-0); 2016-06-11 Navbahor Namangan 2-2 Nasaf (transfermarkt 0-0); 2016-06-21 Neftchi Fergana 2-2 Nasaf (transfermarkt 0-0); 2016-06-30 Shurtan Guzar 1-1 Bukhara (transfermarkt 0-0); 2016-08-08 Bukhara 1-0 Obod (transfermarkt 0-0); 2016-08-13 Shurtan Guzar 1-0 Metallurg Bekabad (transfermarkt 0-0); 2016-08-13 Pakhtakor 1-1 Bukhara (transfermarkt 0-0); 2016-08-19 Bukhara 3-1 Kokand 1912 (transfermarkt 0-1); 2016-10-18 OKMK 0-2 Bunyodkor (transfermarkt 0-0); 2016-10-22 Kokand 1912 2-1 Neftchi Fergana (transfermarkt 0-0); 2016-10-22 Bukhara 2-1 Lokomotiv Tashkent (transfermarkt 0-0); 2016-11-17 Mash'al Mubarek 2-0 Bukhara (transfermarkt 0-0).

### 2017

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Metallurg Bekabad x Lokomotiv Tashkent (2017-06-30): corrigido: o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma.
- Shurtan Guzar x Nasaf (2017-11-09): corrigido: o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma.
- Lokomotiv Tashkent x Bunyodkor (2017-12-04): corrigido: o ogol põe na rodada 30 o Lokomotiv 1-0 Bunyodkor de 04/12/2017, que é a final da copa (Wikipédia en, "2017 FC Bunyodkor season": final em 04/12, 1-0); o jogo da liga é o Lokomotiv 3-2 Bunyodkor de 25/11/2017 (RSSSF, rodada 30 [Nov 25], e a mesma página da Wikipédia en: 25/11, 14:00, Lokomotiv Stadium, 2.063 pagantes); o transfermarkt dá 26/11.
- 7 jogo(s) sem placar no ogol entraram pela RSSSF.
- Lokomotiv Tashkent x Qizilqum: placar da RSSSF (o ogol dá 5-0).
- Dinamo Samarqand x Mash'al Mubarek: placar da RSSSF (o ogol dá 0-1).
- 4 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- autores dos gols de 219 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (19), Igor Sergeev -> Igor Sergeyev (13).
- RSSSF: 233 placares iguais, 0 diferentes.
- transfermarkt: 233 placares iguais, 0 diferentes.
- Artilheiro: Marat Bikmaev (Lokomotiv Tashkent), 27.

### 2018

- Formato: primeira fase em pontos corridos (12 clubes) e segunda fase em dois grupos de 6 (título e rebaixamento).
- Jogos: ogol.
- primeira fase em turno e returno (12 clubes, 22 rodadas) e segunda fase em dois grupos de 6 (título e rebaixamento), em turno e returno, com os jogos da primeira fase entre os 6 contando na tabela do grupo; a classificação é a das tabelas finais dos grupos (RSSSF).
- OKMK x Nasaf: placar da RSSSF (o ogol dá 2-1).
- 24 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- 15 gol(s) com o nome do jogador na grafia da fonte principal da temporada (transfermarkt), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 16 jogos com o mesmo placar (0 com outro); mesmo dia em 16 (em 0 o site dá outro dia), estádio em 16, público em 5, 61 cartões e os autores de 13 jogos.
- hora de início pelo site da liga (pfl.uz) em 119 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 9 em que os dois discordam, em 6 sem a hora do transfermarkt para conferir e em 1 com a hora do site fora de 12:00-23:00 (hora de lançamento do resultado).
- autores dos gols de 106 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (3), Igor Sergeev -> Igor Sergeyev (1).
- RSSSF: 132 placares iguais, 0 diferentes.
- site da liga: 16 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.

### 2019

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Bunyodkor x Bukhara (2019-04-26): corrigido: o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma.
- Kokand 1912 x Lokomotiv Tashkent (2019-05-02): corrigido: o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma.
- Kokand 1912 x Nasaf (2019-05-18): corrigido: o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf.
- Nasaf x Kokand 1912 (2019-08-27): corrigido: o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf.
- Pakhtakor x Andijon: placar da RSSSF (o ogol dá 5-0).
- Bunyodkor x Bukhara: placar da RSSSF (o ogol dá 2-1).
- Andijon x Qizilqum: placar da RSSSF (o ogol dá 0-0).
- 7 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 179 (em 3 o site dá outro dia), estádio em 182, público em 182, 711 cartões e os autores de 166 jogos.
- hora de início pelo site da liga (pfl.uz) em 152 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 27 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (23), Igor Sergeev -> Igor Sergeyev (17).
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (4).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- site da liga: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Diferenças: 2019-05-10 Sogdiana Jizzakh 2-1 Andijon (Wikipédia 2-2).
- Artilheiro: Dragan Ćeran (Pakhtakor), 23.

### 2020

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 115 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- 46 gol(s) com o nome do jogador na grafia da fonte principal da temporada (site da liga (pfl.uz)), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 143 jogos com o mesmo placar (8 com outro); mesmo dia em 142 (em 1 o site dá outro dia), estádio em 143, público em 55, 572 cartões (3 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 130 jogos.
- hora de início pelo site da liga (pfl.uz) em 128 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 11 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir e em 38 com a hora do site fora de 12:00-23:00 (hora de lançamento do resultado).
- autores dos gols de 36 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (20), Igor Sergeev -> Igor Sergeyev (16).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 181 placares iguais, 1 diferentes.
- site da liga: 143 placares iguais, 8 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Diferenças: 2020-03-14 Mash'al Mubarek 1-1 Qizilqum (Wikipédia 1-2); 2020-08-22 Metallurg Bekabad 1-2 Qizilqum (site da liga 1-1); 2020-08-26 Mash'al Mubarek 1-0 Bukhara (site da liga 0-0); 2020-08-29 Metallurg Bekabad 2-1 Mash'al Mubarek (site da liga 2-0); 2020-09-11 Bukhara 2-2 Kokand 1912 (site da liga 2-1); 2020-09-16 Kokand 1912 0-2 Metallurg Bekabad (site da liga 0-1); 2020-09-20 Bukhara 1-3 Lokomotiv Tashkent (site da liga 2-2); 2020-09-22 Bunyodkor 2-3 OKMK (site da liga 2-2); 2020-10-02 Nasaf 4-1 Mash'al Mubarek (site da liga 4-0).
- Artilheiro: Dragan Ćeran (Pakhtakor), 20.

### 2021

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 10 gol(s) com o nome do jogador na grafia da fonte principal da temporada (site da liga (pfl.uz)), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 175 jogos com o mesmo placar (0 com outro); mesmo dia em 174 (em 1 o site dá outro dia), estádio em 173, público em 133, 832 cartões (5 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 156 jogos.
- hora de início pelo site da liga (pfl.uz) em 150 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 24 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- autores dos gols de 7 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo).
- gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (16).
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (7).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abdulaziz Yusupov -> Abdul Aziz Yusupov (1).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- site da liga: 175 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Dragan Ćeran (Pakhtakor), 16.

### 2022

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- site da liga (pfl.uz): 181 jogos com o mesmo placar (0 com outro); mesmo dia em 178 (em 3 o site dá outro dia), estádio em 177, público em 0, 791 cartões (4 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 1 jogos.
- hora de início pelo site da liga (pfl.uz) em 118 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 60 em que os dois discordam, em 1 sem a hora do transfermarkt para conferir.
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (1).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abdurauf Bo'riyev -> Abdurauf Boriyev (1), Aleksandar Ješić -> Aleksandar Jesic (1), G'olib G'aybullayev -> Golib Gaybullayev (1), G'ulom-Haydar G'ulomov -> Gulom Haydar Gulomov (1), Miroslav Markovic -> Miroslav Marković (2), Muhammadali G'iyosov -> Muhammadali G‘iyosov (2), Oliver Sarkic -> Oliver Šarkić (2), Ruben Sanchez -> Rubén Sánchez (1), Ulugbek Abdullayev -> Ulug'bek Abdullayev (1), Xurshid Giyosov -> Xurshid G'iyosov (2).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- site da liga: 181 placares iguais, 0 diferentes.
- transfermarkt: 181 placares iguais, 1 diferentes.
- Diferenças: 2022-06-18 Dinamo Samarqand 1-3 Surkhon Termez (transfermarkt 3-0).
- Artilheiro: Dragan Ćeran (Pakhtakor), 20.

### 2023

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 182 (em 0 o site dá outro dia), estádio em 180, público em 0, 772 cartões (1 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 1 jogos.
- hora de início pelo site da liga (pfl.uz) em 119 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 63 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (5).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (2), Fayzullobek Jumanqo‘ziyev -> Fayzullobek Jumanqo'ziyev (1), Filip Ivanović -> Filip Ivanovic (1), G'olib G'aybullayev -> Golib Gaybullayev (1), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Milan Marcic -> Milan Marčić (1), Muhammadali G'iyosov -> Muhammadali G‘iyosov (4), Rubén Sánchez -> Ruben Sanchez (4), Shahzodbek G'ofurbekov -> Shahzodbek Gofurbekov (1), Tarik Isić -> Tarik Isic (2), Ulug'bek Hoshimov -> Ulugbek Hoshimov (3), Xurshid Giyosov -> Xurshid G'iyosov (4).
- RSSSF: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- site da liga: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Dragan Ćeran (Pakhtakor), 13.

### 2024

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- 53 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 182 (em 0 o site dá outro dia), estádio em 182, público em 91, 714 cartões e os autores de 85 jogos.
- hora de início pelo site da liga (pfl.uz) em 169 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 13 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (3).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (2), Abduvohid Ne'matov -> Abduvohid Nematov (2), Damjan Krajišnik -> Damjan Krajisnik (2), Fayzullobek Jumanqo'ziyev -> Fayzullobek Jumanqo‘ziyev (1), Filip Ivanović -> Filip Ivanovic (2), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Ivan Bulatović -> Ivan Bulatovic (1), Marko Milickovic -> Marko Milićković (2), Miljan Skrbic -> Miljan Škrbić (1), Muhammad-Ali Abdurahmonov -> Muhammadali Abdurahmonov (5), Shahzodjon Nematjonov -> Shahzodjon Ne'matjonov (2), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulug'bek Hoshimov -> Ulugbek Hoshimov (1), Vladimir Jovović -> Vladimir Jovovic (1), Xurshid Giyosov -> Xurshid G'iyosov (1), Zoran Petrović -> Zoran Petrovic (1).
- RSSSF: 181 placares iguais, 0 diferentes.
- Wikipédia: 157 placares iguais, 0 diferentes.
- site da liga: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Dragan Ćeran (Pakhtakor), 13.

### 2025

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 7 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma).
- 2 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols.
- site da liga (pfl.uz): 240 jogos com o mesmo placar (0 com outro); mesmo dia em 240 (em 0 o site dá outro dia), estádio em 240, público em 0, 804 cartões e os autores de 1 jogos.
- hora de início pelo site da liga (pfl.uz) em 221 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 19 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (3), Igor Sergeev -> Igor Sergeyev (1).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos Gulomov -> Abbos G'ulomov (2), Abdugafur Haydarov -> Abdug'afur Haydarov (2), Abdulvohid G'ulomov -> Abdulvohid Gulomov (2), Abubakr Rizo Turdialiyev -> Abubakr-Rizo Turdialiyev (1), Alen Masovic -> Alen Mašović (1), Boburbek Yo'ldoshev -> Boburbek Yoldoshev (1), Dominik Begic -> Dominik Begić (4), Ganisher Qodirov -> G'anisher Qodirov (1), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Ilhom Abdug'aniyev -> Ilhom Abduganiyev (1), Islom To'xtaxo'jayev -> Islom Toxtaxojayev (2), Luis Kaçorri -> Luis Kacorri (2), Martin Sroler -> Martin Šroler (2), Rubén Sánchez -> Ruben Sanchez (2), Stefan Čolović -> Stefan Colovic (2), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulug'bek Xudayberdiyev -> Ulugbek Xudayberdiyev (1), Vladimir Jovovic -> Vladimir Jovović (1), Xurshid Giyosov -> Xurshid G'iyosov (1), Zoir Juraboyev -> Zoir Jūraboyev (1).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- site da liga: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Diferenças: 2025-10-17 Mash'al Mubarek 0-3 Khorazm (Wikipédia 1-0).
- Artilheiro: Igor Sergeyev (Pakhtakor), 20.

### 2026

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 jogo(s) sem placar no ogol entraram pela RSSSF.
- site da liga (pfl.uz): 239 jogos com o mesmo placar (0 com outro); mesmo dia em 239 (em 0 o site dá outro dia), estádio em 238, público em 0, 838 cartões e os autores de 0 jogos.
- hora de início pelo site da liga (pfl.uz) em 239 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 0 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir.
- cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (1).
- grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (3), Abdugafur Haydarov -> Abdug'afur Haydarov (1), Abduvohid Ne'matov -> Abduvohid Nematov (1), Boburbek Yo'ldoshev -> Boburbek Yoldoshev (1), Dominik Begic -> Dominik Begić (3), Filip Ivanović -> Filip Ivanovic (3), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Muhammadali G'iyosov -> Muhammadali G‘iyosov (1), Nodirxon Ne'matxonov -> Nodirxon Nematxonov (1), Nurmuhammad Abdug'aniyev -> Nurmuhammad Abdug`aniyev (2), Shahzodjon Ne'matjonov -> Shahzodjon Nematjonov (1), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulugbek Hoshimov -> Ulug'bek Hoshimov (2), Vladimir Jovovic -> Vladimir Jovović (4), Xurshid Giyosov -> Xurshid G'iyosov (3).
- RSSSF: 239 placares iguais, 0 diferentes.
- Wikipédia: 236 placares iguais, 4 diferentes.
- site da liga: 239 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Diferenças: 2026-02-27 Pakhtakor 2-0 Qizilqum (Wikipédia 2-1); 2026-03-01 OKMK 0-1 Bunyodkor (Wikipédia 3-2); 2026-03-10 Pakhtakor 0-2 Navbahor Namangan (Wikipédia 1-2); 2026-04-17 OKMK 3-2 Bukhara (Wikipédia 0-1).
- Artilheiro: Ljupčo Doriev (Sogdiana Jizzakh), 16; Temurxo'ja Abduxoliqov (Lokomotiv Tashkent), 16.

# Campeonato Turcomeno (Ýokary Liga, 1ª divisão) — coleta de dados

Gerado por `python coleta/tkm-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tkm-1/pacote/`.

**Edições:** 34. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 34 edições da Ýokary Liga
desde a independência, da lista de campeões da RSSSF, `turkmchamp.html`). Não houve temporada 1997 nem 1999 separada (a
liga passou para outono e primavera em 1997/98 e 1998/99 e voltou ao ano civil em 2000). Em fases: 1993 (primeira fase
e os grupos do título e do rebaixamento) e 1997/98 (fase preliminar e campeonato), pelo `parte2.py`; 1995 e 1996 só com
a tabela da fase final (que soma a primeira). Campeão: a lista da RSSSF; o vice, da tabela. Títulos: Altyn Asyr 8, Köpetdag 6, Nisa 4, Nebitçi 4, HTTU 4, Arkadag 4, FK Aşgabat 2, Şagadam 1, Ahal 1.

**Fora do pacote:** o campeonato da RSS Turcomena (1937/38 a 1991: uma liga regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a copa da federação e a Birinji Liga (2ª divisão).

**Fontes:** RSSSF (`data/coleta/tkm-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1994 a tabela de
confrontos, sem datas; de 1996 a 1998/99 jogos soltos; de 2002 em diante as rodadas, com a data de 2002 e de 2004 em
diante, e os autores de 2002 a 2007 e de 2025 e 2026); ogol (competição "liga-turcomenistao", id 1962, jogos de 2012 em
diante, menos 2016; `data/coleta/tkm-1/ogol/` e `data/cache/ogol-tkm-1/`); Wikipédia em inglês (artigos das temporadas,
com a tabela e, em 2009 a 2011, 2013 a 2015 e de 2019 em diante, a matriz de resultados; os artigos dos clubes, em
`data/coleta/tkm-1/wikipedia/`); Soccerway (26/12/2026: os 90 jogos de 2010, `data/coleta/tkm-1/soccerway/`, só para o
dia dos jogos de rodada com intervalo de datas; o arquivo dele começa em 2010; 30/12/2026: os 105 últimos jogos de 2022,
para o dia incerto da D-246); Sport-Express de 20/08/1998 (a tabela final de 1997/98, `data/cache/se-tkm-1/`).

**Clubes:** 33, todos do Turcomenistão. Nome na grafia turcomena (Köpetdag, Nebitçi, Şagadam, Aşgabat), com a cidade
quando o nome sozinho é genérico (Turan Daşoguz, Energetik Mary). Identidade pela regra D-29 a, pelos artigos dos clubes,
pelas notas de troca de nome da RSSSF e pelo código do clube no ogol (motivos no `coleta/tkm-1/clubes_tkm.py`): Nebitçi
= FC Balkan (2010 a 2018); Lebap = Exkavatorshchik-Lebap = Jeýhun = Garagum = Bagtyýarlyk = Bagtyýarlyk-Lebap; Turan
Daşoguz = Zarya-MALS Dashkovuz = FK Daşoguz; Ahal = Akhal Akdashayak = Ahal Annau; HTTU = ITTU = Ýedigen; Asudalyk =
Galkan; Büzmeýin = Sport Byuzmeyin = Bezmeyin; Pagtaçy Çärjew = Hlopkovik (confirmado em 24/12/2026); Balkan Nebit-Dag =
Arlan = Shazada (1992, 1993 e o "Balkan" de 1997/98; decisão do Guilherme de 24/12/2026); separados: Khazar Türkmenbaşy
(1992 e 1993) ≠ Şagadam (a RSSSF tem os dois em 1993, em divisões diferentes; decisão do Guilherme de 24/12/2026, com a
nota nos dois), Dagdan e Köpetdag-2 (times B do Köpetdag), Balkan Nebit-Dag ≠ Nebitçi, Jeýhun Seýdi ≠ Lebap.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; de 2012 em diante a RSSSF dá os jogos dados sem gols
("awarded 0-0 win to X", "X forfeited"), e a tabela conta a vitória sem os gols: o jogo fica W.O. (`wo_m`/`wo_v`), sem
placar, com o vencedor na observação; os W.O. da tabela de confrontos de 1992 e 1993 ("+:-") também (75 jogos; código
comum a, D-229; RC5-651); `awd` sem gols só na derrota dada aos dois (2011); o resultado sem placar ("bt"/"won", "lt"/"lst", "drw": 17 jogos de 2006 e
5 de 1998/99) fica vit_m, vit_v ou emp, sem gols (código comum a; a tabela da RSSSF depois da 20ª rodada de 2006 fecha
com eles; o "drw" de 1998/99 abaixo de "Rounds 20-22 missing." fica sem rodada, com a nota, RC5-653). Último que caiu no
campo e ficou pela saída de outro: com a marca e a nota (D-319; 2015 e 2016 Turan Daşoguz, RC5-650). Jogos: a
RSSSF quando tem todos; o ogol em 2012 e 2015 (a RSSSF tem 143 e 179 dos jogos), com o placar e o mando da RSSSF onde
ela fecha a tabela; a matriz da Wikipédia em 2011. Correções com prova em `coleta/tkm-1/explicacoes.py`. Classificação:
a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada; 1997/98, a tabela final de
28 rodadas do Sport-Express de 20/08/1998 (D-285, decisão do Guilherme de 30/12/2026: o Dagdan, time B do Köpetdag,
vice; o Nisa 3º; com a correção de digitação Şagadam 1-2-25). Pontos por vitória tirados da tabela (2 até 1994, 3 desde
1995). Rebaixado (revisão de 30/12/2026): o marcado na tabela ("Relegation play-off", com ou sem hífen, não conta), o
"Relegated: X" de depois da tabela e o que outra fonte prova com a temporada seguinte confirmando
(`explicacoes.REBAIXADO`); quem sai da liga sem rebaixamento fica com a nota do motivo, ou "sem fonte para o motivo".
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, ou a lista da página, sempre com a 2ª
fonte que confere (D-75: a Wikipédia en em 2005, 2025 e 2026). D-246: o dia com "?" fica, com a nota; com o ogol e o
Soccerway em dias diferentes, fica o da página. Datas (D-228, 25/12/2026): o jogo de rodada com intervalo de datas na RSSSF
("Round 4 [May 17,18]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação: 84 jogos (1998/99: 1, 2008: 36, 2009: 38, 2010: 9), 76 sem data e 8 com o dia do Soccerway (2010: o mesmo mando e placar, dentro do intervalo).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Pendências de fonte (26/12/2026):** procurados a Wikipédia em russo (artigos das temporadas, `data/cache/ruwiki-tkm-1/`:
só tabelas e, em 1992, 1997/98 e 1998/99, as mesmas tabelas de confrontos da RSSSF), as fichas do ogol (sem os autores
nem os cartões), o transfermarkt (não tem a liga), o Soccerway (desde 2010, sem os autores), o KLISF (fora do ar) e o
footballfacts (sem a liga). Achada a tabela final de 28 rodadas de 1997/98 no Sport-Express de 20/08/1998
(`data/cache/se-tkm-1/`): fecha com uma correção de digitação (Şagadam 1-2-25) e dá o Dagdan em 2º e o Nisa em 3º;
entrou em 30/12/2026 pela decisão do Guilherme (D-285).

**Edições sem jogos:** 3 (1995, 2000, 2001).

**Resumo:** 3762 jogos, 2091 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1992 | 15 | 210 | 755 | 0 | RSSSF | Köpetdag | Nebitçi |
| 1993 | 10 | 130 | 405 | 0 | RSSSF | Köpetdag | Büzmeýin |
| 1994 | 10 | 90 | 244 | 0 | RSSSF | Köpetdag | Nisa |
| 1995 | 6 | 0 | 0 | 0 | nenhuma | Köpetdag | Nisa |
| 1996 | 8 | 4 | 18 | 0 | RSSSF | Nisa | Köpetdag |
| 1997/98 | 11 | 75 | 259 | 1 | RSSSF | Köpetdag | Dagdan |
| 1998/99 | 9 | 57 | 155 | 103 | RSSSF | Nisa | Köpetdag |
| 2000 | 11 | 0 | 0 | 0 | nenhuma | Köpetdag | Nebitçi |
| 2001 | 9 | 0 | 0 | 0 | nenhuma | Nisa | Köpetdag |
| 2002 | 9 | 143 | 397 | 364 | RSSSF | Şagadam | Nisa |
| 2003 | 10 | 180 | 567 | 218 | RSSSF | Nisa | Nebitçi |
| 2004 | 10 | 121 | 347 | 170 | RSSSF | Nebitçi | Nisa |
| 2005 | 9 | 144 | 370 | 355 | RSSSF | HTTU | Gazçy Gazojak |
| 2006 | 8 | 97 | 219 | 119 | RSSSF | HTTU | Nebitçi |
| 2007 | 8 | 112 | 309 | 85 | RSSSF | FK Aşgabat | HTTU |
| 2008 | 11 | 85 | 235 | 0 | RSSSF | FK Aşgabat | HTTU |
| 2009 | 9 | 72 | 209 | 0 | RSSSF | HTTU | Nebitçi |
| 2010 | 10 | 90 | 222 | 0 | RSSSF | Nebitçi | Altyn Asyr |
| 2011 | 10 | 180 | 542 | 0 | Wikipédia | Nebitçi | HTTU |
| 2012 | 9 | 144 | 392 | 0 | ogol | Nebitçi | Merw |
| 2013 | 10 | 180 | 558 | 0 | RSSSF | HTTU | Nebitçi |
| 2014 | 10 | 180 | 579 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2015 | 10 | 180 | 524 | 0 | ogol | Altyn Asyr | Nebitçi |
| 2016 | 10 | 180 | 448 | 0 | RSSSF | Altyn Asyr | Nebitçi |
| 2017 | 9 | 144 | 417 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2018 | 8 | 112 | 277 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2019 | 8 | 112 | 291 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2020 | 8 | 112 | 329 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2021 | 8 | 56 | 157 | 0 | RSSSF | Altyn Asyr | Ahal |
| 2022 | 8 | 112 | 351 | 0 | RSSSF | Ahal | Altyn Asyr |
| 2023 | 9 | 108 | 337 | 0 | RSSSF | Arkadag | Altyn Asyr |
| 2024 | 9 | 128 | 429 | 0 | RSSSF | Arkadag | Ahal |
| 2025 | 8 | 112 | 327 | 316 | RSSSF | Arkadag | Ahal |
| 2026 | 8 | 112 | 360 | 360 | RSSSF | Arkadag | Altyn Asyr |

## Conferência e observações, edição a edição

### 1992

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- os W.O. da tabela de confrontos da RSSSF ("+:-" e "-:+") ficam sem placar, com o vencedor: a tabela final conta a vitória e não conta gols.
- a tabela de confrontos da RSSSF não fecha com a tabela final dela em 4 clubes, por 1 gol (3 no Nebitçi): o Nebitçi tem 96 gols pró na tabela e 93 nos confrontos, e o TSHT Aşgabat, o Lebap e o Umyt Baýramaly, 1 gol contra a mais na tabela (os três jogaram com o Nebitçi; três casas com 1 gol a menos para o Nebitçi, sem dizer quais); sem outra fonte (a tabela da Wikipédia é cópia da RSSSF, com o Büzmeýin 63-55 no lugar de 49-37), ficam os confrontos.
- 210 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela, Nebitçi: RSSSF {'jogos': 28, 'vitorias': 22, 'empates': 3, 'derrotas': 3, 'gols_pro': 96, 'gols_contra': 12}, jogos {'jogos': 28, 'vitorias': 22, 'empates': 3, 'derrotas': 3, 'gols_pro': 93, 'gols_contra': 12}; tabela, TSHT Aşgabat: RSSSF {'jogos': 28, 'vitorias': 16, 'empates': 1, 'derrotas': 11, 'gols_pro': 69, 'gols_contra': 37}, jogos {'jogos': 28, 'vitorias': 16, 'empates': 1, 'derrotas': 11, 'gols_pro': 69, 'gols_contra': 36}; tabela, Lebap: RSSSF {'jogos': 28, 'vitorias': 9, 'empates': 5, 'derrotas': 14, 'gols_pro': 30, 'gols_contra': 38}, jogos {'jogos': 28, 'vitorias': 9, 'empates': 5, 'derrotas': 14, 'gols_pro': 30, 'gols_contra': 37}; tabela, Umyt Baýramaly: RSSSF {'jogos': 28, 'vitorias': 1, 'empates': 1, 'derrotas': 26, 'gols_pro': 15, 'gols_contra': 64}, jogos {'jogos': 28, 'vitorias': 1, 'empates': 1, 'derrotas': 26, 'gols_pro': 15, 'gols_contra': 63}; tabela RSSSF x Wikipédia, Büzmeýin: 28 16-5-7 49-37 x 28 16-5-7 63-55.

### 1993

- Formato: primeira fase, segunda fase (2 grupos).
- Jogos: RSSSF.
- na classificação, o 5º (Turan Daşoguz, 23 pontos nas duas fases) fica acima do 6º (Balkan Nebit-Dag, 30): o 5º é o último do grupo do título e o 6º o primeiro do grupo do rebaixamento, como a RSSSF numera.
- classificação: o grupo do título (1º a 5º) e o do rebaixamento (6º a 10º), com os números das duas fases somados.

### 1994

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- nenhum rebaixado (a liga cresceu: RSSSF, "No team relegated because of league expansion").
- 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1995

- Formato: pontos corridos, 6 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia só têm a tabela da segunda fase ("Second Stage Final Standings": 6 clubes, 32 jogos cada, com os da primeira fase somados); a primeira fase e os jogos não estão em nenhuma fonte.

### 1996

- Formato: pontos corridos, 8 clubes (jogos incompletos).
- Jogos: RSSSF.
- campeonato não terminado: o Nisa foi aclamado campeão (RSSSF: "Championship not completely finished. Nisa were acclaimed champions"); a tabela é a da fase final dos 8 melhores, com os pontos da primeira fase somados (RSSSF: "8 best teams, 1st stage points count"); só os 4 jogos da 1ª rodada da fase final.

### 1997/98

- Formato: fase preliminar, campeonato (jogos incompletos).
- Jogos: RSSSF.
- a classificação é a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (D-285; TABELA_FINAL), e a RSSSF só tem a de 20 rodadas ("Final table unavailable"); a tabela da Wikipédia en (28 jogos por clube) é cópia do Sport-Express com o Nebitçi 43-38 e não fecha (100 vitórias para 99 derrotas, 386 gols pró para 376 contra).
- Fase preliminar: a RSSSF só tem os pontos (18 rodadas) e 5 jogos (a 15ª rodada).
- Campeonato: 70 dos 112 jogos na RSSSF.
- classificação: os 8 do campeonato pela tabela final dele (28 rodadas, do Sport-Express: a RSSSF só tem a tabela de 20 das 28 rodadas ("Final table unavailable"); a do Sport-Express é a continuação dela (nenhum número desce, e as 8 rodadas que faltam fecham: 29 vitórias e 29 derrotas, 119 gols pró e 119 contra; revisão de 30/12/2026, TKM1-004) e dá o Dagdan em 2º e o Nisa em 3º (do 4º ao 8º, a mesma ordem); as Wikipédias ru e en copiam o Sport-Express. Decisão do Guilherme de 30/12/2026 (D-285)), depois os eliminados na fase preliminar.
- vice: o Dagdan (time B do Köpetdag, clube à parte: D-51, D-69 a) pela tabela final de 28 rodadas do Sport-Express (D-285, decisão do Guilherme de 30/12/2026; TABELA_FINAL).

### 1998/99

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem parte dos jogos ("Known scores", rodadas 7 a 9, 15 a 19 e 23 a 32 em parte); 5 resultados sem placar ("drw", "won", "lst") entram com o resultado e sem gols (código comum a); as rodadas 20 a 22, 27 e 29 a 31, só com o resumo, ficam de fora.
- 5 jogo(s) da RSSSF sem placar (a página diz só o resultado: "bt", "lt", "drw", "won", "lst"), com o resultado e sem gols.

### 2000

- Formato: pontos corridos, 11 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 2001

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 2002

- Formato: pontos corridos, 9 clubes (jogos incompletos).
- Jogos: RSSSF.

### 2003

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Garagum foi suspenso depois do 2º turno, e todos os jogos dele no 3º e no 4º turnos foram dados 0-3 (RSSSF: "Garagum were suspended due to repeated failures to show up").
- a RSSSF dá três dos quatro jogos entre Asudalyk e Şagadam com o Asudalyk em casa (o 3-0 dado da 6ª rodada, "for Shagadam's breach of regulations", o 0-2 da 15ª e o 2-2 da 33ª); um deve ter o mando trocado, sem dizer qual: fica como na RSSSF (a tabela fecha com os jogos).

### 2004

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Garagum Türkmenabat (o Lebap) desistiu antes do campeonato, por problemas financeiros (RSSSF).

### 2005

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o Asudalyk desistiu antes do campeonato (RSSSF: "apparently withdrew").
- Artilheiro: Berdimyrat Şamyradow (HTTU), 30.

### 2006

- Formato: pontos corridos, 8 clubes (jogos incompletos).
- Jogos: RSSSF.
- 17 jogo(s) da RSSSF sem placar (a página diz só o resultado: "bt", "lt", "drw", "won", "lst"), com o resultado e sem gols.
- 3 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.

### 2007

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.

### 2008

- Formato: pontos corridos, 11 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Köpetdag desistiu antes do campeonato, por problemas financeiros; o Bagtyýarlyk (o Lebap, com o nome de julho em diante) desistiu no meio da temporada, e os jogos restantes dele foram dados 0-3 (RSSSF).
- a tabela da Wikipédia tem outros gols no FK Aşgabat (48-4) e no Şagadam (20-19); fica a da RSSSF.
- 36 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 36 sem data, com o intervalo na observação.
- 8 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Diferenças: tabela RSSSF x Wikipédia, FK Aşgabat: 20 16-4-0 49-5 x 20 16-4-0 48-4; tabela RSSSF x Wikipédia, Şagadam: 20 7-6-7 21-20 x 20 7-6-7 20-19.

### 2009

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- 38 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 38 sem data, com o intervalo na observação.
- Wikipédia: 72 placares iguais, 0 diferentes.

### 2010

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 15 gols pró ao Şagadam, e a da RSSSF 12 (a da RSSSF fecha com os jogos).
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 9 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 1 sem data, com o intervalo na observação, e 8 com o dia do Soccerway, dentro do intervalo.
- Wikipédia: 89 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Şagadam: 18 6-5-7 12-22 x 18 6-5-7 15-22.

### 2011

- Formato: pontos corridos, 10 clubes.
- Jogos: Wikipédia.
- a RSSSF só tem a tabela, e o ogol não tem os jogos: os jogos são os das duas matrizes de resultados da Wikipédia (turnos 1 e 2, turnos 3 e 4), sem a data; FK Aşgabat x Altyn Asyr (7ª rodada) foi dado como derrota aos dois (RSSSF: "awarded a 0-0 loss to both"; Wikipédia: "Both credited with a forfeit"): fica sem placar.
- a RSSSF conta o FK Aşgabat x Altyn Asyr da 7ª rodada como derrota dos dois ("2 more losses than wins"), e a Wikipédia como empate com 1 ponto a menos para cada um: os pontos são os mesmos; fica a RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, FK Aşgabat: 36 23-3-10 79-41 x 36 23-4-9 79-41; tabela RSSSF x Wikipédia, Altyn Asyr: 36 12-8-16 46-42 x 36 12-9-15 46-42.

### 2012

- Formato: pontos corridos, 9 clubes.
- Jogos: ogol.
- a RSSSF dá o Şagadam x HTTU da 33ª rodada só com o vencedor ("Şagadam bt HTTU"; "[*] missing goals match rd 33"), e a tabela dela não conta os gols desse jogo: o jogo é o do ogol (1-0), com o qual o HTTU fica com 48-20 e o Şagadam com 43-39, como na tabela da Wikipédia; a tabela da Wikipédia tem outros gols no Lebap (30-69) e no FK Aşgabat (28-80).
- FK Aşgabat x Ahal (2012-04-10): corrigido: mando da RSSSF (Ahal 4-3 FK Aşgabat, 1ª rodada): o ogol dá FK Aşgabat 3-4 Ahal, e com ele o FK Aşgabat teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando.
- Altyn Asyr x Ahal (2012-10-03): divergência: mando do ogol e do Soccerway (Altyn Asyr 2-2 Ahal); a RSSSF dá Ahal 2-2 Altyn Asyr (31ª rodada), e com o mando do ogol o Altyn Asyr fica com 3 dos 4 jogos do par em casa (os dois mandam os jogos em Aşgabat).
- Altyn Asyr x Şagadam: placar da RSSSF (o ogol dá 0-1).
- Şagadam x Lebap: placar da RSSSF (o ogol dá 1-1).
- HTTU x Nebitçi: placar da RSSSF (o ogol dá 1-3).
- Şagadam x Nebitçi: placar da RSSSF (o ogol dá 0-3).
- 67 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 134 placares iguais, 0 diferentes.
- Diferenças: tabela, HTTU: RSSSF {'jogos': 32, 'vitorias': 15, 'empates': 11, 'derrotas': 6, 'gols_pro': 48, 'gols_contra': 19}, jogos {'jogos': 32, 'vitorias': 15, 'empates': 11, 'derrotas': 6, 'gols_pro': 48, 'gols_contra': 20}; tabela, Şagadam: RSSSF {'jogos': 32, 'vitorias': 14, 'empates': 5, 'derrotas': 13, 'gols_pro': 42, 'gols_contra': 39}, jogos {'jogos': 32, 'vitorias': 14, 'empates': 5, 'derrotas': 13, 'gols_pro': 43, 'gols_contra': 39}; tabela RSSSF x Wikipédia, HTTU: 32 15-11-6 48-19 x 32 15-11-6 48-20; tabela RSSSF x Wikipédia, Şagadam: 32 14-5-13 42-39 x 32 14-5-13 43-39; tabela RSSSF x Wikipédia, Lebap: 32 6-3-23 27-54 x 32 6-3-23 30-69; tabela RSSSF x Wikipédia, FK Aşgabat: 32 5-4-23 22-80 x 32 5-4-23 28-80.

### 2013

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia tem outros gols em 5 clubes (Nebitçi 86-25, Merw 52-37, Şagadam 44-54, Lebap 40-82, Talyp Sporty 22-108); fica a da RSSSF, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 178 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Nebitçi: 36 28-2-6 83-25 x 36 28-2-6 86-25; tabela RSSSF x Wikipédia, Merw: 36 16-9-11 51-37 x 36 16-9-11 52-37; tabela RSSSF x Wikipédia, Şagadam: 36 13-8-15 41-54 x 36 13-8-15 44-54; tabela RSSSF x Wikipédia, Lebap: 36 6-5-25 40-79 x 36 6-5-25 40-82; tabela RSSSF x Wikipédia, Talyp Sporty: 36 3-5-28 22-104 x 36 3-5-28 22-108.

### 2014

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 172 placares iguais, 0 diferentes.

### 2015

- Formato: pontos corridos, 10 clubes.
- Jogos: ogol.
- a tabela da Wikipédia dá ao Ahal 16-10-10 e 67-54, e a da RSSSF 15-10-11 e 68-55; nos dois jogos em que a RSSSF fica sozinha (Ahal 0-1 Altyn Asyr em 24/6, do ogol e da matriz da Wikipédia en; Ahal 2-5 FK Aşgabat em 26/9, do ogol, da matriz e do Soccerway; revisão de 30/12/2026, TKM1-005), fica o placar da maioria: a tabela da RSSSF dá 1 gol a mais ao Ahal (pró e contra), 1 gol pró a mais ao Altyn Asyr e 1 gol contra a mais ao FK Aşgabat; a classificação fica a da RSSSF.
- Ahal x Altyn Asyr (2015-06-23): divergência: placar do ogol e da matriz da Wikipédia en (turnos 1 e 2: Ahal 0–1 Altyn Asyr); a RSSSF dá 0-2; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia.
- Ahal x FK Aşgabat (2015-09-25): divergência: placar do ogol, da matriz da Wikipédia en (turnos 3 e 4: Ahal 2–5 FK Aşgabat) e do Soccerway; a RSSSF dá 3-5; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia.
- Altyn Asyr x FK Aşgabat (2015-11-24): corrigido: placar da RSSSF e da matriz da Wikipédia en (turnos 3 e 4: Altyn Asyr 2–1 FK Aşgabat); o ogol e o Soccerway dão 3-1 (duas fontes contra duas: fica o da RSSSF, que fecha a tabela dela).
- Hazyna x Energetik Mary: placar da RSSSF (o ogol dá 4-1).
- 177 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 174 placares iguais, 2 diferentes.
- Diferenças: 2015-06-24 Ahal 0-1 Altyn Asyr (RSSSF 0-2); 2015-09-26 Ahal 2-5 FK Aşgabat (RSSSF 3-5); tabela, Altyn Asyr: RSSSF {'jogos': 36, 'vitorias': 29, 'empates': 5, 'derrotas': 2, 'gols_pro': 81, 'gols_contra': 21}, jogos {'jogos': 36, 'vitorias': 29, 'empates': 5, 'derrotas': 2, 'gols_pro': 80, 'gols_contra': 21}; tabela, FK Aşgabat: RSSSF {'jogos': 36, 'vitorias': 18, 'empates': 5, 'derrotas': 13, 'gols_pro': 57, 'gols_contra': 42}, jogos {'jogos': 36, 'vitorias': 18, 'empates': 5, 'derrotas': 13, 'gols_pro': 57, 'gols_contra': 41}; tabela, Ahal: RSSSF {'jogos': 36, 'vitorias': 15, 'empates': 10, 'derrotas': 11, 'gols_pro': 68, 'gols_contra': 55}, jogos {'jogos': 36, 'vitorias': 15, 'empates': 10, 'derrotas': 11, 'gols_pro': 67, 'gols_contra': 54}; tabela RSSSF x Wikipédia, Ahal: 36 15-10-11 68-55 x 36 16-10-10 67-54.

### 2016

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o HTTU, com o nome Ýedigen, desistiu depois da pausa do meio da temporada, e os jogos restantes dele foram dados como derrota sem gols (RSSSF: "withdrew after the mid-season break and had all remaining matches awarded technical losses against them").
- a tabela da Wikipédia tem 35 jogos do Köpetdag (11-6-18) e 20 gols pró do Şagadam; fica a da RSSSF, que fecha com os jogos.
- Diferenças: tabela RSSSF x Wikipédia, Köpetdag: 36 11-6-19 37-63 x 35 11-6-18 37-63; tabela RSSSF x Wikipédia, Şagadam: 36 8-8-20 19-38 x 36 8-8-20 20-38.

### 2017

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia tem 54 gols pró do Nebitçi e 89 contra do Turan Daşoguz; fica a da RSSSF, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 143 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Nebitçi: 32 14-5-13 51-47 x 32 14-5-13 54-47; tabela RSSSF x Wikipédia, Turan Daşoguz: 32 1-2-29 12-86 x 32 1-2-29 12-89.

### 2018

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 placares iguais, 4 diferentes.
- Diferenças: 2018-10-21 Energetik Mary 0-1 Köpetdag (ogol 1-0); 2018-10-31 Altyn Asyr 4-0 FK Aşgabat (ogol 0-0); 2018-11-17 Ahal 2-3 Energetik Mary (ogol 2-1); 2018-11-17 Altyn Asyr 2-1 Merw (ogol 2-3).

### 2019

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 111 placares iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 104 placares iguais, 7 diferentes.
- Diferenças: 2020-05-18 Energetik Mary 1-2 Merw (ogol 0-2); 2020-05-18 Köpetdag 1-1 FK Aşgabat (ogol 0-1); 2020-05-19 Ahal 1-2 Altyn Asyr (ogol 0-3); 2020-11-03 Energetik Mary 0-2 Merw (ogol 1-2); 2020-11-03 Köpetdag 0-1 FK Aşgabat (ogol 1-1); 2020-11-04 Ahal 0-3 Altyn Asyr (ogol 1-2); 2020-11-04 Şagadam 4-0 Nebitçi (ogol 3-0).

### 2021

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- temporada curta (de outubro a dezembro, 14 rodadas).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 56 placares iguais, 0 diferentes.
- Wikipédia: 56 placares iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- ogol: 111 placares iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o Arkadag, clube novo da cidade nova de Arkadag, manda os jogos em Aşgabat.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 105 placares iguais, 3 diferentes.
- Diferenças: 2023-08-20 Energetik Mary 2-4 Nebitçi (ogol 2-0); 2023-10-29 Köpetdag 2-2 Nebitçi (ogol 2-1); 2023-11-25 FK Aşgabat 3-0 Şagadam (ogol 2-0).

### 2024

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o Energetik Mary desistiu ou foi excluído na metade da temporada, depois de 16 jogos, e fica na tabela sem posição (RSSSF: "-.", "withdrew or excluded at halfway stage").
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 95 placares iguais, 30 diferentes.
- Diferenças: 2024-04-06 Altyn Asyr 2-0 FK Aşgabat (ogol 0-0); 2024-04-06 Nebitçi 0-1 Ahal (ogol 0-2); 2024-04-17 Ahal 4-0 FK Aşgabat (ogol 0-0); 2024-04-17 Altyn Asyr 4-2 Energetik Mary (ogol 0-0); 2024-05-04 Energetik Mary 0-0 Köpetdag (ogol 0-1); 2024-05-04 Merw 1-0 FK Aşgabat (ogol 2-0); 2024-05-04 Nebitçi 0-4 Arkadag (ogol 1-6); 2024-05-08 Ahal 0-4 Arkadag (ogol 1-5); 2024-05-08 Nebitçi 0-5 Altyn Asyr (ogol 0-6); 2024-05-11 Arkadag 7-1 FK Aşgabat (ogol 11-1); 2024-05-11 Şagadam 1-0 Köpetdag (ogol 1-1); 2024-05-14 Ahal 4-0 Nebitçi (ogol 4-2); 2024-05-15 Energetik Mary 1-3 Şagadam (ogol 0-0); 2024-05-15 FK Aşgabat 1-4 Altyn Asyr (ogol 0-0); 2024-05-18 Altyn Asyr 1-0 Köpetdag (ogol 3-0); 2024-05-18 Nebitçi 2-0 FK Aşgabat (ogol 0-4); 2024-05-18 Şagadam 3-0 Merw (ogol 0-0); 2024-05-22 Energetik Mary 0-6 Altyn Asyr (ogol 0-1); 2024-05-22 FK Aşgabat 1-2 Ahal (ogol 0-0); 2024-05-22 Köpetdag 1-0 Nebitçi (ogol 0-0); 2024-05-25 Ahal 4-0 Köpetdag (ogol 1-0); 2024-05-25 Altyn Asyr 5-2 Merw (ogol 0-0); 2024-05-25 Nebitçi 0-1 Energetik Mary (ogol 1-0); 2024-08-17 Nebitçi 1-1 Köpetdag (ogol 0-0); 2024-10-11 Altyn Asyr 3-1 FK Aşgabat (ogol 0-0); 2024-09-22 Nebitçi 1-0 FK Aşgabat (ogol 2-1); 2024-12-23 FK Aşgabat 1-2 Altyn Asyr (ogol 0-0); 2024-11-30 Arkadag 5-0 Merw (ogol 4-0); 2024-11-30 FK Aşgabat 2-1 Nebitçi (ogol 0-0); 2024-12-27 Altyn Asyr 4-0 Köpetdag (ogol 0-0).

### 2025

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 95 placares iguais, 8 diferentes.
- Diferenças: 2025-03-14 FK Aşgabat 0-0 Merw (ogol 2-0); 2025-04-02 Arkadag 7-0 Merw (ogol 0-7); 2025-06-27 Arkadag 7-3 Altyn Asyr (ogol 0-1); 2025-09-22 Köpetdag 0-0 Merw (ogol 3-1); 2025-09-22 FK Aşgabat 0-1 Şagadam (ogol 0-4); 2025-08-15 Şagadam 1-1 Nebitçi (ogol 0-0); 2025-08-15 Altyn Asyr 2-5 Arkadag (ogol 0-0); 2025-12-04 Ahal 4-0 Merw (ogol 0-0).
- Artilheiro: Didar Durdyýew (Arkadag), 27.

### 2026

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia é de antes da última rodada (26 e 27 jogos por clube); fica a da RSSSF, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 104 placares iguais, 7 diferentes.
- Diferenças: 2026-04-04 Ahal 5-1 Köpetdag (ogol 1-0); 2026-05-20 Altyn Asyr 3-5 Köpetdag (ogol 2-5); 2026-10-11 FK Aşgabat 0-4 Altyn Asyr (ogol 2-4); 2026-10-11 Nebitçi 2-1 Şagadam (ogol 3-0); 2026-11-12 Arkadag 7-0 Altyn Asyr (ogol 5-2); 2026-10-31 FK Aşgabat 1-0 Merw (ogol 2-1); 2026-11-07 Ahal 2-0 Şagadam (ogol 0-0); tabela RSSSF x Wikipédia, Altyn Asyr: 28 20-2-6 60-34 x 27 19-2-6 56-36; tabela RSSSF x Wikipédia, Ahal: 28 18-4-6 62-30 x 26 16-4-6 57-28; tabela RSSSF x Wikipédia, Şagadam: 28 8-5-15 25-43 x 27 8-4-15 24-42; tabela RSSSF x Wikipédia, Nebitçi: 28 7-4-17 24-52 x 27 7-4-16 24-48; tabela RSSSF x Wikipédia, Köpetdag: 28 6-5-17 26-57 x 27 6-5-16 27-56; tabela RSSSF x Wikipédia, FK Aşgabat: 28 6-3-19 29-59 x 27 6-3-18 30-57; tabela RSSSF x Wikipédia, Merw: 28 5-5-18 22-72 x 27 5-4-18 23-73.
- Artilheiro: Didar Durdyýew (Arkadag), 24.

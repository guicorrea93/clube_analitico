# Campeonato Indonésio (`idn-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/idn-1/pacote/`, do código `coleta/idn-1/` e do relatório `docs/coleta/idn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 43, de 1979/80 a 2025/26; 9 sem jogos.
- **Jogos:** 8909 (8909 com placar); **gols:** 23124; **gols com autor:** 6637 (29%); **cartões:** 0.
- **Clubes:** 101; **artilheiros:** 32 edições com artilheiro (34 linhas, com empates).
- **Classificação final:** 43 edições; **tabelas publicadas guardadas para conferência:** 956 linhas.
- **No banco:** sim; **último commit do pacote:** c9a251e9.
- **Observação da competição:** a liga nacional de clubes desde 1979/80: a Galatama (semiprofissional, 1979/80 a 1993/94), a Liga Indonesia (1994/95 a 2007), a Indonesia Super League (2008/09 a 2015), o Torabika Soccer Championship de 2016 (não oficial) e a Liga 1/Super League (2017 em diante); a Perserikatan amadora (1951-1994), a LPI de 2011 (fora da PSSI) e a IPL de 2011/12 e 2013 (a liga da PSSI no dualismo; vale a ISL, como na RSSSF) não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
As 43 edições da 1ª divisão da Indonésia (escopo aprovado pelo Guilherme em 23/12/2026, opção A): a página da RSSSF de
cada uma, o trecho da página que é da liga e a janela das datas sem ano.

- ARQUIVO: temporada -> página da RSSSF (data/coleta/idn-1/rsssf/). Os rótulos seguem a lista de campeões da RSSSF
  (indochamp.html), com "/" nos de vários anos: "1980/82" (a Galatama de 11/10/1980 a 13/03/1982, "1980-82" na lista) e
  "1990/92" (a de 11/11/1990 a 1992, página "indo92.html", título "Indonesia 1991/92"); a "1990" é a Galatama de janeiro a
  agosto de 1990 (página "indo90.html", título "Indonesia 1989/90"); a "2007" é a de fevereiro de 2007 a fevereiro de 2008
  (a Wikipédia chama de "2007-08").
- TRECHO: as temporadas de tabela única (importar.edicao): do título `ini` (a n-ésima linha que começa com ele) até o
  título `fim` (a primeira linha depois que começa com ele). Uma página traz a Galatama, a Perserikatan, as copas e as
  divisões de baixo: o trecho deixa só a liga. As temporadas em fases ficam em parte2.FASES.
- ANOS: (ano de início, ano de fim) quando não saem do rótulo; JANELA: o mês em que a temporada começa (as datas sem ano
  de meses antes dele são do ano de fim) e, quando a temporada dura mais de um ano, o último mês do ano de fim
  ("1979/80": de março de 1979 a maio de 1980; depois de passar por janeiro, março a maio são de 1980).
```

**Edições:** 43. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1979/80 a 2025/26, as 43 edições da lista de campeões da RSSSF, `indochamp.html`): a Galatama (13, de 1979/80 a 1993/94, a liga semiprofissional de clubes), a Liga Indonesia (13, de 1994/95 a 2007), a Indonesia Super League (7, de 2008/09 a 2015), o Torabika Soccer Championship de 2016 (edição não oficial, `oficial` = "não", sem contar título, como a D-53 B do Japão) e a Liga 1, Super League desde 2025/26 (9, de 2017 a 2025/26). 2011/12: vale a ISL (Sriwijaya, como a RSSSF); a LPI (Semen Padang campeão) fica só na observação. Sem campeão: 1997/98 (interrompida em 25/05/1998), 2015 (abandonada) e 2020 (anulada), com a tabela da parada. Campeão e vice: a lista da RSSSF. Títulos (sem 2016): Persib Bandung 5, Persipura Jayapura 4, Mitra Kukar 3, Pelita Jaya 3, Yanita Utama 2, Krama Yudha Tiga Berlian 2, Arema 2, Persebaya Surabaya 2, PSM Makassar 2, Persija Jakarta 2, Persik Kediri 2, Sriwijaya 2, Bali United 2, Warna Agung 1, Arseto 1, Bandung Raya 1, PSIS Semarang 1, Gresik United 1, Bhayangkara 1.

**Fontes:** RSSSF (`data/coleta/idn-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela e as rodadas com as datas; os autores na Galatama 1990/92, nas fases finais e de 2001 a 2009/10; a página de 1980/82 só com os jogos do Cahaya Kita; 2010/11 e 2011/12 só com a tabela; várias Galatamas só com a tabela final); ogol (competição "liga-indonesia", id 629: jogos em 2008/09, 2009/10 e de 2017 em diante, `data/coleta/idn-1/ogol/` e `data/cache/ogol-idn-1/`); Wikipédia em inglês (artigos das temporadas, com as tabelas dos grupos e, em 1979/80, 2004, de 2008/09 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/idn-1/wikipedia/clubes/`, e os da Wikipédia em indonésio para três clubes da Galatama); o site da PT Liga Indonesia (liga-indonesia.co.id, fora do ar, pelas cópias do Internet Archive de 14/07/2011 e 11/07/2012: a página "HASIL PERTANDINGAN" com todos os jogos de 2010/11 e de 2011/12, com a data e o placar; `coleta/idn-1/site_liga.py`, `data/coleta/idn-1/site_liga/`); o transfermarkt (calendário de 2011/12, com a data e a rodada, `data/coleta/idn-1/transfermarkt/`); a matriz de resultados de 2010/11 da Wikipédia em indonésio (confere os 15 jogos que faltam na matriz em inglês).

**Clubes:** 101, todos da Indonésia. Nome do artigo do clube na Wikipédia em inglês, sem "F.C." e sem o patrocinador ("Persib Bandung", "PSM Makassar", "Arema", "Bali United"); os da Galatama como a RSSSF. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF, conferida casando as tabelas da RSSSF com as da Wikipédia pelos números (motivos no `coleta/idn-1/clubes_idn.py`): mudança de cidade, o mesmo clube: Mitra Kukar = NIAC Mitra (Surabaya) = Mitra Surabaya; Mataram Putra = Perkesa '78 = Perkesa Mataram = Mataram Indocement = Indocement Cirebon; Yanita Utama = Jaka Utama; Deltras = Gelora Dewata; Pelita Jaya = Pelita Bakrie = Pelita Solo = Pelita Krakatau Steel = Pelita Bandung Raya; Persijatim = Jakarta FC = Persijatim Solo FC; Badak Lampung = Perseru Serui; Bhayangkara (Surabaya, Bekasi, Jakarta, Bandar Lampung); troca de nome: Bontang = Pupuk Kaltim; Putra Samarinda = Putra Mahakam = Persisam Putra; Arema = Arema Indonesia = Arema Cronus; Persikabo 1973 = PS TNI = PS TIRA = TIRA-Persikabo; outro clube: Sriwijaya ≠ Persijatim, Bali United ≠ Putra Samarinda, Madura United ≠ Pelita Jaya (a compra seguida de nome e fundação novos; conferido em 24/12/2026); Borneo Samarinda; Bhayangkara ≠ Persebaya Surabaya (a ISL de 2014 e 2015 chama o Bhayangkara de "Persebaya"); Persikabo 1973 ≠ Persiram Raja Ampat ≠ Persikabo Bogor; Krama Yudha Tiga Berlian ≠ Yanita Utama; fusão: Gresik United = Petrokimia Putra (a fusão de 2005 com o Persegres continua o Petrokimia, o campeão de 2002: o clube conta a fundação de 1988 e o título; decisão do Guilherme de 24/12/2026) ≠ Persegres Gresik; Persiba Bantul ≠ Persiba Balikpapan.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora (o complemento, "[remaining 35']", entra com o placar final); anulado fica de fora. Temporadas de tabela única: os jogos da RSSSF (o ogol confere; o ogol é a base onde a RSSSF tem menos jogos, 2009/10 e 2019); 2010/11 e 2011/12 com os jogos da matriz da Wikipédia e a data do site da PT Liga Indonesia (pendências de fonte, 26/12/2026): em 2011/12 a data é a mesma do transfermarkt nos 306 jogos, que dá também a rodada, e o Persela x Gresik United fica com o 6-1 do site, que fecha a tabela da RSSSF (a matriz e o transfermarkt dão 6-2); em 2010/11 entram os 15 jogos que faltavam, pelo site (o placar confere com a matriz da Wikipédia em indonésio): os 210 fecham a tabela da RSSSF nos 15 clubes; o PSPS x Persiwa (0-3) é o jogo dado (`awd`) da nota da Wikipédia. D-228 (data com intervalo na página, 25/12/2026): procurada em 26/12/2026 nas páginas da RSSSF da liga, nenhum jogo sob cabeçalho de vários dias (o "Playoffs [Mar 16-Apr 9]" de 1998/99 é o título da fase, cada jogo tem a sua data); o site da liga, o transfermarkt e o ogol dão um dia só. Temporadas em fases: as fases da página da RSSSF (`coleta/idn-1/parte2.py`), com a tabela de confrontos completando as rodadas (1998/99). Correções com prova em `coleta/idn-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a final, o 3º lugar e as semifinais e depois cada fase, da última para a primeira: entre os eliminados na mesma fase e entre os semifinalistas sem a disputa do 3º lugar, pela campanha toda (D-295: as tabelas das fases de grupos somadas e os jogos do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró, a ordem da tabela do grupo só desempata; com isento, pelos pontos da última fase que todos jogaram (D-268); a fase de liga de tabela única (1993/94, 2023/24) na ordem da tabela (D-02 A); os números somam as tabelas das fases de grupos. Pontos por vitória tirados da tabela (2 até 1993/94, menos 1986/87 e 1987/88, e a fase final de 1993/94; 3 depois). Rebaixado: o marcado na tabela (e os de `explicacoes.REBAIXADOS`, com a prova; D-319: o PSIS e o PKT de 2007, fora da ISL nova pela tabela e nela pelas vagas do Persiter e do Persmin, ficam com a marca); sem a marca os de 2004 (rebaixamento anulado). Artilheiro: o que a RSSSF publica (o de todas as fases, `explicacoes.ARTILHEIRO_RSSSF`; 1982/83, 1993/94 a 1997/98, 1999/00 a 2005, 2007 e 2008/09); nas outras, a soma dos gols com autor quando ao menos 95% dos gols têm autor; em 1979/80 a 1992/93 (fora 1982/83) e em 2013, 2017 a 2019, 2021/22, 2022/23, 2024/25 e 2025/26, os de fonte nova que duas fontes dão iguais (D-75, `explicacoes.ARTILHEIRO_FONTE_NOVA`: a Wikipédia en com o Arsip na Galatama, com o transfermarkt depois).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 1998/99, 1999/00, 2011/12.
- **Edições sem tabela para conferir** (16): 1980/82, 1982/83, 1983/84, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2005.
- **Edições com menos jogos que o esperado:** 1980/82 (34 de 306), 1993/94 (7 de 263), 1994/95 (558 de 559), 1995/96 (21 de 471), 1996/97 (21 de 351), 2005 (377 de 378).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 169 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 8 | 38 | 100% | 0% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 1990s | 10 | 1500 | 98% | 0% | 2% | 0% | 0% | 0% | 17% | 0.0 |
| 2000s | 9 | 3326 | 100% | 0% | 34% | 0% | 0% | 0% | 74% | 0.0 |
| 2010s | 9 | 2312 | 100% | 13% | 67% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1564 | 100% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1979/80: 14 clubes
- 1980/82: 18 clubes
- 1982/83: 15 clubes
- 1983/84: 18 clubes
- 1984: 12 clubes
- 1985: 8 clubes
- 1986/87: 9 clubes
- 1987/88: 14 clubes
- 1988/89 a 1990: 18 clubes
- 1990/92: 20 clubes
- 1992/93 a 1993/94: 17 clubes
- 1994/95: 34 clubes
- 1995/96: 31 clubes
- 1996/97: 33 clubes
- 1997/98: 31 clubes
- 1998/99 a 2001: 28 clubes
- 2002: 24 clubes
- 2003: 20 clubes
- 2004: 18 clubes
- 2005 a 2006: 28 clubes
- 2007: 36 clubes
- 2008/09 a 2009/10: 18 clubes
- 2010/11: 15 clubes
- 2011/12 a 2013: 18 clubes
- 2014: 22 clubes
- 2015 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1979/80 a 1982/83: 2
- 1983/84: 
- 1984 a 1985: 2
- 1986/87 a 1987/88: 3
- 1988/89 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1979/80 a 1993/94: Galatama (Liga Sepakbola Utama) <ano>
- 1994/95 a 2007: Liga Indonesia (Divisi Utama) <ano>
- 2008/09 a 2015: Indonesia Super League <ano>
- 2016: Torabika Soccer Championship A <ano>
- 2017 a 2024/25: Liga 1 <ano>
- 2025/26: Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1979/80: pontos corridos, 14 clubes
- 1980/82: pontos corridos, 18 clubes (jogos incompletos)
- 1982/83: pontos corridos, 15 clubes (sem jogos: só a tabela final)
- 1983/84: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, disputa do 3º lugar, final
- 1984: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1985: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1986/87: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1987/88: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1988/89 a 1990: pontos corridos, 18 clubes (sem jogos: só a tabela final)
- 1990/92: pontos corridos, 20 clubes
- 1992/93: pontos corridos, 17 clubes (sem jogos: só a tabela final)
- 1993/94: primeira fase (2 grupos), fase final, final
- 1994/95: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final
- 1995/96: primeira fase (2 grupos), segunda fase (3 grupos), semifinais, final
- 1996/97: primeira fase (3 grupos), segunda fase (3 grupos), semifinais, final
- 1997/98: primeira fase (3 grupos) (interrompida)
- 1998/99: primeira fase (5 grupos), segunda fase (2 grupos), semifinais, final
- 1999/00 a 2002: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final
- 2003: pontos corridos, 20 clubes
- 2004: pontos corridos, 18 clubes
- 2005: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final
- 2006 a 2007: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final
- 2008/09 a 2009/10: pontos corridos, 18 clubes
- 2010/11: pontos corridos, 15 clubes
- 2011/12 a 2013: pontos corridos, 18 clubes
- 2014: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final
- 2015: pontos corridos, 18 clubes (abandonada)
- 2016 a 2019: pontos corridos, 18 clubes
- 2020: pontos corridos, 18 clubes (abandonada)
- 2021/22 a 2022/23: pontos corridos, 18 clubes
- 2023/24: primeira fase, semifinais, disputa do 3º lugar, final
- 2024/25 a 2025/26: pontos corridos, 18 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1983/84: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1993/94: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, jogo_unico)
- 1994/95: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 3 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 3 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Primeira fase (grupos, 5 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023/24: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 43 edições

**Observações das edições:**

- 1979/80: primeira edição da Galatama, a liga semiprofissional de clubes (a Perserikatan, das seleções das cidades, corria em paralelo até 1994); o BBSA Tama desistiu depois do primeiro turno (fica na tabela com os 13 jogos, sem posição); a lista da RSSSF não diz o mando: os dois Sari Bumi Raya x Jayakarta vêm com o Sari Bumi Raya em casa (0-2 em 28/10/1979 e em 20/01/1980) e outros cinco jogos, com o mando trocado; fica o mando da matriz de resultados da Wikipédia, que bate com a RSSSF nos 169 placares; 6 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1980/82: de 11/10/1980 a 13/03/1982; a RSSSF só tem os jogos do Cahaya Kita (fonte: o jornal Pikiran Rakyat); Bintang Timur: -1 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1983/84: dois grupos regionais de 9 (Wilayah Barat e Timur), dois grupos de 4 no "8 Besar", semifinais, 3º lugar e final; a RSSSF só tem os jogos do mata-mata; primeira fase: a RSSSF só tem a lista dos clubes de cada grupo (sem resultados nem ordem; o "*" marca os classificados); segunda fase: a RSSSF só tem a lista dos clubes de cada grupo (sem resultados nem ordem; o "*" marca os classificados); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); sem os resultados da fase (primeira fase, segunda fase): os classificados primeiro, na ordem da lista da página; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1984: o Yanita Utama foi dissolvido depois da temporada e substituído pelo Krama Yudha Tiga Berlian
- 1985: o Krama Yudha Tiga Berlian entrou no lugar do Yanita Utama, dissolvido
- 1986/87: o empate fora valia 2 pontos e o de casa 1 (RSSSF: "away draws yielded 2 points, home draws 1 point"): os pontos a mais de cada clube são os empates fora (entre parênteses na tabela da RSSSF); a RSSSF observa que os números do Tunas Inti e do NIAC Mitra somam 17 jogos; Arseto: +4 ponto(s) na tabela (RSSSF; punição ou bônus); Mitra Kukar: +1 ponto(s) na tabela (RSSSF; punição ou bônus); Makassar Utama: +2 ponto(s) na tabela (RSSSF; punição ou bônus); Semen Padang: +1 ponto(s) na tabela (RSSSF; punição ou bônus); Warna Agung: +3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1987/88: Bandung Raya: -1 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1990: de 7 de janeiro a 4 de agosto de 1990
- 1990/92: de 11/11/1990 a fevereiro de 1992; o Krama Yudha Tiga Berlian foi suspenso por três anos em 27/06/1991 e dissolvido em 08/07/1991, depois de 19 jogos (fica na tabela com eles); cinco pares com os dois jogos no mesmo mando na lista da RSSSF (BPD Jateng x Mataram Putra, Bentoel Galatama x Gresik United, Bontang x Gresik United, Deltras x Mitra Kukar, Gajah Mungkur Muria Tama x Arseto): um deles deve ter o mando trocado ou ter sido em campo neutro; sem outra fonte, ficam como na RSSSF (a tabela fecha com os jogos); o Barito Putra joga duas vezes em 24/02/1991 (Pelita Jaya 0-0 e Bandung Raya 0-1): uma das datas está errada, sem fonte que diga qual; 3 gol(s) com a grafia do jogador unificada no clube (D-313: A. Gamal -> A Gamal; hanafing -> Hanafing)
- 1992/93: Semen Padang: -2 ponto(s) na tabela (RSSSF; punição ou bônus); Putra Samarinda: -2 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1993/94: a última Galatama: dois grupos regionais (vitória valia 2 pontos), a fase final em turno único com os dois primeiros de cada (vitória valia 3) e a final; primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos); Bontang: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda; a fase de liga de tabela única, na ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1994/95: primeira Liga Indonesia (a Galatama e a Perserikatan juntas): dois grupos regionais de 17, o "8 Besar" em dois grupos de 4, semifinais e final; os dois Persib x Bandung Raya vêm com o Persib em casa (1-1 em 08/01/1995 e 0-0 em 25/06/1995): sem outra fonte, ficam como na RSSSF; a tabela da Wikipédia dá 1 gol a menos contra o PSIR e 1 a menos a favor do PSIM do que a da RSSSF (que fecha com os jogos, com o PSIM 2-0 PSIR dado, "awarded 2-0"); primeira fase, grupo oeste: 271 dos 272 jogos na RSSSF; Persija Jakarta: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); PSIR Rembang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1995/96: dois grupos regionais, o "Final 12" em três grupos de 4, semifinais e final; primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos); Bontang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Persma Manado: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Barito Putera: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1996/97: três grupos regionais, o "Final 12" em três grupos de 4 (os campeões e o melhor 2º nas semifinais), semifinais e final; primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo centro: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos); PSB Bogor: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Persija Jakarta: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1997/98: o Bandung Raya não jogou (problemas financeiros); primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo centro: só a tabela (a RSSSF não tem os jogos); primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos); classificação: cada fase, da última para a primeira, pela posição no grupo e pelos pontos; sem campeão: campeonato interrompido em 25/05/1998 pelo comandante das Forças Armadas, pela crise no país (RSSSF: "season not finished"); a classificação é a tabela no momento da parada; artilheiro: sem (D-324, uma fonte só): a RSSSF (indo98) dá "Topscorer overall: Kurniawan DY (Pelita Jakarta?) 20 goals (18 matches)"; o artigo da temporada na Wikipédia en cita a própria RSSSF, a lista de campeões da en não dá artilheiro ("Competition abandoned") e a busca não achou outra fonte
- 1998/99: PSB, Arseto, Mitra Surabaya e Bandung Raya desistiram antes do começo; cinco grupos na primeira fase, dois grupos de 5 na segunda, semifinais e final; a repescagem do rebaixamento fica de fora (o Persita e o Persikabo perderam e caíram; o Persiba caiu direto); grupo A: o PSP x Persiraja foi dado ao PSP por 3-0 ("PSP awd Persiraja [awarded 3-0; Persiraja deducted 3 points]"); a tabela da RSSSF (igual à da Wikipédia) conta os gols do 3-0, mas põe o jogo como empate (PSP 1-5-4 e 8 pontos, Persiraja 1-4-5): fica o placar dado, e a classificação é a da tabela; o PSM joga duas vezes em 29/11/1998 (Persipura 2-1 e Persiba 2-1): uma das datas está errada, sem fonte que diga qual; Persikab Bandung: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Persiraja Banda Aceh: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1999/00: os jogos da RSSSF não fechavam a tabela dela em 10 clubes, sempre por 1 gol (a tabela da Wikipédia é igual à da RSSSF): 4 placares corrigidos pelo Arsip Sepakbola Indonesia, que dá os autores (RSSSF_CORRIGE; fecham o Persijatim, o PSPS, o Semen Padang e o Putra Samarinda); ficam 6 clubes com 1 gol de diferença (gols contra do Medan Jaya, gols pró do Persiraja, Pelita Jaya, gols contra do Persipura, Barito Putera, Gresik United), sem fonte que diga o jogo (o ogol não tem os jogos, a Wikipédia não tem a matriz, o Arsip dá o mesmo placar da RSSSF nos outros); ficam os jogos e a tabela da RSSSF; Bontang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2001: o Putra Samarinda desistiu depois de 22 jogos e os resultados do segundo turno dele foram anulados (fica na tabela com os 13 jogos do primeiro turno); o Gelora Dewata mudou de Denpasar para Sidoarjo depois de 5 rodadas (Gelora Delta Putra, depois Deltras); o Persema jogou o segundo turno como Malang United; Persma Manado: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata); 7 gol(s) com a grafia do jogador unificada no clube (D-313: Anjar J.W -> Anjar JW; Carlos De Mello -> Carlos de Mello; Filipe A Cortez -> Filipe A. Cortez; Komang mariawan -> Komang Mariawan; M. Yusuf -> M Yusuf; Oumluc Junior -> Oum Luc Junior)
- 2002: Persebaya Surabaya: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata); 3 gol(s) com a grafia do jogador unificada no clube (D-313: A. Noval -> A Noval; Arilson de Oliveira -> Arilson De Oliveira; Eduard Ivak Dalam -> Eduard Ivakdalam)
- 2003: 9 gol(s) com a grafia do jogador unificada no clube (D-313: Anderson Da Silva -> Anderson da Silva; Deca dos Santos -> Deca Dos Santos; Eduard Ivak Dalam -> Eduard Ivakdalam; Jefri Dwihadi -> Jefri Dwi Hadi; Kurniawan DY -> Kurniawan D.Y; M Jainal Ichwan -> M. Jainal Ichwan; Nur'kholik -> Nur Kholik; Nurkholiq -> Nur Kholiq)
- 2004: o PSPS, o Pelita Jaya e o Deltras caíram no campo, mas a PSSI anulou o rebaixamento em 30/01/2005 e ampliou a liga para 28 clubes em 2005: ficam sem a marca de rebaixado (D-290); 10 gol(s) com a grafia do jogador unificada no clube (D-313: Agus Rianto -> Agusrianto; Cristián Carrasco -> Cristian Carrasco; David Da Rocha -> David da Rocha; Kleber dos Santos -> Kleber Dos Santos; Kurniawan DY -> Kurniawan D.Y; M.Eksan -> M. Eksan; M.Iqbal -> M. Iqbal; Salim Alidrus -> Salim Al Idrus)
- 2005: primeira fase, grupo leste: 181 dos 182 jogos na RSSSF; Persibom Bolaang Mongondow: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata); 18 gol(s) com a grafia do jogador unificada no clube (D-313: Adrián Colombo -> Adrian Colombo; Cristian Carrasco -> Cristián Carrasco; EP Benson -> E.P. Benson; Emmanuel De Porras -> Emmanuel de Porras; Gustavo Hernán Ortiz -> Gustavo Hernan Ortiz; Jose Carlos da Silva -> Jose Carlos Da Silva; M.Eksan -> M. Eksan; M.Iksan -> M. Iksan; M.Kamri -> M. Kamri; M.Ridwan -> M. Ridwan; Rubén Cecco -> Ruben Cecco)
- 2006: classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata); 9 gol(s) com a grafia do jogador unificada no clube (D-313: Emmanuel De Porras -> Emmanuel de Porras; GH Ortiz -> G.H. Ortiz; M Ansori -> M. Ansori; Marcio Souza Da Silva -> Marcio Souza da Silva)
- 2007: de fevereiro de 2007 a fevereiro de 2008 (a Wikipédia chama de 2007-08); as semifinais e a final foram adiadas pela morte do ex-presidente Soeharto, e a final foi jogada de portões fechados em Soreang; a temporada de transição para a Indonesia Super League (2008/09): os 9 primeiros de cada grupo iam para ela, e os 18 que ficaram fora (os 16 de baixo e o Persiter e o Persmin, que desistiram ou foram excluídos; entraram o PSIS e o PKT) contam como rebaixados (D-290), porque a Divisi Utama passou a ser a 2ª divisão; classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2008/09: o ogol dá outros placares em 17 jogos, quase todos das duas últimas rodadas (junho de 2009); a RSSSF e a matriz da Wikipédia batem nos 306 jogos e fecham a tabela: ficam os da RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 10 gol(s) com a grafia do jogador unificada no clube (D-313: Anouré Richard Obiora -> Anoure Richard Obiora; Benoit Jean Guy Lumineau -> Benoît Jean Guy Lumineau; Bienvenue Dieudonné Nnengué -> Bienvenue Dieudonne Nnengue; Esteban Javier Guillen Tejera -> ESteban Javier Guillen Tejera; Julio Gabriel López Venegas -> Julio Gabriel Lopez Venegas; Julio Gabriel López venegas -> Julio Gabriel Lopez Venegas; Serge Emaleu Ngomgoué -> Serge Emaleu Ngomgoue)
- 2009/10: Persela Lamongan x Pelita Jaya (2009-10-11): placar da RSSSF e da Wikipédia (o ogol dá 1-0); Persiba Balikpapan x Sriwijaya (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 2-0); Persebaya Surabaya x Bontang (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 2-1); Persema Malang x Persija Jakarta (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 1-2); Putra Samarinda x Persiba Balikpapan (2009-11-08): placar da RSSSF e da Wikipédia (o ogol dá 1-2); Persiwa Wamena x PSPS Pekanbaru (2009-12-16): placar da RSSSF e da Wikipédia (o ogol dá 0-1); PSPS Pekanbaru x Pelita Jaya (2009-12-20): placar da RSSSF e da Wikipédia (o ogol dá 1-0); Bontang x Persib Bandung (2010-01-16): placar da RSSSF e da Wikipédia (o ogol dá 0-0); Persebaya Surabaya x Persema Malang (2010-01-20): placar da RSSSF e da Wikipédia (o ogol dá 2-0); Persitara Jakarta Utara x Persija Jakarta (2010-03-07): placar da RSSSF e da Wikipédia (o ogol dá 0-0); Persipura Jayapura x PSM Makassar (2010-05-08): placar da RSSSF e da Wikipédia (o ogol dá 3-1); 5 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); o nome "Hilton Mauro Moreira" vinha com um caractere de controle da página (tirado); 13 gol(s) com a grafia do jogador unificada no clube (D-313: Alberto Goncalves Da Costa -> Alberto Goncalves da Costa; Anderson da Silva -> Anderson Da Silva; Danillo Fernando Bueno de Almeida -> Danillo Fernando Bueno De Almeida; Evaldo Silva De Assis -> Evaldo Silva de Assis; M.Isnaini -> M. Isnaini; Mohd. Noh Alam Shah bin Kamarezaman -> Mohd. Noh Alam Shah Bin Kamarezaman)
- 2010/11: o PSM, o Persema e o Persibo saíram da liga antes do começo e foram para a Liga Primer Indonesia (RSSSF indo2011: "three clubs ... withdrew from the league and entered the Liga Primer Indonesia instead"; a Wikipédia id dá os três com 0 jogos); o Bontang perdeu a repescagem para o Persidafon e caiu; a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia em inglês (195) e os 15 que ela não tem, pelo site da PT Liga Indonesia (o placar igual ao da matriz em indonésio); a data de todos é a do site; os 210 fecham a tabela da RSSSF nos 15 clubes; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), com a data do site da PT Liga Indonesia (liga-indonesia.co.id, cópia do Internet Archive); 15 jogo(s) que a matriz em inglês não tem, pelo site (o placar confere com a matriz da Wikipédia em indonésio)
- 2011/12: dualismo de 2011 a 2013: a ISL (esta, a que a RSSSF conta como 1ª divisão, com o Sriwijaya campeão) correu ao lado da LPI (Liga Prima Indonesia, reconhecida pela PSSI na época), que teve o Semen Padang como campeão e o Persebaya 1927 como vice; a LPI fica fora do pacote; a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia, com a data do site da PT Liga Indonesia (a mesma do transfermarkt nos 306); Persela Lamongan x Gresik United fica com o 6-1 do site, que fecha a tabela da RSSSF (a matriz e o transfermarkt dão 6-2); a matriz, o site e o transfermarkt dão Persiwa Wamena 4-1 e 0-0 com o PSAP Sigli, e a tabela da RSSSF tem 1 gol a menos a favor e contra nos dois (59-41 e 32-65): fica o placar das três fontes, e a classificação é a da RSSSF; Persela Lamongan x Gresik United: placar do site da PT Liga Indonesia (6-1; a matriz da Wikipédia dá 6-2, o transfermarkt 6-2), que fecha a tabela da RSSSF; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), com a data do site da PT Liga Indonesia (liga-indonesia.co.id, cópia do Internet Archive), a mesma do transfermarkt em 306 jogos
- 2013: dualismo: a LPI de 2013, reconhecida pela PSSI, não terminou; vale a ISL (RSSSF)
- 2014: Bhayangkara: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2015: sem campeão: campeonato abandonado depois de 2 rodadas, quando o governo proibiu a PSSI de organizar competições (a FIFA suspendeu a Indonésia; RSSSF: "season abandoned due to government interference"); a classificação é a tabela no momento do abandono
- 2016: edição não oficial: o Torabika Soccer Championship de 2016, organizado no lugar da liga enquanto a Indonésia estava suspensa pela FIFA, não conta como campeonato oficial para a federação (PSSI) nem para a Wikipédia (a Persipura tem "oficialmente 4" títulos); a RSSSF conta o título: edição não oficial, com aviso e sem contar título, como a D-53 B do Japão; Torabika Soccer Championship, organizado no lugar da liga enquanto a Indonésia estava suspensa pela FIFA; a matriz da Wikipédia dá Persela 3-3 Semen Padang (08/10/2016) e Perseru 2-0 Persiba Balikpapan (06/12/2016); a RSSSF dá 0-0 e 3-0, que fecham a tabela dela: ficam os da RSSSF
- 2017: a tabela da Wikipédia dá 2 gols a mais ao Persija, 2 a mais contra o Persib e 1 a menos contra o Semen Padang do que a da RSSSF, que fecha com os jogos (a matriz da Wikipédia bate com a RSSSF nos 303 jogos dela); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: Persebaya Surabaya x Persib Bandung (2019-10-23): placar da RSSSF e da Wikipédia (o ogol dá 0-0); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2020: anulada pela PSSI em janeiro de 2021, depois de 3 rodadas (o ogol lista os outros jogos como "ANU", que não entram); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; sem campeão: campeonato abandonado depois de 3 rodadas, pela pandemia de covid-19, e anulado em janeiro de 2021 (RSSSF: "season abandoned due to Covid-19 pandemic"); a classificação é a tabela no momento do abandono
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Persipura Jayapura: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: fase regular em turno e returno e a "Championship Series" com os 4 primeiros (semifinais e 3º lugar em ida e volta, final em ida e volta); a tabela da Wikipédia da fase regular dá 1 gol a menos ao Borneo Samarinda e 1 a menos contra o Bhayangkara do que a da RSSSF, que fecha com os jogos; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda; a fase de liga de tabela única, na ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; PSS Sleman: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2025/26: a Liga 1 passou a se chamar Super League; a matriz da Wikipédia dá PSM 0-2 Malut United (21/12/2025); a RSSSF e o ogol dão 0-1, que fecha a tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Persib Bandung: 5
- Persipura Jayapura: 5
- Mitra Kukar: 3
- Pelita Jaya: 3
- Yanita Utama: 2
- Krama Yudha Tiga Berlian: 2
- Arema: 2
- Persebaya Surabaya: 2
- PSM Makassar: 2
- Persija Jakarta: 2
- Persik Kediri: 2
- Sriwijaya: 2
- Bali United: 2
- Warna Agung: 1
- Arseto: 1
- Bandung Raya: 1
- PSIS Semarang: 1
- Gresik United: 1
- Bhayangkara: 1
- Sem campeão: 1997/98, 2015, 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1979/80 | Warna Agung | Jayakarta |
| 1980/82 | Mitra Kukar | Jayakarta |
| 1982/83 | Mitra Kukar | UMS 80 |
| 1983/84 | Yanita Utama | Mercu Buana |
| 1984 | Yanita Utama | UMS 80 |
| 1985 | Krama Yudha Tiga Berlian | Arseto |
| 1986/87 | Krama Yudha Tiga Berlian | Pelita Jaya |
| 1987/88 | Mitra Kukar | Pelita Jaya |
| 1988/89 | Pelita Jaya | Mitra Kukar |
| 1990 | Pelita Jaya | Krama Yudha Tiga Berlian |
| 1990/92 | Arseto | Bontang |
| 1992/93 | Arema | Bontang |
| 1993/94 | Pelita Jaya | Deltras |
| 1994/95 | Persib Bandung | Gresik United |
| 1995/96 | Bandung Raya | PSM Makassar |
| 1996/97 | Persebaya Surabaya | Bandung Raya |
| 1997/98 | — | — |
| 1998/99 | PSIS Semarang | Persebaya Surabaya |
| 1999/00 | PSM Makassar | Bontang |
| 2001 | Persija Jakarta | PSM Makassar |
| 2002 | Gresik United | Persita Tangerang |
| 2003 | Persik Kediri | PSM Makassar |
| 2004 | Persebaya Surabaya | PSM Makassar |
| 2005 | Persipura Jayapura | Persija Jakarta |
| 2006 | Persik Kediri | PSIS Semarang |
| 2007 | Sriwijaya | PSMS Medan |
| 2008/09 | Persipura Jayapura | Persiwa Wamena |
| 2009/10 | Arema | Persipura Jayapura |
| 2010/11 | Persipura Jayapura | Arema |
| 2011/12 | Sriwijaya | Persipura Jayapura |
| 2013 | Persipura Jayapura | Arema |
| 2014 | Persib Bandung | Persipura Jayapura |
| 2015 | — | — |
| 2016 | Persipura Jayapura | Arema |
| 2017 | Bhayangkara | Bali United |
| 2018 | Persija Jakarta | PSM Makassar |
| 2019 | Bali United | Persebaya Surabaya |
| 2020 | — | — |
| 2021/22 | Bali United | Persib Bandung |
| 2022/23 | PSM Makassar | Persija Jakarta |
| 2023/24 | Persib Bandung | Madura United |
| 2024/25 | Persib Bandung | Dewa United |
| 2025/26 | Persib Bandung | Borneo Samarinda |

**Rebaixados marcados na classificação:** 97 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: PSIS Semarang (4), PSMS Medan (4), Persebaya Surabaya (4), Semen Padang (4), PSIM Yogyakarta (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1980/82: Bintang Timur -1
- 1986/87: Arseto +4
- 1986/87: Mitra Kukar +1
- 1986/87: Makassar Utama +2
- 1986/87: Semen Padang +1
- 1986/87: Warna Agung +3
- 1987/88: Bandung Raya -1
- 1992/93: Semen Padang -2
- 1992/93: Putra Samarinda -2
- 1993/94: Bontang +1
- 1994/95: Persija Jakarta -3
- 1994/95: PSIR Rembang -3
- 1995/96: Bontang -3
- 1995/96: Persma Manado -3
- 1995/96: Barito Putera -3
- 1996/97: PSB Bogor -3
- 1996/97: Persija Jakarta -3
- 1998/99: Persikab Bandung -3
- 1998/99: Persiraja Banda Aceh -3
- 1999/00: Bontang -3
- 2001: Persma Manado -3
- 2002: Persebaya Surabaya -3
- 2005: Persibom Bolaang Mongondow -3
- 2014: Bhayangkara -3
- 2021/22: Persipura Jayapura -3
- 2024/25: PSS Sleman -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/idn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 14)

- **1995/96 · 1:** «Date : 6-10-1996 
Stadium : Utama Senayan, Jakarta
Att: 50,000 
Team :  PSM 0 - Bandung Raya 2
Scorer : Peri Sandria (3'), Rafni Kotari (11')» → «[Oct 6, 1996]
PSM                  0-2 Mastrans Bandung Raya
  [Peri Sandria 3, Rafni Kotari 11. Att: 50,000]»: a final vem em ficha ("Team :  PSM 0 - Bandung Raya 2", "Scorer : Peri Sandria (3'), Rafni Kotari (11')"), sem a linha do jogo: vira a linha do jogo, com a data, os autores e o público
- **1990/92 · 1:** «18/11/1990
Perkesa Mataram    0-0     Aceh Putra» → «[date?]
Perkesa Mataram    0-0     Aceh Putra»: a 2ª rodada vem com duas datas "18/11/1990": na segunda, Perkesa Mataram, Medan Jaya, Aceh Putra, Arseto, Semen Padang e Barito Putra jogariam duas vezes no mesmo dia; os jogos da segunda ficam sem a data (entre 18/11 e 22/11/1990)
- **2008/09 · 1:** «Rigobert Salomon G: Bengondo» → «Rigobert Salomon G. Bengondo»: dois-pontos no lugar do ponto no nome do autor
- **1994/95 · 1:** «[May 22]
Barito Putra      vs PSM               1-0 [remaining time]» → «»: o Barito Putra x PSM abandonado em 21/05/1995 (1-0) e completado em 22/05 ("remaining time", 1-0) foi jogado de novo em 17/07, em Gresik (2-1): a tabela final da RSSSF só conta o de 17/07 (com o de 22/05, o Barito e o PSM ficavam com 33 jogos, e as tabelas dos dois só fecham sem ele)
- **2001 · 1:** «Persma         1-1 Pelita 
  [Roland T 85; Matius Warinusa 75]
  [Persma used 4 substitutes; match apparently awarded 1-4 and Persma had
   3 points deducted]» → «Persma         1-1 Pelita         [awarded 1-4: Persma used 4 substitutes; 3 points deducted]
  [Roland T 85; Matius Warinusa 75]»: Persma 1-1 Pelita (17/05/2001): a nota ("Persma used 4 substitutes; match apparently awarded 1-4") vem depois dos autores e não chegava ao jogo; com o 1-4 dado, as tabelas dos dois fecham com a da RSSSF
- **2007 · 1:** «Persita       1-1 Persma» → «Persita       1-1 Persema»: 20/10/2007: "Persma" (Manado, do grupo leste) no lugar do "Persema" (Malang, do grupo oeste): é o único Persita x Persema que falta no grupo oeste, e a tabela dos dois fecha com ele
- **2006 · 1:** «PSIS          1-1 Arema
  [Hari Salisburi 85]» → «PSIS          1-0 Arema
  [Hari Salisburi 85]»: PSIS x Arema (22/01/2006): a lista dá 1-1, mas o colchete só tem um gol (Hari Salisburi, do PSIS, aos 85); com 1-0, as tabelas do Arema (13-8-5, 39-17) e do PSIS (13-5-8, 33-27) fecham com a da RSSSF e com a da Wikipédia
- **1998/99 · 1:** «24-2-99
Persipura    2-1 PSM 
Persema     3-2 PSIS» → «»: o fim da lista do grupo E repete o Persipura 2-1 PSM de 29/11/1998 e traz o Persema 3-2 PSIS de 24/02/1999, que é do grupo D e já está lá (a tabela de confrontos do grupo E tem um Persipura x PSM só)
- **1998/99 · 2:** «11-2-99
Persma      1-1 PSM» → «»: o Persma 1-1 PSM aparece em 11/02 e em 14/02/1999 (a tabela de confrontos tem um jogo só; fica o de 14/02, na rodada com os outros jogos)
- **1998/99 · 3:** «13-12-98
PKT         1-1 Persiba 
PSM         1-0 Persipura» → «13-12-98
PKT         1-1 Persiba»: o PSM 1-0 Persipura aparece em 08/11 e em 13/12/1998 (a tabela de confrontos do grupo E tem um jogo só; fica o de 08/11)
- **1998/99 · 4:** «2.Pelita Bakrie    10  6  2  3  14-» → «2.Pelita Bakrie    10  6  2  2  14-»: grupo central: a linha do Pelita Bakrie soma 11 jogos (6-2-3 em 10); os jogos dão 6-2-2, como a tabela da Wikipédia, e os pontos (20) também
- **2001 · 2:** «2.PSM (Makassar,Ujungpandang)    3   3  0  1   4-» → «2.PSM (Makassar,Ujungpandang)    3   2  0  1   4-»: segunda fase, grupo B: a linha do PSM soma 4 jogos (3-0-1 em 3); os jogos dão 2-0-1, como a tabela da Wikipédia, e os pontos (6) também
- **2002 · 1:** «PKT            awd Persebaya
  [Bambang Harsoyo 15]
  [abandoned at 0-1 in 18' after Persebaya walked off in protest to a second yellow
   card against Bambang Harsoyo; match awarded 3-1 to PKT]» → «PKT            0-1 Persebaya      [abandoned at 0-1 in 18', Persebaya walked off; awarded 3-1]
  [Bambang Harsoyo 15]»: 24/01/2002, PKT x Persebaya: o "awd" sem o placar na linha e a nota ("match awarded 3-1 to PKT") duas linhas abaixo; o jogo não era lido (2º parecer da revisão, IDN1-010; RSSSF_CORRIGE põe o jogo no fim da temporada)
- **1999/00 · 1:** «Group B  
 1.Persikota» → «Final Table:
 1.Persikota»: a tabela do grupo Barat (oeste) do "Final-8" vem com o título "Group B"

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 12)

- **1979/80:** a lista da RSSSF não diz o mando: os dois Sari Bumi Raya x Jayakarta vêm com o Sari Bumi Raya em casa (0-2 em 28/10/1979 e em 20/01/1980) e outros cinco jogos, com o mando trocado; fica o mando da matriz de resultados da Wikipédia, que bate com a RSSSF nos 169 placares
- **1990/92:** cinco pares com os dois jogos no mesmo mando na lista da RSSSF (BPD Jateng x Mataram Putra, Bentoel Galatama x Gresik United, Bontang x Gresik United, Deltras x Mitra Kukar, Gajah Mungkur Muria Tama x Arseto): um deles deve ter o mando trocado ou ter sido em campo neutro; sem outra fonte, ficam como na RSSSF (a tabela fecha com os jogos); o Barito Putra joga duas vezes em 24/02/1991 (Pelita Jaya 0-0 e Bandung Raya 0-1): uma das datas está errada, sem fonte que diga qual
- **1994/95:** os dois Persib x Bandung Raya vêm com o Persib em casa (1-1 em 08/01/1995 e 0-0 em 25/06/1995): sem outra fonte, ficam como na RSSSF; a tabela da Wikipédia dá 1 gol a menos contra o PSIR e 1 a menos a favor do PSIM do que a da RSSSF (que fecha com os jogos, com o PSIM 2-0 PSIR dado, "awarded 2-0")
- **1998/99:** grupo A: o PSP x Persiraja foi dado ao PSP por 3-0 ("PSP awd Persiraja [awarded 3-0; Persiraja deducted 3 points]"); a tabela da RSSSF (igual à da Wikipédia) conta os gols do 3-0, mas põe o jogo como empate (PSP 1-5-4 e 8 pontos, Persiraja 1-4-5): fica o placar dado, e a classificação é a da tabela; o PSM joga duas vezes em 29/11/1998 (Persipura 2-1 e Persiba 2-1): uma das datas está errada, sem fonte que diga qual
- **1999/00:** os jogos da RSSSF não fechavam a tabela dela em 10 clubes, sempre por 1 gol (a tabela da Wikipédia é igual à da RSSSF): 4 placares corrigidos pelo Arsip Sepakbola Indonesia, que dá os autores (RSSSF_CORRIGE; fecham o Persijatim, o PSPS, o Semen Padang e o Putra Samarinda); ficam 6 clubes com 1 gol de diferença (gols contra do Medan Jaya, gols pró do Persiraja, Pelita Jaya, gols contra do Persipura, Barito Putera, Gresik United), sem fonte que diga o jogo (o ogol não tem os jogos, a Wikipédia não tem a matriz, o Arsip dá o mesmo placar da RSSSF nos outros); ficam os jogos e a tabela da RSSSF
- **2008/09:** o ogol dá outros placares em 17 jogos, quase todos das duas últimas rodadas (junho de 2009); a RSSSF e a matriz da Wikipédia batem nos 306 jogos e fecham a tabela: ficam os da RSSSF
- **2011/12:** a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia, com a data do site da PT Liga Indonesia (a mesma do transfermarkt nos 306); Persela Lamongan x Gresik United fica com o 6-1 do site, que fecha a tabela da RSSSF (a matriz e o transfermarkt dão 6-2); a matriz, o site e o transfermarkt dão Persiwa Wamena 4-1 e 0-0 com o PSAP Sigli, e a tabela da RSSSF tem 1 gol a menos a favor e contra nos dois (59-41 e 32-65): fica o placar das três fontes, e a classificação é a da RSSSF
- **2010/11:** a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia em inglês (195) e os 15 que ela não tem, pelo site da PT Liga Indonesia (o placar igual ao da matriz em indonésio); a data de todos é a do site; os 210 fecham a tabela da RSSSF nos 15 clubes
- **2016:** a matriz da Wikipédia dá Persela 3-3 Semen Padang (08/10/2016) e Perseru 2-0 Persiba Balikpapan (06/12/2016); a RSSSF dá 0-0 e 3-0, que fecham a tabela dela: ficam os da RSSSF
- **2017:** a tabela da Wikipédia dá 2 gols a mais ao Persija, 2 a mais contra o Persib e 1 a menos contra o Semen Padang do que a da RSSSF, que fecha com os jogos (a matriz da Wikipédia bate com a RSSSF nos 303 jogos dela)
- **2023/24:** a tabela da Wikipédia da fase regular dá 1 gol a menos ao Borneo Samarinda e 1 a menos contra o Bhayangkara do que a da RSSSF, que fecha com os jogos
- **2025/26:** a matriz da Wikipédia dá PSM 0-2 Malut United (21/12/2025); a RSSSF e o ogol dão 0-1, que fecha a tabela

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 1)

- **2010/11 · PSPS Pekanbaru · Persiwa Wamena:** [gm = 0, gv = 3, campo = None] jogo não realizado, dado ao Persiwa por 3-0 (nota da matriz da Wikipédia em inglês: "awarded to Persiwa by a score of 3-0 after PSPS were unable to conduct the match"; o site da PT Liga Indonesia dá 0-3, em 11/04/2011)

### Jogos da RSSSF corrigidos ou com divergência sem terceira fonte (com a prova) (`RSSSF_CORRIGE`, 9)

- **1999/00 · Persikota Tangerang · Bontang · 2000-07-20:** [gm = 0, gv = 0, pm = 3, pv = 4, prorrogacao = True] a RSSSF dá "Persikota 3-4 Pupuk Kaltim", que são os pênaltis: 0-0 na prorrogação e 3-4 nos pênaltis (Wikipédia en 1999-2000: "Persikota 0 (3) x Pupuk Kaltim (pen.) 0 (4)"; Arsip: "Persikota Tangerang 0-0 Pupuk Kaltim (p.w., 3-4 pen.)", com os cobradores)
- **1999/00 · Persijatim · Medan Jaya · 2000-01-16:** [gm = 7, gv = 0] a RSSSF dá 7-1; o Arsip dá 7-0, com os 7 autores (Michael Pao 13 e 17, Abdul Manan 53, Rochy Putiray 60 e 78...), e com ele fecham os gols contra do Persijatim na tabela da RSSSF (27)
- **1999/00 · Persipura Jayapura · Putra Samarinda · 2000-03-29:** [gm = 2, gv = 0] a RSSSF dá 2-1; o Arsip dá 2-0, com os autores (Albert Yom 18, Urbanus Kwaub 67), e com ele fecham os gols pró do Putra Samarinda na tabela da RSSSF (28)
- **1999/00 · Persiraja Banda Aceh · PSPS Pekanbaru · 2000-05-28:** [gm = 4, gv = 1] a RSSSF dá 4-0; o Arsip dá 4-1, com os autores (Oum Luc Junior 6, Ismed Sofyan 19, Ebanda Timothy 74 e 86; Mourmada Marco 73), e com ele fecham os gols pró do PSPS (41) e os gols contra do Persiraja (33) na tabela da RSSSF
- **1999/00 · Semen Padang · Medan Jaya · 2000-06-07:** [gm = 9, gv = 1] a RSSSF dá 9-0; o Arsip dá 9-1, com os autores (Purwanto 4, Suwarno 2, Elie Aiboy, Agus Rianto, Effendi Ibrahim; Didi Firmansyah 84), e com ele fecham os gols contra do Semen Padang (20) e os gols pró do Medan Jaya (19) na tabela da RSSSF
- **1999/00 · PSIM Yogyakarta · PSIS Semarang · 2000-02-05:** [data = 2000-03-05] a RSSSF dá 05/02/2000, mas o PSIM joga em Bontang (PKT 6-1 PSIM) e o PSIS em Samarinda (Pusam 0-0 PSIS) no dia seguinte; o Arsip dá "5 Maret 2000 - Stadion Mandala Krida, Yogyakarta" (o mês errado na RSSSF)
- **2002 · PSIS Semarang · Persebaya Surabaya · 2002-01-21:** [data = 2002-02-21] a RSSSF dá "[Jan 21]" no meio da rodada 8 (entre 20/02 e a rodada 9, de 24/02), e o PSIS já tinha jogado em 20/01; o Arsip dá "21 Februari 2002 - Stadion Jatidiri, Semarang" (o mês errado na RSSSF)
- **2002 · Bontang · Persebaya Surabaya · 2002-01-24:** [fim = True] jogo que faltava (a linha da RSSSF, "PKT awd Persebaya", com a nota nas linhas de baixo, não era lida): o Persebaya saiu de campo aos 18', perdendo por 0-1 (Bambang Harsoyo 15), em protesto contra a expulsão de Bambang Harsoyo; a PSSI deu o jogo ao PKT por 3-1 e tirou 3 pontos do Persebaya (RSSSF indo02; Arsip 2002, nota 7); com ele fecham as tabelas do Bontang e do Persebaya
- **2023/24 · Persik Kediri · Borneo Samarinda · 2023-07-02:** [data = 2023-07-03] a RSSSF dá 02/07/2023; o ogol e o transfermarkt dão 03/07/2023

### Identidade dos clubes

Regras em `coleta/idn-1/clubes_idn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga indonésia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o do artigo do clube na Wikipédia em inglês, sem "F.C." e sem o patrocinador do ano ("Persib Bandung",
"PSM Makassar", "Arema", "Bali United"); os da Galatama sem artigo, como a RSSSF ("Warna Agung", "Jayakarta"). A RSSSF
escreve o nome curto com a cidade entre parênteses ("Persib (Bandung)", "PSIS (Semarang)") e as listas das rodadas
abreviam ("Persija P", "Semen P", "Pupuk K", "PSM Ujungp."): a chave tira os acentos, a cidade entre parênteses (menos
em "Persiba (Bantul)") e o "FC".

Identidade (regra D-29 a: (1) mudança de cidade do mesmo clube = mesmo clube; (2) compra de vaga ou de franquia que
cria time novo, e refundação = outro clube; (3) troca só de nome na mesma cidade = mesmo clube; (4) fusão = continuação
quando o clube resultante assume a história de um dos dois). Do agente, pelos artigos dos clubes na Wikipédia em inglês
e em indonésio (data/coleta/idn-1/wikipedia/clubes/, consulta de 23/12/2026) e pelas notas da RSSSF; como critério, a
compra seguida de nome novo e de data de fundação nova ("founded 2015") é time novo (2); a compra do clube que guarda o
nome ou a fundação antiga é o mesmo clube (1):
- mudança de cidade, o mesmo clube: Mitra Kukar = NIAC Mitra (Surabaya, 1979) = Mitra (1990/92) = Mitra Surabaya (até
  1999) = Mitra Kalteng Putra (Palangkaraya) = Mitra Kukar (Tenggarong; o artigo: "founded in 1979 as NIAC Mitra"; o
  dono novo comprou o clube em 2005); Mataram Putra = Perkesa '78 (Bogor, 1978) = Perkesa Utama/Perkesa 78 (Sidoarjo,
  1980) = Perkesa Mataram (Yogyakarta, 1987) = Mataram Putra (1992) = Mataram Indocement (1994) = Indocement Putra
  Cirebon (1997; o artigo da Wikipédia em indonésio); Yanita Utama = Jaka Utama (Tanjungkarang, Lampung, 1979; comprado
  por um empresário de Bogor e renomeado em 1983); Krama Yudha Tiga Berlian (Palembang, 1985; Bekasi em 1990; dissolvido
  em julho de 1991, no meio da Galatama 1990/92); Arseto (Jakarta, 1978; Solo em 1983); Sari Bumi Raya (Bandung;
  Yogyakarta em 1980); Warna Agung (Jakarta; Bengkulu de 1986 a 1989); Deltras = Gelora Dewata '89 (Denpasar, 1989) =
  Gelora Delta Putra (Sidoarjo, 2001) = Deltras/Delta Putra Sidoarjo; Pelita Jaya (Jakarta, 1986) = Pelita Mastrans (1997)
  = Pelita Jakarta = Pelita Bakrie (1998) = Pelita Solo (2000) = Pelita Krakatau Steel (Cilegon, 2002) = Pelita Jaya
  Purwakarta (2006) = Pelita Jabar (Bandung, 2008) = Pelita Jaya Karawang/Jawa Barat (2009) = Pelita Bandung Raya (2012) =
  Persipasi Bandung Raya (Bekasi, 2015); Persijatim (Jakarta Timur) = Jakarta FC (2001) = Persijatim Solo FC (Solo, 2002;
  "Solo FC" na RSSSF de 2003); Persegi (Gianyar; Mojokerto em 2006; Bali em 2007, Persegi Bali FC: RSSSF "Persegi
  relocated from Gianyar to Mojokerto", "relocated again for 2007"); Badak Lampung = Perseru Serui (Serui, 1970; comprado
  e levado para Bandar Lampung em 2019, o artigo: "established in 1970 as Perseru Serui"); Bhayangkara (Surabaya, 2016;
  Bekasi em 2017; Jakarta de 2018 a 2023/24; Bandar Lampung em 2025/26);
- troca de nome, o mesmo clube: Bontang = Pupuk Kaltim = PKT Bontang (1988; "Bontang FC" em 2009); Putra Samarinda =
  Putra Mahakam (Samarinda, 1989, "Pusam") = Persisam Putra Samarinda (2003: a fusão com o Persisam usou a licença e o nome
  do Pusam, e o clube voltou a se chamar Putra Samarinda em 2014); Arema = Arema Malang = Arema Indonesia (a da ISL) =
  Arema Cronus = Arema FC (as duas facções de 2011-2015 se juntaram como Arema Cronus em 2016; a da ISL é a que fica);
  Assyabaab = ASGG (Assyabaab Salim Grup Galatama) = ASGS = Assyabaab SGS; Palu Putra = Palu Iradat Putra; Bandung Raya =
  Mastrans Bandung Raya (1995/96); Persema Malang = Malang United (2001, depois da metade do campeonato); Persikabo 1973 =
  PS TNI (2015) = PS TIRA (Bantul, 2018) = TIRA-Persikabo (Bogor, 2019, a fusão com o Persikabo de 1973, que manteve a
  vaga e o clube do PS TIRA) = Persikabo 1973 (2020); Gresik United = Persegres Gresik United (2016-2017); Persepam Madura
  Utama = Persepam Madura United (2013-2014);
- fusão que continua um clube (regra 4): Gresik United = Petrokimia Putra (Gresik, 20/05/1988; "Petrokimia (Gresik)" em
  2005, o campeão de 2002): em dezembro de 2005 o Petrokimia "meleburkan diri dengan Persegres Gresik menjadi ... Gresik
  United" (a id, "PS Petrokimia Putra Gresik"; a liga, ligaindonesia.com de 22/11/2005, "Petrokimia-Persegres Merger",
  web.archive.org/web/20141204190651/...), e o Gresik United assume a história do Petrokimia: a id "Gresik United FC"
  diz "founded 20 Mei 1988 sebagai Petrokimia Gresik" e começa a história no Petrokimia, com o título de 2002; a en,
  "The club was founded as Petrokimia Putra Gresik, which was established on 20 May 1988", conta em Honours "Liga
  Indonesia Premier Division Champions (1): 2002"; o apelido "Kebo Giras" é o do Petrokimia. A frase "established to
  replace" os dois e o infobox da en com "2005" ficam como contraponto; a RSSSF conta os dois à parte (decisão do
  Guilherme de 24/12/2026). O Persegres Gresik continua à parte (o Gresik United não assume a história dele);
- outro clube (compra de vaga ou de franquia, refundação): Krama Yudha Tiga Berlian ≠ Yanita Utama (RSSSF: "replaced
  champions Yanita Utama, who had been dissolved"); Sriwijaya (Palembang, fundado em 23/10/2004, quando o governo de
  Sumatra do Sul comprou o Persijatim Solo) ≠ Persijatim (o artigo do Sriwijaya diz "historically founded in 1976 as
  Persijatim"; conferido em 24/12/2026: a en, "founded on 23 October 2004 ... after the Government of South Sumatra ...
  bought the debt-ridden Persijatim Solo FC", e a id, "dibeli oleh Pemerintah Provinsi Sumatera Selatan dan diganti
  namanya": dono novo, cidade nova e fundação nova, regra 2); Bali United (fundado em 14/02/2015, com a compra do Putra
  Samarinda e a mudança para Gianyar) ≠ Putra Samarinda (conferido em 24/12/2026: a en, "established on 14 February 2015
  following the acquisition of Putra Samarinda", "sold the club to businessman Pieter Tanuri", e a id, "diambil alih"
  com a empresa nova PT Bali Bintang Sejahtera: dono, empresa e cidade novos, regra 2); Madura United (2016, com a
  compra do Persipasi Bandung Raya e a mudança para Pamekasan: "the current form of the club was established on 10
  January 2016") ≠ Pelita Jaya (conferido em 24/12/2026: a id diz que em 10/01/2016 o dono do Persipasi Bandung Raya
  "menjual lisensi klubnya" (vendeu a licença do clube) a Achsanul Qosasi: compra de vaga, regra 2; o artigo en conta
  os 3 títulos da Galatama do Pelita no Madura, a linhagem que o clube reivindica); Borneo Samarinda
  (Pusamania Borneo, 2014, com a vaga comprada do Perseba Bangkalan) ≠ Putra Samarinda; Bhayangkara (a facção que comprou
  o Persikubar em 2010 e jogou a ISL de 2014 e 2015 como "Persebaya"; Bonek FC, Surabaya United, Bhayangkara Surabaya
  United em 2016) ≠ Persebaya Surabaya (o de 1927, reconhecido pela PSSI em 2017); Persikabo 1973 (o PS TNI comprou o
  Persiram Raja Ampat em 2016; conferido em 24/12/2026: a id, "guna mendapatkan lisensi klub sepak bola profesional,
  klub PS TNI secara resmi mengakuisisi Persiram Raja Ampat" (para ter a licença profissional, o PS TNI, fundado em
  2015, comprou o Persiram), e a en, "acquired Persiram Raja Ampat ... for a cost of 17 billion rupiah": compra de
  vaga, regra 2) ≠ Persiram Raja Ampat; Persikabo Bogor (o de 1973, até 2007 na 1ª divisão) ≠ Persikabo
  1973; Gresik United (a fusão de 2005 do Petrokimia Putra com o Persegres, que continua o Petrokimia) ≠ Persegres
  Gresik; Persiba Bantul ≠ Persiba Balikpapan.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Perserikatan amadora (1951 a 1993/94, das seleções das cidades, que corria ao lado da Galatama), a LPI rebelde (2011, 2011/12 e 2013), a Piala Liga, as copas, a 2ª divisão e as repescagens; 2026/27 (em andamento).
- **Edições sem jogos:** 9 (1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990, 1992/93, 1997/98).
- **Edições sem jogos** (9): 1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990, 1992/93, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Galatama: a RSSSF só tem a tabela final de 1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990 e 1992/93. De 1980/82 tem só os 34 jogos do Cahaya Kita; de 1983/84, só os participantes dos grupos e o mata-mata. A Wikipédia em indonésio só tem tabelas: as dos grupos de 1983/84 (da monografia de Erik Destiawan, 2010) não fecham no Wilayah Barat e no Grupo A, e a monografia não tem resultados. Resolveriam os jornais da época (Pikiran Rakyat, Kompas) ou um anuário da PSSI.
- Liga Indonesia: sem os jogos das primeiras fases de 1993/94, 1995/96, 1996/97 e 1997/98 (só as tabelas dos grupos). A Wikipédia em indonésio (artigos Divisi Utama), o transfermarkt (saisons vazias) e o ogol não têm os jogos; o site da PT Liga Indonesia no Internet Archive só tem de 2008 em diante. Resolveriam os jornais da época (Kompas, Pikiran Rakyat) ou o arquivo da PT Liga Indonesia.
- 1999/00: 10 clubes com 1 gol de diferença entre os jogos e a tabela da RSSSF. A tabela é igual nas Wikipédias em inglês e em indonésio, nenhuma das duas tem os jogos, e só a RSSSF tem a lista. Os mandos repetidos de 1990/92 e de 1994/95 e as datas duplicadas de 24/02/1991 e 29/11/1998 também precisam de uma terceira fonte (imprensa da época).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/idn-1.md`):

- RC5-645 (baixa) B pódio: 3º pela campanha com a semifinal, sem a conta na linha — 1998/99: O 3º está certo pela D-295 (a campanha com a semifinal, por jogo: PSMS 27 em 15 = 1,800 x Persija 23 em 13 = 1,769; indo99 'Persebaya 1-1 PSMS [aet, 4-2 pen]', 'Persija Pusat 0-1 PSIS'); a kuw-1 1998/99 já escreve a cont
- RC5-646 (baixa) D artilheiros da Galatama: a lista da en cita o Arsip; a id diverge — 1983/84; 1985; 1986/87; 1992/93: A seção Galatama da 'List of Indonesian football champions' tem como fonte a RSSSF indochamp e a página Galatama do Arsip (data/coleta/idn-1/wikipedia/en_campeoes.txt, linha 265): em 1983/84, 1985, 1986/87 e 1992/93 as '

## 10. Arquivos e comandos

Código em `coleta/idn-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga indonésia ("liga-indonesia", id 629) para data/coleta/idn-1/ogol/: a página da competição |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga indonésia para data/coleta/idn-1/rsssf/: as listas de campeões (indochamp.html, os |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/idn-1/wikipedia/ (wikitexto, action=raw; redirecionamento seguido): |
| `campeoes.py` | Campeão e vice de cada temporada da liga indonésia pela lista da RSSSF (data/coleta/idn-1/rsssf/indochamp.html, "List |
| `clubes_idn.py` | Identidade dos clubes da liga indonésia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `edicoes.py` | As 43 edições da 1ª divisão da Indonésia (escopo aprovado pelo Guilherme em 23/12/2026, opção A): a página da RSSSF de |
| `explicacoes.py` | Correções e casos especiais da liga indonésia, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga indonésia, já com o nome de exibição dos clubes (clubes_idn.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Indonésio (idn-1) em data/coleta/idn-1/pacote/. Cópia adaptada do coleta/vie-1/importar.py. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga indonésia (data/coleta/idn-1/rsssf/, pasta tablesi/ da RSSSF; a página de cada |
| `parte2.py` | Temporadas da liga indonésia em fases, pela página da RSSSF. Cópia adaptada do coleta/vie-1/parte2.py (o mesmo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/idn-1.md) a partir do pacote e de data/coleta/idn-1/conferencia_detalhe.json. |
| `site_liga.py` | Jogos da ISL de 2010/11 e 2011/12 pelo site da PT Liga Indonesia (liga-indonesia.co.id, fora do ar; as cópias do |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/idn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-idn-1/`.
- Pacote: `data/coleta/idn-1/pacote/`; relatório: `docs/coleta/idn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/idn-1/baixar_ogol.py
python coleta/idn-1/baixar_rsssf.py
python coleta/idn-1/baixar_wikipedia.py
python coleta/idn-1/importar.py
python coleta/idn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py idn-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


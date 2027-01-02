# Campeonato Indonésio (1ª divisão) — coleta de dados

Gerado por `python coleta/idn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/idn-1/pacote/`.

**Edições:** 43. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1979/80 a 2025/26, as 43 edições da lista
de campeões da RSSSF, `indochamp.html`): a Galatama (13, de 1979/80 a 1993/94, a liga semiprofissional de clubes), a Liga
Indonesia (13, de 1994/95 a 2007), a Indonesia Super League (7, de 2008/09 a 2015), o Torabika Soccer Championship de 2016
(edição não oficial, `oficial` = "não", sem contar título, como a D-53 B do Japão) e a Liga 1, Super League desde 2025/26
(9, de 2017 a 2025/26). 2011/12: vale a ISL (Sriwijaya, como a RSSSF); a LPI (Semen Padang campeão) fica só na
observação. Sem campeão: 1997/98 (interrompida em 25/05/1998), 2015 (abandonada) e 2020 (anulada), com a tabela da parada.
Campeão e vice: a lista da RSSSF. Títulos (sem 2016): Persib Bandung 5, Persipura Jayapura 4, Mitra Kukar 3, Pelita Jaya 3, Yanita Utama 2, Krama Yudha Tiga Berlian 2, Arema 2, Persebaya Surabaya 2, PSM Makassar 2, Persija Jakarta 2, Persik Kediri 2, Sriwijaya 2, Bali United 2, Warna Agung 1, Arseto 1, Bandung Raya 1, PSIS Semarang 1, Gresik United 1, Bhayangkara 1.

**Fora do pacote:** a Perserikatan amadora (1951 a 1993/94, das seleções das cidades, que corria ao lado da Galatama), a LPI
rebelde (2011, 2011/12 e 2013), a Piala Liga, as copas, a 2ª divisão e as repescagens; 2026/27 (em andamento).

**Fontes:** RSSSF (`data/coleta/idn-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela e as rodadas com
as datas; os autores na Galatama 1990/92, nas fases finais e de 2001 a 2009/10; a página de 1980/82 só com os jogos do
Cahaya Kita; 2010/11 e 2011/12 só com a tabela; várias Galatamas só com a tabela final); ogol (competição
"liga-indonesia", id 629: jogos em 2008/09, 2009/10 e de 2017 em diante, `data/coleta/idn-1/ogol/` e
`data/cache/ogol-idn-1/`); Wikipédia em inglês (artigos das temporadas, com as tabelas dos grupos e, em 1979/80, 2004, de
2008/09 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/idn-1/wikipedia/clubes/`, e os da
Wikipédia em indonésio para três clubes da Galatama); o site da PT Liga Indonesia (liga-indonesia.co.id, fora do ar,
pelas cópias do Internet Archive de 14/07/2011 e 11/07/2012: a página "HASIL PERTANDINGAN" com todos os jogos de 2010/11
e de 2011/12, com a data e o placar; `coleta/idn-1/site_liga.py`, `data/coleta/idn-1/site_liga/`); o transfermarkt
(calendário de 2011/12, com a data e a rodada, `data/coleta/idn-1/transfermarkt/`); a matriz de resultados de 2010/11 da
Wikipédia em indonésio (confere os 15 jogos que faltam na matriz em inglês).

**Clubes:** 101, todos da Indonésia. Nome do artigo do clube na Wikipédia em inglês, sem "F.C." e sem o patrocinador
("Persib Bandung", "PSM Makassar", "Arema", "Bali United"); os da Galatama como a RSSSF. Identidade pela regra D-29 a,
pelos artigos dos clubes e pelas notas da RSSSF, conferida casando as tabelas da RSSSF com as da Wikipédia pelos números
(motivos no `coleta/idn-1/clubes_idn.py`): mudança de cidade, o mesmo clube: Mitra Kukar = NIAC Mitra (Surabaya) = Mitra
Surabaya; Mataram Putra = Perkesa '78 = Perkesa Mataram = Mataram Indocement = Indocement Cirebon; Yanita Utama = Jaka
Utama; Deltras = Gelora Dewata; Pelita Jaya = Pelita Bakrie = Pelita Solo = Pelita Krakatau Steel = Pelita Bandung Raya;
Persijatim = Jakarta FC = Persijatim Solo FC; Badak Lampung = Perseru Serui; Bhayangkara (Surabaya, Bekasi, Jakarta,
Bandar Lampung); troca de nome: Bontang = Pupuk Kaltim; Putra Samarinda = Putra Mahakam = Persisam Putra; Arema = Arema
Indonesia = Arema Cronus; Persikabo 1973 = PS TNI = PS TIRA = TIRA-Persikabo; outro clube: Sriwijaya ≠ Persijatim, Bali
United ≠ Putra Samarinda, Madura United ≠ Pelita Jaya (a compra seguida de nome e fundação novos; conferido em 24/12/2026); Borneo
Samarinda; Bhayangkara ≠ Persebaya Surabaya (a ISL de 2014 e 2015 chama o Bhayangkara de "Persebaya"); Persikabo 1973 ≠
Persiram Raja Ampat ≠ Persikabo Bogor; Krama Yudha Tiga Berlian ≠ Yanita Utama; fusão: Gresik United = Petrokimia
Putra (a fusão de 2005 com o Persegres continua o Petrokimia, o campeão de 2002: o clube conta a fundação de 1988 e o
título; decisão do Guilherme de 24/12/2026) ≠ Persegres Gresik; Persiba Bantul ≠ Persiba Balikpapan.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora (o
complemento, "[remaining 35']", entra com o placar final); anulado fica de fora. Temporadas de tabela única: os jogos da
RSSSF (o ogol confere; o ogol é a base onde a RSSSF tem menos jogos, 2009/10 e 2019); 2010/11 e 2011/12 com os jogos da
matriz da Wikipédia e a data do site da PT Liga Indonesia (pendências de fonte, 26/12/2026): em 2011/12 a data é a mesma
do transfermarkt nos 306 jogos, que dá também a rodada, e o Persela x Gresik United fica com o 6-1 do site, que fecha a
tabela da RSSSF (a matriz e o transfermarkt dão 6-2); em 2010/11 entram os 15 jogos que faltavam, pelo site (o placar
confere com a matriz da Wikipédia em indonésio): os 210 fecham a tabela da RSSSF nos 15 clubes; o PSPS x Persiwa (0-3) é
o jogo dado (`awd`) da nota da Wikipédia. D-228 (data com intervalo na página, 25/12/2026): procurada em 26/12/2026 nas
páginas da RSSSF da liga, nenhum jogo sob cabeçalho de vários dias (o "Playoffs [Mar 16-Apr 9]" de 1998/99 é o título da
fase, cada jogo tem a sua data); o site da liga, o transfermarkt e o ogol dão um dia só. Temporadas em fases: as fases da página da RSSSF (`coleta/idn-1/parte2.py`), com a tabela
de confrontos completando as rodadas (1998/99). Correções com prova em `coleta/idn-1/explicacoes.py`. Classificação: a
tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a final, o 3º lugar e as semifinais e depois cada
fase, da última para a primeira: entre os eliminados na mesma fase e entre os semifinalistas sem a disputa do 3º lugar,
pela campanha toda (D-295: as tabelas das fases de grupos somadas e os jogos do mata-mata; por jogo quando vêm de grupos
de tamanhos diferentes), o saldo e os gols pró, a ordem da tabela do grupo só desempata; com isento, pelos pontos da
última fase que todos jogaram (D-268); a fase de liga de tabela única (1993/94, 2023/24) na ordem da tabela (D-02 A); os
números somam as tabelas das fases de grupos.
Pontos por vitória tirados da tabela (2 até 1993/94, menos 1986/87 e 1987/88, e a fase final de 1993/94; 3 depois).
Rebaixado: o marcado na tabela (e os de `explicacoes.REBAIXADOS`, com a prova; D-319: o PSIS e o PKT de 2007, fora da
ISL nova pela tabela e nela pelas vagas do Persiter e do Persmin, ficam com a marca); sem a marca os de 2004 (rebaixamento
anulado). Artilheiro: o que a RSSSF publica (o de todas as fases, `explicacoes.ARTILHEIRO_RSSSF`;
1982/83, 1993/94 a 1997/98, 1999/00 a 2005, 2007 e 2008/09); nas outras, a soma dos gols com autor quando ao menos 95% dos
gols têm autor; em 1979/80 a 1992/93 (fora 1982/83) e em 2013, 2017 a 2019, 2021/22, 2022/23, 2024/25 e 2025/26, os de fonte nova que
duas fontes dão iguais (D-75, `explicacoes.ARTILHEIRO_FONTE_NOVA`: a Wikipédia en com o Arsip na Galatama, com o
transfermarkt depois).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia (também as dos
grupos); os placares da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 9 (1982/83, 1984, 1985, 1986/87, 1987/88, 1988/89, 1990, 1992/93, 1997/98).

**Resumo:** 8909 jogos, 6637 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1979/80 | 14 | 169 | 503 | 0 | RSSSF | Warna Agung | Jayakarta |
| 1980/82 | 18 | 34 | 163 | 0 | RSSSF | Mitra Kukar | Jayakarta |
| 1982/83 | 15 | 0 | 0 | 0 | nenhuma | Mitra Kukar | UMS 80 |
| 1983/84 | 18 | 4 | 21 | 1 | RSSSF | Yanita Utama | Mercu Buana |
| 1984 | 12 | 0 | 0 | 0 | nenhuma | Yanita Utama | UMS 80 |
| 1985 | 8 | 0 | 0 | 0 | nenhuma | Krama Yudha Tiga Berlian | Arseto |
| 1986/87 | 9 | 0 | 0 | 0 | nenhuma | Krama Yudha Tiga Berlian | Pelita Jaya |
| 1987/88 | 14 | 0 | 0 | 0 | nenhuma | Mitra Kukar | Pelita Jaya |
| 1988/89 | 18 | 0 | 0 | 0 | nenhuma | Pelita Jaya | Mitra Kukar |
| 1990 | 18 | 0 | 0 | 0 | nenhuma | Pelita Jaya | Krama Yudha Tiga Berlian |
| 1990/92 | 20 | 361 | 681 | 588 | RSSSF | Arseto | Bontang |
| 1992/93 | 17 | 0 | 0 | 0 | nenhuma | Arema | Bontang |
| 1993/94 | 17 | 7 | 10 | 6 | RSSSF | Pelita Jaya | Deltras |
| 1994/95 | 34 | 558 | 1416 | 1 | RSSSF | Persib Bandung | Gresik United |
| 1995/96 | 31 | 21 | 54 | 2 | RSSSF | Bandung Raya | PSM Makassar |
| 1996/97 | 33 | 21 | 66 | 4 | RSSSF | Persebaya Surabaya | Bandung Raya |
| 1997/98 | 31 | 0 | 0 | 0 | RSSSF | — | — |
| 1998/99 | 28 | 153 | 364 | 3 | RSSSF | PSIS Semarang | Persebaya Surabaya |
| 1999/00 | 28 | 379 | 902 | 5 | RSSSF | PSM Makassar | Bontang |
| 2001 | 28 | 366 | 870 | 823 | RSSSF | Persija Jakarta | PSM Makassar |
| 2002 | 24 | 279 | 725 | 686 | RSSSF | Gresik United | Persita Tangerang |
| 2003 | 20 | 380 | 993 | 837 | RSSSF | Persik Kediri | PSM Makassar |
| 2004 | 18 | 306 | 713 | 693 | RSSSF | Persebaya Surabaya | PSM Makassar |
| 2005 | 28 | 377 | 882 | 846 | RSSSF | Persipura Jayapura | Persija Jakarta |
| 2006 | 28 | 379 | 908 | 825 | RSSSF | Persik Kediri | PSIS Semarang |
| 2007 | 36 | 627 | 1459 | 33 | RSSSF | Sriwijaya | PSMS Medan |
| 2008/09 | 18 | 306 | 814 | 807 | RSSSF | Persipura Jayapura | Persiwa Wamena |
| 2009/10 | 18 | 306 | 813 | 473 | ogol | Arema | Persipura Jayapura |
| 2010/11 | 15 | 210 | 612 | 0 | Wikipédia + site da liga | Persipura Jayapura | Arema |
| 2011/12 | 18 | 306 | 917 | 0 | Wikipédia + site da liga | Sriwijaya | Persipura Jayapura |
| 2013 | 18 | 306 | 898 | 0 | RSSSF | Persipura Jayapura | Arema |
| 2014 | 22 | 247 | 676 | 4 | RSSSF | Persib Bandung | Persipura Jayapura |
| 2015 | 18 | 19 | 58 | 0 | RSSSF | — | — |
| 2016 | 18 | 306 | 803 | 0 | RSSSF | Persipura Jayapura (não oficial) | Arema |
| 2017 | 18 | 306 | 882 | 0 | RSSSF | Bhayangkara | Bali United |
| 2018 | 18 | 306 | 872 | 0 | RSSSF | Persija Jakarta | PSM Makassar |
| 2019 | 18 | 306 | 838 | 0 | ogol | Bali United | Persebaya Surabaya |
| 2020 | 18 | 26 | 68 | 0 | RSSSF | — | — |
| 2021/22 | 18 | 306 | 738 | 0 | RSSSF | Bali United | Persib Bandung |
| 2022/23 | 18 | 306 | 845 | 0 | RSSSF | PSM Makassar | Persija Jakarta |
| 2023/24 | 18 | 314 | 905 | 0 | RSSSF | Persib Bandung | Madura United |
| 2024/25 | 18 | 306 | 799 | 0 | RSSSF | Persib Bandung | Dewa United |
| 2025/26 | 18 | 306 | 856 | 0 | RSSSF | Persib Bandung | Borneo Samarinda |

## Conferência e observações, edição a edição

### 1979/80

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- primeira edição da Galatama, a liga semiprofissional de clubes (a Perserikatan, das seleções das cidades, corria em paralelo até 1994); o BBSA Tama desistiu depois do primeiro turno (fica na tabela com os 13 jogos, sem posição).
- a lista da RSSSF não diz o mando: os dois Sari Bumi Raya x Jayakarta vêm com o Sari Bumi Raya em casa (0-2 em 28/10/1979 e em 20/01/1980) e outros cinco jogos, com o mando trocado; fica o mando da matriz de resultados da Wikipédia, que bate com a RSSSF nos 169 placares.
- 6 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 169 placares iguais, 0 diferentes.
- Artilheiro: Hadi Ismanto (Indonesia Muda), 22.

### 1980/82

- Formato: pontos corridos, 18 clubes (jogos incompletos).
- Jogos: RSSSF.
- de 11/10/1980 a 13/03/1982; a RSSSF só tem os jogos do Cahaya Kita (fonte: o jornal Pikiran Rakyat).
- Bintang Timur: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Syamsul Arifin (Mitra Kukar), 30.

### 1982/83

- Formato: pontos corridos, 15 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Dede Sulaiman (Indonesia Muda), 17.

### 1983/84

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- dois grupos regionais de 9 (Wilayah Barat e Timur), dois grupos de 4 no "8 Besar", semifinais, 3º lugar e final; a RSSSF só tem os jogos do mata-mata.
- primeira fase: a RSSSF só tem a lista dos clubes de cada grupo (sem resultados nem ordem; o "*" marca os classificados).
- segunda fase: a RSSSF só tem a lista dos clubes de cada grupo (sem resultados nem ordem; o "*" marca os classificados).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); sem os resultados da fase (primeira fase, segunda fase): os classificados primeiro, na ordem da lista da página; os números somam as tabelas das fases de grupos (sem o mata-mata).
- Artilheiro: Bambang Nurdiansyah (Yanita Utama), 16.

### 1984

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Yanita Utama foi dissolvido depois da temporada e substituído pelo Krama Yudha Tiga Berlian.
- Artilheiro: Bambang Nurdiansyah (Yanita Utama), 13.

### 1985

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Krama Yudha Tiga Berlian entrou no lugar do Yanita Utama, dissolvido.
- Artilheiro: Bambang Nurdiansyah (Krama Yudha Tiga Berlian), 9.

### 1986/87

- Formato: pontos corridos, 9 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o empate fora valia 2 pontos e o de casa 1 (RSSSF: "away draws yielded 2 points, home draws 1 point"): os pontos a mais de cada clube são os empates fora (entre parênteses na tabela da RSSSF); a RSSSF observa que os números do Tunas Inti e do NIAC Mitra somam 17 jogos.
- Arseto: +4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Mitra Kukar: +1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Makassar Utama: +2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Semen Padang: +1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Warna Agung: +3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Ricky Yacobi (Arseto), 9.

### 1987/88

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Bandung Raya: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Nasrul Koto (Arseto), 16.

### 1988/89

- Formato: pontos corridos, 18 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Artilheiro: Mecky Tata (Arema), 18; Dadang Kurnia (Bandung Raya), 18.

### 1990

- Formato: pontos corridos, 18 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- de 7 de janeiro a 4 de agosto de 1990.
- Artilheiro: Bambang Nurdiansyah (Pelita Jaya), 15.

### 1990/92

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- de 11/11/1990 a fevereiro de 1992; o Krama Yudha Tiga Berlian foi suspenso por três anos em 27/06/1991 e dissolvido em 08/07/1991, depois de 19 jogos (fica na tabela com eles).
- cinco pares com os dois jogos no mesmo mando na lista da RSSSF (BPD Jateng x Mataram Putra, Bentoel Galatama x Gresik United, Bontang x Gresik United, Deltras x Mitra Kukar, Gajah Mungkur Muria Tama x Arseto): um deles deve ter o mando trocado ou ter sido em campo neutro; sem outra fonte, ficam como na RSSSF (a tabela fecha com os jogos); o Barito Putra joga duas vezes em 24/02/1991 (Pelita Jaya 0-0 e Bandung Raya 0-1): uma das datas está errada, sem fonte que diga qual.
- 3 gol(s) com a grafia do jogador unificada no clube (D-313: A. Gamal -> A Gamal; hanafing -> Hanafing).
- Artilheiro: Singgih Pitono (Arema), 21.

### 1992/93

- Formato: pontos corridos, 17 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Semen Padang: -2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Putra Samarinda: -2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: Singgih Pitono (Arema), 16.

### 1993/94

- Formato: primeira fase (2 grupos), fase final, final.
- Jogos: RSSSF.
- a última Galatama: dois grupos regionais (vitória valia 2 pontos), a fase final em turno único com os dois primeiros de cada (vitória valia 3) e a final.
- primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos).
- Bontang: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda; a fase de liga de tabela única, na ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Artilheiro: Ansyari Lubis (Pelita Jaya), 19.

### 1994/95

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- primeira Liga Indonesia (a Galatama e a Perserikatan juntas): dois grupos regionais de 17, o "8 Besar" em dois grupos de 4, semifinais e final.
- os dois Persib x Bandung Raya vêm com o Persib em casa (1-1 em 08/01/1995 e 0-0 em 25/06/1995): sem outra fonte, ficam como na RSSSF; a tabela da Wikipédia dá 1 gol a menos contra o PSIR e 1 a menos a favor do PSIM do que a da RSSSF (que fecha com os jogos, com o PSIM 2-0 PSIR dado, "awarded 2-0").
- primeira fase, grupo oeste: 271 dos 272 jogos na RSSSF.
- Persija Jakarta: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- PSIR Rembang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 3 tabela(s) conferida(s), 2 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Primeira fase Grupo Leste, PSIR Rembang: 32 5-9-18 26-53 x 32 5-9-18 26-52; tabela RSSSF x Wikipédia, Primeira fase Grupo Leste, PSIM Yogyakarta: 32 2-12-18 15-48 x 32 2-12-18 14-48.
- Artilheiro: Peri Sandria (Bandung Raya), 34.

### 1995/96

- Formato: primeira fase (2 grupos), segunda fase (3 grupos), semifinais, final.
- Jogos: RSSSF.
- dois grupos regionais, o "Final 12" em três grupos de 4, semifinais e final.
- primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos).
- Bontang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Persma Manado: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Barito Putera: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Dejan Gluscevic (Bandung Raya), 30.

### 1996/97

- Formato: primeira fase (3 grupos), segunda fase (3 grupos), semifinais, final.
- Jogos: RSSSF.
- três grupos regionais, o "Final 12" em três grupos de 4 (os campeões e o melhor 2º nas semifinais), semifinais e final.
- primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo centro: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos).
- PSB Bogor: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Persija Jakarta: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 6 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Jacksen F. Tiago (Persebaya Surabaya), 26.

### 1997/98

- Formato: primeira fase (3 grupos) (interrompida).
- Jogos: RSSSF.
- o Bandung Raya não jogou (problemas financeiros).
- primeira fase, grupo oeste: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo centro: só a tabela (a RSSSF não tem os jogos).
- primeira fase, grupo leste: só a tabela (a RSSSF não tem os jogos).
- classificação: cada fase, da última para a primeira, pela posição no grupo e pelos pontos.
- sem campeão: campeonato interrompido em 25/05/1998 pelo comandante das Forças Armadas, pela crise no país (RSSSF: "season not finished"); a classificação é a tabela no momento da parada.
- artilheiro: sem (D-324, uma fonte só): a RSSSF (indo98) dá "Topscorer overall: Kurniawan DY (Pelita Jakarta?) 20 goals (18 matches)"; o artigo da temporada na Wikipédia en cita a própria RSSSF, a lista de campeões da en não dá artilheiro ("Competition abandoned") e a busca não achou outra fonte.
- Tabelas dos grupos x Wikipédia: 3 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 1998/99

- Formato: primeira fase (5 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- PSB, Arseto, Mitra Surabaya e Bandung Raya desistiram antes do começo; cinco grupos na primeira fase, dois grupos de 5 na segunda, semifinais e final; a repescagem do rebaixamento fica de fora (o Persita e o Persikabo perderam e caíram; o Persiba caiu direto).
- grupo A: o PSP x Persiraja foi dado ao PSP por 3-0 ("PSP awd Persiraja [awarded 3-0; Persiraja deducted 3 points]"); a tabela da RSSSF (igual à da Wikipédia) conta os gols do 3-0, mas põe o jogo como empate (PSP 1-5-4 e 8 pontos, Persiraja 1-4-5): fica o placar dado, e a classificação é a da tabela; o PSM joga duas vezes em 29/11/1998 (Persipura 2-1 e Persiba 2-1): uma das datas está errada, sem fonte que diga qual.
- Persikab Bandung: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Persiraja Banda Aceh: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 7 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: tabela, Primeira fase Grupo A, PSP Padang: RSSSF {'jogos': 10, 'vitorias': 1, 'empates': 5, 'derrotas': 4, 'gols_pro': 10, 'gols_contra': 11}, jogos {'jogos': 10, 'vitorias': 2, 'empates': 4, 'derrotas': 4, 'gols_pro': 10, 'gols_contra': 11}; tabela, Primeira fase Grupo A, Persiraja Banda Aceh: RSSSF {'jogos': 10, 'vitorias': 1, 'empates': 4, 'derrotas': 5, 'gols_pro': 8, 'gols_contra': 16}, jogos {'jogos': 10, 'vitorias': 1, 'empates': 3, 'derrotas': 6, 'gols_pro': 8, 'gols_contra': 16}.

### 1999/00

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- os jogos da RSSSF não fechavam a tabela dela em 10 clubes, sempre por 1 gol (a tabela da Wikipédia é igual à da RSSSF): 4 placares corrigidos pelo Arsip Sepakbola Indonesia, que dá os autores (RSSSF_CORRIGE; fecham o Persijatim, o PSPS, o Semen Padang e o Putra Samarinda); ficam 6 clubes com 1 gol de diferença (gols contra do Medan Jaya, gols pró do Persiraja, Pelita Jaya, gols contra do Persipura, Barito Putera, Gresik United), sem fonte que diga o jogo (o ogol não tem os jogos, a Wikipédia não tem a matriz, o Arsip dá o mesmo placar da RSSSF nos outros); ficam os jogos e a tabela da RSSSF.
- Bontang: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: tabela, Primeira fase Grupo Oeste, Persiraja Banda Aceh: RSSSF {'jogos': 26, 'vitorias': 12, 'empates': 2, 'derrotas': 12, 'gols_pro': 31, 'gols_contra': 33}, jogos {'jogos': 26, 'vitorias': 12, 'empates': 2, 'derrotas': 12, 'gols_pro': 32, 'gols_contra': 33}; tabela, Primeira fase Grupo Oeste, Medan Jaya: RSSSF {'jogos': 26, 'vitorias': 4, 'empates': 4, 'derrotas': 18, 'gols_pro': 19, 'gols_contra': 59}, jogos {'jogos': 26, 'vitorias': 4, 'empates': 4, 'derrotas': 18, 'gols_pro': 19, 'gols_contra': 60}; tabela, Primeira fase Grupo Leste, Pelita Jaya: RSSSF {'jogos': 26, 'vitorias': 12, 'empates': 9, 'derrotas': 5, 'gols_pro': 31, 'gols_contra': 18}, jogos {'jogos': 26, 'vitorias': 12, 'empates': 9, 'derrotas': 5, 'gols_pro': 30, 'gols_contra': 17}; tabela, Primeira fase Grupo Leste, Persipura Jayapura: RSSSF {'jogos': 26, 'vitorias': 11, 'empates': 7, 'derrotas': 8, 'gols_pro': 37, 'gols_contra': 24}, jogos {'jogos': 26, 'vitorias': 11, 'empates': 7, 'derrotas': 8, 'gols_pro': 37, 'gols_contra': 25}; tabela, Primeira fase Grupo Leste, Barito Putera: RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 22, 'gols_contra': 35}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 22, 'gols_contra': 34}; tabela, Primeira fase Grupo Leste, Gresik United: RSSSF {'jogos': 26, 'vitorias': 8, 'empates': 7, 'derrotas': 11, 'gols_pro': 27, 'gols_contra': 38}, jogos {'jogos': 26, 'vitorias': 8, 'empates': 7, 'derrotas': 11, 'gols_pro': 26, 'gols_contra': 37}.
- Artilheiro: Bambang Pamungkas (Persija Jakarta), 24.

### 2001

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- o Putra Samarinda desistiu depois de 22 jogos e os resultados do segundo turno dele foram anulados (fica na tabela com os 13 jogos do primeiro turno); o Gelora Dewata mudou de Denpasar para Sidoarjo depois de 5 rodadas (Gelora Delta Putra, depois Deltras); o Persema jogou o segundo turno como Malang United.
- Persma Manado: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 7 gol(s) com a grafia do jogador unificada no clube (D-313: Anjar J.W -> Anjar JW; Carlos De Mello -> Carlos de Mello; Filipe A Cortez -> Filipe A. Cortez; Komang mariawan -> Komang Mariawan; M. Yusuf -> M Yusuf; Oumluc Junior -> Oum Luc Junior).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Bako Sadissou (Barito Putera), 22.

### 2002

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- Persebaya Surabaya: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 3 gol(s) com a grafia do jogador unificada no clube (D-313: A. Noval -> A Noval; Arilson de Oliveira -> Arilson De Oliveira; Eduard Ivak Dalam -> Eduard Ivakdalam).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Ilham Jayakesuma (Persita Tangerang), 26.

### 2003

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- 9 gol(s) com a grafia do jogador unificada no clube (D-313: Anderson Da Silva -> Anderson da Silva; Deca dos Santos -> Deca Dos Santos; Eduard Ivak Dalam -> Eduard Ivakdalam; Jefri Dwihadi -> Jefri Dwi Hadi; Kurniawan DY -> Kurniawan D.Y; M Jainal Ichwan -> M. Jainal Ichwan; Nur'kholik -> Nur Kholik; Nurkholiq -> Nur Kholiq).
- Artilheiro: Oscar Aravena (PSM Makassar), 31.

### 2004

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- o PSPS, o Pelita Jaya e o Deltras caíram no campo, mas a PSSI anulou o rebaixamento em 30/01/2005 e ampliou a liga para 28 clubes em 2005: ficam sem a marca de rebaixado (D-290).
- 10 gol(s) com a grafia do jogador unificada no clube (D-313: Agus Rianto -> Agusrianto; Cristián Carrasco -> Cristian Carrasco; David Da Rocha -> David da Rocha; Kleber dos Santos -> Kleber Dos Santos; Kurniawan DY -> Kurniawan D.Y; M.Eksan -> M. Eksan; M.Iqbal -> M. Iqbal; Salim Alidrus -> Salim Al Idrus).
- Wikipédia: 42 placares iguais, 0 diferentes.
- Artilheiro: Ilham Jayakesuma (Persita Tangerang), 22.

### 2005

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final.
- Jogos: RSSSF.
- primeira fase, grupo leste: 181 dos 182 jogos na RSSSF.
- Persibom Bolaang Mongondow: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 18 gol(s) com a grafia do jogador unificada no clube (D-313: Adrián Colombo -> Adrian Colombo; Cristian Carrasco -> Cristián Carrasco; EP Benson -> E.P. Benson; Emmanuel De Porras -> Emmanuel de Porras; Gustavo Hernán Ortiz -> Gustavo Hernan Ortiz; Jose Carlos da Silva -> Jose Carlos Da Silva; M.Eksan -> M. Eksan; M.Iksan -> M. Iksan; M.Kamri -> M. Kamri; M.Ridwan -> M. Ridwan; Rubén Cecco -> Ruben Cecco).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Cristian Gonzales (Persik Kediri), 25.

### 2006

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 9 gol(s) com a grafia do jogador unificada no clube (D-313: Emmanuel De Porras -> Emmanuel de Porras; GH Ortiz -> G.H. Ortiz; M Ansori -> M. Ansori; Marcio Souza Da Silva -> Marcio Souza da Silva).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2007

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- de fevereiro de 2007 a fevereiro de 2008 (a Wikipédia chama de 2007-08); as semifinais e a final foram adiadas pela morte do ex-presidente Soeharto, e a final foi jogada de portões fechados em Soreang; a temporada de transição para a Indonesia Super League (2008/09): os 9 primeiros de cada grupo iam para ela, e os 18 que ficaram fora (os 16 de baixo e o Persiter e o Persmin, que desistiram ou foram excluídos; entraram o PSIS e o PKT) contam como rebaixados (D-290), porque a Divisi Utama passou a ser a 2ª divisão.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Cristian Gonzales (Persik Kediri), 32.

### 2008/09

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- o ogol dá outros placares em 17 jogos, quase todos das duas últimas rodadas (junho de 2009); a RSSSF e a matriz da Wikipédia batem nos 306 jogos e fecham a tabela: ficam os da RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 10 gol(s) com a grafia do jogador unificada no clube (D-313: Anouré Richard Obiora -> Anoure Richard Obiora; Benoit Jean Guy Lumineau -> Benoît Jean Guy Lumineau; Bienvenue Dieudonné Nnengué -> Bienvenue Dieudonne Nnengue; Esteban Javier Guillen Tejera -> ESteban Javier Guillen Tejera; Julio Gabriel López Venegas -> Julio Gabriel Lopez Venegas; Julio Gabriel López venegas -> Julio Gabriel Lopez Venegas; Serge Emaleu Ngomgoué -> Serge Emaleu Ngomgoue).
- ogol: 289 placares iguais, 17 diferentes.
- Wikipédia: 306 placares iguais, 0 diferentes.
- Diferenças: 2009-04-26 Arema 2-2 Persija Jakarta (ogol 0-1); 2009-05-26 Persitara Jakarta Utara 0-3 PSMS Medan (ogol 3-1); 2009-05-30 Persib Bandung 6-1 Deltras (ogol 5-1); 2009-05-30 Persija Jakarta 1-1 PSMS Medan (ogol 0-1); 2009-06-06 Arema 4-1 Persita Tangerang (ogol 3-1); 2009-06-06 Persik Kediri 1-1 Persijap Jepara (ogol 3-1); 2009-06-06 Persija Jakarta 2-4 Persitara Jakarta Utara (ogol 1-1); 2009-06-06 Persela Lamongan 2-0 Persib Bandung (ogol 2-2); 2009-06-06 Persiba Balikpapan 2-0 Pelita Jaya (ogol 3-1); 2009-06-06 Bontang 3-0 PSIS Semarang (ogol 4-0); 2009-06-10 Bontang 5-1 Pelita Jaya (ogol 3-0); 2009-06-10 Persiba Balikpapan 5-0 PSIS Semarang (ogol 2-0); 2009-06-10 Persik Kediri 3-1 Persita Tangerang (ogol 1-1); 2009-06-10 Arema 3-1 Persijap Jepara (ogol 4-1); 2009-06-10 Persela Lamongan 2-1 Persitara Jakarta Utara (ogol 2-4); 2009-06-10 Persija Jakarta 1-2 Persib Bandung (ogol 2-0); 2009-06-10 Deltras 5-3 PSM Makassar (ogol 2-0).
- Artilheiro: Boaz Solossa (Persipura Jayapura), 28; Cristian Gonzales (Persib Bandung), 28.

### 2009/10

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Persela Lamongan x Pelita Jaya (2009-10-11): placar da RSSSF e da Wikipédia (o ogol dá 1-0).
- Persiba Balikpapan x Sriwijaya (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 2-0).
- Persebaya Surabaya x Bontang (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 2-1).
- Persema Malang x Persija Jakarta (2009-10-14): placar da RSSSF e da Wikipédia (o ogol dá 1-2).
- Putra Samarinda x Persiba Balikpapan (2009-11-08): placar da RSSSF e da Wikipédia (o ogol dá 1-2).
- Persiwa Wamena x PSPS Pekanbaru (2009-12-16): placar da RSSSF e da Wikipédia (o ogol dá 0-1).
- PSPS Pekanbaru x Pelita Jaya (2009-12-20): placar da RSSSF e da Wikipédia (o ogol dá 1-0).
- Bontang x Persib Bandung (2010-01-16): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- Persebaya Surabaya x Persema Malang (2010-01-20): placar da RSSSF e da Wikipédia (o ogol dá 2-0).
- Persitara Jakarta Utara x Persija Jakarta (2010-03-07): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- Persipura Jayapura x PSM Makassar (2010-05-08): placar da RSSSF e da Wikipédia (o ogol dá 3-1).
- 5 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- o nome "Hilton Mauro Moreira" vinha com um caractere de controle da página (tirado).
- 13 gol(s) com a grafia do jogador unificada no clube (D-313: Alberto Goncalves Da Costa -> Alberto Goncalves da Costa; Anderson da Silva -> Anderson Da Silva; Danillo Fernando Bueno de Almeida -> Danillo Fernando Bueno De Almeida; Evaldo Silva De Assis -> Evaldo Silva de Assis; M.Isnaini -> M. Isnaini; Mohd. Noh Alam Shah bin Kamarezaman -> Mohd. Noh Alam Shah Bin Kamarezaman).
- RSSSF: 303 placares iguais, 0 diferentes.
- Wikipédia: 304 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 15 clubes.
- Jogos: Wikipédia + site da liga.
- o PSM, o Persema e o Persibo saíram da liga antes do começo e foram para a Liga Primer Indonesia (RSSSF indo2011: "three clubs ... withdrew from the league and entered the Liga Primer Indonesia instead"; a Wikipédia id dá os três com 0 jogos); o Bontang perdeu a repescagem para o Persidafon e caiu.
- a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia em inglês (195) e os 15 que ela não tem, pelo site da PT Liga Indonesia (o placar igual ao da matriz em indonésio); a data de todos é a do site; os 210 fecham a tabela da RSSSF nos 15 clubes.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), com a data do site da PT Liga Indonesia (liga-indonesia.co.id, cópia do Internet Archive); 15 jogo(s) que a matriz em inglês não tem, pelo site (o placar confere com a matriz da Wikipédia em indonésio).
- Wikipédia: 194 placares iguais, 0 diferentes.

### 2011/12

- Formato: pontos corridos, 18 clubes.
- Jogos: Wikipédia + site da liga.
- dualismo de 2011 a 2013: a ISL (esta, a que a RSSSF conta como 1ª divisão, com o Sriwijaya campeão) correu ao lado da LPI (Liga Prima Indonesia, reconhecida pela PSSI na época), que teve o Semen Padang como campeão e o Persebaya 1927 como vice; a LPI fica fora do pacote.
- a RSSSF só tem a tabela; os jogos são os da matriz da Wikipédia, com a data do site da PT Liga Indonesia (a mesma do transfermarkt nos 306); Persela Lamongan x Gresik United fica com o 6-1 do site, que fecha a tabela da RSSSF (a matriz e o transfermarkt dão 6-2); a matriz, o site e o transfermarkt dão Persiwa Wamena 4-1 e 0-0 com o PSAP Sigli, e a tabela da RSSSF tem 1 gol a menos a favor e contra nos dois (59-41 e 32-65): fica o placar das três fontes, e a classificação é a da RSSSF.
- Persela Lamongan x Gresik United: placar do site da PT Liga Indonesia (6-1; a matriz da Wikipédia dá 6-2, o transfermarkt 6-2), que fecha a tabela da RSSSF.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), com a data do site da PT Liga Indonesia (liga-indonesia.co.id, cópia do Internet Archive), a mesma do transfermarkt em 306 jogos.
- Wikipédia: 305 placares iguais, 1 diferentes.
- Diferenças: 2012-06-25 Persela Lamongan 6-1 Gresik United (Wikipédia 6-2); tabela, Persiwa Wamena: RSSSF {'jogos': 34, 'vitorias': 19, 'empates': 4, 'derrotas': 11, 'gols_pro': 59, 'gols_contra': 41}, jogos {'jogos': 34, 'vitorias': 19, 'empates': 4, 'derrotas': 11, 'gols_pro': 60, 'gols_contra': 42}; tabela, PSAP Sigli: RSSSF {'jogos': 34, 'vitorias': 6, 'empates': 9, 'derrotas': 19, 'gols_pro': 32, 'gols_contra': 65}, jogos {'jogos': 34, 'vitorias': 6, 'empates': 9, 'derrotas': 19, 'gols_pro': 33, 'gols_contra': 66}; tabela RSSSF x Wikipédia, Persiwa Wamena: 34 19-4-11 59-41 x 34 19-4-11 60-42; tabela RSSSF x Wikipédia, Persela Lamongan: 34 15-11-8 58-42 x 34 15-11-8 58-43; tabela RSSSF x Wikipédia, Gresik United: 34 11-5-18 35-69 x 34 11-5-18 36-69; tabela RSSSF x Wikipédia, PSAP Sigli: 34 6-9-19 32-65 x 34 6-9-19 33-66.

### 2013

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- dualismo: a LPI de 2013, reconhecida pela PSSI, não terminou; vale a ISL (RSSSF).
- Wikipédia: 302 placares iguais, 0 diferentes.
- Artilheiro: Boaz Solossa (Persipura Jayapura), 25.

### 2014

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: RSSSF.
- Bhayangkara: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase e entre os semifinalistas, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 4 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2015

- Formato: pontos corridos, 18 clubes (abandonada).
- Jogos: RSSSF.
- sem campeão: campeonato abandonado depois de 2 rodadas, quando o governo proibiu a PSSI de organizar competições (a FIFA suspendeu a Indonésia; RSSSF: "season abandoned due to government interference"); a classificação é a tabela no momento do abandono.
- Wikipédia: 19 placares iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- edição não oficial: o Torabika Soccer Championship de 2016, organizado no lugar da liga enquanto a Indonésia estava suspensa pela FIFA, não conta como campeonato oficial para a federação (PSSI) nem para a Wikipédia (a Persipura tem "oficialmente 4" títulos); a RSSSF conta o título: edição não oficial, com aviso e sem contar título, como a D-53 B do Japão.
- Torabika Soccer Championship, organizado no lugar da liga enquanto a Indonésia estava suspensa pela FIFA.
- a matriz da Wikipédia dá Persela 3-3 Semen Padang (08/10/2016) e Perseru 2-0 Persiba Balikpapan (06/12/2016); a RSSSF dá 0-0 e 3-0, que fecham a tabela dela: ficam os da RSSSF.
- Wikipédia: 301 placares iguais, 2 diferentes.
- Diferenças: 2016-10-08 Persela Lamongan 0-0 Semen Padang (Wikipédia 3-3); 2016-12-06 Badak Lampung 3-0 Persiba Balikpapan (Wikipédia 2-0).

### 2017

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 2 gols a mais ao Persija, 2 a mais contra o Persib e 1 a menos contra o Semen Padang do que a da RSSSF, que fecha com os jogos (a matriz da Wikipédia bate com a RSSSF nos 303 jogos dela).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 305 placares iguais, 0 diferentes.
- Wikipédia: 303 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Persija Jakarta: 34 17-10-7 46-24 x 34 17-10-7 48-24; tabela RSSSF x Wikipédia, Persib Bandung: 34 9-14-11 39-34 x 34 9-14-11 39-36; tabela RSSSF x Wikipédia, Semen Padang: 34 9-8-17 34-52 x 34 9-8-17 34-51.
- Artilheiro: Sylvano Comvalius (Bali United), 37.

### 2018

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 306 placares iguais, 0 diferentes.
- Wikipédia: 302 placares iguais, 0 diferentes.
- Artilheiro: Aleksandar Rakić (Persikabo 1973), 21.

### 2019

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Persebaya Surabaya x Persib Bandung (2019-10-23): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 305 placares iguais, 0 diferentes.
- Wikipédia: 302 placares iguais, 0 diferentes.
- Artilheiro: Marko Šimić (Persija Jakarta), 28.

### 2020

- Formato: pontos corridos, 18 clubes (abandonada).
- Jogos: RSSSF.
- anulada pela PSSI em janeiro de 2021, depois de 3 rodadas (o ogol lista os outros jogos como "ANU", que não entram).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- sem campeão: campeonato abandonado depois de 3 rodadas, pela pandemia de covid-19, e anulado em janeiro de 2021 (RSSSF: "season abandoned due to Covid-19 pandemic"); a classificação é a tabela no momento do abandono.
- ogol: 26 placares iguais, 0 diferentes.
- Wikipédia: 26 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Persipura Jayapura: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 305 placares iguais, 0 diferentes.
- Wikipédia: 299 placares iguais, 0 diferentes.
- Artilheiro: Ilija Spasojević (Bali United), 23.

### 2022/23

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 305 placares iguais, 0 diferentes.
- Wikipédia: 300 placares iguais, 0 diferentes.
- Artilheiro: Matheus Pato (Borneo Samarinda), 25.

### 2023/24

- Formato: primeira fase, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- fase regular em turno e returno e a "Championship Series" com os 4 primeiros (semifinais e 3º lugar em ida e volta, final em ida e volta).
- a tabela da Wikipédia da fase regular dá 1 gol a menos ao Borneo Samarinda e 1 a menos contra o Bhayangkara do que a da RSSSF, que fecha com os jogos.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo só desempata; quem saiu meio da fase fica abaixo dos que a jogaram toda; a fase de liga de tabela única, na ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Tabelas dos grupos x Wikipédia: 1 tabela(s) conferida(s), 2 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Primeira fase, Borneo Samarinda: 34 21-7-6 53-31 x 34 21-7-6 52-31; tabela RSSSF x Wikipédia, Primeira fase, Bhayangkara: 34 5-11-18 42-57 x 34 5-11-18 42-56.

### 2024/25

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- PSS Sleman: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 306 placares iguais, 0 diferentes.
- Wikipédia: 294 placares iguais, 0 diferentes.
- Artilheiro: Alex Martins (Dewa United), 26.

### 2025/26

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- a Liga 1 passou a se chamar Super League.
- a matriz da Wikipédia dá PSM 0-2 Malut United (21/12/2025); a RSSSF e o ogol dão 0-1, que fecha a tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 305 placares iguais, 0 diferentes.
- Wikipédia: 295 placares iguais, 1 diferentes.
- Diferenças: 2025-12-21 PSM Makassar 0-1 Malut United (Wikipédia 0-2).
- Artilheiro: David da Silva (Malut United), 23.

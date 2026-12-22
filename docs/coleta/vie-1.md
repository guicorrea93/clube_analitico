# Campeonato Vietnamita (1ª divisão) — coleta de dados

Gerado por `python coleta/vie-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/vie-1/pacote/`.

**Edições:** 26. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 edições da lista
de campeões da RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), em duas partes. **Parte 1** (este
pacote): as 26 temporadas de tabela única, 1997, 1998 e de 1999/00 a 2025/26, menos 2020, 2021 e 2023. A parte 2 (1980
a 1996, 2020, 2021 e 2023, em fases) vem depois. Campeão e vice: a lista da RSSSF (`vietchamp.html`). Títulos nesta
parte: Hà Nội 6, Bình Dương 4, Sông Lam Nghệ An 3, Thành phố Hồ Chí Minh 2, Hoàng Anh Gia Lai 2, Long An 2, Đà Nẵng 2, Nam Định 2, Thể Công-Viettel 1, Quảng Nam 1, Công An Hà Nội 1.

**Fora do pacote:** a copa (Cúp QG), a supercopa, a Dunhill Cup, a 2ª, a 3ª e a 4ª divisão, as repescagens de acesso;
as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979; os anos sem liga (1988 e 1999).

**Fontes:** RSSSF (`data/coleta/vie-1/rsssf/`, pasta `tablesv/`: uma página por temporada, com a tabela e as rodadas
com as datas de 1999/00 em diante, e os autores de 2004 a 2007 e de parte de 2009; 2011 e 2012 só com a tabela);
ogol (competição "liga-vietnamita", jogos de 2009 em diante, `data/coleta/vie-1/ogol/` e `data/cache/ogol-vie-1/`);
Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2011 em diante, a matriz de resultados; os artigos dos
clubes, em `data/coleta/vie-1/wikipedia/`).

**Clubes:** 39, todos do Vietnã. Nome em vietnamita, com os acentos e sem o patrocinador do ano (os nomes mudam
quase todo ano: "TCDK.SLNA", "DPM.Nam Dinh", "XM Vicem Hải Phòng"), com o ano de fundação quando dois clubes têm o mesmo
nome. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a
da RSSSF pelos números (motivos no `coleta/vie-1/clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ
Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel; Hà Nội = Hà Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt =
Hà Nội ACB; Thanh Hóa = Halida = Lam Sơn = FLC = Đông Á Thanh Hóa (a confirmar); separados: Công An Hà Nội (1956) ≠
Công An Hà Nội (refundado em 2008; a RSSSF conta juntos), Khánh Hòa (1976) ≠ Khánh Hòa, Công An TP Hồ Chí Minh (1979)
≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (o clube que desistiu ou foi excluído: 1999/00, 2013, 2014) ficam de fora. Jogos: a RSSSF; o ogol em
2011 e 2012 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF
fecha com ele, e para conferir. Correções com prova em `coleta/vie-1/explicacoes.py`. Classificação: a tabela final da
RSSSF (a da Wikipédia, com a fonte VFF, em 1997 e 1998), com o campeão em cima. Pontos por vitória tirados da tabela.
Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 1 (1998).

**Resumo:** 3835 jogos, 1414 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1997 | 12 | 1 | 0 | 0 | RSSSF | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 1998 | 14 | 0 | 0 | 0 | nenhuma | Thể Công-Viettel | Sông Lam Nghệ An |
| 1999/00 | 14 | 156 | 370 | 0 | RSSSF | Sông Lam Nghệ An | Công An TP Hồ Chí Minh (1979) |
| 2000/01 | 10 | 90 | 230 | 0 | RSSSF | Sông Lam Nghệ An | Nam Định |
| 2001/02 | 10 | 90 | 186 | 0 | RSSSF | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 2003 | 12 | 132 | 323 | 0 | RSSSF | Hoàng Anh Gia Lai | Long An |
| 2004 | 12 | 132 | 339 | 335 | RSSSF | Hoàng Anh Gia Lai | Nam Định |
| 2005 | 12 | 132 | 340 | 323 | RSSSF | Long An | Đà Nẵng |
| 2006 | 13 | 156 | 379 | 326 | RSSSF | Long An | Bình Dương |
| 2007 | 14 | 182 | 473 | 284 | RSSSF | Bình Dương | Long An |
| 2008 | 14 | 182 | 480 | 0 | RSSSF | Bình Dương | Long An |
| 2009 | 14 | 182 | 548 | 146 | RSSSF | Đà Nẵng | Bình Dương |
| 2010 | 14 | 182 | 513 | 0 | RSSSF | Hà Nội | Hải Phòng |
| 2011 | 14 | 182 | 554 | 0 | ogol | Sông Lam Nghệ An | Hà Nội |
| 2012 | 14 | 182 | 512 | 0 | ogol | Đà Nẵng | Hà Nội |
| 2013 | 11 | 110 | 357 | 0 | RSSSF | Hà Nội | Đà Nẵng |
| 2014 | 12 | 132 | 466 | 0 | RSSSF | Bình Dương | Hà Nội |
| 2015 | 14 | 182 | 555 | 0 | RSSSF | Bình Dương | Hà Nội |
| 2016 | 14 | 182 | 548 | 0 | RSSSF | Hà Nội | Hải Phòng |
| 2017 | 14 | 182 | 530 | 0 | RSSSF | Quảng Nam | Thanh Hóa |
| 2018 | 14 | 182 | 541 | 0 | RSSSF | Hà Nội | Thanh Hóa |
| 2019 | 14 | 182 | 534 | 0 | RSSSF | Hà Nội | Thành phố Hồ Chí Minh |
| 2022 | 13 | 156 | 380 | 0 | RSSSF | Hà Nội | Hải Phòng |
| 2023/24 | 14 | 182 | 491 | 0 | RSSSF | Nam Định | Bình Định |
| 2024/25 | 14 | 182 | 449 | 0 | RSSSF | Nam Định | Hà Nội |
| 2025/26 | 14 | 182 | 478 | 0 | RSSSF | Công An Hà Nội | Thể Công-Viettel |

## Conferência e observações, edição a edição

### 1997

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a tabela final é a da Wikipédia (fonte: VFF); a RSSSF só tem a tabela de junho (7 rodadas) e um jogo da 22ª rodada (Cảng Sài Gòn 0-0 Thể Công).

### 1998

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a tabela final é a da Wikipédia (fonte: VFF), sem os jogos (a RSSSF só tem o campeão, o vice e o 3º); resultados cancelados: Công An Hà Nội x Công An Hải Phòng (15ª rodada, 3 pontos a menos ao Công An Hà Nội) e os dois jogos do Bình Dương com Nam Định e Khánh Hòa (2 pontos a menos ao Bình Dương).
- Công An Hà Nội (1956): -3 ponto(s) na tabela (Wikipédia; punição ou bônus).
- Bình Dương: -2 ponto(s) na tabela (Wikipédia; punição ou bônus).

### 1999/00

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o Vĩnh Long desistiu depois de 13 rodadas e os jogos dele foram anulados (RSSSF: "Vinh Long's matches annulled"): fica na tabela sem jogos.
- a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); os placares fecham a tabela, o mando de um deles deve estar trocado: fica como na RSSSF.

### 2000/01

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2001/02

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2003

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 (um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos.
- Diferenças: tabela, Công An TP Hồ Chí Minh (1979): RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 7, 'derrotas': 8, 'gols_pro': 22, 'gols_contra': 24}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 7, 'derrotas': 8, 'gols_pro': 23, 'gols_contra': 25}.

### 2004

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Amaobi Honest (Nam Định), 15.

### 2005

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Artilheiro: Kesley (Bình Dương), 19.

### 2006

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.

### 2007

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.

### 2008

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: "1 point deducted and given 3 additional goals against"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros gols em 8 clubes (a da RSSSF fecha com os jogos).
- Sông Lam Nghệ An: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Diferenças: tabela, Sông Lam Nghệ An: RSSSF {'jogos': 26, 'vitorias': 10, 'empates': 7, 'derrotas': 9, 'gols_pro': 46, 'gols_contra': 38}, jogos {'jogos': 26, 'vitorias': 10, 'empates': 7, 'derrotas': 9, 'gols_pro': 46, 'gols_contra': 35}; tabela RSSSF x Wikipédia, Bình Dương: 26 14-5-7 32-18 x 26 14-5-7 31-18; tabela RSSSF x Wikipédia, Long An: 26 13-6-7 51-37 x 26 13-6-7 51-36; tabela RSSSF x Wikipédia, Hải Phòng: 26 12-8-6 47-25 x 26 12-8-6 46-25; tabela RSSSF x Wikipédia, Đà Nẵng: 26 12-6-8 44-34 x 26 12-6-8 43-33; tabela RSSSF x Wikipédia, Hoàng Anh Gia Lai: 26 11-6-9 36-35 x 26 11-6-9 35-33; tabela RSSSF x Wikipédia, Thành phố Hồ Chí Minh: 26 11-6-9 35-35 x 26 11-6-9 34-34; tabela RSSSF x Wikipédia, Sông Lam Nghệ An: 26 10-7-9 46-38 x 26 10-7-9 45-35; tabela RSSSF x Wikipédia, Thanh Hóa: 26 8-9-9 25-32 x 26 8-9-9 35-32; tabela RSSSF x Wikipédia, Hòa Phát Hà Nội: 26 2-9-15 21-44 x 26 2-9-15 26-48.

### 2009

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a tabela; ficam os jogos da RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 180 placares iguais, 2 diferentes.
- Diferenças: 2009-06-27 Hải Phòng 0-3 Bình Dương (ogol 1-2); 2009-08-02 Đà Nẵng 2-1 Nam Định (ogol 2-0); tabela RSSSF x Wikipédia, Đà Nẵng: 26 15-5-6 48-30 x 26 15-5-6 48-29; tabela RSSSF x Wikipédia, Đồng Tháp: 26 10-8-8 43-30 x 26 10-8-8 43-31; tabela RSSSF x Wikipédia, Nam Định: 26 8-7-11 32-36 x 26 8-7-11 31-36; tabela RSSSF x Wikipédia, Thanh Hóa: 26 5-4-17 32-68 x 26 5-4-17 32-69.

### 2010

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 placares iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Đồng Tháp x Navibank Sài Gòn: placar da Wikipédia (o ogol dá 0-1).
- Vissai Ninh Bình x Bình Dương: placar da Wikipédia (o ogol dá 2-0).
- Hà Nội (1956) x Thanh Hóa: placar da Wikipédia (o ogol dá 0-0).
- Hà Nội x Hà Nội (1956): placar da Wikipédia (o ogol dá 3-0).
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Vissai Ninh Bình: 26 11-6-9 37-36 x 26 11-6-9 37-35; tabela RSSSF x Wikipédia, Navibank Sài Gòn: 26 9-7-10 37-37 x 26 9-7-10 36-37.

### 2012

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- o Khatoco Khánh Hòa foi extinto em dezembro de 2012, depois da temporada.
- a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa.
- Đà Nẵng x Khánh Hòa (1976): placar da Wikipédia (o ogol dá 0-0).
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela, Sông Lam Nghệ An: RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 14, 'derrotas': 3, 'gols_pro': 45, 'gols_contra': 31}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 14, 'derrotas': 3, 'gols_pro': 44, 'gols_contra': 30}; tabela, Hà Nội (1956): RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 46, 'gols_contra': 47}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 45, 'gols_contra': 46}; tabela, Kiên Giang: RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 30, 'gols_contra': 39}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 29, 'gols_contra': 38}; tabela, Khánh Hòa (1976): RSSSF {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 34, 'gols_contra': 35}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 33, 'gols_contra': 34}; tabela RSSSF x Wikipédia, Sông Lam Nghệ An: 26 9-14-3 45-31 x 26 9-14-3 44-30; tabela RSSSF x Wikipédia, Khánh Hòa (1976): 26 9-5-12 34-35 x 26 9-5-12 33-34; tabela RSSSF x Wikipédia, Đồng Tháp: 26 7-9-10 32-37 x 26 7-9-10 32-38.

### 2013

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o Xuân Thành Sài Gòn foi excluído depois de 20 rodadas e os jogos dele, anulados (RSSSF: "excluded; all results annulled"): fica fora da tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 placares iguais, 2 diferentes.
- Wikipédia: 108 placares iguais, 1 diferentes.
- Diferenças: 2013-05-04 Đồng Nai 2-2 Hải Phòng (ogol 0-4); 2013-07-28 Hải Phòng 4-0 Đồng Nai (ogol 2-2); 2013-05-10 Long An 1-2 Hải Phòng (Wikipédia 1-0).

### 2014

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Vissai Ninh Bình desistiu depois de 8 rodadas e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"): fica fora da tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 2 diferentes.
- Diferenças: 2014-02-16 Quảng Nam 3-5 Hoàng Anh Gia Lai (Wikipédia 2-1); 2014-07-19 Hoàng Anh Gia Lai 1-2 Quảng Nam (Wikipédia 3-5); tabela RSSSF x Wikipédia, Hà Nội: 22 14-5-3 66-40 x 22 14-5-3 66-39; tabela RSSSF x Wikipédia, Thanh Hóa: 22 12-4-6 32-34 x 22 12-4-6 32-49; tabela RSSSF x Wikipédia, Than Quảng Ninh: 22 9-2-11 43-44 x 22 9-2-11 42-44; tabela RSSSF x Wikipédia, Hải Phòng: 22 5-6-11 26-37 x 22 5-6-11 16-27.

### 2015

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 175 placares iguais, 7 diferentes.
- Diferenças: 2015-01-31 Đồng Tháp 3-0 Quảng Nam (Wikipédia 1-0); 2015-02-07 Đồng Tháp 0-1 Khánh Hòa (Wikipédia 1-0); 2015-04-12 Đồng Tháp 1-3 Thanh Hóa (Wikipédia 2-0); 2015-04-19 Đồng Tháp 1-3 Sông Lam Nghệ An (Wikipédia 2-2); 2015-05-01 Đồng Tháp 2-0 Hà Nội (Wikipédia 1-2); 2015-07-05 Đồng Tháp 2-1 Than Quảng Ninh (Wikipédia 0-0); 2015-07-23 Đồng Tháp 2-1 Long An (Wikipédia 1-1).

### 2016

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o Hà Nội mudou para a Cidade de Ho Chi Minh em abril, depois de 4 jogos, com o nome Sài Gòn (RSSSF: "Hà Nội were relocated to Thành phố Hồ Chí Minh and renamed Sài Gòn").
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Than Quảng Ninh: 26 13-5-8 39-31 x 26 13-5-8 39-32.

### 2017

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Khánh Hòa: 26 11-8-7 38-37 x 26 11-8-7 38-36; tabela RSSSF x Wikipédia, Đà Nẵng: 26 8-9-9 36-34 x 26 8-9-9 36-35.

### 2018

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Sài Gòn: 26 9-4-13 38-42 x 26 9-4-13 36-40; tabela RSSSF x Wikipédia, Thành phố Hồ Chí Minh: 26 7-6-13 37-45 x 26 7-6-13 36-44.

### 2019

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 placares iguais, 0 diferentes.
- Wikipédia: 154 placares iguais, 2 diferentes.
- Diferenças: 2022-11-19 Bình Định 2-1 Thành phố Hồ Chí Minh (Wikipédia 1-2); 2022-11-19 Hồng Lĩnh Hà Tĩnh 2-1 Thanh Hóa (Wikipédia 1-2).

### 2023/24

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.

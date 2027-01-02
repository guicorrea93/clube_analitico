# Campeonato Vietnamita (`vie-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/vie-1/pacote/`, do código `coleta/vie-1/` e do relatório `docs/coleta/vie-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 43, de 1980 a 2025/26; 0 sem jogos.
- **Jogos:** 5303 (5302 com placar); **gols:** 14130; **gols com autor:** 6092 (43%); **cartões:** 0.
- **Clubes:** 60; **artilheiros:** 11 edições com artilheiro (16 linhas, com empates).
- **Classificação final:** 43 edições; **tabelas publicadas guardadas para conferência:** 702 linhas.
- **No banco:** sim; **último commit do pacote:** e572b658.
- **Observação da competição:** liga nacional unificada desde 1980 (National A1 Football Cup, campeonato nacional, V-League e, desde 2013, V.League 1); as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979 não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 43. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 edições da lista de campeões da RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), completo em duas partes: a 1 com as temporadas de tabela única (1997, 1998 e de 1999/00 a 2025/26, menos 2020 e 2023); a 2 com 2021 (abandonada) e as em fases: 1980 a 1985 pela RSSSF (grupos, segunda fase, mata-mata; a classificação pela tabela agregada da RSSSF), 1986 a 1996 pela Wikipédia (as tabelas dos grupos, quase sempre com a fonte VFF, e os jogos do mata-mata; os jogos de 3 grupos de 1987 e 1989 pelo PDF da VFF), 2020 e 2023 pela RSSSF (a segunda fase em dois grupos, com os pontos da primeira). Campeão e vice: a lista da RSSSF (`vietchamp.html`; o vice de 1991 pela Wikipédia e pelo PDF da VFF). Títulos: Thể Công-Viettel 6, Hà Nội 6, Thành phố Hồ Chí Minh 4, Bình Dương 4, Nam Định 3, Đà Nẵng 3, Sông Lam Nghệ An 3, Đồng Tháp 2, Hoàng Anh Gia Lai 2, Long An 2, Công An Hà Nội 2, Hà Nội (1956) 1, Công An Hà Nội (1956) 1, Hải Quan 1, Công An TP Hồ Chí Minh (1979) 1, Quảng Nam 1.

**Fontes:** RSSSF (`data/coleta/vie-1/rsssf/`, pasta `tablesv/`: uma página por temporada, com a tabela e as rodadas com as datas de 1999/00 em diante, e os autores de 2004 a 2007 e de parte de 2009; 2011 e 2012 só com a tabela); ogol (competição "liga-vietnamita", jogos de 2009 em diante, `data/coleta/vie-1/ogol/` e `data/cache/ogol-vie-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2011 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/vie-1/wikipedia/`); desde as pendências de fonte de 25/12/2026, também: os PDFs da federação (VFF, `vff.org.vn/uploads/docs/<ano>.pdf`, a fonte que a Wikipédia cita; texto em `data/coleta/vie-1/vff/`, `vff.py`), com todos os jogos de 1997 e 1998 e os de alguns grupos de 1987 e 1989; a Wikipédia em vietnamita (`wikipedia/vi/`, `wiki_vi.py`: os jogos de 1997 a 2003 e de 2021 a 2023 com a data, os autores e o público, quase sempre com o relatório da época); o transfermarkt (as rodadas, com os autores dos gols de 2017 em diante, `transfermarkt/`).

**Clubes:** 60, todos do Vietnã. Nome em vietnamita, com os acentos e sem o patrocinador do ano (os nomes mudam quase todo ano: "TCDK.SLNA", "DPM.Nam Dinh", "XM Vicem Hải Phòng"), com o ano de fundação quando dois clubes têm o mesmo nome. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a da RSSSF pelos números (motivos no `coleta/vie-1/clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel; Hà Nội = Hà Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt = Hà Nội ACB; Thanh Hóa = Halida = Lam Sơn = FLC = Đông Á Thanh Hóa (conferido em 24/12/2026); separados: Công An Hà Nội (1956) ≠ Công An Hà Nội (refundado em 2008; a RSSSF conta juntos), Khánh Hòa (1976) ≠ Khánh Hòa, Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội, Than Quảng Ninh (1956, extinto em 1991) ≠ Than Quảng Ninh (refundado em 1994). Dos anos 80: Bình Định = Công Nhân Nghĩa Bình; Khánh Hòa (1976) = Phú Khánh; Nam Định = Công Nghiệp Hà Nam Ninh; Bình Dương = Sông Bé; Đà Nẵng = Quảng Nam-Đà Nẵng; Công An Thanh Hóa (o time da polícia, de 1986 a 1993/94, extinto em 1994) ≠ Thanh Hóa (refundado em 2000 por outro dono; o artigo da temporada liga um ao outro); Quân Khu 4 (2009, de Vinh) ≠ Navibank Sài Gòn (o banco recebeu o time e o levou para a Cidade de Ho Chi Minh). Os dois separados por decisão do Guilherme de 24/12/2026.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (o clube que desistiu ou foi excluído: 1999/00, 2013, 2014) ficam de fora. Jogos: a RSSSF; o ogol em 2011 e 2012 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF fecha com ele, e para conferir. Correções com prova em `coleta/vie-1/explicacoes.py`. Classificação: a tabela final da RSSSF (em 1997, a tabela final impressa no PDF da VFF, D-287; em 1998, a da Wikipédia, com a fonte VFF; os jogos dessas duas pelo PDF da VFF), com o campeão em cima e os empatados em pontos pelo confronto direto (o critério do regulamento, D-263); nas temporadas em fases, a tabela agregada da RSSSF (1980 a 1985), as tabelas finais dos dois grupos da segunda fase (2020 e 2023) ou o mata-mata e depois cada fase, pela posição no grupo (1986 a 1996; 1995, a ordem do artigo; o grupo B de 1987 pela tabela impressa no PDF da VFF, D-287). Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela e, com a nota da prova, o que perdeu a repescagem ("NB: X relegated") ou ficou abaixo da linha de corte (explicacoes.REBAIXADO_NOTA, 30/12/2026); o que caiu no campo e ficou pela vaga de outro fica com a marca e a nota (D-269 e D-319: 2003, 2009, 2011 e 2012; explicacoes.REBAIXADO_FICOU). O "drw" de 1986 (empate sem placar, decidido nos pênaltis) fica "emp" sem gols (código comum a). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (com os autores do transfermarkt e da Wikipédia vi, só quando a soma dá a lista da Wikipédia en); em 1997 e 1998, o do PDF da VFF. Autores dos gols: a RSSSF; nos jogos sem autor, o transfermarkt e a Wikipédia vi, só quando os gols com autor somam o placar do jogo, lado a lado (o placar do pacote não muda; as diferenças ficam na conferência). Datas (regra D-228, 25/12/2026): jogo com intervalo de datas na página fica sem data; a liga não tem esse caso (os cabeçalhos de vários dias das páginas da RSSSF são da copa, da repescagem e da A2).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 28.
- **Edições com alguma tabela divergente** (6; motivo no relatório, na edição): 1982/83, 1985, 1997, 2003, 2008, 2012.
- **Edições sem tabela para conferir** (9): 1986, 1987, 1989, 1990, 1991, 1992, 1993/94, 1995, 1996.
- **Edições com menos jogos que o esperado:** 1982/83 (155 de 154).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 8 | 784 | 1% | 0% | 18% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 489 | 74% | 37% | 96% | 0% | 0% | 16% | 46% | 0.0 |
| 2000s | 9 | 1278 | 100% | 0% | 100% | 0% | 0% | 0% | 55% | 0.0 |
| 2010s | 10 | 1698 | 100% | 11% | 100% | 0% | 0% | 0% | 21% | 0.0 |
| 2020s | 7 | 1054 | 100% | 0% | 100% | 0% | 0% | 0% | 100% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1980 a 1982/83: 17 clubes
- 1984 a 1985: 18 clubes
- 1986: 20 clubes
- 1987: 27 clubes
- 1989: 32 clubes
- 1990: 18 clubes
- 1991: 19 clubes
- 1992: 4 clubes
- 1993/94: 15 clubes
- 1995: 14 clubes
- 1996 a 1997: 12 clubes
- 1998 a 1999/00: 14 clubes
- 2000/01 a 2001/02: 10 clubes
- 2003 a 2005: 12 clubes
- 2006: 13 clubes
- 2007 a 2012: 14 clubes
- 2013: 11 clubes
- 2014: 12 clubes
- 2015 a 2021: 14 clubes
- 2022: 13 clubes
- 2023 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1980 a 1989: 2
- 1990 a 1995: 
- 1996 a 2025/26: 3

**Nome oficial:**

- 1980 a 1989: Giải bóng đá A1 toàn quốc (National A1 Football Cup) <ano>
- 1990 a 1999/00: Giải vô địch quốc gia (Campeonato Nacional) <ano>
- 2000/01 a 2012: V-League <ano>
- 2013 a 2025/26: V.League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1980: primeira fase (3 grupos), fase final
- 1981/82: primeira fase (2 grupos), segunda fase
- 1982/83: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final, repescagem do rebaixamento
- 1984: primeira fase (3 grupos), segunda fase (2 grupos), semifinais, disputa do 3º lugar, final, repescagem do rebaixamento
- 1985: primeira fase (3 grupos), segunda fase (2 grupos), final, repescagem do rebaixamento
- 1986: primeira fase (3 grupos), segunda fase
- 1987: primeira fase (3 grupos), segunda fase (3 grupos), quartas de final, semifinais, disputa do 3º lugar, final
- 1989: primeira fase (3 grupos), segunda fase (3 grupos), semifinais, disputa do 3º lugar, final
- 1990: primeira fase (3 grupos), segunda fase (2 grupos), semifinais, final
- 1991: primeira fase (3 grupos), quartas de final, semifinais, final
- 1992: semifinais, final
- 1993/94: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final
- 1995: final
- 1996: primeira fase, fase final (2 grupos), disputa do 3º lugar, final
- 1997: pontos corridos, 12 clubes
- 1998 a 1999/00: pontos corridos, 14 clubes
- 2000/01 a 2001/02: pontos corridos, 10 clubes
- 2003 a 2005: pontos corridos, 12 clubes
- 2006: pontos corridos, 13 clubes
- 2007 a 2012: pontos corridos, 14 clubes
- 2013: pontos corridos, 11 clubes
- 2014: pontos corridos, 12 clubes
- 2015 a 2019: pontos corridos, 14 clubes
- 2020: primeira fase em turno único (14 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 6) com os pontos da primeira
- 2021: pontos corridos, 14 clubes (abandonada)
- 2022: pontos corridos, 13 clubes
- 2023: primeira fase em turno único (14 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 6) com os pontos da primeira
- 2023/24 a 2025/26: pontos corridos, 14 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1980: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1981/82: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 1982/83: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Repescagem do rebaixamento (mata_mata, jogo_unico)
- 1984: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Repescagem do rebaixamento (liga)
- 1985: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 2 grupos); Final (mata_mata, jogo_unico); Repescagem do rebaixamento (liga)
- 1986: Primeira fase (grupos, 3 grupos); Segunda fase (liga)
- 1987: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 3 grupos); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 3 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1990: Primeira fase (grupos, 3 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992: Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1993/94: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996: Primeira fase (liga); Fase final (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2023: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 40 edições
- Wikipédia: 2 edições
- VFF: 1 edições

**Observações das edições:**

- 1980: 17 clubes em três grupos (a RSSSF fala em 8 do campeonato do Norte e 10 do Sul); os campeões dos grupos no triangular final; classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada)
- 1981/82: classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada)
- 1982/83: os jogos da RSSSF não fecham as tabelas dela em três pares da primeira fase (Công Nhân Xây Dựng Hà Nội x Quân Khu Thủ Đô, Nam Định x Quân Khu 3, Sở Công nghiệp x Hải Quan: um empate na lista que seria outro placar na tabela); a tabela agregada dá 23 jogos ao Cảng Hải Phòng e 21 ao Cảng Sài Gòn, e os jogos, o contrário; sem outra fonte, ficam os jogos e a ordem da tabela agregada; classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada)
- 1984: a tabela agregada da RSSSF diz ignorar os pênaltis, mas conta como vitória e derrota os empates da segunda fase e da repescagem decididos nos pênaltis (11 clubes com 1 a 3 empates a menos que os jogos); ficam os jogos (com os pênaltis) e a ordem da tabela agregada; classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada); os pontos dos grupos com pênaltis seguem as notas da RSSSF
- 1985: semifinais por W.O.: o Thể Công (Câu lạc bộ Quân đội) e o Công An Hà Nội (1956) foram desclassificados por terem "arranjado" o último jogo do grupo (RSSSF); empate decidido nos pênaltis nos grupos da segunda fase e na repescagem (2 pontos e 1 gol a mais ao vencedor); os jogos da RSSSF não fecham as tabelas dela em 6 clubes da primeira fase e 4 da repescagem do rebaixamento (gols a mais; na repescagem, o Than Quảng Ninh com 4 vitórias nos jogos e 3 na tabela); sem outra fonte, ficam os jogos e a ordem da tabela agregada; classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada); os pontos dos grupos com pênaltis seguem as notas da RSSSF
- 1986: Thể Công-Viettel: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Hải Quan: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Sở Công nghiệp TP Hồ Chí Minh: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Nam Định: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An TP Hồ Chí Minh (1979): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Đà Nẵng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Phòng Không: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An Hà Nội (1956): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Cảng Hải Phòng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Khánh Hòa (1976): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Quân Khu Thủ Đô: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus); Lương Thực Thực Phẩm: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata); primeira fase, Grupo A: 0 dos 42 jogos; primeira fase, Grupo B: 0 dos 42 jogos; primeira fase, Grupo C: 0 dos 30 jogos; segunda fase: 5 dos 15 jogos
- 1987: as tabelas impressas no PDF da VFF dos grupos A e C da primeira fase não fecham por dentro (A: o Quân Đội com 3-6-2, 11 jogos, e 40 vitórias para 45 derrotas; C: 166 gols pró e 168 contra): ficam as da Wikipédia (a D-287 vale para a tabela impressa que fecha, a do grupo B); primeira fase, Grupo B: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia (não a impressa no próprio PDF, que é a que fica: D-287); segunda fase, Grupo 3: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia; primeira fase, Grupo B, Công An Hà Nội (1956): gp 30, gc 20 (o PDF imprime 31/12; com 30/20 (o saldo da Wikipédia) os gols pró e contra do grupo fecham (189 e 189); impresso: gp 31, gc 12); primeira fase, Grupo B: a tabela impressa no PDF da VFF ("Xếp hạng bảng B"), que fecha por dentro (D-287, D-74), no lugar da da Wikipédia; a ordem muda: Thành phố Hồ Chí Minh 1º (Wikipédia 2º), Đà Nẵng 2º (Wikipédia 1º), Tiền Giang 5º (Wikipédia 6º), Công An Thanh Hóa 6º (Wikipédia 7º), Nam Định 7º (Wikipédia 5º); Thể Công-Viettel: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); An Giang: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Khánh Hòa (1976): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Thành phố Hồ Chí Minh: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Lâm Đồng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An Hà Nội (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Bình Định: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Hải Phòng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Dệt Nam Định: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus); Tiền Giang: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Than Quảng Ninh (1956): -4 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An Quảng Nam-Đà Nẵng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An Thanh Hóa: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Nam Định: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Điện Hải Phòng: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus); Quân Khu 3: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Long An: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Phòng Không: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata); primeira fase, Grupo A: 0 dos 72 jogos; primeira fase, Grupo B: 72 dos 72 jogos; primeira fase, Grupo C: 0 dos 72 jogos; segunda fase, Grupo 1: 0 dos 6 jogos; segunda fase, Grupo 2: 0 dos 6 jogos; segunda fase, Grupo 3: 6 dos 6 jogos
- 1989: primeira fase, Grupo B: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata); primeira fase, Grupo A: 0 dos 55 jogos; primeira fase, Grupo B: 45 dos 45 jogos; primeira fase, Grupo C: 0 dos 55 jogos; segunda fase, Grupo 1: 0 dos 21 jogos; segunda fase, Grupo 2: 0 dos 15 jogos; segunda fase, Grupo 3: 0 dos 15 jogos
- 1990: classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); sem os números da fase (primeira fase, segunda fase): pela posição no grupo; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1991: Hải Phòng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); An Giang: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Điện Hải Phòng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Thể Công-Viettel: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Long An: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus); Công An Hà Nội (1956): -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Hà Nội (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Đồng Tháp: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); Than Quảng Ninh (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus); Sông Lam Nghệ An: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata); primeira fase, Grupo A: 0 dos 30 jogos; primeira fase, Grupo B: 0 dos 42 jogos; primeira fase, Grupo C: 0 dos 30 jogos; vice: a lista da RSSSF dá a final Hải Quan 2-0 Công an (Hải Phòng), e a página dela de 1991 é confusa ("Quang Nam (?!)", "Winners: Quang Nam" na segunda fase); a Wikipédia dá a final em 9/6/1991, Hải Quan 2-2 Quảng Nam-Đà Nẵng, 3-2 nos pênaltis, com os autores, o público (25.000) e o link do registro, e o Hải Phòng eliminado na semifinal (2-2, 8-9 nos pênaltis pelo Hải Quan), como o PDF da federação (VFF) e o Vietnamnet de 2004: o vice é o Quảng Nam-Đà Nẵng (o Đà Nẵng)
- 1992: classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1993/94: primeira fase, Grupo A: a Wikipédia só lista os clubes, sem a ordem; primeira fase, Grupo B: a Wikipédia só lista os clubes, sem a ordem; segunda fase, Grupo 1: a Wikipédia só lista os clubes, sem a ordem; segunda fase, Grupo 2: a Wikipédia só lista os clubes, sem a ordem; classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); sem os números da fase (primeira fase, segunda fase): pela posição no grupo; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1995: classificação: a da Wikipédia ("Standings", só a ordem)
- 1996: classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata); primeira fase: 0 dos 132 jogos; fase final, Grupo A: 0 dos 6 jogos; fase final, Grupo B: 0 dos 6 jogos
- 1997: a tabela final é a impressa no PDF da federação (D-287); os 132 jogos pelo mesmo PDF (VFF, vff.org.vn/uploads/docs/1997.pdf), com a rodada; a RSSSF só tem a tabela de junho (7 rodadas, que fecha com os jogos do PDF) e um jogo da 22ª rodada (Cảng Sài Gòn 0-0 Thể Công); a classificação é a tabela final impressa no PDF da VFF ("Bảng xếp hạng chung cuộc", pág. 2), que a Wikipédia vi copia e que fecha por dentro (103 vitórias e 103 derrotas, 29 empates; 314 gols pró, os "314 bàn thắng" do texto do PDF, e 315 contra): decisão D-287 (30/12/2026), pela D-74; a da Wikipédia en (a soma dos jogos) ficava antes. Os 132 jogos do PDF (317 gols) não fecham essa tabela: dão a da Wikipédia en em 11 clubes, e o Lâm Đồng fecha com a impressa (com o 0-2 do An Giang x Lâm Đồng da grade da Wikipédia vi, VFF_CORRIGE); sem fonte dos jogos que a fecham, ficam os jogos do PDF e a tabela impressa. Campeão, vice, 3º e os dois rebaixados não mudam (o Vĩnh Long passa a 11º e o An Giang a 12º); Hải Quan na tabela do PDF: pontos 31 (o PDF imprime 21 pontos; 9-4-9 dá 31, e com 31 os pontos fecham a tabela; impresso: pontos 21); An Giang x Lâm Đồng (2ª rodada): 0-2, placar da grade de jogos da Wikipédia vi (2ª rodada, "An Giang - Lâm Đồng 0-2"; as outras 109 partidas da grade batem com o PDF); o PDF da VFF dá 2-0, e a tabela de junho da RSSSF conta o 2-0 (talvez o placar de campo, mudado depois); o 0-2 fecha a tabela final do Lâm Đồng (a impressa no PDF) e a do An Giang na Wikipédia en (VIE1-002); 1 gol(s) com a grafia do jogador unificada no clube (D-313: Tuán Thành -> Tuấn Thành)
- 1998: a tabela final é a da Wikipédia (fonte: VFF); os jogos pelo PDF da federação (VFF, vff.org.vn/uploads/docs/1998.pdf), com a rodada, e pela Wikipédia vi (a data, a hora, o público e os autores, com o relatório da época, vnn.vn), que bate com o PDF em 180 dos 182 jogos (nos 2 outros fica o placar da Wikipédia vi, que fecha a tabela); resultados cancelados (fora dos jogos, como na tabela): Công An Hà Nội 0-1 Công An Hải Phòng (15ª rodada, 3 pontos a menos ao Công An Hà Nội), Bình Dương 0-0 Nam Định (13ª) e Bình Dương 4-4 Khánh Hòa (17ª; 2 pontos a menos ao Bình Dương); Nam Định x Hải Phòng (1ª rodada): 1-0, placar da Wikipédia vi (1/3/1998, gol de Văn Tuấn aos 21', com o relatório da época, vnn.vn); o PDF da VFF dá 0-1; com o 1-0, o Nam Định e o Công An Hải Phòng fecham a tabela; Thể Công-Viettel x Công An TP Hồ Chí Minh (1979) (25ª rodada): 3-1, placar da Wikipédia vi (11/6/1998, gols de Mạnh Dũng, Minh Tiến e Việt Hoàng; Sỹ Thành); o PDF da VFF dá o placar ao contrário (1-3); com o 3-1, o Thể Công e o Công An TP Hồ Chí Minh fecham a tabela; Công An Hà Nội (1956): -3 ponto(s) na tabela (Wikipédia; punição ou bônus); Bình Dương: -2 ponto(s) na tabela (Wikipédia; punição ou bônus); 4 gol(s) com a grafia do jogador unificada no clube (D-313: Sỹ Thuỷ -> Sỹ Thủy; Ðặng Ðạo -> Đặng Đạo; Đại Ninh -> Ðại Ninh; Đức Thắng -> Ðức Thắng)
- 1999/00: o Vĩnh Long desistiu depois de 13 rodadas e os jogos dele foram anulados (RSSSF: "Vinh Long's matches annulled"): fica na tabela sem jogos; a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); a Wikipédia vi dá o de 19/3 em Hanói (Công An Hà Nội 3-0 Đà Nẵng, estádio Hàng Đẫy): fica o mando dela (MANDO_CORRIGE), com o mesmo placar; Công An Hà Nội (1956) x Đà Nẵng (2000-03-19): mando da Wikipédia vi (17ª rodada, 19/3/2000, Công An Hà Nội 3-0 Đà Nẵng no estádio Hàng Đẫy, de Hanói); a RSSSF dá os dois jogos do par com o Đà Nẵng em casa ("Da Nang 0-3 Cong An Hanoi", "earlier erroneously reported 3-0"); a ida foi em Đà Nẵng (1-1, 8/12/1999, estádio Chi Lăng); ordem dos empatados com 34 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Nam Định (4 pontos, saldo +1, 3 gols), Đồng Tháp (1 pontos, saldo -1, 2 gols); a RSSSF dá Đồng Tháp, Nam Định; 1 gol(s) com a grafia do jogador unificada no clube (D-313: Xuân Thành -> Xuân Thanh)
- 2003: os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 (um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos; 18 gol(s) com a grafia do jogador unificada no clube (D-313: Bảo Khanh -> Bao Khanh; Bảo Tâm -> Bao Tâm; Minh Hải -> Minh Hai; Trọng Lộc -> Trong Loc; Tân Thịnh -> Tân Thinh; Văn Quyến -> Van Quyen; Văn Tâm -> Van Tâm; Văn Đàn -> Van Ðàn)
- 2004: 25 gol(s) com a grafia do jogador unificada no clube (D-313: Anh Tuan -> Anh Tuấn; Hoang Hung -> Hoàng Hùng; Huỳnh Ðiep -> Huynh Ðiep; Huỳnh Ðuc -> Huynh Ðuc; Liem Thanh -> Liêm Thanh; Minh Hài -> Minh Hai; Ngoc Tho -> Ngọc Thọ; Phuong Nam -> Phương Nam; Quoc Trung -> Quốc Trung; Tai Em -> Tài Em; Thanh Thuong -> Thanh Thưởng; Thanh Xuan -> Thanh Xuân; Trung Kien -> Trung Kiên; Van Ngan -> Van Ngân; Viet Hoàng -> Việt Hoàng; uc Thang -> Đức Thắng)
- 2005: 9 gol(s) com a grafia do jogador unificada no clube (D-313: Hái Lâm -> Hai Lâm; Hô Van Loi -> Ho Van Loi; Hông Minh -> Hong Minh; Hông Viêt -> Hong Viet; Nguyên Van Linh -> Nguyen Van Linh; Quôc Vuong -> Quoc Vuong; Truòng Giang -> Truong Giang; Van Tam -> Van Tâm)
- 2006: 12 gol(s) com a grafia do jogador unificada no clube (D-313: Hong Viêt -> Hong Viet; Lê Công Vinh -> Le Cong Vinh; Lê Huynh Ðúc -> Lê Huynh Ðuc; Tan Tài -> Tan Tai; Thiên Hao -> Thien Hao; Tran Ðúc Duong -> Tran Ðuc Duong; Tràn Trong Lôc -> Tran Trong Loc; Tân Tài -> Tan Tai; Viêt Hoàng -> Viet Hoàng)
- 2007: ordem dos empatados com 34 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Thành phố Hồ Chí Minh (8 pontos, saldo +4, 8 gols), Thanh Hóa (5 pontos, saldo -1, 5 gols), Khánh Hòa (1976) (2 pontos, saldo -3, 4 gols); a RSSSF dá Thành phố Hồ Chí Minh, Khánh Hòa (1976), Thanh Hóa; 11 gol(s) com a grafia do jogador unificada no clube (D-313: Cong Vinh -> Công Vinh; Helio D.S.Assis -> Helio D.S. Assis; Kim Bình -> Kim Binh; Minh Minh -> Minh Mính; Ngu Chi Thang -> Ngu Chí Thang; Tai Em -> Tài Em; Thanh Thong -> Thành Thông)
- 2008: o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: "1 point deducted and given 3 additional goals against"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros gols em 8 clubes (a da RSSSF fecha com os jogos); ordem dos empatados com 39 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Thành phố Hồ Chí Minh (6 pontos, saldo +1, 8 gols), Khánh Hòa (1976) (6 pontos, saldo +0, 5 gols), Hoàng Anh Gia Lai (6 pontos, saldo -1, 6 gols); a RSSSF dá Khánh Hòa (1976), Hoàng Anh Gia Lai, Thành phố Hồ Chí Minh; Sông Lam Nghệ An: -1 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2009: o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a tabela; ficam os jogos da RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2011: Đồng Tháp x Navibank Sài Gòn: placar da Wikipédia (o ogol dá 0-1); Vissai Ninh Bình x Bình Dương: placar da Wikipédia (o ogol dá 2-0); Hà Nội (1956) x Thanh Hóa: placar da Wikipédia (o ogol dá 0-0); Hà Nội x Hà Nội (1956): placar da Wikipédia (o ogol dá 3-0)
- 2012: o Khatoco Khánh Hòa foi extinto em dezembro de 2012, depois da temporada; a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa; Đà Nẵng x Khánh Hòa (1976): placar da Wikipédia (o ogol dá 0-0); de 31/12/2011 a 19/08/2012 (Wikipédia en, "started on 31 December 2011"; vi, "khởi tranh vào ngày 31 tháng 12 năm 2011")
- 2013: o Xuân Thành Sài Gòn foi excluído depois de 20 rodadas e os jogos dele, anulados (RSSSF: "excluded; all results annulled"): fica fora da tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2014: o Vissai Ninh Bình desistiu depois de 8 rodadas e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"): fica fora da tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2016: o Hà Nội mudou para a Cidade de Ho Chi Minh em abril, depois de 4 jogos, com o nome Sài Gòn (RSSSF: "Hà Nội were relocated to Thành phố Hồ Chí Minh and renamed Sài Gòn"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 14º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2021: campeonato abandonado depois de 12 rodadas, pela pandemia de covid-19 (RSSSF: "league abandoned due to Covid-19 pandemic"); a tabela do abandono; a segunda fase (grupo do título e do rebaixamento) não foi jogada; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; sem campeão: campeonato abandonado (RSSSF: "abandoned"; a pandemia de covid-19); a classificação é a tabela no momento do abandono
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023: classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 14º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; ordem dos empatados com 35 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Hải Phòng (6 pontos, saldo +2, 7 gols), Thanh Hóa (6 pontos, saldo -1, 6 gols), Bình Dương (6 pontos, saldo -1, 5 gols); a RSSSF dá Hải Phòng, Bình Dương, Thanh Hóa
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Thể Công-Viettel: 6
- Hà Nội: 6
- Thành phố Hồ Chí Minh: 4
- Bình Dương: 4
- Nam Định: 3
- Đà Nẵng: 3
- Sông Lam Nghệ An: 3
- Đồng Tháp: 2
- Hoàng Anh Gia Lai: 2
- Long An: 2
- Công An Hà Nội: 2
- Hà Nội (1956): 1
- Công An Hà Nội (1956): 1
- Hải Quan: 1
- Công An TP Hồ Chí Minh (1979): 1
- Quảng Nam: 1
- Sem campeão: 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1980 | Hà Nội (1956) | Công An Hà Nội (1956) |
| 1981/82 | Thể Công-Viettel | Quân Khu Thủ Đô |
| 1982/83 | Thể Công-Viettel | Hải Quan |
| 1984 | Công An Hà Nội (1956) | Thể Công-Viettel |
| 1985 | Nam Định | Sở Công nghiệp TP Hồ Chí Minh |
| 1986 | Thành phố Hồ Chí Minh | Thể Công-Viettel |
| 1987 | Thể Công-Viettel | Đà Nẵng |
| 1989 | Đồng Tháp | Thể Công-Viettel |
| 1990 | Thể Công-Viettel | Đà Nẵng |
| 1991 | Hải Quan | Đà Nẵng |
| 1992 | Đà Nẵng | Hải Phòng |
| 1993/94 | Thành phố Hồ Chí Minh | Công An TP Hồ Chí Minh (1979) |
| 1995 | Công An TP Hồ Chí Minh (1979) | Huế |
| 1996 | Đồng Tháp | Công An TP Hồ Chí Minh (1979) |
| 1997 | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 1998 | Thể Công-Viettel | Sông Lam Nghệ An |
| 1999/00 | Sông Lam Nghệ An | Công An TP Hồ Chí Minh (1979) |
| 2000/01 | Sông Lam Nghệ An | Nam Định |
| 2001/02 | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 2003 | Hoàng Anh Gia Lai | Long An |
| 2004 | Hoàng Anh Gia Lai | Nam Định |
| 2005 | Long An | Đà Nẵng |
| 2006 | Long An | Bình Dương |
| 2007 | Bình Dương | Long An |
| 2008 | Bình Dương | Long An |
| 2009 | Đà Nẵng | Bình Dương |
| 2010 | Hà Nội | Hải Phòng |
| 2011 | Sông Lam Nghệ An | Hà Nội |
| 2012 | Đà Nẵng | Hà Nội |
| 2013 | Hà Nội | Đà Nẵng |
| 2014 | Bình Dương | Hà Nội |
| 2015 | Bình Dương | Hà Nội |
| 2016 | Hà Nội | Hải Phòng |
| 2017 | Quảng Nam | Thanh Hóa |
| 2018 | Hà Nội | Thanh Hóa |
| 2019 | Hà Nội | Thành phố Hồ Chí Minh |
| 2020 | Thể Công-Viettel | Hà Nội |
| 2021 | — | — |
| 2022 | Hà Nội | Hải Phòng |
| 2023 | Công An Hà Nội | Hà Nội |
| 2023/24 | Nam Định | Bình Định |
| 2024/25 | Nam Định | Hà Nội |
| 2025/26 | Công An Hà Nội | Thể Công-Viettel |

**Rebaixados marcados na classificação:** 61 em 34 edições (só onde a tabela publicada marca a queda); quem mais caiu: Đồng Tháp (6), An Giang (4), Hà Nội (1956) (4), Huế (3), Bình Định (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1982/83: Nam Định +1
- 1986: Thể Công-Viettel -1
- 1986: Hải Quan -1
- 1986: Sở Công nghiệp TP Hồ Chí Minh -2
- 1986: Nam Định -1
- 1986: Công An TP Hồ Chí Minh (1979) -1
- 1986: Đà Nẵng -2
- 1986: Phòng Không -3
- 1986: Công An Hà Nội (1956) -1
- 1986: Cảng Hải Phòng -3
- 1986: Khánh Hòa (1976) -2
- 1986: Quân Khu Thủ Đô -4
- 1986: Lương Thực Thực Phẩm -1
- 1987: Thể Công-Viettel -2
- 1987: An Giang -1
- 1987: Khánh Hòa (1976) -1
- 1987: Thành phố Hồ Chí Minh -2
- 1987: Lâm Đồng -3
- 1987: Công An Hà Nội (1956) -2
- 1987: Bình Định -3
- 1987: Hải Phòng -3
- 1987: Dệt Nam Định -4
- 1987: Tiền Giang -1
- 1987: Than Quảng Ninh (1956) -4
- 1987: Công An Quảng Nam-Đà Nẵng -3
- 1987: Công An Thanh Hóa -1
- 1987: Nam Định -1
- 1987: Điện Hải Phòng -4
- 1987: Quân Khu 3 -2
- 1987: Long An -3
- 1987: Phòng Không -2
- 1991: Hải Phòng -2
- 1991: An Giang -2
- 1991: Điện Hải Phòng -2
- 1991: Thể Công-Viettel -2
- 1991: Long An -1
- 1991: Công An Hà Nội (1956) -3
- 1991: Hà Nội (1956) -2
- 1991: Đồng Tháp -3
- 1991: Than Quảng Ninh (1956) -2
- 1991: Sông Lam Nghệ An -3
- 1998: Công An Hà Nội (1956) -3
- 1998: Bình Dương -2
- 2008: Sông Lam Nghệ An -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vie-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 9)

- **1999/00 · 1:** «14.Vinh Long (Vinh Long)              13  0  4  9  7-23  4» → «Vinh Long (Vinh Long): 13 jogos, 0-4-9, 7-23, 4 pontos»: o retrospecto do Vĩnh Long antes da anulação ("their playing record was") vem como uma 14ª linha logo depois da tabela final e entrava nela: vira texto
- **2007 · 1:** «[abandoned at 2-0 in 66'; result 
  [A Vy 15, Helio 59]                    apparently stood]» → «[abandoned at 2-0 in 66'; result stood]
  [A Vy 15, Helio 59]»: a nota do TMN.CSG 2-0 H.Thanh Hoa (abandonado aos 66 minutos, "result apparently stood") vem partida em duas linhas, com os autores no meio: o jogo ficava de fora como abandonado
- **2004 · 1:** «Van Ngân 90}» → «Van Ngân 90]»: 6ª rodada: o colchete dos autores do Đồng Tháp 2-0 Thể Công fechado com "}" engolia o título da 7ª rodada, que ficava com a data da 6ª
- **2004 · 2:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)
- **2004 · 3:** «Anh Tu?n» → «Anh Tuấn»: "?" no lugar do "ấ" (Tuấn)
- **2005 · 1:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)
- **2006 · 1:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)
- **1980 · 1:** «Cang Hai Phong  0-0 1-1 Phong khong» → «Cang Hai Phong  0-0 1-1 An Giang»: grupo B, rodadas 2 e 7: o Phòng Không aparece duas vezes nas rodadas (também em "Phong khong 1-0 0-0 So CN TP.HCM") e o An Giang nenhuma; com o An Giang, as tabelas dos dois fecham com a da RSSSF
- **2023 · 1:** «HHoàng Anh Gia Lai     1-1» → «Hoàng Anh Gia Lai     1-1»: o "H" dobrado no Hoàng Anh Gia Lai

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 9)

- **1997:** a classificação é a tabela final impressa no PDF da VFF ("Bảng xếp hạng chung cuộc", pág. 2), que a Wikipédia vi copia e que fecha por dentro (103 vitórias e 103 derrotas, 29 empates; 314 gols pró, os "314 bàn thắng" do texto do PDF, e 315 contra): decisão D-287 (30/12/2026), pela D-74; a da Wikipédia en (a soma dos jogos) ficava antes. Os 132 jogos do PDF (317 gols) não fecham essa tabela: dão a da Wikipédia en em 11 clubes, e o Lâm Đồng fecha com a impressa (com o 0-2 do An Giang x Lâm Đồng da grade da Wikipédia vi, VFF_CORRIGE); sem fonte dos jogos que a fecham, ficam os jogos do PDF e a tabela impressa. Campeão, vice, 3º e os dois rebaixados não mudam (o Vĩnh Long passa a 11º e o An Giang a 12º)
- **1982/83:** os jogos da RSSSF não fecham as tabelas dela em três pares da primeira fase (Công Nhân Xây Dựng Hà Nội x Quân Khu Thủ Đô, Nam Định x Quân Khu 3, Sở Công nghiệp x Hải Quan: um empate na lista que seria outro placar na tabela); a tabela agregada dá 23 jogos ao Cảng Hải Phòng e 21 ao Cảng Sài Gòn, e os jogos, o contrário; sem outra fonte, ficam os jogos e a ordem da tabela agregada
- **1984:** a tabela agregada da RSSSF diz ignorar os pênaltis, mas conta como vitória e derrota os empates da segunda fase e da repescagem decididos nos pênaltis (11 clubes com 1 a 3 empates a menos que os jogos); ficam os jogos (com os pênaltis) e a ordem da tabela agregada
- **1985:** os jogos da RSSSF não fecham as tabelas dela em 6 clubes da primeira fase e 4 da repescagem do rebaixamento (gols a mais; na repescagem, o Than Quảng Ninh com 4 vitórias nos jogos e 3 na tabela); sem outra fonte, ficam os jogos e a ordem da tabela agregada
- **1999/00:** a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); a Wikipédia vi dá o de 19/3 em Hanói (Công An Hà Nội 3-0 Đà Nẵng, estádio Hàng Đẫy): fica o mando dela (MANDO_CORRIGE), com o mesmo placar
- **2003:** os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 (um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos
- **2008:** o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: "1 point deducted and given 3 additional goals against"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros gols em 8 clubes (a da RSSSF fecha com os jogos)
- **2009:** o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a tabela; ficam os jogos da RSSSF
- **2012:** a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa

### Identidade dos clubes

Regras em `coleta/vie-1/clubes_vie.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga vietnamita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube em vietnamita, com os acentos e sem o patrocinador do ano ("SHB.Đà Nẵng", "B.Bình
Dương", "Xi măng Hải Phòng" -> Đà Nẵng, Bình Dương, Hải Phòng), com o ano de fundação quando dois clubes têm o mesmo
nome (Công An Hà Nội (1956), Khánh Hòa (1976), Công An TP Hồ Chí Minh (1979), Hà Nội (1956)). As grafias mudam quase
todo ano (o patrocinador vem na frente do nome, "TCDK.SLNA", "DPM.Nam Dinh"); a chave tira os acentos, o "CLB." e a
cidade entre parênteses (menos no "Công An (Hà Nội)", em que a cidade é o clube).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/vie-1/wikipedia/clubes/, consulta de 22/12/2026), pelas tabelas
dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF pelos números) e pela lista de
campeões da RSSSF (rsssf/vietchamp.html):
- troca de nome, o mesmo clube: Thành phố Hồ Chí Minh = Cảng Sài Gòn (até 2009; "Thép Miền Nam-Cảng Sài Gòn" de 2005 a
  2008) = Công An TP Hồ Chí Minh de 2025/26 (o artigo: "Cảng Sài Gòn between 1975 and 2009, and Hồ Chí Minh City between
  2009 and 2025"; em 2025 a polícia ficou com o clube e trocou o nome. Confirmado em 24/12/2026: a Wikipédia vi
  "Câu lạc bộ bóng đá Công an Thành phố Hồ Chí Minh (1975)" diz que o clube "mang tính kế thừa pháp lý từ CLB TP.HCM"
  (é o sucessor legal do CLB TP.HCM) e cita a Tuổi Trẻ de 14/07/2025, "VFF đồng ý đổi tên 3 CLB bóng đá của TP.HCM" (a
  VFF aprovou a troca de nome); o "CLB TP.HCM (2025)" de hoje é o antigo Bà Rịa-Vũng Tàu); Thể Công-Viettel = Quân Đội =
  Câu lạc bộ Quân đội = Viettel (em 2009 vendeu a vaga da 1ª divisão ao Thanh Hóa e recomeçou da 3ª divisão em 2012,
  com a história e os títulos: o vendedor continua); Hà Nội = Hà Nội T&T (2006); Hà Nội (1956) = Tổng cục Đường sắt =
  Đường sắt Việt Nam = LG-ACB = Hà Nội ACB (o artigo "Hà Nội F.C. (1956)": "can be traced back to the Railway Authority
  football club"; em 2012 jogou na vaga do Hòa Phát, que se fundiu a ele: a RSSSF chama de "Hòa Phát (Hà Nội)" em 2012.
  Confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Hà Nội (1956)": no fim de 2011 a empresa do Hà Nội ACB
  "tiếp quản" (assumiu) o Hòa Phát, que o dono tinha desfeito, jogou com a vaga dele e passou a se chamar CLB Hà Nội;
  o elenco antigo foi para o time B, o "Trẻ Hà Nội". É a fusão em que fica a história do Hà Nội ACB, regra 4);
  Công An TP Hồ Chí Minh (1979) = Ngân hàng Đông Á (2002 a 2004; "2002 (become Dong A Bank)"); Hải Phòng = Công An Hải
  Phòng (até 2002) = Thép Việt-Úc, Mitsustar, Xi măng, Vicem Hải Phòng; Thanh Hóa = Halida/Xi măng Công Thanh Thanh Hóa
  (o clube de 1962) = Lam Sơn/FLC/Đông Á Thanh Hóa (o atual entrou em 2010 na vaga do Viettel e o de 1962 se fundiu a
  ele, que fica com a história: "founded 1962". Confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Thanh
  Hóa": em 18/01/2010 a província "giải tán" (desfez) o Thanh Hóa e o "sáp nhập" (fundiu) ao Lam Sơn Thanh Hóa, que
  tinha a vaga do Viettel; o clube conta a fundação de 1962 e voltou ao nome antigo, regra 4); Bình Dương = Becamex
  Bình Dương = Becamex TP Hồ Chí Minh
  (2025/26); Bình Định = Pisico, Boss, Hoa Lâm, Topenland, Quy Nhơn Bình Định; Nam Định = Công nghiệp Hà Nam Ninh e os
  nomes de patrocinador (Sông Đà, Mikado, Đạm Phú Mỹ, Megastar, Dược Nam Hà, Thép Xanh); Long An = Gạch Đồng Tâm Long An
  = Đồng Tâm Long An; Đồng Tháp = Delta, Cao su (TĐCS) Đồng Tháp; Đà Nẵng = Quảng Nam-Đà Nẵng = SHB Đà Nẵng; Huế =
  Thừa Thiên Huế = Huda Huế; Quảng Nam = QNK Quảng Nam; Khánh Hòa = Sanna Khánh Hòa;
- separados: Công An Hà Nội (1956) ≠ Công An Hà Nội (o de 1956 foi extinto em 2002, "sold their participation slot to
  Vietnam Airlines", e refundado em 2008 como Công An Nhân Dân, o de hoje: a RSSSF conta os três títulos juntos;
  confirmado em 24/12/2026 pela Wikipédia vi "Câu lạc bộ bóng đá Công an Hà Nội": "Năm 2002, đội bị giải thể" (em 2002 o
  time foi extinto), "bị giải thể hoàn toàn" (extinto de todo), e "tái lập" (refundado) em 2022 com a vaga do Công An
  Nhân Dân, o clube de 2008 que a polícia de Hanói assumiu e renomeou);
  Hàng Không Việt Nam (2003, na vaga comprada do Công An Hà Nội) ≠ os dois; Khánh Hòa (1976, o Khatoco, extinto em 2012
  depois de vender a vaga ao Hải Phòng) ≠ Khánh Hòa (o Sanna, de 2013); Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình
  (o clube foi comprado e levado para Ninh Bình em 2007: "bought by… VinaKansai cement company and moved to Ninh Bình")
  ≠ Ninh Bình (2025/26, o antigo Phù Đổng) ≠ Công An TP Hồ Chí Minh de 2025/26 (o Thành phố Hồ Chí Minh); Hòa Phát Hà
  Nội (até 2011) ≠ Hà Nội (1956); Sài Gòn (de 2016: o Hà Nội que se mudou para a Cidade de Ho Chi Minh em abril de 2016,
  o antigo time B do Thể Công) ≠ Hà Nội ≠ Xuân Thành Sài Gòn ≠ Navibank Sài Gòn; Hồng Lĩnh Hà Tĩnh (de 2019, o Hà Nội B
  levado para Hà Tĩnh) ≠ Hà Nội; PVF-CAND ≠ Công An Hà Nội;
  Công An Thanh Hóa (1986 a 1993/94) ≠ Thanh Hóa (2007 em diante): o artigo da temporada liga o Công An Thanh Hóa ao
  Thanh Hóa, mas a Wikipédia vi "Đội bóng đá Công an Thanh Hóa" diz que o time era da polícia da província, foi fundado
  em 1947 e "bị giải thể vào năm 1994" (extinto em 1994, depois de cair em 1993/94), e a vi "Câu lạc bộ bóng đá Thanh
  Hóa" diz "Năm 2000, Sở thể dục thể thao đã tái lập Đội bóng đá Thanh Hóa" (refundado em 2000 por outro dono, o órgão
  de esportes, na 3ª divisão): dois artigos, refundação = outro clube (decisão do Guilherme de 24/12/2026);
  Quân Khu 4 (2009, de Vinh, Nghệ An) ≠ Navibank Sài Gòn (2010 a 2012; "formerly known as Quân Khu 4"): a Thể thao & Văn
  hóa de 27/10/2009 ("QK4 được chuyển giao và mang tên mới NaviBank–Sài Gòn ở mùa 2010", web.archive.org/web/
  20091029232359/...) diz que o banco Nam Việt "tiếp nhận toàn bộ đội 1 QK4" (recebeu todo o time principal) e que "cái
  tên QK4 biến mất" (o nome sumiu); na vi, o Quân Khu 4 vai de 1998 a 2009 e o Navibank é fundado em 2009, com a sede
  levada de Vinh para a Cidade de Ho Chi Minh: dono e cidade novos = outro clube (decisão do Guilherme de 24/12/2026).
  O ogol de 2010 e 2011 ainda diz "Quan Khu 4": essas temporadas são do Navibank.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a copa (Cúp QG), a supercopa, a Dunhill Cup, a 2ª, a 3ª e a 4ª divisão, as repescagens de acesso; as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979; os anos sem liga (1988 e 1999).
- **Edições sem jogos:** 0 ().
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 1980 a 1996 com pouco, mas o PDF da VFF (vff.org.vn/uploads/docs/<ano>.pdf) já está baixado, com o texto em data/coleta/vie-1/vff/ e o leitor em coleta/vie-1/vff.py. Já entraram 3 grupos (1987 B, 1987 grupo 3, 1989 B: 123 jogos). Os outros grupos de 1986, 1987, 1989 e 1996 (cerca de 450 jogos) não fecham por linhas que o PDF parte em duas ou por placares sem par: dá para consertar um a um em vff.CONSERTA (o "python coleta/vie-1/vff.py <ano>" mostra as diferenças). Em 1993/94 e 1995 há jogos no PDF, mas a Wikipédia só tem a ordem: dá para conferir com a tabela do próprio PDF. 1990 e 1992 só com as posições, também no PDF. Em 1991 o PDF está incompleto, como o Vietnamnet. 1980 a 1985: falta comparar os jogos do PDF com os da RSSSF (as tabelas agregadas de 1982/83, 1984 e 1985 não fecham) e procurar datas nele.
- 1997: An Giang e Lâm Đồng não fecham a tabela da Wikipédia com os jogos do PDF da VFF (um resultado; a tabela do próprio PDF dá outros números aos dois). 115 jogos de 1997 sem data (o PDF só dá a rodada). 2011 e 2012 sem os jogos na RSSSF: os do ogol, conferidos com a matriz da Wikipédia. Fonte que resolveria: bongdaplus ou vnexpress da época.
- Diferenças de 1 gol entre a tabela da RSSSF e os jogos em 2003 (Ngân hàng Đông Á; a Wikipédia vi discorda em 6 placares, e nenhum fecha a tabela) e em 2012 (4 clubes; a tabela da Wikipédia vi é igual à da RSSSF, e os jogos do ogol batem com a matriz da en). 2008, o SLNA com 3 gols contra a mais na tabela da RSSSF (punição; a vi e os jogos dão 46-35). Autores: faltam 2001/02, 2008, 2010 a 2016 e parte de 2009, 2017 (352 de 530) e 2018 (185 de 541); em 1997, 1998, 1999/00, 2000/01 e 2003, só os jogos da Wikipédia vi. O transfermarkt só tem os gols de 2017 em diante. Fonte que resolveria: os relatórios da VPF (vpf.vn) ou da imprensa (bongdaplus, vnexpress).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/vie-1.md`):

- RC5-643 (media) B ordem: grupo final único reordenado pela campanha (regressão, contra a D-02 A) — 1986: A segunda fase de 1986 é o grupo único que decide o título (6 clubes, turno único, empate nos pênaltis): pela D-02 A, 'campeão e vice; depois a ordem da última fase de liga'. A tabela dela (Wikipédia vi, fonte VFF 1986.p

## 10. Arquivos e comandos

Código em `coleta/vie-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga vietnamita no ogol ("liga-vietnamita", id 534; as edições com o nome |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga vietnamita para data/coleta/vie-1/rsssf/: a lista de campeões (vietchamp.html) e as |
| `baixar_tm_gols.py` | Baixa as rodadas ("spieltag") da liga vietnamita no transfermarkt (VIE1) e tira de cada jogo os autores dos gols, para |
| `baixar_vff.py` | Baixa os PDFs da federação vietnamita (VFF) com a história de cada temporada, de 1980 a 1998 |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/vie-1/wikipedia/: |
| `baixar_wikipedia_vi.py` | Baixa os artigos das temporadas na Wikipédia em vietnamita (action=raw), para data/coleta/vie-1/wikipedia/vi/ |
| `campeoes.py` | Campeão e vice de cada temporada da liga vietnamita pela lista da RSSSF (data/coleta/vie-1/rsssf/vietchamp.html, a |
| `clubes_vie.py` | Identidade dos clubes da liga vietnamita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga vietnamita, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga vietnamita, já com o nome de exibição dos clubes (clubes_vie.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Vietnamita (vie-1) em data/coleta/vie-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga vietnamita (data/coleta/vie-1/rsssf/, pasta tablesv/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga vietnamita em fases (1980 a 1996: grupos, 2ª fase e mata-mata; 2020, 2021 e 2023: o grupo do título |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/vie-1.md) a partir do pacote e de data/coleta/vie-1/conferencia_detalhe.json. |
| `vff.py` | Jogos dos PDFs da federação vietnamita (VFF, "vff.org.vn/uploads/docs/<ano>.pdf", a fonte que a Wikipédia cita nas |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |
| `wiki_fases.py` | Temporadas de 1986 a 1996 pela Wikipédia em inglês (a RSSSF só tem o campeão, a final e pouco mais): as fases do |
| `wiki_vi.py` | Jogos dos artigos das temporadas na Wikipédia em vietnamita (data/coleta/vie-1/wikipedia/vi/<temporada>.txt, baixados |

- Fontes baixadas: `data/coleta/vie-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-vie-1/`.
- Pacote: `data/coleta/vie-1/pacote/`; relatório: `docs/coleta/vie-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vie-1/baixar_ogol.py
python coleta/vie-1/baixar_rsssf.py
python coleta/vie-1/baixar_tm_gols.py
python coleta/vie-1/baixar_vff.py
python coleta/vie-1/baixar_wikipedia.py
python coleta/vie-1/baixar_wikipedia_vi.py
python coleta/vie-1/importar.py
python coleta/vie-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py vie-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


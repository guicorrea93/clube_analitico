# Campeonato Vietnamita (1ª divisão) — coleta de dados

Gerado por `python coleta/vie-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/vie-1/pacote/`.

**Edições:** 43. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 edições da lista
de campeões da RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), completo em duas partes: a 1
com as temporadas de tabela única (1997, 1998 e de 1999/00 a 2025/26, menos 2020 e 2023); a 2 com 2021 (abandonada)
e as em fases: 1980 a 1985 pela RSSSF (grupos, segunda fase, mata-mata; a classificação pela tabela agregada da
RSSSF), 1986 a 1996 pela Wikipédia (as tabelas dos grupos, quase sempre com a fonte VFF, e os jogos do mata-mata; os
jogos de 3 grupos de 1987 e 1989 pelo PDF da VFF), 2020
e 2023 pela RSSSF (a segunda fase em dois grupos, com os pontos da primeira). Campeão e vice: a lista da RSSSF
(`vietchamp.html`; o vice de 1991 pela Wikipédia e pelo PDF da VFF). Títulos: Thể Công-Viettel 6, Hà Nội 6, Thành phố Hồ Chí Minh 4, Bình Dương 4, Nam Định 3, Đà Nẵng 3, Sông Lam Nghệ An 3, Đồng Tháp 2, Hoàng Anh Gia Lai 2, Long An 2, Công An Hà Nội 2, Hà Nội (1956) 1, Công An Hà Nội (1956) 1, Hải Quan 1, Công An TP Hồ Chí Minh (1979) 1, Quảng Nam 1.

**Fora do pacote:** a copa (Cúp QG), a supercopa, a Dunhill Cup, a 2ª, a 3ª e a 4ª divisão, as repescagens de acesso;
as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979; os anos sem liga (1988 e 1999).

**Fontes:** RSSSF (`data/coleta/vie-1/rsssf/`, pasta `tablesv/`: uma página por temporada, com a tabela e as rodadas
com as datas de 1999/00 em diante, e os autores de 2004 a 2007 e de parte de 2009; 2011 e 2012 só com a tabela);
ogol (competição "liga-vietnamita", jogos de 2009 em diante, `data/coleta/vie-1/ogol/` e `data/cache/ogol-vie-1/`);
Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2011 em diante, a matriz de resultados; os artigos dos
clubes, em `data/coleta/vie-1/wikipedia/`); desde as pendências de fonte de 25/12/2026, também: os PDFs da federação
(VFF, `vff.org.vn/uploads/docs/<ano>.pdf`, a fonte que a Wikipédia cita; texto em `data/coleta/vie-1/vff/`, `vff.py`),
com todos os jogos de 1997 e 1998 e os de alguns grupos de 1987 e 1989; a Wikipédia em vietnamita (`wikipedia/vi/`,
`wiki_vi.py`: os jogos de 1997 a 2003 e de 2021 a 2023 com a data, os autores e o público, quase sempre com o relatório
da época); o transfermarkt (as rodadas, com os autores dos gols de 2017 em diante, `transfermarkt/`).

**Pendências de fonte (25/12/2026):** 434 jogos novos pelo PDF da VFF (1987: 78, 1989: 45, 1997: 132, 1998: 179); 3713 gols com autor do transfermarkt e 965 da Wikipédia vi (antes, só os 1414 da RSSSF); o vice de 1991 confirmado pelo PDF da VFF; o mando de um jogo de 1999/00 pela Wikipédia vi. Nenhum campeão, vice ou classificação mudou.

**Clubes:** 60, todos do Vietnã. Nome em vietnamita, com os acentos e sem o patrocinador do ano (os nomes mudam
quase todo ano: "TCDK.SLNA", "DPM.Nam Dinh", "XM Vicem Hải Phòng"), com o ano de fundação quando dois clubes têm o mesmo
nome. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a
da RSSSF pelos números (motivos no `coleta/vie-1/clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ
Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel; Hà Nội = Hà Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt =
Hà Nội ACB; Thanh Hóa = Halida = Lam Sơn = FLC = Đông Á Thanh Hóa (conferido em 24/12/2026); separados: Công An Hà Nội (1956) ≠
Công An Hà Nội (refundado em 2008; a RSSSF conta juntos), Khánh Hòa (1976) ≠ Khánh Hòa, Công An TP Hồ Chí Minh (1979)
≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội, Than Quảng Ninh (1956, extinto
em 1991) ≠ Than Quảng Ninh (refundado em 1994). Dos anos 80: Bình Định = Công Nhân Nghĩa Bình; Khánh Hòa (1976) = Phú
Khánh; Nam Định = Công Nghiệp Hà Nam Ninh; Bình Dương = Sông Bé; Đà Nẵng = Quảng Nam-Đà Nẵng; Công An Thanh Hóa (o
time da polícia, de 1986 a 1993/94, extinto em 1994) ≠ Thanh Hóa (refundado em 2000 por outro dono; o artigo da
temporada liga um ao outro); Quân Khu 4 (2009, de Vinh) ≠ Navibank Sài Gòn (o banco recebeu o time e o levou para a
Cidade de Ho Chi Minh). Os dois separados por decisão do Guilherme de 24/12/2026.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (o clube que desistiu ou foi excluído: 1999/00, 2013, 2014) ficam de fora. Jogos: a RSSSF; o ogol em
2011 e 2012 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF
fecha com ele, e para conferir. Correções com prova em `coleta/vie-1/explicacoes.py`. Classificação: a tabela final da
RSSSF (em 1997, a tabela final impressa no PDF da VFF, D-287; em 1998, a da Wikipédia, com a fonte VFF; os jogos dessas
duas pelo PDF da VFF), com o campeão em cima e os empatados em pontos pelo confronto direto (o critério do regulamento,
D-263); nas temporadas em fases, a tabela
agregada da RSSSF (1980 a 1985), as tabelas finais dos dois grupos da segunda fase (2020 e 2023) ou o mata-mata e depois
cada fase, pela posição no grupo (1986 a 1996; 1995, a ordem do artigo; o grupo B de 1987 pela tabela impressa no PDF
da VFF, D-287). Pontos por vitória tirados da tabela.
Rebaixado: o marcado na tabela e, com a nota da prova, o que perdeu a repescagem ("NB: X relegated") ou ficou abaixo da
linha de corte (explicacoes.REBAIXADO_NOTA, 30/12/2026); o que caiu no campo e ficou pela vaga de outro fica com a
marca e a nota (D-269 e D-319: 2003, 2009, 2011 e 2012; explicacoes.REBAIXADO_FICOU). O "drw" de 1986 (empate sem
placar, decidido nos pênaltis) fica "emp" sem gols (código comum a). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (com os
autores do transfermarkt e da Wikipédia vi, só quando a soma dá a lista da Wikipédia en); em 1997 e 1998, o do PDF da
VFF. Autores dos gols: a RSSSF; nos jogos sem autor, o transfermarkt e a Wikipédia vi, só quando os gols com autor somam
o placar do jogo, lado a lado (o placar do pacote não muda; as diferenças ficam na conferência). Datas (regra D-228,
25/12/2026): jogo com intervalo de datas na página fica sem data; a liga não tem esse caso (os cabeçalhos de vários dias
das páginas da RSSSF são da copa, da repescagem e da A2).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 0 ().

**Resumo:** 5303 jogos, 6092 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1980 | 17 | 83 | 188 | 0 | RSSSF | Hà Nội (1956) | Công An Hà Nội (1956) |
| 1981/82 | 17 | 143 | 339 | 0 | RSSSF | Thể Công-Viettel | Quân Khu Thủ Đô |
| 1982/83 | 17 | 155 | 355 | 0 | RSSSF | Thể Công-Viettel | Hải Quan |
| 1984 | 18 | 127 | 341 | 0 | RSSSF | Công An Hà Nội (1956) | Thể Công-Viettel |
| 1985 | 18 | 136 | 313 | 0 | RSSSF | Nam Định | Sở Công nghiệp TP Hồ Chí Minh |
| 1986 | 20 | 5 | 11 | 0 | Wikipédia e RSSSF | Thành phố Hồ Chí Minh | Thể Công-Viettel |
| 1987 | 27 | 86 | 225 | 0 | Wikipédia e VFF | Thể Công-Viettel | Đà Nẵng |
| 1989 | 32 | 49 | 100 | 0 | Wikipédia e VFF | Đồng Tháp | Thể Công-Viettel |
| 1990 | 18 | 2 | 6 | 0 | Wikipédia | Thể Công-Viettel | Đà Nẵng |
| 1991 | 19 | 11 | 30 | 0 | Wikipédia | Hải Quan | Đà Nẵng |
| 1992 | 4 | 3 | 8 | 0 | Wikipédia | Đà Nẵng | Hải Phòng |
| 1993/94 | 15 | 3 | 7 | 0 | Wikipédia | Thành phố Hồ Chí Minh | Công An TP Hồ Chí Minh (1979) |
| 1995 | 14 | 1 | 4 | 0 | Wikipédia | Công An TP Hồ Chí Minh (1979) | Huế |
| 1996 | 12 | 2 | 4 | 0 | Wikipédia | Đồng Tháp | Công An TP Hồ Chí Minh (1979) |
| 1997 | 12 | 132 | 317 | 20 | VFF | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 1998 | 14 | 179 | 449 | 211 | VFF | Thể Công-Viettel | Sông Lam Nghệ An |
| 1999/00 | 14 | 156 | 370 | 318 | RSSSF | Sông Lam Nghệ An | Công An TP Hồ Chí Minh (1979) |
| 2000/01 | 10 | 90 | 230 | 219 | RSSSF | Sông Lam Nghệ An | Nam Định |
| 2001/02 | 10 | 90 | 186 | 0 | RSSSF | Thành phố Hồ Chí Minh | Sông Lam Nghệ An |
| 2003 | 12 | 132 | 323 | 196 | RSSSF | Hoàng Anh Gia Lai | Long An |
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
| 2017 | 14 | 182 | 530 | 352 | RSSSF | Quảng Nam | Thanh Hóa |
| 2018 | 14 | 182 | 541 | 185 | RSSSF | Hà Nội | Thanh Hóa |
| 2019 | 14 | 182 | 534 | 522 | RSSSF | Hà Nội | Thành phố Hồ Chí Minh |
| 2020 | 14 | 134 | 346 | 346 | RSSSF | Thể Công-Viettel | Hà Nội |
| 2021 | 14 | 84 | 194 | 194 | RSSSF | — | — |
| 2022 | 13 | 156 | 380 | 380 | RSSSF | Hà Nội | Hải Phòng |
| 2023 | 14 | 134 | 317 | 317 | RSSSF | Công An Hà Nội | Hà Nội |
| 2023/24 | 14 | 182 | 491 | 491 | RSSSF | Nam Định | Bình Định |
| 2024/25 | 14 | 182 | 449 | 449 | RSSSF | Nam Định | Hà Nội |
| 2025/26 | 14 | 182 | 478 | 478 | RSSSF | Công An Hà Nội | Thể Công-Viettel |

## Conferência e observações, edição a edição

### 1980

- Formato: primeira fase (3 grupos), fase final.
- Jogos: RSSSF.
- 17 clubes em três grupos (a RSSSF fala em 8 do campeonato do Norte e 10 do Sul); os campeões dos grupos no triangular final.
- classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada).

### 1981/82

- Formato: primeira fase (2 grupos), segunda fase.
- Jogos: RSSSF.
- classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada).

### 1982/83

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final, repescagem do rebaixamento.
- Jogos: RSSSF.
- os jogos da RSSSF não fecham as tabelas dela em três pares da primeira fase (Công Nhân Xây Dựng Hà Nội x Quân Khu Thủ Đô, Nam Định x Quân Khu 3, Sở Công nghiệp x Hải Quan: um empate na lista que seria outro placar na tabela); a tabela agregada dá 23 jogos ao Cảng Hải Phòng e 21 ao Cảng Sài Gòn, e os jogos, o contrário; sem outra fonte, ficam os jogos e a ordem da tabela agregada.
- classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada).
- Diferenças: tabela, Primeira fase Grupo A, Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 14, 'vitorias': 5, 'empates': 6, 'derrotas': 3, 'gols_pro': 13, 'gols_contra': 10}, jogos {'jogos': 14, 'vitorias': 5, 'empates': 6, 'derrotas': 3, 'gols_pro': 14, 'gols_contra': 11}; tabela, Primeira fase Grupo A, Quân Khu Thủ Đô: RSSSF {'jogos': 14, 'vitorias': 4, 'empates': 6, 'derrotas': 4, 'gols_pro': 11, 'gols_contra': 12}, jogos {'jogos': 14, 'vitorias': 4, 'empates': 6, 'derrotas': 4, 'gols_pro': 12, 'gols_contra': 13}; tabela, Primeira fase Grupo A, Nam Định: RSSSF {'jogos': 14, 'vitorias': 3, 'empates': 6, 'derrotas': 5, 'gols_pro': 12, 'gols_contra': 13}, jogos {'jogos': 14, 'vitorias': 2, 'empates': 7, 'derrotas': 5, 'gols_pro': 11, 'gols_contra': 13}; tabela, Primeira fase Grupo A, Quân Khu 3: RSSSF {'jogos': 14, 'vitorias': 2, 'empates': 7, 'derrotas': 5, 'gols_pro': 8, 'gols_contra': 13}, jogos {'jogos': 14, 'vitorias': 2, 'empates': 8, 'derrotas': 4, 'gols_pro': 8, 'gols_contra': 12}; tabela, Primeira fase Grupo B, Hải Quan: RSSSF {'jogos': 16, 'vitorias': 7, 'empates': 7, 'derrotas': 2, 'gols_pro': 27, 'gols_contra': 17}, jogos {'jogos': 16, 'vitorias': 7, 'empates': 6, 'derrotas': 3, 'gols_pro': 26, 'gols_contra': 17}; tabela, Primeira fase Grupo B, Sở Công nghiệp TP Hồ Chí Minh: RSSSF {'jogos': 16, 'vitorias': 6, 'empates': 8, 'derrotas': 2, 'gols_pro': 21, 'gols_contra': 14}, jogos {'jogos': 16, 'vitorias': 7, 'empates': 7, 'derrotas': 2, 'gols_pro': 21, 'gols_contra': 13}; tabela agregada, Hải Quan: RSSSF {'jogos': 23, 'vitorias': 10, 'empates': 9, 'derrotas': 4, 'gols_pro': 42, 'gols_contra': 26}, jogos {'jogos': 23, 'vitorias': 10, 'empates': 8, 'derrotas': 5, 'gols_pro': 41, 'gols_contra': 26}; tabela agregada, Cảng Hải Phòng: RSSSF {'jogos': 23, 'vitorias': 9, 'empates': 6, 'derrotas': 6, 'gols_pro': 24, 'gols_contra': 20}, jogos {'jogos': 21, 'vitorias': 9, 'empates': 6, 'derrotas': 6, 'gols_pro': 24, 'gols_contra': 20}; tabela agregada, Thành phố Hồ Chí Minh: RSSSF {'jogos': 21, 'vitorias': 10, 'empates': 9, 'derrotas': 4, 'gols_pro': 32, 'gols_contra': 19}, jogos {'jogos': 23, 'vitorias': 10, 'empates': 9, 'derrotas': 4, 'gols_pro': 32, 'gols_contra': 19}; tabela agregada, Sở Công nghiệp TP Hồ Chí Minh: RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 10, 'derrotas': 5, 'gols_pro': 31, 'gols_contra': 34}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 9, 'derrotas': 5, 'gols_pro': 31, 'gols_contra': 33}; tabela agregada, Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 20, 'vitorias': 6, 'empates': 8, 'derrotas': 6, 'gols_pro': 20, 'gols_contra': 22}, jogos {'jogos': 20, 'vitorias': 6, 'empates': 8, 'derrotas': 6, 'gols_pro': 21, 'gols_contra': 23}; tabela agregada, Quân Khu Thủ Đô: RSSSF {'jogos': 14, 'vitorias': 4, 'empates': 6, 'derrotas': 4, 'gols_pro': 11, 'gols_contra': 12}, jogos {'jogos': 14, 'vitorias': 4, 'empates': 6, 'derrotas': 4, 'gols_pro': 12, 'gols_contra': 13}; tabela agregada, Nam Định: RSSSF {'jogos': 14, 'vitorias': 3, 'empates': 6, 'derrotas': 5, 'gols_pro': 12, 'gols_contra': 13}, jogos {'jogos': 14, 'vitorias': 2, 'empates': 7, 'derrotas': 5, 'gols_pro': 11, 'gols_contra': 13}; tabela agregada, Quân Khu 3: RSSSF {'jogos': 15, 'vitorias': 3, 'empates': 7, 'derrotas': 5, 'gols_pro': 11, 'gols_contra': 13}, jogos {'jogos': 15, 'vitorias': 3, 'empates': 8, 'derrotas': 4, 'gols_pro': 11, 'gols_contra': 12}.

### 1984

- Formato: primeira fase (3 grupos), segunda fase (2 grupos), semifinais, disputa do 3º lugar, final, repescagem do rebaixamento.
- Jogos: RSSSF.
- a tabela agregada da RSSSF diz ignorar os pênaltis, mas conta como vitória e derrota os empates da segunda fase e da repescagem decididos nos pênaltis (11 clubes com 1 a 3 empates a menos que os jogos); ficam os jogos (com os pênaltis) e a ordem da tabela agregada.
- classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada); os pontos dos grupos com pênaltis seguem as notas da RSSSF.
- Diferenças: tabela agregada, Công An Hà Nội (1956): RSSSF {'jogos': 17, 'vitorias': 9, 'empates': 5, 'derrotas': 3, 'gols_pro': 24, 'gols_contra': 16}, jogos {'jogos': 17, 'vitorias': 8, 'empates': 6, 'derrotas': 3, 'gols_pro': 24, 'gols_contra': 16}; tabela agregada, Sở Công nghiệp TP Hồ Chí Minh: RSSSF {'jogos': 17, 'vitorias': 8, 'empates': 5, 'derrotas': 4, 'gols_pro': 27, 'gols_contra': 20}, jogos {'jogos': 17, 'vitorias': 7, 'empates': 7, 'derrotas': 3, 'gols_pro': 27, 'gols_contra': 20}; tabela agregada, Hà Nội (1956): RSSSF {'jogos': 17, 'vitorias': 7, 'empates': 4, 'derrotas': 6, 'gols_pro': 29, 'gols_contra': 26}, jogos {'jogos': 17, 'vitorias': 6, 'empates': 5, 'derrotas': 6, 'gols_pro': 29, 'gols_contra': 26}; tabela agregada, Nam Định: RSSSF {'jogos': 15, 'vitorias': 8, 'empates': 3, 'derrotas': 4, 'gols_pro': 27, 'gols_contra': 26}, jogos {'jogos': 15, 'vitorias': 6, 'empates': 5, 'derrotas': 4, 'gols_pro': 27, 'gols_contra': 26}; tabela agregada, Hải Quan: RSSSF {'jogos': 15, 'vitorias': 7, 'empates': 2, 'derrotas': 6, 'gols_pro': 26, 'gols_contra': 16}, jogos {'jogos': 15, 'vitorias': 7, 'empates': 3, 'derrotas': 5, 'gols_pro': 26, 'gols_contra': 16}; tabela agregada, Phòng Không: RSSSF {'jogos': 15, 'vitorias': 6, 'empates': 4, 'derrotas': 5, 'gols_pro': 18, 'gols_contra': 23}, jogos {'jogos': 15, 'vitorias': 5, 'empates': 5, 'derrotas': 5, 'gols_pro': 18, 'gols_contra': 23}; tabela agregada, Cảng Hải Phòng: RSSSF {'jogos': 15, 'vitorias': 6, 'empates': 3, 'derrotas': 6, 'gols_pro': 14, 'gols_contra': 14}, jogos {'jogos': 15, 'vitorias': 6, 'empates': 4, 'derrotas': 5, 'gols_pro': 14, 'gols_contra': 14}; tabela agregada, Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 15, 'vitorias': 4, 'empates': 7, 'derrotas': 4, 'gols_pro': 20, 'gols_contra': 21}, jogos {'jogos': 15, 'vitorias': 3, 'empates': 9, 'derrotas': 3, 'gols_pro': 20, 'gols_contra': 21}; tabela agregada, Thành phố Hồ Chí Minh: RSSSF {'jogos': 15, 'vitorias': 5, 'empates': 2, 'derrotas': 8, 'gols_pro': 29, 'gols_contra': 25}, jogos {'jogos': 15, 'vitorias': 5, 'empates': 5, 'derrotas': 5, 'gols_pro': 29, 'gols_contra': 25}; tabela agregada, Khánh Hòa (1976): RSSSF {'jogos': 12, 'vitorias': 4, 'empates': 3, 'derrotas': 5, 'gols_pro': 12, 'gols_contra': 18}, jogos {'jogos': 12, 'vitorias': 3, 'empates': 4, 'derrotas': 5, 'gols_pro': 12, 'gols_contra': 18}; tabela agregada, An Giang: RSSSF {'jogos': 12, 'vitorias': 4, 'empates': 2, 'derrotas': 6, 'gols_pro': 16, 'gols_contra': 19}, jogos {'jogos': 12, 'vitorias': 4, 'empates': 3, 'derrotas': 5, 'gols_pro': 16, 'gols_contra': 19}.

### 1985

- Formato: primeira fase (3 grupos), segunda fase (2 grupos), final, repescagem do rebaixamento.
- Jogos: RSSSF.
- semifinais por W.O.: o Thể Công (Câu lạc bộ Quân đội) e o Công An Hà Nội (1956) foram desclassificados por terem "arranjado" o último jogo do grupo (RSSSF); empate decidido nos pênaltis nos grupos da segunda fase e na repescagem (2 pontos e 1 gol a mais ao vencedor).
- os jogos da RSSSF não fecham as tabelas dela em 6 clubes da primeira fase e 4 da repescagem do rebaixamento (gols a mais; na repescagem, o Than Quảng Ninh com 4 vitórias nos jogos e 3 na tabela); sem outra fonte, ficam os jogos e a ordem da tabela agregada.
- classificação: a tabela agregada da RSSSF (todas as fases; o empate decidido nos pênaltis conta como empate, a ordem pela fase alcançada); os pontos dos grupos com pênaltis seguem as notas da RSSSF.
- Diferenças: tabela, Primeira fase Grupo A, Nam Định: RSSSF {'jogos': 10, 'vitorias': 5, 'empates': 5, 'derrotas': 0, 'gols_pro': 9, 'gols_contra': 3}, jogos {'jogos': 10, 'vitorias': 5, 'empates': 5, 'derrotas': 0, 'gols_pro': 10, 'gols_contra': 4}; tabela, Primeira fase Grupo A, Hà Nội (1956): RSSSF {'jogos': 10, 'vitorias': 2, 'empates': 4, 'derrotas': 4, 'gols_pro': 9, 'gols_contra': 11}, jogos {'jogos': 10, 'vitorias': 2, 'empates': 4, 'derrotas': 4, 'gols_pro': 10, 'gols_contra': 12}; tabela, Primeira fase Grupo B, Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 10, 'vitorias': 1, 'empates': 5, 'derrotas': 4, 'gols_pro': 4, 'gols_contra': 6}, jogos {'jogos': 10, 'vitorias': 1, 'empates': 5, 'derrotas': 4, 'gols_pro': 6, 'gols_contra': 8}; tabela, Primeira fase Grupo C, Lâm Đồng: RSSSF {'jogos': 10, 'vitorias': 3, 'empates': 4, 'derrotas': 3, 'gols_pro': 10, 'gols_contra': 9}, jogos {'jogos': 10, 'vitorias': 3, 'empates': 4, 'derrotas': 3, 'gols_pro': 12, 'gols_contra': 11}; tabela, Primeira fase Grupo C, Lương Thực Thực Phẩm: RSSSF {'jogos': 10, 'vitorias': 2, 'empates': 6, 'derrotas': 2, 'gols_pro': 11, 'gols_contra': 11}, jogos {'jogos': 10, 'vitorias': 2, 'empates': 6, 'derrotas': 2, 'gols_pro': 15, 'gols_contra': 15}; tabela, Primeira fase Grupo C, Khánh Hòa (1976): RSSSF {'jogos': 10, 'vitorias': 1, 'empates': 4, 'derrotas': 5, 'gols_pro': 4, 'gols_contra': 11}, jogos {'jogos': 10, 'vitorias': 1, 'empates': 4, 'derrotas': 5, 'gols_pro': 5, 'gols_contra': 12}; tabela, Repescagem do rebaixamento , Than Quảng Ninh (1956): RSSSF {'jogos': 5, 'vitorias': 3, 'empates': 0, 'derrotas': 2, 'gols_pro': 10, 'gols_contra': 7}, jogos {'jogos': 5, 'vitorias': 4, 'empates': 0, 'derrotas': 1, 'gols_pro': 9, 'gols_contra': 4}; tabela, Repescagem do rebaixamento , Lương Thực Thực Phẩm: RSSSF {'jogos': 5, 'vitorias': 3, 'empates': 0, 'derrotas': 2, 'gols_pro': 9, 'gols_contra': 8}, jogos {'jogos': 5, 'vitorias': 3, 'empates': 0, 'derrotas': 2, 'gols_pro': 10, 'gols_contra': 9}; tabela, Repescagem do rebaixamento , Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 5, 'vitorias': 3, 'empates': 0, 'derrotas': 2, 'gols_pro': 7, 'gols_contra': 7}, jogos {'jogos': 5, 'vitorias': 2, 'empates': 0, 'derrotas': 3, 'gols_pro': 4, 'gols_contra': 6}; tabela, Repescagem do rebaixamento , Hà Nội (1956): RSSSF {'jogos': 5, 'vitorias': 0, 'empates': 0, 'derrotas': 5, 'gols_pro': 2, 'gols_contra': 10}, jogos {'jogos': 5, 'vitorias': 0, 'empates': 0, 'derrotas': 5, 'gols_pro': 3, 'gols_contra': 11}; tabela agregada, Nam Định: RSSSF {'jogos': 16, 'vitorias': 8, 'empates': 8, 'derrotas': 0, 'gols_pro': 21, 'gols_contra': 9}, jogos {'jogos': 16, 'vitorias': 8, 'empates': 8, 'derrotas': 0, 'gols_pro': 22, 'gols_contra': 10}; tabela agregada, Lâm Đồng: RSSSF {'jogos': 15, 'vitorias': 4, 'empates': 5, 'derrotas': 6, 'gols_pro': 15, 'gols_contra': 16}, jogos {'jogos': 15, 'vitorias': 4, 'empates': 5, 'derrotas': 6, 'gols_pro': 17, 'gols_contra': 18}; tabela agregada, Lương Thực Thực Phẩm: RSSSF {'jogos': 15, 'vitorias': 5, 'empates': 7, 'derrotas': 3, 'gols_pro': 20, 'gols_contra': 18}, jogos {'jogos': 15, 'vitorias': 5, 'empates': 7, 'derrotas': 3, 'gols_pro': 25, 'gols_contra': 23}; tabela agregada, Than Quảng Ninh (1956): RSSSF {'jogos': 15, 'vitorias': 5, 'empates': 3, 'derrotas': 7, 'gols_pro': 19, 'gols_contra': 20}, jogos {'jogos': 15, 'vitorias': 5, 'empates': 4, 'derrotas': 6, 'gols_pro': 17, 'gols_contra': 17}; tabela agregada, Đà Nẵng: RSSSF {'jogos': 15, 'vitorias': 4, 'empates': 5, 'derrotas': 6, 'gols_pro': 14, 'gols_contra': 20}, jogos {'jogos': 15, 'vitorias': 4, 'empates': 4, 'derrotas': 7, 'gols_pro': 14, 'gols_contra': 21}; tabela agregada, Khánh Hòa (1976): RSSSF {'jogos': 15, 'vitorias': 2, 'empates': 7, 'derrotas': 6, 'gols_pro': 11, 'gols_contra': 17}, jogos {'jogos': 15, 'vitorias': 3, 'empates': 6, 'derrotas': 6, 'gols_pro': 13, 'gols_contra': 18}; tabela agregada, Công Nhân Xây Dựng Hà Nội: RSSSF {'jogos': 15, 'vitorias': 3, 'empates': 6, 'derrotas': 6, 'gols_pro': 10, 'gols_contra': 13}, jogos {'jogos': 15, 'vitorias': 2, 'empates': 7, 'derrotas': 6, 'gols_pro': 9, 'gols_contra': 13}; tabela agregada, Hà Nội (1956): RSSSF {'jogos': 15, 'vitorias': 2, 'empates': 5, 'derrotas': 8, 'gols_pro': 11, 'gols_contra': 20}, jogos {'jogos': 15, 'vitorias': 2, 'empates': 5, 'derrotas': 8, 'gols_pro': 13, 'gols_contra': 22}.

### 1986

- Formato: primeira fase (3 grupos), segunda fase.
- Jogos: Wikipédia e RSSSF.
- Thể Công-Viettel: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Hải Quan: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Sở Công nghiệp TP Hồ Chí Minh: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Nam Định: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An TP Hồ Chí Minh (1979): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Đà Nẵng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Phòng Không: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An Hà Nội (1956): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Cảng Hải Phòng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Khánh Hòa (1976): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Quân Khu Thủ Đô: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Lương Thực Thực Phẩm: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- primeira fase, Grupo A: 0 dos 42 jogos.
- primeira fase, Grupo B: 0 dos 42 jogos.
- primeira fase, Grupo C: 0 dos 30 jogos.
- segunda fase: 5 dos 15 jogos.

### 1987

- Formato: primeira fase (3 grupos), segunda fase (3 grupos), quartas de final, semifinais, disputa do 3º lugar, final.
- Jogos: Wikipédia e VFF.
- as tabelas impressas no PDF da VFF dos grupos A e C da primeira fase não fecham por dentro (A: o Quân Đội com 3-6-2, 11 jogos, e 40 vitórias para 45 derrotas; C: 166 gols pró e 168 contra): ficam as da Wikipédia (a D-287 vale para a tabela impressa que fecha, a do grupo B).
- primeira fase, Grupo B: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia (não a impressa no próprio PDF, que é a que fica: D-287).
- segunda fase, Grupo 3: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia.
- primeira fase, Grupo B, Công An Hà Nội (1956): gp 30, gc 20 (o PDF imprime 31/12; com 30/20 (o saldo da Wikipédia) os gols pró e contra do grupo fecham (189 e 189); impresso: gp 31, gc 12).
- primeira fase, Grupo B: a tabela impressa no PDF da VFF ("Xếp hạng bảng B"), que fecha por dentro (D-287, D-74), no lugar da da Wikipédia; a ordem muda: Thành phố Hồ Chí Minh 1º (Wikipédia 2º), Đà Nẵng 2º (Wikipédia 1º), Tiền Giang 5º (Wikipédia 6º), Công An Thanh Hóa 6º (Wikipédia 7º), Nam Định 7º (Wikipédia 5º).
- Thể Công-Viettel: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- An Giang: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Khánh Hòa (1976): -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Thành phố Hồ Chí Minh: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Lâm Đồng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An Hà Nội (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Bình Định: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Hải Phòng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Dệt Nam Định: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Tiền Giang: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Than Quảng Ninh (1956): -4 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An Quảng Nam-Đà Nẵng: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An Thanh Hóa: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Nam Định: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Điện Hải Phòng: -4 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Quân Khu 3: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Long An: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Phòng Không: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- primeira fase, Grupo A: 0 dos 72 jogos.
- primeira fase, Grupo B: 72 dos 72 jogos.
- primeira fase, Grupo C: 0 dos 72 jogos.
- segunda fase, Grupo 1: 0 dos 6 jogos.
- segunda fase, Grupo 2: 0 dos 6 jogos.
- segunda fase, Grupo 3: 6 dos 6 jogos.

### 1989

- Formato: primeira fase (3 grupos), segunda fase (3 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: Wikipédia e VFF.
- primeira fase, Grupo B: os jogos pelo PDF da federação (VFF), que fecham a tabela do grupo da Wikipédia.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- primeira fase, Grupo A: 0 dos 55 jogos.
- primeira fase, Grupo B: 45 dos 45 jogos.
- primeira fase, Grupo C: 0 dos 55 jogos.
- segunda fase, Grupo 1: 0 dos 21 jogos.
- segunda fase, Grupo 2: 0 dos 15 jogos.
- segunda fase, Grupo 3: 0 dos 15 jogos.

### 1990

- Formato: primeira fase (3 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: Wikipédia.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); sem os números da fase (primeira fase, segunda fase): pela posição no grupo; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1991

- Formato: primeira fase (3 grupos), quartas de final, semifinais, final.
- Jogos: Wikipédia.
- Hải Phòng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- An Giang: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Điện Hải Phòng: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Thể Công-Viettel: -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Long An: -1 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Công An Hà Nội (1956): -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Hà Nội (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Đồng Tháp: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Than Quảng Ninh (1956): -2 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Sông Lam Nghệ An: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- primeira fase, Grupo A: 0 dos 30 jogos.
- primeira fase, Grupo B: 0 dos 42 jogos.
- primeira fase, Grupo C: 0 dos 30 jogos.
- vice: a lista da RSSSF dá a final Hải Quan 2-0 Công an (Hải Phòng), e a página dela de 1991 é confusa ("Quang Nam (?!)", "Winners: Quang Nam" na segunda fase); a Wikipédia dá a final em 9/6/1991, Hải Quan 2-2 Quảng Nam-Đà Nẵng, 3-2 nos pênaltis, com os autores, o público (25.000) e o link do registro, e o Hải Phòng eliminado na semifinal (2-2, 8-9 nos pênaltis pelo Hải Quan), como o PDF da federação (VFF) e o Vietnamnet de 2004: o vice é o Quảng Nam-Đà Nẵng (o Đà Nẵng).

### 1992

- Formato: semifinais, final.
- Jogos: Wikipédia.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1993/94

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), semifinais, final.
- Jogos: Wikipédia.
- primeira fase, Grupo A: a Wikipédia só lista os clubes, sem a ordem.
- primeira fase, Grupo B: a Wikipédia só lista os clubes, sem a ordem.
- segunda fase, Grupo 1: a Wikipédia só lista os clubes, sem a ordem.
- segunda fase, Grupo 2: a Wikipédia só lista os clubes, sem a ordem.
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); sem os números da fase (primeira fase, segunda fase): pela posição no grupo; os números somam as tabelas das fases de grupos (sem o mata-mata).

### 1995

- Formato: final.
- Jogos: Wikipédia.
- classificação: a da Wikipédia ("Standings", só a ordem).

### 1996

- Formato: primeira fase, fase final (2 grupos), disputa do 3º lugar, final.
- Jogos: Wikipédia.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (D-295: os pontos de todos os jogos da edição, com os do mata-mata; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a ordem da tabela do grupo desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- primeira fase: 0 dos 132 jogos.
- fase final, Grupo A: 0 dos 6 jogos.
- fase final, Grupo B: 0 dos 6 jogos.

### 1997

- Formato: pontos corridos, 12 clubes.
- Jogos: VFF.
- a tabela final é a impressa no PDF da federação (D-287); os 132 jogos pelo mesmo PDF (VFF, vff.org.vn/uploads/docs/1997.pdf), com a rodada; a RSSSF só tem a tabela de junho (7 rodadas, que fecha com os jogos do PDF) e um jogo da 22ª rodada (Cảng Sài Gòn 0-0 Thể Công).
- a classificação é a tabela final impressa no PDF da VFF ("Bảng xếp hạng chung cuộc", pág. 2), que a Wikipédia vi copia e que fecha por dentro (103 vitórias e 103 derrotas, 29 empates; 314 gols pró, os "314 bàn thắng" do texto do PDF, e 315 contra): decisão D-287 (30/12/2026), pela D-74; a da Wikipédia en (a soma dos jogos) ficava antes. Os 132 jogos do PDF (317 gols) não fecham essa tabela: dão a da Wikipédia en em 11 clubes, e o Lâm Đồng fecha com a impressa (com o 0-2 do An Giang x Lâm Đồng da grade da Wikipédia vi, VFF_CORRIGE); sem fonte dos jogos que a fecham, ficam os jogos do PDF e a tabela impressa. Campeão, vice, 3º e os dois rebaixados não mudam (o Vĩnh Long passa a 11º e o An Giang a 12º).
- Hải Quan na tabela do PDF: pontos 31 (o PDF imprime 21 pontos; 9-4-9 dá 31, e com 31 os pontos fecham a tabela; impresso: pontos 21).
- An Giang x Lâm Đồng (2ª rodada): 0-2, placar da grade de jogos da Wikipédia vi (2ª rodada, "An Giang - Lâm Đồng 0-2"; as outras 109 partidas da grade batem com o PDF); o PDF da VFF dá 2-0, e a tabela de junho da RSSSF conta o 2-0 (talvez o placar de campo, mudado depois); o 0-2 fecha a tabela final do Lâm Đồng (a impressa no PDF) e a do An Giang na Wikipédia en (VIE1-002).
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Tuán Thành -> Tuấn Thành).
- Wikipédia vi: 14 placares iguais, 0 diferentes.
- Diferenças: tabela, Thành phố Hồ Chí Minh: VFF {'jogos': 22, 'vitorias': 11, 'empates': 4, 'derrotas': 7, 'gols_pro': 20, 'gols_contra': 17}, jogos {'jogos': 22, 'vitorias': 12, 'empates': 4, 'derrotas': 6, 'gols_pro': 22, 'gols_contra': 15}; tabela, Công An TP Hồ Chí Minh (1979): VFF {'jogos': 22, 'vitorias': 9, 'empates': 6, 'derrotas': 7, 'gols_pro': 35, 'gols_contra': 29}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 7, 'derrotas': 7, 'gols_pro': 36, 'gols_contra': 31}; tabela, Hải Phòng: VFF {'jogos': 22, 'vitorias': 10, 'empates': 2, 'derrotas': 10, 'gols_pro': 39, 'gols_contra': 37}, jogos {'jogos': 22, 'vitorias': 9, 'empates': 2, 'derrotas': 11, 'gols_pro': 38, 'gols_contra': 38}; tabela, Công An Hà Nội (1956): VFF {'jogos': 22, 'vitorias': 9, 'empates': 4, 'derrotas': 9, 'gols_pro': 33, 'gols_contra': 37}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 4, 'derrotas': 10, 'gols_pro': 32, 'gols_contra': 38}; tabela, Thể Công-Viettel: VFF {'jogos': 22, 'vitorias': 7, 'empates': 8, 'derrotas': 7, 'gols_pro': 26, 'gols_contra': 23}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 8, 'derrotas': 6, 'gols_pro': 28, 'gols_contra': 21}; tabela, Vĩnh Long: VFF {'jogos': 22, 'vitorias': 4, 'empates': 11, 'derrotas': 7, 'gols_pro': 18, 'gols_contra': 23}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 12, 'derrotas': 7, 'gols_pro': 18, 'gols_contra': 26}; tabela, An Giang: VFF {'jogos': 22, 'vitorias': 6, 'empates': 4, 'derrotas': 12, 'gols_pro': 25, 'gols_contra': 41}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 4, 'derrotas': 11, 'gols_pro': 25, 'gols_contra': 40}.
- Artilheiro: Lê Huỳnh Đức (Công An TP Hồ Chí Minh (1979)), 16.

### 1998

- Formato: pontos corridos, 14 clubes.
- Jogos: VFF.
- a tabela final é a da Wikipédia (fonte: VFF); os jogos pelo PDF da federação (VFF, vff.org.vn/uploads/docs/1998.pdf), com a rodada, e pela Wikipédia vi (a data, a hora, o público e os autores, com o relatório da época, vnn.vn), que bate com o PDF em 180 dos 182 jogos (nos 2 outros fica o placar da Wikipédia vi, que fecha a tabela); resultados cancelados (fora dos jogos, como na tabela): Công An Hà Nội 0-1 Công An Hải Phòng (15ª rodada, 3 pontos a menos ao Công An Hà Nội), Bình Dương 0-0 Nam Định (13ª) e Bình Dương 4-4 Khánh Hòa (17ª; 2 pontos a menos ao Bình Dương).
- Nam Định x Hải Phòng (1ª rodada): 1-0, placar da Wikipédia vi (1/3/1998, gol de Văn Tuấn aos 21', com o relatório da época, vnn.vn); o PDF da VFF dá 0-1; com o 1-0, o Nam Định e o Công An Hải Phòng fecham a tabela.
- Thể Công-Viettel x Công An TP Hồ Chí Minh (1979) (25ª rodada): 3-1, placar da Wikipédia vi (11/6/1998, gols de Mạnh Dũng, Minh Tiến e Việt Hoàng; Sỹ Thành); o PDF da VFF dá o placar ao contrário (1-3); com o 3-1, o Thể Công e o Công An TP Hồ Chí Minh fecham a tabela.
- Công An Hà Nội (1956): -3 ponto(s) na tabela (Wikipédia; punição ou bônus).
- Bình Dương: -2 ponto(s) na tabela (Wikipédia; punição ou bônus).
- 4 gol(s) com a grafia do jogador unificada no clube (D-313: Sỹ Thuỷ -> Sỹ Thủy; Ðặng Ðạo -> Đặng Đạo; Đại Ninh -> Ðại Ninh; Đức Thắng -> Ðức Thắng).
- Wikipédia vi: 179 placares iguais, 0 diferentes.
- Artilheiro: Nguyễn Văn Dũng (Nam Định), 17.

### 1999/00

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o Vĩnh Long desistiu depois de 13 rodadas e os jogos dele foram anulados (RSSSF: "Vinh Long's matches annulled"): fica na tabela sem jogos.
- a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); a Wikipédia vi dá o de 19/3 em Hanói (Công An Hà Nội 3-0 Đà Nẵng, estádio Hàng Đẫy): fica o mando dela (MANDO_CORRIGE), com o mesmo placar.
- Công An Hà Nội (1956) x Đà Nẵng (2000-03-19): mando da Wikipédia vi (17ª rodada, 19/3/2000, Công An Hà Nội 3-0 Đà Nẵng no estádio Hàng Đẫy, de Hanói); a RSSSF dá os dois jogos do par com o Đà Nẵng em casa ("Da Nang 0-3 Cong An Hanoi", "earlier erroneously reported 3-0"); a ida foi em Đà Nẵng (1-1, 8/12/1999, estádio Chi Lăng).
- ordem dos empatados com 34 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Nam Định (4 pontos, saldo +1, 3 gols), Đồng Tháp (1 pontos, saldo -1, 2 gols); a RSSSF dá Đồng Tháp, Nam Định.
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Xuân Thành -> Xuân Thanh).
- Wikipédia vi: 154 placares iguais, 1 diferentes.
- Diferenças: 2000-04-23 Công An Hà Nội (1956) 2-1 Thành phố Hồ Chí Minh (Wikipédia vi 1-1).

### 2000/01

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Wikipédia vi: 90 placares iguais, 0 diferentes.

### 2001/02

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.

### 2003

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 (um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos.
- 18 gol(s) com a grafia do jogador unificada no clube (D-313: Bảo Khanh -> Bao Khanh; Bảo Tâm -> Bao Tâm; Minh Hải -> Minh Hai; Trọng Lộc -> Trong Loc; Tân Thịnh -> Tân Thinh; Văn Quyến -> Van Quyen; Văn Tâm -> Van Tâm; Văn Đàn -> Van Ðàn).
- Wikipédia vi: 86 placares iguais, 6 diferentes.
- Diferenças: tabela, Công An TP Hồ Chí Minh (1979): RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 7, 'derrotas': 8, 'gols_pro': 22, 'gols_contra': 24}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 7, 'derrotas': 8, 'gols_pro': 23, 'gols_contra': 25}; 2003-03-09 Đồng Tháp 1-1 Thể Công-Viettel (Wikipédia vi 0-1); 2003-03-23 Đà Nẵng 2-0 Công An TP Hồ Chí Minh (1979) (Wikipédia vi 1-0); 2003-04-20 Bình Định 2-0 Đà Nẵng (Wikipédia vi 0-0); 2003-04-20 Công An TP Hồ Chí Minh (1979) 0-1 Thành phố Hồ Chí Minh (Wikipédia vi 1-0); 2003-05-14 Công An TP Hồ Chí Minh (1979) 1-1 Nam Định (Wikipédia vi 0-0); 2003-06-15 Đà Nẵng 1-1 Thể Công-Viettel (Wikipédia vi 3-2).

### 2004

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 25 gol(s) com a grafia do jogador unificada no clube (D-313: Anh Tuan -> Anh Tuấn; Hoang Hung -> Hoàng Hùng; Huỳnh Ðiep -> Huynh Ðiep; Huỳnh Ðuc -> Huynh Ðuc; Liem Thanh -> Liêm Thanh; Minh Hài -> Minh Hai; Ngoc Tho -> Ngọc Thọ; Phuong Nam -> Phương Nam; Quoc Trung -> Quốc Trung; Tai Em -> Tài Em; Thanh Thuong -> Thanh Thưởng; Thanh Xuan -> Thanh Xuân; Trung Kien -> Trung Kiên; Van Ngan -> Van Ngân; Viet Hoàng -> Việt Hoàng; uc Thang -> Đức Thắng).
- Wikipédia vi: 5 placares iguais, 1 diferentes.
- Diferenças: 2004-01-04 Long An 2-1 Đồng Tháp (Wikipédia vi 4-0).
- Artilheiro: Amaobi Honest (Nam Định), 15.

### 2005

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 9 gol(s) com a grafia do jogador unificada no clube (D-313: Hái Lâm -> Hai Lâm; Hô Van Loi -> Ho Van Loi; Hông Minh -> Hong Minh; Hông Viêt -> Hong Viet; Nguyên Van Linh -> Nguyen Van Linh; Quôc Vuong -> Quoc Vuong; Truòng Giang -> Truong Giang; Van Tam -> Van Tâm).
- Wikipédia vi: 0 placares iguais, 0 diferentes.
- Artilheiro: Kesley (Bình Dương), 19.

### 2006

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- 12 gol(s) com a grafia do jogador unificada no clube (D-313: Hong Viêt -> Hong Viet; Lê Công Vinh -> Le Cong Vinh; Lê Huynh Ðúc -> Lê Huynh Ðuc; Tan Tài -> Tan Tai; Thiên Hao -> Thien Hao; Tran Ðúc Duong -> Tran Ðuc Duong; Tràn Trong Lôc -> Tran Trong Loc; Tân Tài -> Tan Tai; Viêt Hoàng -> Viet Hoàng).
- Wikipédia vi: 0 placares iguais, 0 diferentes.

### 2007

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- ordem dos empatados com 34 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Thành phố Hồ Chí Minh (8 pontos, saldo +4, 8 gols), Thanh Hóa (5 pontos, saldo -1, 5 gols), Khánh Hòa (1976) (2 pontos, saldo -3, 4 gols); a RSSSF dá Thành phố Hồ Chí Minh, Khánh Hòa (1976), Thanh Hóa.
- 11 gol(s) com a grafia do jogador unificada no clube (D-313: Cong Vinh -> Công Vinh; Helio D.S.Assis -> Helio D.S. Assis; Kim Bình -> Kim Binh; Minh Minh -> Minh Mính; Ngu Chi Thang -> Ngu Chí Thang; Tai Em -> Tài Em; Thanh Thong -> Thành Thông).

### 2008

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: "1 point deducted and given 3 additional goals against"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros gols em 8 clubes (a da RSSSF fecha com os jogos).
- ordem dos empatados com 39 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Thành phố Hồ Chí Minh (6 pontos, saldo +1, 8 gols), Khánh Hòa (1976) (6 pontos, saldo +0, 5 gols), Hoàng Anh Gia Lai (6 pontos, saldo -1, 6 gols); a RSSSF dá Khánh Hòa (1976), Hoàng Anh Gia Lai, Thành phố Hồ Chí Minh.
- Sông Lam Nghệ An: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wikipédia vi: 0 placares iguais, 0 diferentes.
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
- Wikipédia vi: 0 placares iguais, 0 diferentes.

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
- de 31/12/2011 a 19/08/2012 (Wikipédia en, "started on 31 December 2011"; vi, "khởi tranh vào ngày 31 tháng 12 năm 2011").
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
- Wikipédia vi: 0 placares iguais, 0 diferentes.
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
- transfermarkt: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Khánh Hòa: 26 11-8-7 38-37 x 26 11-8-7 38-36; tabela RSSSF x Wikipédia, Đà Nẵng: 26 8-9-9 36-34 x 26 8-9-9 36-35.

### 2018

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Wikipédia vi: 0 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Sài Gòn: 26 9-4-13 38-42 x 26 9-4-13 36-40; tabela RSSSF x Wikipédia, Thành phố Hồ Chí Minh: 26 7-6-13 37-45 x 26 7-6-13 36-44.

### 2019

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Pape Omar Faye (Hà Nội), 15; Bruno Cantanhede (Thể Công-Viettel), 15.

### 2020

- Formato: primeira fase em turno único (14 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 6) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 14º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 134 placares iguais, 0 diferentes.
- transfermarkt: 134 placares iguais, 0 diferentes.
- Artilheiro: Pedro Paulo (Sài Gòn), 12; Rimario Gordon (Hà Nội), 12.

### 2021

- Formato: pontos corridos, 14 clubes (abandonada).
- Jogos: RSSSF.
- campeonato abandonado depois de 12 rodadas, pela pandemia de covid-19 (RSSSF: "league abandoned due to Covid-19 pandemic"); a tabela do abandono; a segunda fase (grupo do título e do rebaixamento) não foi jogada.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- sem campeão: campeonato abandonado (RSSSF: "abandoned"; a pandemia de covid-19); a classificação é a tabela no momento do abandono.
- ogol: 84 placares iguais, 0 diferentes.
- Wikipédia: 79 placares iguais, 1 diferentes.
- transfermarkt: 84 placares iguais, 0 diferentes.
- Wikipédia vi: 84 placares iguais, 0 diferentes.
- Diferenças: 2021-01-24 Thanh Hóa 0-0 Thể Công-Viettel (Wikipédia 1-1).
- Artilheiro: Rodrigo Dias (Nam Định), 7; Van Toan Nguyen (Hoàng Anh Gia Lai), 7; Konan Oussou (Nam Định), 7.

### 2022

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 placares iguais, 0 diferentes.
- Wikipédia: 154 placares iguais, 2 diferentes.
- transfermarkt: 156 placares iguais, 0 diferentes.
- Wikipédia vi: 156 placares iguais, 0 diferentes.
- Diferenças: 2022-11-19 Bình Định 2-1 Thành phố Hồ Chí Minh (Wikipédia 1-2); 2022-11-19 Hồng Lĩnh Hà Tĩnh 2-1 Thanh Hóa (Wikipédia 1-2).
- Artilheiro: Rimario Gordon (Hải Phòng), 17.

### 2023

- Formato: primeira fase em turno único (14 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 6) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 14º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 134 placares iguais, 0 diferentes.
- transfermarkt: 134 placares iguais, 0 diferentes.
- Wikipédia vi: 134 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ordem dos empatados com 35 pontos pelo confronto direto (o critério do regulamento depois dos pontos, como na Wikipédia vi; D-263): Hải Phòng (6 pontos, saldo +2, 7 gols), Thanh Hóa (6 pontos, saldo -1, 6 gols), Bình Dương (6 pontos, saldo -1, 5 gols); a RSSSF dá Hải Phòng, Bình Dương, Thanh Hóa.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Wikipédia vi: 0 placares iguais, 0 diferentes.
- Artilheiro: Rafaelson (Nam Định), 31.

### 2024/25

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Lucão (Hải Phòng), 14; Alan Grafite (Công An Hà Nội), 14.

### 2025/26

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.
- Artilheiro: Alan Grafite (Công An Hà Nội), 16.

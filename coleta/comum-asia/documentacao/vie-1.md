# Campeonato Vietnamita (`vie-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/vie-1/pacote/`, do código `coleta/vie-1/` e do relatório `docs/coleta/vie-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 26, de 1997 a 2025/26; 1 sem jogos.
- **Jogos:** 3835 (3835 com placar); **gols:** 10576; **gols com autor:** 1414 (13%); **cartões:** 0.
- **Clubes:** 39; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 341 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** liga nacional unificada desde 1980 (National A1 Football Cup, campeonato nacional, V-League e, desde 2013, V.League 1); as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979 não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 26. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 edições da lista de campeões da RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), em duas partes. **Parte 1** (este pacote): as 26 temporadas de tabela única, 1997, 1998 e de 1999/00 a 2025/26, menos 2020, 2021 e 2023. A parte 2 (1980 a 1996, 2020, 2021 e 2023, em fases) vem depois. Campeão e vice: a lista da RSSSF (`vietchamp.html`). Títulos nesta parte: Hà Nội 6, Bình Dương 4, Sông Lam Nghệ An 3, Thành phố Hồ Chí Minh 2, Hoàng Anh Gia Lai 2, Long An 2, Đà Nẵng 2, Nam Định 2, Thể Công-Viettel 1, Quảng Nam 1, Công An Hà Nội 1.

**Fontes:** RSSSF (`data/coleta/vie-1/rsssf/`, pasta `tablesv/`: uma página por temporada, com a tabela e as rodadas com as datas de 1999/00 em diante, e os autores de 2004 a 2007 e de parte de 2009; 2011 e 2012 só com a tabela); ogol (competição "liga-vietnamita", jogos de 2009 em diante, `data/coleta/vie-1/ogol/` e `data/cache/ogol-vie-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2011 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/vie-1/wikipedia/`).

**Clubes:** 39, todos do Vietnã. Nome em vietnamita, com os acentos e sem o patrocinador do ano (os nomes mudam quase todo ano: "TCDK.SLNA", "DPM.Nam Dinh", "XM Vicem Hải Phòng"), com o ano de fundação quando dois clubes têm o mesmo nome. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a da RSSSF pelos números (motivos no `coleta/vie-1/clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel; Hà Nội = Hà Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt = Hà Nội ACB; Thanh Hóa = Halida = Lam Sơn = FLC = Đông Á Thanh Hóa (a confirmar); separados: Công An Hà Nội (1956) ≠ Công An Hà Nội (refundado em 2008; a RSSSF conta juntos), Khánh Hòa (1976) ≠ Khánh Hòa, Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (o clube que desistiu ou foi excluído: 1999/00, 2013, 2014) ficam de fora. Jogos: a RSSSF; o ogol em 2011 e 2012 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF fecha com ele, e para conferir. Correções com prova em `coleta/vie-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia, com a fonte VFF, em 1997 e 1998), com o campeão em cima. Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2003, 2008, 2012.
- **Edições sem tabela para conferir** (2): 1997, 1998.
- **Edições com menos jogos que o esperado:** 1997 (1 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 3 | 157 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 1278 | 100% | 0% | 100% | 0% | 0% | 0% | 43% | 0.0 |
| 2010s | 10 | 1698 | 100% | 14% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 702 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1997: 12 clubes
- 1998 a 1999/00: 14 clubes
- 2000/01 a 2001/02: 10 clubes
- 2003 a 2005: 12 clubes
- 2006: 13 clubes
- 2007 a 2012: 14 clubes
- 2013: 11 clubes
- 2014: 12 clubes
- 2015 a 2019: 14 clubes
- 2022: 13 clubes
- 2023/24 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1997 a 2025/26: 3

**Nome oficial:**

- 1997 a 1999/00: Giải vô địch quốc gia (Campeonato Nacional) <ano>
- 2000/01 a 2012: V-League <ano>
- 2013 a 2025/26: V.League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1997: pontos corridos, 12 clubes (jogos incompletos)
- 1998: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1999/00: pontos corridos, 14 clubes
- 2000/01 a 2001/02: pontos corridos, 10 clubes
- 2003 a 2005: pontos corridos, 12 clubes
- 2006: pontos corridos, 13 clubes
- 2007 a 2012: pontos corridos, 14 clubes
- 2013: pontos corridos, 11 clubes
- 2014: pontos corridos, 12 clubes
- 2015 a 2019: pontos corridos, 14 clubes
- 2022: pontos corridos, 13 clubes
- 2023/24 a 2025/26: pontos corridos, 14 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 24 edições
- Wikipédia: 2 edições

**Observações das edições:**

- 1997: a tabela final é a da Wikipédia (fonte: VFF); a RSSSF só tem a tabela de junho (7 rodadas) e um jogo da 22ª rodada (Cảng Sài Gòn 0-0 Thể Công)
- 1998: a tabela final é a da Wikipédia (fonte: VFF), sem os jogos (a RSSSF só tem o campeão, o vice e o 3º); resultados cancelados: Công An Hà Nội x Công An Hải Phòng (15ª rodada, 3 pontos a menos ao Công An Hà Nội) e os dois jogos do Bình Dương com Nam Định e Khánh Hòa (2 pontos a menos ao Bình Dương); Công An Hà Nội (1956): -3 ponto(s) na tabela (Wikipédia; punição ou bônus); Bình Dương: -2 ponto(s) na tabela (Wikipédia; punição ou bônus)
- 1999/00: o Vĩnh Long desistiu depois de 13 rodadas e os jogos dele foram anulados (RSSSF: "Vinh Long's matches annulled"): fica na tabela sem jogos; a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); os placares fecham a tabela, o mando de um deles deve estar trocado: fica como na RSSSF
- 2003: os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 (um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos
- 2008: o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: "1 point deducted and given 3 additional goals against"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros gols em 8 clubes (a da RSSSF fecha com os jogos); Sông Lam Nghệ An: -1 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2009: o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a tabela; ficam os jogos da RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2011: Đồng Tháp x Navibank Sài Gòn: placar da Wikipédia (o ogol dá 0-1); Vissai Ninh Bình x Bình Dương: placar da Wikipédia (o ogol dá 2-0); Hà Nội (1956) x Thanh Hóa: placar da Wikipédia (o ogol dá 0-0); Hà Nội x Hà Nội (1956): placar da Wikipédia (o ogol dá 3-0)
- 2012: o Khatoco Khánh Hòa foi extinto em dezembro de 2012, depois da temporada; a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa; Đà Nẵng x Khánh Hòa (1976): placar da Wikipédia (o ogol dá 0-0)
- 2013: o Xuân Thành Sài Gòn foi excluído depois de 20 rodadas e os jogos dele, anulados (RSSSF: "excluded; all results annulled"): fica fora da tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2014: o Vissai Ninh Bình desistiu depois de 8 rodadas e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"): fica fora da tabela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2016: o Hà Nội mudou para a Cidade de Ho Chi Minh em abril, depois de 4 jogos, com o nome Sài Gòn (RSSSF: "Hà Nội were relocated to Thành phố Hồ Chí Minh and renamed Sài Gòn"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Hà Nội: 6
- Bình Dương: 4
- Sông Lam Nghệ An: 3
- Thành phố Hồ Chí Minh: 2
- Hoàng Anh Gia Lai: 2
- Long An: 2
- Đà Nẵng: 2
- Nam Định: 2
- Thể Công-Viettel: 1
- Quảng Nam: 1
- Công An Hà Nội: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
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
| 2022 | Hà Nội | Hải Phòng |
| 2023/24 | Nam Định | Bình Định |
| 2024/25 | Nam Định | Hà Nội |
| 2025/26 | Công An Hà Nội | Thể Công-Viettel |

**Rebaixados marcados na classificação:** 35 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: Đồng Tháp (4), Long An (3), Hà Nội (1956) (3), Vĩnh Long (2), Bình Dương (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1998: Công An Hà Nội (1956) -3
- 1998: Bình Dương -2
- 2008: Sông Lam Nghệ An -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vie-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 7)

- **1999/00 · 1:** «14.Vinh Long (Vinh Long)              13  0  4  9  7-23  4» → «Vinh Long (Vinh Long): 13 jogos, 0-4-9, 7-23, 4 pontos»: o retrospecto do Vĩnh Long antes da anulação ("their playing record was") vem como uma 14ª linha logo depois da tabela final e entrava nela: vira texto
- **2007 · 1:** «[abandoned at 2-0 in 66'; result 
  [A Vy 15, Helio 59]                    apparently stood]» → «[abandoned at 2-0 in 66'; result stood]
  [A Vy 15, Helio 59]»: a nota do TMN.CSG 2-0 H.Thanh Hoa (abandonado aos 66 minutos, "result apparently stood") vem partida em duas linhas, com os autores no meio: o jogo ficava de fora como abandonado
- **2004 · 1:** «Van Ngân 90}» → «Van Ngân 90]»: 6ª rodada: o colchete dos autores do Đồng Tháp 2-0 Thể Công fechado com "}" engolia o título da 7ª rodada, que ficava com a data da 6ª
- **2004 · 2:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)
- **2004 · 3:** «Anh Tu?n» → «Anh Tuấn»: "?" no lugar do "ấ" (Tuấn)
- **2005 · 1:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)
- **2006 · 1:** «Hu?nh» → «Huỳnh»: "?" no lugar do "ỳ" (Huỳnh)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **1999/00:** a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em 19/3, "earlier erroneously reported 3-0"); os placares fecham a tabela, o mando de um deles deve estar trocado: fica como na RSSSF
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
  2009 and 2025"; em 2025 a polícia ficou com o clube e trocou o nome: a confirmar); Thể Công-Viettel = Quân Đội =
  Câu lạc bộ Quân đội = Viettel (em 2009 vendeu a vaga da 1ª divisão ao Thanh Hóa e recomeçou da 3ª divisão em 2012,
  com a história e os títulos: o vendedor continua); Hà Nội = Hà Nội T&T (2006); Hà Nội (1956) = Tổng cục Đường sắt =
  Đường sắt Việt Nam = LG-ACB = Hà Nội ACB (o artigo "Hà Nội F.C. (1956)": "can be traced back to the Railway Authority
  football club"; em 2012 jogou na vaga do Hòa Phát, que se fundiu a ele: a RSSSF chama de "Hòa Phát (Hà Nội)" em 2012);
  Công An TP Hồ Chí Minh (1979) = Ngân hàng Đông Á (2002 a 2004; "2002 (become Dong A Bank)"); Hải Phòng = Công An Hải
  Phòng (até 2002) = Thép Việt-Úc, Mitsustar, Xi măng, Vicem Hải Phòng; Thanh Hóa = Halida/Xi măng Công Thanh Thanh Hóa
  (o clube de 1962) = Lam Sơn/FLC/Đông Á Thanh Hóa (o atual entrou em 2010 na vaga do Viettel e o de 1962 se fundiu a
  ele, que fica com a história: "founded 1962"; a confirmar); Bình Dương = Becamex Bình Dương = Becamex TP Hồ Chí Minh
  (2025/26); Bình Định = Pisico, Boss, Hoa Lâm, Topenland, Quy Nhơn Bình Định; Nam Định = Công nghiệp Hà Nam Ninh e os
  nomes de patrocinador (Sông Đà, Mikado, Đạm Phú Mỹ, Megastar, Dược Nam Hà, Thép Xanh); Long An = Gạch Đồng Tâm Long An
  = Đồng Tâm Long An; Đồng Tháp = Delta, Cao su (TĐCS) Đồng Tháp; Đà Nẵng = Quảng Nam-Đà Nẵng = SHB Đà Nẵng; Huế =
  Thừa Thiên Huế = Huda Huế; Navibank Sài Gòn = Quân Khu 4 (2009; "formerly known as Quân Khu 4", sem dizer de venda: a
  confirmar); Quảng Nam = QNK Quảng Nam; Khánh Hòa = Sanna Khánh Hòa;
- separados: Công An Hà Nội (1956) ≠ Công An Hà Nội (o de 1956 foi extinto em 2002, "sold their participation slot to
  Vietnam Airlines", e refundado em 2008 como Công An Nhân Dân, o de hoje: a RSSSF conta os três títulos juntos);
  Hàng Không Việt Nam (2003, na vaga comprada do Công An Hà Nội) ≠ os dois; Khánh Hòa (1976, o Khatoco, extinto em 2012
  depois de vender a vaga ao Hải Phòng) ≠ Khánh Hòa (o Sanna, de 2013); Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình
  (o clube foi comprado e levado para Ninh Bình em 2007: "bought by… VinaKansai cement company and moved to Ninh Bình")
  ≠ Ninh Bình (2025/26, o antigo Phù Đổng) ≠ Công An TP Hồ Chí Minh de 2025/26 (o Thành phố Hồ Chí Minh); Hòa Phát Hà
  Nội (até 2011) ≠ Hà Nội (1956); Sài Gòn (de 2016: o Hà Nội que se mudou para a Cidade de Ho Chi Minh em abril de 2016,
  o antigo time B do Thể Công) ≠ Hà Nội ≠ Xuân Thành Sài Gòn ≠ Navibank Sài Gòn; Hồng Lĩnh Hà Tĩnh (de 2019, o Hà Nội B
  levado para Hà Tĩnh) ≠ Hà Nội; PVF-CAND ≠ Công An Hà Nội.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a copa (Cúp QG), a supercopa, a Dunhill Cup, a 2ª, a 3ª e a 4ª divisão, as repescagens de acesso; as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979; os anos sem liga (1988 e 1999).
- **Edições sem jogos:** 1 (1998).
- **Edições sem jogos** (1): 1998.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- PARTE 1 de 2: só as 26 temporadas de tabela única (1997, 1998 e de 1999/00 a 2025/26, menos 2020, 2021 e 2023); 1980 a 1996, 2020, 2021 e 2023 (em fases) vêm na parte 2.
- 1998 sem os jogos (nenhuma fonte tem) e 1997 com um jogo só (a RSSSF tem a tabela de junho e um jogo da 22ª rodada): as duas com a tabela da Wikipédia (fonte VFF). 2011 e 2012 sem os jogos na RSSSF (só a tabela): os do ogol, conferidos com a matriz da Wikipédia. Fonte que resolveria: o arquivo da VFF (vff.org.vn) ou o bongdaplus/vnexpress.
- Identidade a confirmar: Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ Chí Minh de 2025/26; Thanh Hóa = o clube de 1962 (o atual entrou em 2010 na vaga do Viettel); Navibank Sài Gòn = Quân Khu 4; Hà Nội (1956) na vaga do Hòa Phát em 2012. Separados contra a RSSSF: Công An Hà Nội (1956) ≠ Công An Hà Nội (refundado em 2008).
- Diferenças de 1 gol entre a tabela da RSSSF e os jogos em 2003 (Ngân hàng Đông Á) e 2012 (4 clubes); 2008, o Sông Lam Nghệ An com 3 gols contra a mais na tabela (punição); 1999/00, os dois Đà Nẵng x Công An Hà Nội (1956) com o mesmo mando (como na RSSSF). Autores só de 2004 a 2007 e em parte de 2009.

## 10. Arquivos e comandos

Código em `coleta/vie-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga vietnamita no ogol ("liga-vietnamita", id 534; as edições com o nome |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga vietnamita para data/coleta/vie-1/rsssf/: a lista de campeões (vietchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/vie-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga vietnamita pela lista da RSSSF (data/coleta/vie-1/rsssf/vietchamp.html, a |
| `clubes_vie.py` | Identidade dos clubes da liga vietnamita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga vietnamita, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga vietnamita, já com o nome de exibição dos clubes (clubes_vie.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Vietnamita (vie-1) em data/coleta/vie-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga vietnamita (data/coleta/vie-1/rsssf/, pasta tablesv/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga vietnamita em fases (1980 a 1996: grupos, 2ª fase e mata-mata; 2020, 2021 e 2023: o grupo do título |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/vie-1.md) a partir do pacote e de data/coleta/vie-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/vie-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-vie-1/`.
- Pacote: `data/coleta/vie-1/pacote/`; relatório: `docs/coleta/vie-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vie-1/baixar_ogol.py
python coleta/vie-1/baixar_rsssf.py
python coleta/vie-1/baixar_wikipedia.py
python coleta/vie-1/importar.py
python coleta/vie-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py vie-1 <scratchpad>
python coleta/comum-asia/documentar.py
```


# Campeonato Birmanês (1ª divisão) — coleta de dados

Gerado por `python coleta/mya-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mya-1/pacote/`.

**Edições:** 30. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1995/96 a 2025/26, as 30 edições da
lista de campeões da RSSSF, `myanchamp.html`, "Number of Titles (30, since 1995/96)"): a Premier League de Rangum
(1995/96 a 2008/09, 14 edições, a liga dos clubes dos ministérios, que a Wikipédia chama de "the top division of football
in Myanmar from 1996 to 2009") e a Myanmar National League (2009/10 em diante, 16 edições, profissional). Campeão: a lista
da RSSSF (a mesma da Wikipédia); vice: o 2º da tabela. Títulos: Finance and Revenue 11, Shan United 7, Yangon United 5, Yadanarbon 4, Ministry of Commerce (Mianmar) 2, Yangon City Development Committee 1.

Decisões do Guilherme (23/12/2026): (1) 2021, cancelada antes de começar (o golpe militar de fevereiro de 2021), fica sem
edição; (2) 2020 com a tabela válida (10 clubes, 90 jogos, Shan United campeão), sem os 21 jogos anulados do Chin United
e do Zwekapin United, que desistiram na parada da covid-19; (3) os rótulos das temporadas antigas são os da RSSSF, de
dois anos ("2005/06"); a Wikipédia usa o ano de fim ("2006"), que fica na observação de cada edição; (4) 2007/08 com a
tabela incoerente da RSSSF como publicada, com o campeão (Finance and Revenue) e a nota. Fora: a Rangoon League antiga
(1947 a 1987/88), o campeonato dos estados e das divisões, as copas (MFF Cup, General Aung San Shield, Charity Cup), a
MNL-2, a MNL Cup de 2009 (copa de preparação), os torneios dos ministérios e do exército e a 2026/27, em andamento.

O que há em cada período:
- só o campeão: 1995/96, 1996/97, 1997/98, 1998/99, 2000/01 e 2001/02 (sem tabela em fonte nenhuma); 2006/07 com os 14
  participantes;
- só a tabela: 1999/00 e 2007/08 (incoerente);
- tabela e parte dos jogos: 2002/03 (42 dos 91, alguns com os autores), 2003/04 (7 dos 120), 2004/05 (41 dos 120, e o
  Padamya Naga sem os números); 2008/09 só com a tabela de março (8 rodadas, em `tabelas_publicadas`), a ordem dos 5
  primeiros da tabela final (a classificação) e 2 jogos;
- todos os jogos: 2005/06 e a MNL de 2009/10 a 2025/26 (2011 e 2012 pelo ogol).

**Fontes:** RSSSF (`data/coleta/mya-1/rsssf/`, pasta `tablesm/`: as páginas de temporada que a lista de campeões liga e a
das datas de fundação dos clubes, `myanfound.html`; a tabela e as rodadas com a data; sem autores na MNL); ogol (competição
"liga-myanmar", jogos de 2010 em diante; os rótulos "2009", "2024" e "2025" são as temporadas 2009/10, 2023 e 2024/25,
`baixar_ogol.ROTULO`; `data/coleta/mya-1/ogol/` e `data/cache/ogol-mya-1/`); Wikipédia em inglês (os artigos da liga e
da Myanmar Premier League; os artigos das temporadas da MNL: a tabela, a matriz de resultados e as caixas de jogo,
"football box", com os autores dos gols, o estádio e o público, de 2013 em diante; os artigos dos clubes, em
`data/coleta/mya-1/wikipedia/clubes/`). Os artigos das temporadas da Premier League (2000, 2003 a 2008) copiam a tabela
da RSSSF e não são lidos.

**Clubes:** 45. Nome sem o patrocinador e sem o "FC"; na Premier League, o nome do ministério por extenso ("Ministry
of Energy"; a RSSSF usa também "Energy", "MOE"); "(Mianmar)" quando o nome já é de um clube de outro país (Ministry of
Commerce, Ministry of Transport, Royal FC); o exército é "Tatmadaw". Identidade pela regra D-29 a (motivos no
`coleta/mya-1/clubes_mya.py`): Shan United = Kanbawza (levado de Yangon para Taunggyi em 2009, com os 7 títulos juntos,
como a RSSSF e a Wikipédia contam); Yangon United = Air Bagan (fundado em 2007 como Air Bagan); Finance and Revenue =
Customs; Ayeyawady United = Delta United; Hantharwady United = Okkthar United; Rakhine United = Rakhapura United; Magwe =
Magway; Chinland = GFA; Sagaing United = Mahar United; Dagon Star United = Dagon; City Yangon = Horizon; Yangon City
Development Committee = YCDC = "Municipal" (2002/03 e 2003/04); Ministry of Communications, Posts and Telegraphs = "MAPT"
(a RSSSF pergunta "Municipal?", mas o YCDC está na mesma tabela); Myanmar Railways = MRT; Ruby Dragon = Padamya Naga.
Clubes à parte: Myawady (2009, do Ministério da Defesa) ≠ Tatmadaw ≠ Mawyawadi (2012); Banner ≠ Myanmar Railways (a RSSSF
diz "renamed or merged into MRT" em 2006, mas os dois estão na tabela de 2005/06); Yarmanya United (2024) ≠ Southern
Myanmar.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2017: os 5 jogos que faltavam ao Nay Pyi Taw, que
abandonou a liga, e o GFA x Yadanarbon); os jogos anulados ficam de fora (2020). Jogos: a RSSSF (com a data); o ogol em
2011 e 2012 (a RSSSF só tem a tabela). Correções com prova em `coleta/mya-1/explicacoes.py`. Classificação: a tabela
final da RSSSF, com o campeão em cima. 3 pontos por vitória em todas as edições com tabela. Autores dos gols: as caixas
de jogo da Wikipédia (2013 em diante; só nos jogos com o mesmo placar e com o autor de todos os gols) e a RSSSF (2002/03 e
2008/09, poucos jogos). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o dia com "?" da página fica, com "data incerta (a página:
25/08?)" (D-246; 2014, Manaw Myay x Zwekapin United); o jogo abandonado e completado depois ("[second half]") é um jogo
só, com a data do início e "suspenso em ... e completado em ..." (D-259; 2018, Yangon United x Hantharwady United, e
2024/25, Yadanarbon x ISPE); o abandonado e jogado de novo ("[replay]") fica com o de novo. Sem intervalo de datas
(D-228) na liga. Todas as edições são de fase única (a ordem não muda).

**Recado da revisão de 02/01/2027 (MYA1-001 a 003 e o código comum):** as grafias do mesmo jogador no mesmo clube e
temporada juntas (`importar.juntar_grafias_temporada` e `explicacoes.GRAFIAS`, 175 dos 182 pares; o nome mais
completo); o número de homônimo da Wikipédia fora do nome ("Nyi Nyi Aung (Hantharwady, n. 2)"); o artilheiro só com duas
fontes independentes (D-75): a Golden Boot da Wikipédia e o transfermarkt em 2017, 2019 e 2025/26, a soma dos gols com
autor (as caixas da Wikipédia) e o transfermarkt em 2022 e, pela D-324 (caso 3), em 2018 (o transfermarkt dá 17 ao
Mpande e ao Sylla; fica o Mpande com os 18 da soma, que cobre 98,7% dos gols); D-319: 2016 Southern Myanmar, 2018 Chinland e 2024/25 Rakhine United com a marca de rebaixado e a nota (ficaram
pela desistência de outro); a cidade de época do Shan United (o Kanbawza, em Yangon até 2008/09).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com todos os jogos); a tabela
da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol, os da matriz da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** 9 (1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2006/07, 2007/08).

**Resumo:** 2192 jogos, 4052 gols com autor; sem cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1995/96 |  | 0 | 0 | 0 | nenhuma | Finance and Revenue | — |
| 1996/97 |  | 0 | 0 | 0 | nenhuma | Finance and Revenue | — |
| 1997/98 |  | 0 | 0 | 0 | nenhuma | Yangon City Development Committee | — |
| 1998/99 |  | 0 | 0 | 0 | nenhuma | Finance and Revenue | — |
| 1999/00 | 12 | 0 | 0 | 0 | nenhuma | Finance and Revenue | Ministry of Home Affairs |
| 2000/01 |  | 0 | 0 | 0 | nenhuma | Ministry of Commerce (Mianmar) | — |
| 2001/02 |  | 0 | 0 | 0 | nenhuma | Finance and Revenue | — |
| 2002/03 | 14 | 42 | 147 | 33 | RSSSF | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2003/04 | 16 | 7 | 27 | 0 | RSSSF | Finance and Revenue | Ministry of Energy |
| 2004/05 | 16 | 41 | 164 | 0 | RSSSF | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2005/06 | 16 | 120 | 327 | 0 | RSSSF | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2006/07 | 14 | 0 | 0 | 0 | nenhuma | Finance and Revenue | — |
| 2007/08 | 14 | 0 | 0 | 0 | nenhuma | Finance and Revenue | Shan United |
| 2008/09 | 14 | 2 | 8 | 2 | RSSSF | Ministry of Commerce (Mianmar) | Finance and Revenue |
| 2009/10 | 8 | 56 | 152 | 0 | RSSSF | Yadanarbon | Ayeyawady United |
| 2010 | 11 | 110 | 350 | 0 | RSSSF | Yadanarbon | Zeyar Shwe Myay |
| 2011 | 12 | 132 | 360 | 0 | ogol | Yangon United | Ayeyawady United |
| 2012 | 14 | 182 | 529 | 0 | ogol | Yangon United | Shan United |
| 2013 | 12 | 132 | 354 | 333 | RSSSF | Yangon United | Nay Pyi Taw |
| 2014 | 12 | 132 | 430 | 353 | RSSSF | Yadanarbon | Yangon United |
| 2015 | 12 | 132 | 405 | 152 | RSSSF | Yangon United | Yadanarbon |
| 2016 | 12 | 132 | 361 | 339 | RSSSF | Yadanarbon | Yangon United |
| 2017 | 12 | 132 | 344 | 306 | RSSSF | Shan United | Yangon United |
| 2018 | 12 | 132 | 392 | 387 | RSSSF | Yangon United | Shan United |
| 2019 | 12 | 132 | 389 | 372 | RSSSF | Shan United | Ayeyawady United |
| 2020 | 10 | 90 | 284 | 275 | RSSSF | Shan United | Hantharwady United |
| 2022 | 10 | 90 | 269 | 264 | RSSSF | Shan United | Yangon United |
| 2023 | 12 | 132 | 418 | 397 | RSSSF | Shan United | Yangon United |
| 2024/25 | 12 | 132 | 448 | 416 | RSSSF | Shan United | Yangon United |
| 2025/26 | 12 | 132 | 469 | 423 | RSSSF | Shan United | Yangon United |

## Conferência e observações, edição a edição

### 1995/96

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia ("1996") só têm o campeão.

### 1996/97

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia ("1997") só têm o campeão.

### 1997/98

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia ("1998") só têm o campeão ("Champions 1998: Yangon City Development").

### 1998/99

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia ("1999") só têm o campeão.

### 1999/00

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF só tem a tabela final, sem os jogos (Wikipédia: "2000", a mesma tabela).

### 2000/01

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia ("2001") só têm o campeão.

### 2001/02

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF só tem o campeão ("Champions 2002") e um jogo da fase eliminatória ("Final match of elimination round": Ministry of Finance and Revenue 3-2 Ministry of Forestry), que fica fora; a Wikipédia ("2002") só tem o campeão.

### 2002/03

- Formato: pontos corridos, 14 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final e 44 dos 91 jogos ("Known Results"), alguns com os autores; os 2 jogos do "Infantry", que não está na tabela, ficam fora (fontes.FORA_DA_TABELA); a Wikipédia ("2003") copia a tabela.

### 2003/04

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final e só 7 jogos (a Wikipédia, "2004", copia a tabela).

### 2004/05

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- turno único com 16 clubes: a RSSSF tem a tabela de 15 (o Padamya Naga, = Ruby Dragon, sem os números: "?"; a nota "12 more wins than losses, overall goal difference 48" diz que ele teve 12 derrotas a mais que vitórias e saldo de -48) e 41 dos 120 jogos, de março a maio de 2005; os jogos de junho e julho de 2004 da página ficam fora ("2004 matches probably not part of season", fontes.ANTES); a Wikipédia ("2005") copia a tabela.

### 2005/06

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- turno único com 16 clubes, todos os 120 jogos com a data e a rodada (RSSSF); a Wikipédia ("2006") copia a tabela.

### 2006/07

- Formato: pontos corridos, 14 clubes (só a lista dos clubes e o campeão).
- Jogos: nenhuma.
- a RSSSF só tem os 14 participantes e o campeão ("Champions: Finance and Revenue [aka Customs]"); a lista dos participantes marca o Kanbawza com "(champions)", que não bate com a lista de campeões da RSSSF nem com a Wikipédia ("2007": Finance and Revenue); o Ministry of Electric Power e o Ministry of Communications, Post and Telephone caíram.

### 2007/08

- Formato: pontos corridos, 14 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa "1 more win than loss; odd number of matches; total goal difference +1"; o Ministry of Commerce aparece com 5 pontos a menos ("[-5]"); o campeão é o Finance and Revenue, como na lista de campeões.
- Ministry of Commerce (Mianmar): -5 ponto(s) na tabela (RSSSF; punição ou bônus).

### 2008/09

- Formato: pontos corridos, 14 clubes (só a tabela de março, a ordem dos 5 primeiros da tabela final e 2 jogos).
- Jogos: RSSSF.
- a RSSSF só tem a tabela de março (8 rodadas, "Table (Mar)", em tabelas_publicadas, com o Air Bagan com "[-3?]"), a ordem dos 5 primeiros da tabela final ("Top Final Table": a classificação) e 2 jogos da 1ª rodada; a Wikipédia ("2009") só tem o campeão.

### 2009/10

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- primeira temporada da Myanmar National League (a liga profissional, de setembro de 2009 a janeiro de 2010); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 20 dos 28 pares, e não há outra fonte do mando (o ogol não tem os jogos; a Wikipédia não tem a matriz): fica o mando da lista.

### 2010

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- a lista da RSSSF e o ogol põem o mesmo clube na frente nos dois jogos de 12 pares (11 no ogol, os mesmos), e a Wikipédia não tem a matriz: fica o mando da lista.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 109 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Yangon United: 20 11-6-3 44-12 x 20 11-6-3 44-13; tabela RSSSF x Wikipédia, Southern Myanmar: 20 6-7-7 32-29 x 20 6-7-7 30-27; tabela RSSSF x Wikipédia, Zwekapin United: 20 1-0-19 13-74 x 20 1-0-19 13-73.

### 2011

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- a RSSSF só tem a tabela final; os jogos são os do ogol (o ogol põe o Yangon United em casa nos dois jogos com o Ayeyawady United, 29/05 e 28/09; sem outra fonte do mando).

### 2012

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- a RSSSF só tem a tabela final; os jogos são os do ogol.
- Diferenças: tabela RSSSF x Wikipédia, Zeyar Shwe Myay: 26 16-3-7 52-26 x 26 16-3-7 51-26; tabela RSSSF x Wikipédia, Magwe: 26 12-7-7 39-21 x 26 12-8-6 39-21; tabela RSSSF x Wikipédia, Mawyawadi: 26 1-5-20 8-74 x 26 1-6-19 8-74; tabela RSSSF x Wikipédia, Chin United: 26 1-3-22 17-78 x 26 1-3-22 17-77.

### 2013

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 117 jogo(s) pelas caixas de jogo do artigo da Wikipédia (333 gols).
- ogol: 131 placares iguais, 1 diferentes.
- Wikipédia: 128 placares iguais, 4 diferentes.
- caixas da Wikipédia: 126 placares iguais, 4 diferentes.
- Diferenças: 2013-05-04 Rakhine United 0-2 Shan United (ogol 0-3); 2013-06-20 Hantharwady United 2-2 Magwe (Wikipédia 1-1); 2013-07-23 Nay Pyi Taw 1-0 Rakhine United (Wikipédia 3-0); 2013-08-04 Rakhine United 0-3 Ayeyawady United (Wikipédia 2-3); 2013-08-05 Shan United 3-4 Hantharwady United (Wikipédia 4-3); 2013-06-20 Hantharwady United 2-2 Magwe (caixa da Wikipédia 1-1); 2013-07-23 Nay Pyi Taw 1-0 Rakhine United (caixa da Wikipédia 3-0); 2013-08-04 Rakhine United 0-3 Ayeyawady United (caixa da Wikipédia 2-3); 2013-08-05 Shan United 3-4 Hantharwady United (caixa da Wikipédia 4-3); tabela RSSSF x Wikipédia, Nay Pyi Taw: 22 12-6-4 34-21 x 22 12-6-4 36-21; tabela RSSSF x Wikipédia, Shan United: 22 10-8-4 46-24 x 22 11-8-3 47-23; tabela RSSSF x Wikipédia, Magwe: 22 7-11-4 32-27 x 22 7-11-4 31-26; tabela RSSSF x Wikipédia, Ayeyawady United: 22 6-11-5 36-31 x 22 6-11-5 36-33; tabela RSSSF x Wikipédia, Hantharwady United: 22 3-8-11 23-39 x 22 2-8-12 21-39; tabela RSSSF x Wikipédia, Rakhine United: 22 2-5-15 21-46 x 22 2-5-15 23-48.

### 2014

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- autores dos gols de 108 jogo(s) pelas caixas de jogo do artigo da Wikipédia (353 gols).
- correção na página da RSSSF: rodada 20 (14/09/2014): a RSSSF dá "GFA 0-1 Magwe", o mesmo mando e o mesmo placar do jogo da rodada 8 (23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual.
- ogol: 131 placares iguais, 1 diferentes.
- Wikipédia: 125 placares iguais, 1 diferentes.
- caixas da Wikipédia: 119 placares iguais, 0 diferentes.
- Diferenças: 2014-02-22 Zeyar Shwe Myay 2-1 Chinland (ogol 3-1); 2014-08-27 Yadanarbon 2-0 Ayeyawady United (Wikipédia 1-0); tabela RSSSF x Wikipédia, Yadanarbon: 22 15-6-1 43-16 x 21 15-5-1 40-14; tabela RSSSF x Wikipédia, Yangon United: 22 15-4-3 63-23 x 21 14-4-3 60-22; tabela RSSSF x Wikipédia, Shan United: 22 12-4-6 37-27 x 21 11-4-6 35-27; tabela RSSSF x Wikipédia, Magwe: 22 11-3-8 37-29 x 21 11-3-7 36-26; tabela RSSSF x Wikipédia, Ayeyawady United: 22 10-6-6 41-34 x 21 9-6-6 37-30; tabela RSSSF x Wikipédia, Nay Pyi Taw: 22 10-3-9 36-34 x 21 10-2-9 33-31; tabela RSSSF x Wikipédia, Manaw Myay: 22 8-5-9 28-27 x 21 8-5-8 27-25; tabela RSSSF x Wikipédia, Zeyar Shwe Myay: 22 7-5-10 36-47 x 21 7-4-10 33-44; tabela RSSSF x Wikipédia, Zwekapin United: 22 6-6-10 34-31 x 21 6-6-9 34-29; tabela RSSSF x Wikipédia, Chin United: 22 6-2-14 42-58 x 21 6-2-13 39-54; tabela RSSSF x Wikipédia, Chinland: 22 3-4-15 15-46 x 21 2-4-15 13-45; tabela RSSSF x Wikipédia, Southern Myanmar: 22 3-4-15 18-58 x 21 3-3-15 16-56.

### 2015

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 42 jogo(s) pelas caixas de jogo do artigo da Wikipédia (152 gols).
- ogol: 129 placares iguais, 3 diferentes.
- Wikipédia: 127 placares iguais, 1 diferentes.
- caixas da Wikipédia: 125 placares iguais, 2 diferentes.
- Diferenças: 2015-10-21 Zeyar Shwe Myay 1-1 Yadanarbon (ogol 3-1); 2015-10-31 Ayeyawady United 2-2 Zeyar Shwe Myay (ogol 3-2); 2015-10-31 Yadanarbon 3-0 Manaw Myay (ogol 2-0); 2015-03-08 Nay Pyi Taw 2-1 Chin United (Wikipédia 2-0); 2015-03-08 Nay Pyi Taw 2-1 Chin United (caixa da Wikipédia 2-0); 2015-07-05 Magwe 2-1 Shan United (caixa da Wikipédia 2-0); tabela RSSSF x Wikipédia, Yangon United: 22 17-3-2 61-28 x 22 17-3-2 61-27; tabela RSSSF x Wikipédia, Manaw Myay: 22 5-4-13 21-41 x 22 5-5-12 21-41.

### 2016

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 114 jogo(s) pelas caixas de jogo do artigo da Wikipédia (339 gols).
- ogol: 129 placares iguais, 3 diferentes.
- Wikipédia: 126 placares iguais, 4 diferentes.
- caixas da Wikipédia: 127 placares iguais, 2 diferentes.
- Diferenças: 2016-01-16 Zwekapin United 2-3 City Yangon (ogol 1-3); 2016-06-26 Hantharwady United 3-2 Chin United (ogol 2-2); 2016-08-13 Ayeyawady United 3-1 Zeyar Shwe Myay (ogol 2-1); 2016-01-31 Zeyar Shwe Myay 0-0 Shan United (Wikipédia 1-1); 2016-06-12 Zeyar Shwe Myay 5-0 Chin United (Wikipédia 4-0); 2016-08-13 Ayeyawady United 3-1 Zeyar Shwe Myay (Wikipédia 2-1); 2016-08-21 Rakhine United 2-2 Zeyar Shwe Myay (Wikipédia 1-2); 2016-08-13 Ayeyawady United 3-1 Zeyar Shwe Myay (caixa da Wikipédia 2-1); 2016-08-21 Rakhine United 2-2 Zeyar Shwe Myay (caixa da Wikipédia 1-2); tabela RSSSF x Wikipédia, Yadanarbon: 22 17-3-2 52-18 x 22 17-3-2 52-12; tabela RSSSF x Wikipédia, Ayeyawady United: 22 10-7-5 40-29 x 22 10-7-5 39-29; tabela RSSSF x Wikipédia, Zeyar Shwe Myay: 22 9-7-6 29-24 x 21 10-6-5 29-20; tabela RSSSF x Wikipédia, Rakhine United: 22 3-9-10 19-29 x 22 3-8-11 18-29; tabela RSSSF x Wikipédia, City Yangon: 22 1-4-17 19-59 x 21 1-4-16 19-59.

### 2017

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Nay Pyi Taw abandonou a liga no 2º turno: os 5 jogos que faltavam dele foram dados ao adversário por 3-0 (RSSSF: "awarded 0-3, Nay Pyi Taw forfeited"); o GFA x Yadanarbon também foi dado (0-3).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 108 jogo(s) pelas caixas de jogo do artigo da Wikipédia (306 gols).
- autor homônimo: as caixas da Wikipédia escrevem "Nyi Nyi Aung(2)" para separar dois jogadores de mesmo nome; fica "Nyi Nyi Aung (Hantharwady, n. 2)".
- ogol: 124 placares iguais, 0 diferentes.
- Wikipédia: 126 placares iguais, 0 diferentes.
- caixas da Wikipédia: 125 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Rakhine United: 22 9-7-6 25-26 x 22 9-7-6 25-25; tabela RSSSF x Wikipédia, Southern Myanmar: 22 5-8-9 19-25 x 22 5-8-9 19-24; tabela RSSSF x Wikipédia, Hantharwady United: 22 5-8-9 30-38 x 22 5-8-9 30-37.
- Artilheiro: Keith Martu Nah (Ayeyawady United), 15; Christopher Chizoba (Shan United), 15.

### 2018

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- autores dos gols de 123 jogo(s) pelas caixas de jogo do artigo da Wikipédia (387 gols).
- ogol: 130 placares iguais, 2 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- caixas da Wikipédia: 131 placares iguais, 0 diferentes.
- Diferenças: 2018-03-04 Zwekapin United 3-2 Sagaing United (ogol 1-0); 2018-07-01 Sagaing United 0-1 Zwekapin United (ogol 2-3); tabela RSSSF x Wikipédia, Zwekapin United: 22 11-4-7 30-21 x 22 12-4-6 30-21; tabela RSSSF x Wikipédia, Yadanarbon: 22 9-7-6 47-30 x 22 9-7-6 37-30; tabela RSSSF x Wikipédia, Ayeyawady United: 22 8-5-9 38-45 x 22 8-6-8 38-45; tabela RSSSF x Wikipédia, Rakhine United: 22 8-4-10 34-36 x 22 8-4-10 34-30; tabela RSSSF x Wikipédia, Myawady: 22 0-2-20 12-68 x 22 0-2-20 12-66.
- Artilheiro: Joseph Mpande (Hantharwady United), 18.

### 2019

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 117 jogo(s) pelas caixas de jogo do artigo da Wikipédia (372 gols).
- autor homônimo: as caixas da Wikipédia escrevem "Nyi Nyi Aung(2)" para separar dois jogadores de mesmo nome; fica "Nyi Nyi Aung (Hantharwady, n. 2)".
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 129 placares iguais, 3 diferentes.
- caixas da Wikipédia: 129 placares iguais, 3 diferentes.
- Diferenças: 2019-05-12 Southern Myanmar 1-1 Hantharwady United (Wikipédia 0-0); 2019-05-12 Zwekapin United 1-2 Magwe (Wikipédia 1-1); 2019-08-17 Dagon Star United 5-3 Sagaing United (Wikipédia 5-2); 2019-05-12 Southern Myanmar 1-1 Hantharwady United (caixa da Wikipédia 0-0); 2019-05-12 Zwekapin United 1-2 Magwe (caixa da Wikipédia 1-1); 2019-08-17 Dagon Star United 5-3 Sagaing United (caixa da Wikipédia 5-2).
- Artilheiro: Win Naing Soe (Yadanarbon), 18.

### 2020

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a liga parou de 24/03 a 21/08/2020 pela covid-19; na parada, o Chin United e o Zwekapin United desistiram e os jogos deles foram anulados (RSSSF: "withdrew; all results annulled", 21 jogos): a tabela válida tem 10 clubes e 90 jogos, e o Shan United é o campeão (decisão do Guilherme de 23/12/2026); os jogos anulados ficam fora.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (275 gols).
- autor homônimo: as caixas da Wikipédia escrevem "Aung Moe Htwe(2)" para separar dois jogadores de mesmo nome; fica "Aung Moe Htwe (Hantharwady, n. 2)".
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 88 placares iguais, 2 diferentes.
- caixas da Wikipédia: 90 placares iguais, 0 diferentes.
- Diferenças: 2020-03-08 Hantharwady United 5-0 ISPE (Wikipédia 4-0); 2020-09-19 Rakhine United 1-2 Ayeyawady United (Wikipédia 1-3).

### 2022

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 80 jogo(s) pelas caixas de jogo do artigo da Wikipédia (264 gols).
- autor homônimo: as caixas da Wikipédia escrevem "Aung Moe Htwe(1)" para separar dois jogadores de mesmo nome; fica "Aung Moe Htwe (Hantharwady, n. 1)".
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- caixas da Wikipédia: 88 placares iguais, 1 diferentes.
- Diferenças: 2022-11-12 Yadanarbon 2-1 Hantharwady United (caixa da Wikipédia 1-2).
- Artilheiro: Yan Kyaw Htwe (Ayeyawady United), 14.

### 2023

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 116 jogo(s) pelas caixas de jogo do artigo da Wikipédia (397 gols).
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- caixas da Wikipédia: 127 placares iguais, 2 diferentes.
- Diferenças: 2023-08-07 Yangon United 2-1 Kachin United (Wikipédia 1-0); 2023-02-23 Chinland 0-5 Yangon United (caixa da Wikipédia 0-4); 2023-02-27 Yangon United 3-1 Myawady (caixa da Wikipédia 2-1); tabela RSSSF x Wikipédia, Sagaing United: 22 8-6-8 28-37 x 22 8-6-8 27-37; tabela RSSSF x Wikipédia, Rakhine United: 22 7-6-9 32-38 x 22 7-6-9 31-37; tabela RSSSF x Wikipédia, Ayeyawady United: 22 7-5-10 35-44 x 22 7-5-10 34-42.

### 2024/25

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols de 115 jogo(s) pelas caixas de jogo do artigo da Wikipédia (416 gols).
- ogol: 130 placares iguais, 2 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- caixas da Wikipédia: 128 placares iguais, 2 diferentes.
- Diferenças: 2024-08-02 Myawady 0-2 ISPE (ogol 0-0); 2025-01-19 ISPE 0-0 Myawady (ogol 2-0); 2025-01-13 Ayeyawady United 0-2 ISPE (Wikipédia 0-1); 2024-10-21 ISPE 2-0 Yadanarbon (caixa da Wikipédia 0-0); 2025-02-08 Yangon United 1-1 Yadanarbon (caixa da Wikipédia 1-4).

### 2025/26

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- autores dos gols de 110 jogo(s) pelas caixas de jogo do artigo da Wikipédia (423 gols).
- ogol: 128 placares iguais, 3 diferentes.
- Wikipédia: 128 placares iguais, 4 diferentes.
- caixas da Wikipédia: 125 placares iguais, 1 diferentes.
- Diferenças: 2025-09-16 Yangon United 3-0 ISPE (ogol 0-0); 2025-10-27 Sagaing United 2-2 Dagon Star United (ogol 0-1); 2026-03-03 Dagon Star United 1-0 Sagaing United (ogol 2-2); 2025-09-22 Sagaing United 3-2 Rakhine United (Wikipédia 2-2); 2025-09-29 Yadanarbon 7-3 Rakhine United (Wikipédia 7-2); 2025-10-20 Thitsar Arman 0-3 Rakhine United (Wikipédia 0-0); 2026-03-06 Dagon Port 5-3 Rakhine United (Wikipédia 5-2); 2025-09-29 Yadanarbon 7-3 Rakhine United (caixa da Wikipédia 7-2); tabela RSSSF x Wikipédia, Yangon United: 22 18-3-1 70-7 x 22 18-3-1 69-7; tabela RSSSF x Wikipédia, Yarmanya United: 22 1-3-18 17-80 x 22 1-3-18 17-79.
- Artilheiro: Sa Aung Pyae Ko (Shan United), 17.

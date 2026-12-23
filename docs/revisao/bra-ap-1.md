# Revisão: Campeonato Amapaense (`bra-ap-1`)

1ª revisão, 23/12/2026 (grupo RC6, prefixo `BRAP1`). Pacote revisado: commit `80872043` ("Coleta: Capixaba (bra-es-1),
Tocantinense (bra-to-1) e Amapaense (bra-ap-1): os 27 estaduais prontos"). Ids `BRAP1-001` a `BRAP1-011` em
`SCRATCH/RC6/achados_BRAP1.csv`; pergunta em `SCRATCH/RC6/decisoes_BRAP1.md`.

**Resumo.** Campeões das 81 edições e os 48 vices certos (Bola n@ Área, Futebol Nacional, Wikipédias); placares bons (730
de 743 iguais ao Futebol Nacional). Um erro alto: **rebaixamento** (faltam 2024 e 2026; 2007 tem dois rebaixados que a
página diz cancelados). Dois médios: **três placares de 2008** (FN e Bola, e com eles a tabela da página fecha) e **as
finais de 2005 em agosto, não em julho**.

## O que foi conferido

- **Pacote:** 81 edições (1944-2026, sem 1949 e 1996), 44 com jogos e 37 só com pódio, 1.371 jogos, 26 clubes, 33 edições sem
  vice (29 das só com pódio e 1962, 1964, 1965, 1974), como o recado.
- **Banco e site:** não está no banco local nem no site (`dados/bra-ap-1.js` devolve a página inicial).
- **testar_carga:** refeito numa pasta do SCRATCH (apagada): "81 edições, 1371 jogos, 16 clubes novos -> OK" (aviso: 1 clube
  sem cidade, o Municipal).
- **Varredura no pacote:** "2 jogos no mesmo dia" só em 2005 (`BRAP1-003`); "mesmo mando repetido" de 1962-1965 e 1974 são
  os jogos do FN (só a campanha do campeão em 1962) e de 1992-1993 as finais em 3 jogos no mesmo estádio.

## A. Edições e títulos

- **Escopo:** 1949 fora (a Bola escreve "não houve"); 1996 sem campeonato (Bola: "Não houve campeonato"); 1972 Santana
  campeão e São José vice, como a Bola e o FN.
- **Campeões:** 81 de 81 certos contra a Wikipédia en, a lista da Wikipédia pt, o resumo do FN e a Bola n@ Área (menos 1956,
  em que só a Bola dá o Trem: `BRAP1-010`, não é erro). Panair (1944) = Macapá, como a Bola ("Panair (atual Macapá)").
- **Vices:** os 48 vices do pacote batem com a Bola e as Wikipédias. `BRAP1-006` (baixa): em 11 edições só com pódio a Bola
  dá o mesmo vice da Wikipédia pt (1945, 1952, 1960, 1964, 1965, 1969, 1974, 1979, 1981, 1982, 1989): com ela ficam duas
  fontes (pergunta D1).
- `BRAP1-007` (baixa): 2021, a semifinal Santos x Ypiranga foi jogada em outubro, depois da final de setembro (o TJD
  eliminou o Independente); o ogol e a Bola têm as semifinais canceladas com o Independente. A observação só diz
  "sub-judice".

## B. Classificação, rebaixados e acessos

- `BRAP1-001` (alta): faltam os rebaixados de 2024 (Macapá e São Paulo-AP: "the last 2 will be relegated"; os dois somem em
  2025) e 2026 ("Macapá e Cristal foram rebaixados"); e 2007 tem Santos-AP e São Paulo-AP rebaixados, mas a página diz "there
  was no 2nd level in 2008, and the relegations were cancelled".
- Os outros (2004-2006) batem com as marcas das páginas; 2022 e 2023 "no relegation".
- D-02: os casos da varredura são turnos com final própria (1997, 2000, 2002, 2003, 2009, 2011, 2013, 2016), não fase alcançada;
  1964 é o FN parcial.
- Pontos por vitória: 2 até 1994, 3 desde 1995.

## C. Jogos

- **Futebol Nacional** (24 edições, sem as do próprio FN, D-60): 743 casados, placar 730, data ~703. Por década: 1970s 84,
  1990s 53, 2000s 255, 2010s 231, 2020s 120.
- **Bola n@ Área** (2002-2015, 2021, 2022): 474 casados, placar 463, data 422.
- `BRAP1-002` (média): 2008, três placares (Independente 1-0 Macapá, Santos 2-1 São Paulo, São Paulo 3-1 Macapá): FN e Bola dão
  2-0, 3-1 e 1-1, e com eles as quatro linhas divergentes da tabela da página fecham.
- `BRAP1-003` (média): as finais de 2005 (São José 3-3 Amapá e Amapá 0-1 São José) estão em 10/07 e 17/07, dentro do 2º turno;
  a Bola dá 10/08 e 17/08 (depois do turno).
- `BRAP1-004` (baixa): 2014 Santana 0-0 Macapá em 12/03; FN e Bola: 12/04.
- `BRAP1-005` (baixa): 15 datas de 2005-2013 e 2022 com 1-3 dias de diferença em que FN e Bola concordam.
- `BRAP1-009` (baixa): 18 autores "?", "??", "Demir ?", "Miro ?p", "Azevedo ?f" (1975, 2003, 2009).
- Outras diferenças só com uma fonte (FN: 1998 Aliança 3-2 x 3-0 Santos; 1999 1ª final 2-0 x 2-1; 2000 Santos 2-2 x 1-2 Ruy
  Barbosa; 2002 dois jogos com a prorrogação; Bola: 2003, 2004, 2010) ficam sem achado.
- Sem amostra: 1944-1972 (só pódio ou jogos do próprio FN), 1985 (as duas finais), 1991-1997 (FN "com pendências", sem jogos;
  a Bola começa em 2002). Nenhuma série de ida e volta com um jogo só, nenhum jogo em duas temporadas.

## D. Artilheiros

44 linhas contra FN e Bola: 43 batem. `BRAP1-008` (baixa): 1975 Antúsio 12 (FN 11). FN e Bola ainda dão Juca (1991) e Miranda
(1992) sem os gols no FN; o pacote não tem (uma fonte com gols só).

## E. Clubes

- 26 clubes, nomes únicos (com "-AP": Santos-AP, São José-AP, Ypiranga-AP, Independente-AP, Juventus-AP, Guarany-AP,
  América-AP, Londrina-AP, Municipal-AP, Portuguesa-AP, São Paulo-AP, Aliança-AP); Trem, Macapá, Amapá, Cristal, Oratório,
  Santana e Mazagão sem homônimo no banco. Os do banco (Amapá, Cristal, Independente-AP, Macapá, Oratório, Santana, Santos-AP,
  São José-AP, Trem, Ypiranga-AP) têm o mesmo nome e cidade das Séries C/D e da Copa.
- O "São Paulo FC" do FN é o São Paulo-AP (casado em 1999-2018); "13 de Setembro" = Treze de Setembro; "Guarani" =
  Guarany: coerente com a coleta.
- Municipal (1964-1965) sem cidade: limite da fonte.
- Escudos: não está no painel; não conferidos.

## F. Painel

Não está no site nem no banco.

## Recado da coleta (item 7)

- 2008: resolvido pelo `BRAP1-002` (não é "jogo sem conferência no ogol", são três placares da página).
- 2005: as finais em agosto (`BRAP1-003`) tiram os dois jogos do mesmo dia.
- 1975 (2 tabelas, "several results missing"): o FN tem 1 jogo a mais (São José 1-1 Trem, 26/10/1975) que o pacote não tem
  (`BRAP1-011`, baixa); os outros 38 batem.
- 1973: o FN tem 1 jogo a mais na 1ª fase (Guarany 3-2 Santana, 05/08/1973; a conferir no `BRAP1-011`); 1999 e 2015 (W.O.,
  D-59): certos.
- Fases dos anos de turnos: sem fase fora de ordem na varredura.

## Perguntas ao Guilherme

- **BRAP1-D1:** aceitar a Bola n@ Área como 2ª fonte e gravar os vices de 11 edições só com pódio? Recomendo sim.

## Fontes

- Bola n@ Área: https://www.bolanaarea.com/estaduais_ap.htm (edições `estaduais_ap_<ano>.htm`; lista ano a ano com vice e
  artilheiro `estaduais_ap_ranking.htm`).
- Futebol Nacional, resumo do Amapá:
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=98AD19710724A8DD708405E358A9D6B56F3D79FEB8AA88CF64651ABC4311A7A7&state=AP&country=BR
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Amapaense; pt: https://pt.wikipedia.org/wiki/Campeonato_Amapaense_de_Futebol
  (os artigos de cada edição não existem mais).
- RSSSF Brasil (páginas da coleta, só leitura): https://www.rsssfbrasil.com/tablesae/ap2007.htm, ap2008.htm, ap2024.htm,
  ap2026.htm.
- Scripts: `revisao/BRES1/` (os mesmos do Capixaba, com `bra-ap-1` como argumento); dados em `revisao/BRAP1/`; cache em
  `data/cache/revisao/BRAP1/`; saídas em `SCRATCH/RC6/BRAP1/`.

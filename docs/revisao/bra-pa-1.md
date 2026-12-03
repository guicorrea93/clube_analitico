# Revisão: Campeonato Paraense (`bra-pa-1`)

Revisão da 4ª rodada (grupo BRC), 03/12/2026. Ids `BRPA1-001` a `BRPA1-009` e `BRC-001` em `achados_BRC.csv`.

**Resumo.** Campeões das 114 edições certos. Quatro erros altos, todos no ar: **1971 é o Paraense de 1970** (a página da
RSSSF de 1971 traz o de 1970; 42 jogos copiados), **~300 jogos de 2003-2015 com o ano trocado** (leitor comum da RSSSF),
**~27 jogos em dobro** por causa disso (2004: o mesmo Paysandu 0x2 Remo quatro vezes) e **vices errados no site** em
1908, 1924 e 1971.

## O que foi conferido

Pacote x banco x painel: 114 edições e 4.765 jogos iguais; site = arquivo local. O painel mostra 4.761 (2 sem placar
fora, `BRC-001`; 2 "Desempate" de 1980 fora da tabela, certo).

## A. Edições e títulos

- **Campeões:** 114 de 114 certos contra a lista da RSSSF, o Futebol Nacional (121 linhas, inclusive os anos não
  disputados), a Wikipédia en e a Bola n@ Área.
- **Vices:** o pacote segue a lista da RSSSF; batem com mais uma fonte em quase todos os anos. Dúvidas:
  - 1988 (`BRPA1-007`, média): pacote Remo (Wikipédia pt e en); lista da RSSSF, FN e Bola: Paysandu. Decisão D-BRC-01.
  - 1928 (Remo na RSSSF e na Bola; União Esportiva no FN, en e pt) e 1916: já estão na pendência da coleta.
  - 1973: Sport Belém (lista da RSSSF e pt) x Tuna Luso (FN, en): fica, a lista é a regra do escopo.
- **Vice no site** (`BRPA1-004`, alta): o painel usa o 2º da classificação calculada, e em 1908 (Pará Club), 1924 (União
  Sportiva) e 1971 (Tuna Luso) esse 2º não é o vice oficial (Sport Club do Pará, Paysandu, Remo).
- **1971** (`BRPA1-001`, alta): a página `pa1971.htm` da RSSSF (no ar hoje) tem o título "Pará 1970" e o campeonato de
  1970; o pacote copiou os 42 jogos para 1971. O Futebol Nacional não tem os jogos de 1971 (campeão Paysandu, vice Remo,
  artilheiro Benê 20).

## B. Classificação

- `BRPA1-005` (média): de 2004 a 2015 quase todos os jogos ficam numa "Primeira fase" (preliminar de nov-dez e os dois
  turnos juntos); é a causa da maioria das 149 tabelas divergentes da ficha.
- `BRPA1-006` (média): jogos cancelados contados (1983 Remo 2x0 Paysandu de 21/08; 1975 Sport Belém 2x1 Sporting e o
  replay).
- `BRPA1-009` (média): 8 W.O. com placar 3-0 (D-15).

## C. Jogos

- **Amostra:** Futebol Nacional 362 jogos (1917, 1923, 1938, 1953, 1969, 1973, 2003, 2015, 2023): placar 354 certos,
  data 309. Bola n@ Área 1.252 jogos (2002-2015, 2021, 2022): placar 1.146, data 995. As diferenças de placar da Bola
  se concentram em 2004-2006 e 2010 e vêm do ano errado (o casamento pega o jogo de outra fase).
  Por década: 1910s 30, 1920s 19, 1930s 13, 1950s 22, 1960s 50, 1970s 45, 2000s ~790, 2010s ~530, 2020s ~190.
  Sem amostra: 1980s e 1990s (FN "com pendências", sem jogos; Bola só de 2002).
- `BRPA1-002` (alta): ano trocado. A página de 2010 abre com "[Nov 21 2009]" e o leitor (`coleta/comum/rsssf.py`,
  `ler_data`) só vira o ano quando ele é o da edição; resultado: a 2ª fase de 2010 inteira em 2009. Datas 29/02 em
  2003 e 2011.
- `BRPA1-003` (alta): jogos em dobro (lista em `revisao/BRC/duplos_lista.csv`).
- `BRPA1-008` (baixa): faltam 2 jogos (1917, 1938) e 2 placares de 1938 diferem do FN.
- 1984 (62 de 78), 1998 e 2000 sem data: as páginas não trazem; limite da fonte.

## D. Artilheiros

74 edições contra o Futebol Nacional: 69 batem; as 5 diferenças são grafia (Nélson/Nílson Diabo, Marajá/Marajó) ou
1 gol (1939, 2014, 2015). Sem achado.

## E. Clubes e escudos

- 66 clubes, nomes únicos, UF certa. Remo, Paysandu, Tuna Luso, Sport Belém, Águia, São Raimundo-PA, São Francisco-PA,
  Castanhal, Cametá, Independente Tucuruí, Izabelense, Santa Rosa, Tiradentes-PA, Vênus-PA, Abaeté têm o mesmo cadastro
  das Séries A-D e da Copa. "São Raimundo" (sem sufixo) é o do Amazonas; o do Pará é "São Raimundo-PA": certo.
- "Sport Belém" (1968-2012) e "Belém Sport" (1913) separados; "Pará Club" e "Sport Club do Pará" (1908) separados;
  "Luso Brasileiro" (1921, 1929) separado da Tuna Luso: coerente com as páginas.
- Escudos: 31 de 66; folha de contato olhada inteira: nenhum errado.

## F. Painel (site)

Telas: Classificação de 1971 (mostra a tabela de 1970, Paysandu em 1º com menos pontos que a Tuna Luso) e Pódio.
Varredura: "pódio x final" em 1924 e 1971 (`BRPA1-004`), jogos repetidos (`BRPA1-003`), fases fora de ordem em 2003 (ano
errado).

## Recado da coleta (item 7)

- Fases dos turnos e 2005-2006/2015: confirmado e ampliado (`BRPA1-005`).
- Grafias à mão (`GRAFIAS`): nomes conferidos contra o FN e a Bola na amostra; sem erro.

## Perguntas ao Guilherme

- **D-BRC-01:** vice de 1988: Paysandu (lista da RSSSF, FN, Bola; recomendado, é a regra do escopo) ou Remo?
- **D-BRC-03:** W.O. com 3-0 (D-15 vale para estaduais?).

## Fontes

- Futebol Nacional, resumo do Pará: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=B29F63942225494AB383CBE1E0C681649248C6B1D26811774DB5AFD43B0DDCE2&state=PA&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_pa.htm e `estaduais_pa_ranking.htm`
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Paraense
- RSSSF Brasil: https://www.rsssfbrasil.com/tablesfq/pa1971.htm (título "Pará 1970"), pa2010.htm, pa1983.htm, pacamp.htm

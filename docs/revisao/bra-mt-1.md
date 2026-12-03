# Revisão: Campeonato Mato-Grossense (`bra-mt-1`)

Revisão da 4ª rodada (grupo BRC), 03/12/2026. Ids `BRMT1-001` a `BRMT1-010` e `BRC-001` em `achados_BRC.csv`.

**Resumo.** Campeões das 88 edições certos (1944 sem campeão). Quatro erros altos, todos no ar: **vices de 1943, 1947,
1950, 1951 e 1953 trocados** pela Wikipédia pt contra a tabela da própria página (1953: o Americano, último, aparece vice),
**datas não lidas em 1978, 1984 e 1991** (formato " 3. 9.1978"), **jogos em dobro** (2004, 2006, 2011) e o **vice de 2001
errado no site** (Mixto; o certo é o União).

## O que foi conferido

Pacote x banco x painel: 88 edições e 4.024 jogos iguais; site = local. O painel mostra 4.008 (13 sem placar fora,
`BRC-001`; 3 "Desempate da vaga" fora da tabela, certo).

## A. Edições e títulos

- **Campeões:** 88 de 88 certos contra a lista da RSSSF (mtcamp.htm), o Futebol Nacional (desde 1943) e a Wikipédia en.
  1936-1942 só na RSSSF e na en (o FN começa em 1943): ok. 1950 (Paulistano) e 1960 (Atlético): FN e en dão o mesmo.
  1944: RSSSF e en "sem campeão"; o FN dá Dom Bosco (fica a decisão do escopo).
- **Vices:**
  - `BRMT1-001` (alta): 1943, 1947, 1950, 1951 e 1953 são turno único e a tabela da página da RSSSF (livro de 2018) dá
    outro 2º, o mesmo do FN e da en. O pacote usa a Wikipédia pt por cima da tabela (regra de `classificacao()`) e põe o
    vice em 2º com menos pontos. Na tela de 1953: Americano-MT em 2º com 2 pontos.
  - `BRMT1-004` (alta, painel): 2001, o painel mostra o Mixto (2º da tabela) e não o União (vice do pacote, RSSSF, pt, FN).
  - Anos sem jogos: o FN diverge em vários (1963, 1966, 1968, 1970, 1973, 1975, 1978) e a en concorda com o pacote; fica.
- **Estado dividido:** de 1936 a 1978 Operário-MS, Comercial-MS e Ubiratan jogam com o cadastro do MS (o mesmo das
  Séries A-D); SEI, Industriária, Operário de Dourados e XXI de Abril (MS) só aqui. Certo. Não há edição de 1979 em diante
  com clube do MS.

## B. Classificação

- `BRMT1-005` (média, painel): 1944 sem campeão mostra pódio com o Dom Bosco em 1º e conta um vice ao Mixto.
- `BRMT1-009` (baixa): 1976, jogo anulado (Comercial 4x1 União) conta.
- `BRMT1-008` (média): 13 W.O. com placar 3-0 (D-15).

## C. Jogos

- **Amostra:** Futebol Nacional 349 jogos (1943, 1950, 1978, 2011, 2018, 2024): placar 306, data 257 (quase toda a
  diferença é 1978). Bola n@ Área 1.412 jogos (2003-2015, 2021, 2022): placar 1.390, data 1.337.
  Por década: 1940s 30, 1950s 30, 1970s 102, 2000s ~730, 2010s ~730, 2020s ~170. Sem amostra: 1930s (FN sem 1936-1942),
  1960s (sem jogos), 1980s-1990s (FN "com pendências").
- `BRMT1-002` (alta): datas. O conversor `_data_pontos` de `rsssf_mt1.py` só aceita "13.03.1938"; as páginas de 1976-1991
  escrevem " 3. 9.1978", "12. 8.1984": 52 jogos sem data em 1978, 29 em 1984 e 117 em 1991, e os outros herdam a data
  anterior (14 jogos em 29/10/1978).
- `BRMT1-003` (alta): jogos em dobro em 2004, 2006 e 2011.
- 1998 e 1999 sem data: as páginas não trazem (limite da fonte).

## D. Artilheiros

65 edições contra o FN: 59 batem. `BRMT1-007` (média): 1974, Tadeu Macrini é do Operário de Campo Grande ("Operário-CPE"
na lista), não do CEOV. As outras (1964, 1966, 1979, 1984, 2009) são grafia ou 1-2 gols.

## E. Clubes e escudos

- 71 clubes, nomes únicos, UF certa. Mixto, Dom Bosco-MT, Cuiabá, CEOV Operário, Luverdense, União-MT, Vila Aurora,
  Sinop, Araguaia etc. com o mesmo cadastro das Séries A-D e da Copa.
- `BRMT1-006` (média): o Operário de Várzea Grande nos títulos de 1994, 1995, 1997, 2002 e 2006: a lista da RSSSF, o FN e
  a Wikipédia não batem entre si, e o pacote mistura (1997 "EC Operário" contra "Clube Esportivo Operário" da lista).
  Decisão D-BRC-02.
- Palmeiras de Cuiabá = Mato Grosso EC (nome de época, D-03); "Mato Grosso" de 1999 separado: ok (as duas fontes).
- Escudos: 40 de 71; folha olhada inteira. `BRMT1-010` (baixa): o Operário-MT usa o escudo do CEOV.

## F. Painel (site)

Telas: Classificação de 1953 e 2001, Resumo de 1944. Varredura: "pódio x final" 2001 (`BRMT1-004`), 196 casos de clube
com 2 jogos no mesmo dia (60 no MT, quase todos 1978, 1984, 1997, 2003, 2015 e 2018: datas).

## Recado da coleta (item 7)

- Operário de Várzea Grande ano a ano: `BRMT1-006`.
- Tabelas divergentes dos anos 1930-1950: a divergência é o vice forçado (`BRMT1-001`), não os jogos.
- Repescagens de 2004 e 2007: conferidas com a Bola; 2004 tem o jogo a mais do `BRMT1-003`.

## Perguntas ao Guilherme

- **D-BRC-02:** Operário de Várzea Grande: qual cadastro fica com os títulos de 1994, 1995 e 1997 (CEOV ou EC Operário)?
- **D-BRC-03:** W.O. com 3-0 (D-15 vale para estaduais?).

## Fontes

- Futebol Nacional, resumo de MT: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=37D214FB4927117EDF6A4CFE5E82E978D9F66173BAD3E5FAAAD6A6087CD3760A&state=MT&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_mt.htm
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Mato-Grossense
- RSSSF Brasil: https://www.rsssfbrasil.com/tablesfq/mt1943.htm ... mt1953.htm, mt1978.htm, mtcamp.htm, mttops.htm

# Plano de correção — grupo BRC (AL, PA, MT, AM), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: Futebol Nacional (resumo por estado e páginas de edição) e Bola n@ Área
(estaduais 2002-2024) — ver fontes_BRC.md.

## Coleta Brasil

### 1. `coleta/comum/rsssf.py` (leitor comum — vale para todas as coletas Brasil)
- **BRPA1-002** (alta): `ler_data`, linha 297: virar o ano sempre que o mês volta de out-dez para jan-mar (hoje só quando
  `ano_data == ano`); página que abre em out-dez sem ano começa no ano anterior. Reimportar PA (2003-2015) e conferir as
  outras coletas que têm temporada começando no fim do ano (comparar totais antes e depois).

### 2. `coleta/bra-*/importar.py`, regra do vice (`classificacao()`, "sem final de dois clubes, o vice segue a Wikipédia")
- **BRMT1-001** (alta): MT 1943, 1947, 1950, 1951, 1953 — vice e 2º pela tabela da página.
- **BRAM1-001** (alta): AM 1996 — vice Cliper (a página diz "Runner-up").
- A mesma regra está em AL, PA, AM, BA, CE, GO, MT, PE, PR, RS e SC: aplicar a Wikipédia só quando a edição não tem tabela
  completa; rever as edições em que a regra trocou o 2º da tabela (o log diz "vice pela Wikipédia (sem final de dois
  clubes)").

### 3. `coleta/bra-pa-1/`
- **BRPA1-001** (alta): `edicoes.py`/`importar.PODIO_SEM_JOGOS["1971"]` — 1971 sem jogos (página de 1970).
- **BRPA1-003** (alta): `importar.juntar_ogol` — depois do item 1, rodar e tirar os ~27 jogos em dobro
  (`revisao/BRC/duplos_lista.csv`); tirar os 2 ogol iguais de 2004.
- **BRPA1-004** (alta): `importar.classificacao()` — o vice de `VICES_MANUAIS` (1908, 1924) em 2º; tirar a situacao
  "vice" do outro clube.
- **BRPA1-005** (média): `rsssf_pa1.py` FASE_ANO/ANOS_TURNOS — separar as fases de 2004-2015.
- **BRPA1-006** (média): `importar.JOGOS_ANULADOS` — 1983 (21/08) e 1975 (23/03).
- **BRPA1-007** (média): `importar.VICES_MANUAIS["1988"]` — depois da D-BRC-01.
- **BRPA1-009** (média): regra do W.O. 3-0 — depois da D-BRC-03.
- **BRPA1-008** (baixa): 1917 e 1938, jogos que faltam (fonte: Futebol Nacional).

### 4. `coleta/bra-mt-1/`
- **BRMT1-002** (alta): `rsssf_mt1._data_pontos` (linha 247) — aceitar " 3. 9.1978"; reimportar 1976-1991.
- **BRMT1-003** (alta): `importar.RSSSF_FORA` — 2011 (2º "Barra 1x3 Cuiabá"), 2006 (Final 13/04 e datas 04/05 x 28/05),
  2004 (CEOV 2x1 Cuiabá de 13/06). Fonte: Bola n@ Área.
- **BRMT1-006** (média): `importar.NOME_ANO`/`PODIO_SEM_JOGOS` — depois da D-BRC-02.
- **BRMT1-007** (média): `pacote.ARTILHEIRO_CLUBE[("1974", "Operário-CPE")] = "Operário-MS"`.
- **BRMT1-008** (média): W.O. 3-0 — depois da D-BRC-03.
- **BRMT1-009** (baixa): `importar.JOGOS_ANULADOS` — 1976 Comercial 4x1 União.

### 5. `coleta/bra-al-1/`
- **BRAL1-001** (alta): `rsssf_al1.py` (CORRECOES de al1984.htm) ou `importar.RSSSF_FORA` — tirar o que repete 1983 (D-BRC-05).
- **BRAL1-002** (alta): `rsssf_al1.py` — ano 2008 -> 2009 em al2009.htm; os 14-15 repetidos saem no casamento.
- **BRAL1-003** (alta): `importar.JOGOS_ANULADOS` — os 10 jogos do Penedense em 2008.
- **BRAL1-004** (média): `rsssf_al1.py`/`importar` — 2022: pênaltis como jogo, Murici x Cruzeiro-AL, fases (3º lugar, seletiva fora da tabela).
- **BRAL1-005** (média): `importar.juntar_ogol` — datas de 2003-2016 (FN e Bola concordam); 2013 "2023-03-09".
- **BRAL1-006** (média): W.O. 3-0 — depois da D-BRC-03.
- **BRAL1-007**, **BRAL1-008**, **BRAL1-009** (baixa): notas de vice, artilheiros (FN), jogo da final de 1947.

### 6. `coleta/bra-am-1/`
- **BRAM1-002** (média): `importar.RSSSF_FORA` — 2001, jogo abandonado.
- **BRAM1-003**, **BRAM1-004**, **BRAM1-005** (baixa): notas de vice (1919, 1960), artilheiros (1915, 2013), placares de 1979.

## Banco e painel (agente 1)

### `gerar_dashboard_v2.py`, `campeoes()`
- **BRMT1-004** (alta) e a parte de painel do **BRPA1-004**: usar `vice_oficial` (edicao.vice_id) sempre que existir,
  não o 2º da classificação (MT 2001, PA 1908, 1924, 1971).
- **BRMT1-005** (média): edição sem campeão (MT 1944) sem vice no Pódio/Corrida e sem pódio no Resumo.
- **BRC-001** (baixa): jogos sem placar na sub-aba Jogos (pendência já conhecida).

### `baixar_escudos.py` / `painel/escudos`
- **BRMT1-010** (baixa): escudo do Operário-MT.

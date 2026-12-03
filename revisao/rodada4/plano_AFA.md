# Plano de correção — grupo AFA (egy-1, mar-1, alg-1, tun-1), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: Wikipédia fr (artigos de temporada) e transfermarkt (gesamtspielplan).

## coleta-africa

### 1. Vices e classificação (altos, no ar)
- `coleta/mar-1/importar.py` `podio()` + `edicoes.py`: **MAR1-001** (1972/73 vice MAS Fès, tabela na ordem da página) e **MAR1-002** (1973/74 vice Raja Casablanca). Corrigir o `podio()` para não reordenar quando a tabela da página dá outro 2º (o mesmo `podio()` existe no alg-1 e no tun-1: conferir as ligas seguintes).
- `coleta/alg-1/importar.py` + `edicoes.py`: **ALG1-001** (2019/20 pela média de pontos: vice MC Alger) e **ALG1-002** (1999/00 vice MO Constantine, confronto direto).
- `coleta/egy-1/ler_rsssf.py` / `explicacoes.py` CONSERTA_TEXTO: **EGY1-002** (1977/78 Factory 36 13º rebaixado) e **EGY1-003** (1993/94 El-Merreikh 13º rebaixado).

### 2. Datas com o ano trocado (médio, 6.165 jogos)
- `coleta/egy-1/ler_rsssf.py`, `coleta/mar-1/ler_rsssf.py`, `coleta/tun-1/ler_rsssf.py`: copiar `_acerta_anos` de `coleta/alg-1/ler_rsssf.py` e reimportar: **EGY1-001**, **MAR1-003**, **TUN1-001**. Conferir depois com `revisao/AFA/datas_fora.py` (deve dar 0) e o transfermarkt.
- Na mesma passada: **MAR1-006** (data do desempate 1946/47), **TUN1-003** (datas dos replays), **ALG1-005** (1963-11-31, 2010-11-31, 1965/66) em `explicacoes.py` CORRIGE.

### 3. Ordem e artilheiros (médios)
- `coleta/alg-1/importar.py` e `coleta/tun-1/importar.py` `classificacao()`: **ALG1-004** (reordenar depois de usar os números dos jogos).
- `coleta/egy-1/wiki_tabelas.py` `artilheiros()`: **EGY1-005** (linha de continuação do rowspan).
- `coleta/mar-1/importar.py`: **MAR1-007** (2000/01 FAR 8º).

### 4. Depende do Guilherme
- **MAR1-004** (D-AFA-01) em `coleta/mar-1/edicoes.py`; **MAR1-005** (D-AFA-02) em `coleta/mar-1/clubes_mar.py`.
- **ALG1-003** e **TUN1-002** (D-AFA-03): `coleta/alg-1/explicacoes.py` EXTRAS; leitor novo da tabela de confrontos da fr para a Tunísia.

### 5. Baixos
- **EGY1-007** (`coleta/egy-1/explicacoes.py`), **EGY1-008** (conferir 13 placares com o ogol).

## banco-painel
- `gerar_dashboard_v2.py` (ED): **EGY1-004** (edição sem campeão não gera vice nem 3º; egy-1 e tun-1) — médio, no ar.
- `gerar_dashboard_v2.py`: **EGY1-006** (mostrar edições sem jogos nem tabela: egy-1 1954/55, 1971/72, 1973/74; mar-1 1942/43).
- `baixar_escudos.py` PAGINAS: **EGY1-009**, **MAR1-008**, **ALG1-006**, **TUN1-004** (146 clubes sem escudo, 23 deles campeões).

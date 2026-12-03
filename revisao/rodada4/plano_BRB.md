# Plano de correção — grupo BRB (Cearense, Goiano, Catarinense, Baiano, Pernambucano), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: Futebol Nacional (FN) e os calendários do ogol já guardados.

## coleta-brasil

### 0. Comum a todos os estaduais (vale também para AL, PA, MT, AM e os próximos)
1. `coleta/bra-*/pacote.py`, `rebaixados_rsssf`: a regex "relegat" pega "Relegation Stage/Group/tournament". Só "Relegated".
   Ids: BRACE1-002, BRAGO1-001, BRAGO1-002, BRAPE1-003. Fora do grupo, há anos com 4 ou mais rebaixados no AL (1996), MT
   (2008, 2010, 2011), RS e MG: conferir com a mesma regra.
2. `coleta/bra-*/pacote.py`, `linhas_cf`: o vice de `VICES_MANUAIS` (e o de título dividido) tem de levar `situacao`
   "vice" na classificação, e os co-campeões "campeao". Ids: BRASC1-001, BRACE1-007, BRABA1-006 (o mesmo acontece no PA
   1908, 1924, 1971 e no MT 2001).
3. `coleta/comum/testar_carga.py` (ou `confere_nomes.py`): acusar nome de clube só com dígitos e data fora da temporada
   (±1 ano). Ids: BRAPE1-001, BRACE1-004, BRABA1-002, BRAPE1-004.

### 1. Catarinense (`coleta/bra-sc-1/`)
- `importar.py` VICES_MANUAIS + `rsssf_sc1.py` CORRECOES/FASE_ANO: BRASC1-004 (1976, nova final), BRASC1-002 (1960),
  BRASC1-003 (1973), BRASC1-001 (via item 0.2).
- `importar.py` NOME_CODIGO/NOME_ANO: BRASC1-005 (Juventus de Rio do Sul, Porto União, Alto Vale 1998-1999). Depende da D-BRB-05.
- `rsssf_sc1.py` `_duas_colunas` e FASE_ANO: BRASC1-006, BRASC1-007.
- `pacote.py`: BRASC1-009.
- novo `baixar_fn.py`: BRASC1-010 (D-BRB-06).

### 2. Goiano (`coleta/bra-go-1/`)
- `rsssf_go1.py` (séries "May 9/12 A x-y B (a-b, c-d)" e FASE_ANO 1990) + item 0.1: BRAGO1-001, BRAGO1-002.
- `importar.py` VICES_MANUAIS: BRAGO1-003 (D-BRB-02), BRAGO1-004 (D-BRB-03, só nota).
- `importar.py` correções de jogo: BRAGO1-007, BRAGO1-008.
- `importar.py` NOME_CODIGO + `clubes_go1.py` MANUAL_NOVO: BRAGO1-005, BRAGO1-006.
- `pacote.py`: BRAGO1-009. Novo `baixar_fn.py`: BRAGO1-010.

### 3. Baiano (`coleta/bra-ba-1/`)
- `importar.py` VICES_MANUAIS/OBS_EDICAO + FN: BRABA1-001 (1991).
- `rsssf_ba1.py` (ano de 2 dígitos; virada de ano de 1976; datas de 1943, 1946, 1949): BRABA1-002, BRABA1-003.
- novo `baixar_fn.py` + `edicoes.SEM_JOGOS`: BRABA1-004 (D-BRB-06).
- `pacote.py`: BRABA1-006 (item 0.2), BRABA1-005. BRABA1-007 só com a D-BRB-04.

### 4. Pernambucano (`coleta/bra-pe-1/`)
- `clubes_pe1.py` DE_OUTRAS_COLETAS (16927, 66985) + `importar.py`: BRAPE1-001 (no ar).
- `importar.py` NOME_CODIGO '18915': BRAPE1-002.
- item 0.1: BRAPE1-003.
- `rsssf_pe1.py` `_seculo`: BRAPE1-004. `importar.py` (casamento RSSSF x ogol): BRAPE1-005, BRAPE1-006.
- novo `baixar_fn.py`: BRAPE1-007. `clubes_pe1.py`: BRAPE1-008.

### 5. Cearense (`coleta/bra-ce-1/`)
- `rsssf_ce1.py` (linha de W.O. sem placar) + VICES_MANUAIS: BRACE1-001 (D-BRB-01).
- item 0.1: BRACE1-002. `importar.py` NOME_CODIGO: BRACE1-003.
- `rsssf_ce1.py` (ano de 2 dígitos): BRACE1-004. `importar.py` correções: BRACE1-005, BRACE1-006.
- novo `baixar_fn.py`: BRACE1-008. `rsssf_ce1.py` FASE_ANO 1982: BRACE1-009. Item 0.2: BRACE1-007.

## banco-painel
- `gerar_dashboard_v2.py`: BRASC1-008 (edição sem campeão fora do painel; 101 x 102).
- Depois que a coleta corrigir BRAPE1-001 e BRAPE1-002 e BRACE1-003: apagar os cadastros 6213, 6215, 6237 e 5467 na
  recarga (o banco é refeito por script).

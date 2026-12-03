# Plano de correção — grupo BRA (Carioca, Mineiro, Gaúcho, Paranaense), 4ª rodada (03/12/2026)

Ordem: gravidade x tamanho x custo. Fonte nova para quase tudo: Futebol Nacional (FN), já baixado e casado jogo a jogo
(revisao/BRA/fn_jogos_<slug>.json e fn_diferencas_<slug>.csv; leitor revisao/QS/fn_jogos.py).

## coleta-brasil

### 0. Antes da próxima competição (vale para todos os importadores copiados do Carioca)
- `importar.py`, `classificacao()`: fase que não está em `ORDEM` recebe alcance 50 (o máximo) e joga o clube para 2º-5º
  (BRARJ1-002). Trocar por erro (ou 0) e conferir o vice com `VICES_WIKI` parando quando divergir (BRARJ1-001,
  BRARS1-002, BRAPR1-001). Custo: baixo; evita o mesmo erro nos próximos estaduais.

### 1. Carioca — `coleta/bra-rj-1/`
1. BRARJ1-001, -002, -003 (alta, no ar): `importar.py` (`classificacao`, `ORDEM`, `FORA_DO_ALCANCE`, criar
   `VICES_MANUAIS`) e `rsssf_rj1.py` (FASE_ANO por ano: "Prova Eliminatória" 1915, Série B 1921-1923, "Quadrangular de
   Descenso" 2017, 1998). Fonte: FN resumo + Wikipédia pt. Ordem da fase final pela tabela dela (D-02): 1955, 1972, 1974,
   1975, 1983.
2. BRARJ1-004 (média): fases de 2017-2020 (`rsssf_rj1._estagios`/`TURNOS`) e 2025-2026 (`importar.fase_do_ogol`; o ogol
   mistura a Taça Rio dos clubes de baixo com o mata-mata).
3. BRARJ1-006, -007, -008, -013 (média): jogos duplicados (`importar.juntar_ogol`, `completar_sem_ogol`): 1952, 1953,
   1984, 1991 sem data; 14 edições com dois jogos no mesmo dia; 1996 (+28); Bangu x Bangu 1991.
4. BRARJ1-005, -014 (datas): `data/coleta/bra-rj-1/datas_corrigidas.csv` (2019, 2020, 2025, 2026).
5. BRARJ1-011, -012, -010 (W.O. e jogos que faltam): `importar.wo_do_ogol`; jogos do FN de 1912 AFRJ, 1980, 1995.
6. BRARJ1-009, -016, -017 (placares, vice 1933 AMEA, artilheiros): 3ª fonte; `importar.decidir_placar`, `pacote.py`.
7. BRARJ1-015, -019, -018 (baixa): nomes e ordem de fases (`rsssf_rj1.py`), grupo "C", nomes e cidades
   (`clubes_rj1.py`).

### 2. Gaúcho — `coleta/bra-rs-1/`
1. BRARS1-001 (alta, no ar): `importar.NOME_CODIGO` ("São Paulo"/"SÃO PAULO"/"SC Sao Paulo" -> código do São Paulo-RS) e
   o cadastro comum `data/coleta/comum/clubes_ogol.json`.
2. BRARS1-003 (alta, no ar): `rsssf_rs1.py`, cortar "Second Level" de rs1986.htm e rs1987.htm; reimportar (corrige o vice
   de 1986).
3. BRARS1-002 (alta, no ar): vices 1921, 1993, 2013 (`VICES_MANUAIS`; 1993 pela ordem do octogonal, D-02).
4. BRARS1-012 (alta): esperar a D-26; se B, `oficial` = "não" em 1918.
5. BRARS1-005, -006, -007 (datas): `datas_corrigidas.csv` com as datas do FN (2.773 jogos sem data; 0000-00-00; 0978;
   1977 com 7 dias).
6. BRARS1-004, -008, -009 (média): 1984 (Copa ACEG), duplicados (1995...), jogos que faltam (1962-1978, 1996) pelo FN.
7. BRARS1-010, -011, -013 (identidade e nomes): `rsssf_rs1.GRAFIAS`, `importar.NOME_CODIGO/NOME_ANO`, `pacote.py`.

### 3. Paranaense — `coleta/bra-pr-1/`
1. BRAPR1-003 (alta, no ar): `rsssf_pr1._POR_PAGINA` (1963: 71 jogos em dobro; 1920: 9).
2. BRAPR1-008 (alta, no ar): `rsssf_pr1.A_PARTE` para 2014 (Prudentópolis x Rio Branco).
3. BRAPR1-001 (alta, no ar): `importar.VICES_MANUAIS` 1923 e 1940 (Operário-PR).
4. BRAPR1-004, -005 (datas): conversores de data de `rsssf_pr1.py` (ano seguinte em 1957, 1960-1965, 1972; 3003; 0000)
   e `datas_corrigidas.csv` com o FN (2.425 jogos sem data).
5. BRAPR1-009 (média): `importar.NOME_CODIGO` (CAMA = Monte Alegre; América-Paraná = América-PR; Água Verde FBC).
6. BRAPR1-006, -007, -010, -002 (média): jogos que faltam (FN), placares de 1966, artilheiros 2015-2024, vices 1924/1926.

### 4. Mineiro — `coleta/bra-mg-1/`
1. BRAMG1-001, -002, -003, -004 (média): duplicados no mesmo dia (1959...), datas dos anos 1970-1980, placares e jogos
   que faltam (1918-1942) pelo FN.
2. BRAMG1-005 (média): artilheiros (1922, 1926, 1956, 1993...).
3. BRAMG1-006, -007, -008 (baixa): 1931 (jogos cancelados que sobraram), 1956 (campeão fora do 1º), data de 1958.

## banco-painel
- BRAMG1-009 (baixa): escudos do Fluminense-BH e do Grêmio Calafate (`baixar_escudos.py`, PAGINAS).
- BRAPR1-011 (baixa): escudos dos clubes antigos do Paraná (Britânia, Palestra Itália, Monte Alegre...).
- Depois de cada reimportação da coleta: recarregar e publicar `bra-rj-1`, `bra-rs-1`, `bra-pr-1` e `bra-mg-1`.

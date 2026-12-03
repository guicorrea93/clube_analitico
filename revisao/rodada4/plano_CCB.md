# Plano de correção — grupo CCB (hon-1, crc-1, gua-1, slv-1, pan-1), 03/12/2026

Ordem: gravidade x tamanho x custo. Quase tudo é da coleta CONCACAF; quatro defeitos estão no leitor comum e voltam em toda liga nova.

## coleta-concacaf

### 1. `coleta/comum-concacaf/rsssf_concacaf.py` (leitor comum; reimportar as ligas e comparar os totais, plano 2.3)
1. `ler()`: data na linha de título ("First Leg [Dec 14]", "Second Legs [Oct 11]") e rodada zerada no mata-mata —
   HON1-001, CRC1-008, GUA1-005, SLV1-005, PAN1-004 (1.277 jogos). Depois, casar de novo a ESPN (CRC1-009).
2. `_LINHA_TAB` / `linha_tabela()`: posição sem ponto ("9 Guadalupe") e nome com número ("Sporting 89", "Indep. Nacional 1906") —
   CRC1-006, SLV1-003, PAN1-001 (avisos do painel).
3. `fixa_data()`: virada de ano contada duas vezes; recusar dia inexistente — CRC1-007, PAN1-003.

### 2. Classificação final e vice (`importar.py` de cada liga, função `classificacao()`; mesma lógica copiada do mex-1)
1. GUA1-001, GUA1-002 (alta, no ar): vice = finalista / 2º da fase final; classificação por fase alcançada (D-02 A). Fonte: Wikipédia es.
2. CRC1-001, CRC1-002 (alta, no ar): usar a "Aggregate Table" (ou calcular com todos os jogos) em 1999/00 a 2003/04.
3. SLV1-004 (média): 2020 Apertura e 2021 Clausura com todas as fases.
4. Rebaixados pela tabela acumulada do ano e sem pegar "Relegation Playoff" (`situacao()`): HON1-003, CRC1-012, GUA1-007, SLV1-006, PAN1-005 (alta, só no banco).

### 3. Edições, trechos e fases (`edicoes.py` / `ler_rsssf.py` de cada liga)
- crc-1: CRC1-003 (alta, no ar: cortar a Segunda División de 1995/96), CRC1-005 (3ª divisão em 1998/99), CRC1-010 (Aggregate Table de 1971-1979), CRC1-011 (fase "Grande final"), CRC1-013 (Invierno/Verano).
- hon-1: HON1-002 (Super Copas fora), HON1-005 (pontos de 1974).
- gua-1: GUA1-003 (repescagem como "Desempate do rebaixamento"), GUA1-006 (nome da fase de 1997/98), GUA1-009 (num_clubes).
- slv-1: SLV1-008 (grupo "A").
- pan-1: PAN1-002 (jogo da UNCAF fora).

### 4. Títulos e vices pontuais (`explicacoes.py` / lista de campeões)
- SLV1-001 (alta, no ar; decisão): 2020 Clausura sem campeão.
- SLV1-002 (alta, no ar): vice 1987/88 FAS.
- CRC1-004 (alta, no ar): vice 1932 Orión.

### 5. Clubes (`clubes_<pais>.py`)
- GUA1-004 (Fundazúcar = Azucareros), HON1-004 (decisão: Progreso = Honduras Progreso), SLV1-009 (decisão: Hércules 2025), SLV1-010 (Ferrocarril de Santa Ana).

### 6. Autores e artilheiros (`autores.py`, `importar.py`)
- HON1-006, CRC1-014, GUA1-008, SLV1-007, PAN1-006 (nomes com lixo e letras perdidas), PAN1-007 (artilheiro da LINFUNA), PAN1-008 (mando, conferir no ogol).

Fontes novas: transfermarkt gesamtspielplan (fase regular da Costa Rica 2010 Apertura; 3ª opinião de placar); Wikipédia es das ligas
(vices, rebaixados de Honduras, artilheiros da Costa Rica). Ver `fontes_CCB.md`.

## banco-painel
- HON1-007, CRC1-015, GUA1-010, SLV1-011 (baixa): escudos faltando (`baixar_escudos.py` PAGINAS).

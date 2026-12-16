# Plano vin-1 (16/12/2026): ids em ordem de prioridade

## coleta-concacaf
1. Código comum, `coleta/comum-concacaf/rsssf_concacaf.py`. São os mesmos consertos das caixas de 15/12 e 16/12; depois deles, reimporte a vin-1:
   - VIN1-002 (alto): rebaixado em linha sem números (CUB1-002);
   - VIN1-008: "drw" (ATG1-006);
   - VIN1-009: "bt/lt" (LCA1-007);
   - VIN1-010: nota de várias linhas (GUY1-003);
   - VIN1-011: intervalo de datas (ATG1-013).
2. VIN1-001 (alto, depois da VIN1-D1): `coleta/vin-1/edicoes.py` (`_TEMPORADAS`, `_TRECHO`) e `explicacoes.py` (`EXTRAS` e `EXPLICACOES`). Fontes: as matérias do Searchlight de 2004 e 2005.
3. VIN1-004 e VIN1-003: `importar.py` (`classificacao()`, ordem pela D-02 em 2013/14 e ordem final de 2016) e `explicacoes.py` (os 2 jogos de jan/2014). Fonte: Searchlight 21/01/2014 e 29/04/2016.
4. VIN1-005 (depois da VIN1-D2): importar a 2014/15 do ogol, em `importar.py` e `outras_fontes.py`.
5. VIN1-006: `edicoes.py` e `explicacoes.py`, com os vices e as posições de 2012 e 2010/11 (Searchlight).
6. VIN1-007: `importar.py` (sem artilheiro por contagem em 2010/11).
7. Baixos:
   - VIN1-012: `ler_rsssf.py` (FASES);
   - VIN1-013: `importar.py` (nomes_fonte);
   - VIN1-014: `documentar.py` e `outras_fontes.py`.

## banco-painel
- VIN1-015: a bandeira VIN e os escudos (conferir o do North Leeward Predators).
- A vin-1 só entra no site depois dos dois altos (regra de 16/12).

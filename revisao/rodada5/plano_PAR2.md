# Plano de correção — PAR2 (par-2, 10/12/2026)

Tudo é da coleta América do Sul (`coleta-sulamerica`). A par-2 ainda não está no banco: corrigir antes de o agente 1 carregar.

## Antes da próxima coleta (código que se repetiria na ven-2)
1. **PAR2-002, PAR2-003** — `coleta/par-2/importar.py`: `REBAIXADOS` vazio (preencher pela ficha "descendidos" da
   Wikipédia es) e a regex de `situacao()` que casa "Relegation Playoff" (mesmo defeito do PY-011). Na ven-2, já nascer
   com a lista de rebaixados e a regex certa.
2. **PAR2-007** — `importar.py`, `acerta_grupos()`: tabela da RSSSF partida pela linha do rebaixamento vira 2 grupos.
3. **PAR2-006** — `conferir.py`, `soma()`: fases "Desempate" somadas na classificação (já houve AR-003/AR-016).
4. **PAR2-005** — `importar.py`, `classificacao()` / `ordem_final.chave`: com fase final de liga, ordenar pela tabela dela
   (D-02); quando a fase final só tem tabela (2000) ou a página só tem a tabela (1999), usá-la.
5. **PAR2-014** — artilheiro pela lista publicada ("Topscorer") e não pela contagem de autores parciais.

## Dados (por arquivo)
- `coleta/par-2/explicacoes.py` (CORRIGE, AJUSTE_PONTOS, EXPLICACOES)
  - PAR2-008 (2015 FdlM 2-0 Sport Colombia), PAR2-009 (2011 rodada 19 awd para o Capiatá; tirar AJUSTE_PONTOS),
    PAR2-010 (4 placares: 2011, 2012, 2014, 2023), PAR2-011 (datas 2014 rodada 24; 2012 rodada 28 e W.O. de 16/09),
    PAR2-013 (2017 Ovetense 10V, sem ajuste), PAR2-019 (motivo do -3 da Guaireña 2024), PAR2-001 (nota de 1937, depois da D-PAR2-1),
    PAR2-016 (vice 1917, depois da D-PAR2-2). Fonte nova: Soccerway (fontes_PAR2.md).
- `coleta/par-2/edicoes.py`
  - PAR2-004 (2013: `classif_tabela=True`; o River x 12 de Octubre que falta fica como pendência de jornal),
  - PAR2-012 (edição 2026: Wikipédia es + transfermarkt PAR2 saison_id 2025),
  - PAR2-021 (ler as tabelas da RSSSF de 2012-2014 e 2017 e a linha do R.I. 3 Corrales de 2018/2019 na conferência).
- `coleta/par-2/clubes_par2.py` e `coleta/par-1/clubes_par.py`
  - PAR2-015 (Deportivo Meilicke = General Caballero; C.A.L.T. = Atlético Corrales, D-29 a).
- `coleta/par-copa/clubes_copa.py`
  - PAR2-017 (12 de Octubre de Santo Domingo: Asunción).
- `importar.py` (ordem das fases): PAR2-018.

## Só conferir (sem mexer agora)
- PAR2-020: 11 placares/datas em que só o Soccerway diverge (D-13: manter até uma 3ª fonte; ABC Color por rodada).
- PAR2-022: os 4 W.O. do Caaguazú em 2011 estão certos.

Ordem sugerida: 1-5 (código comum), depois PAR2-004/008/009/010/013 (classificação e placares), PAR2-012 (2026),
PAR2-015/017, e o resto. Recarregar par-1 e par-copa junto (cadastros).

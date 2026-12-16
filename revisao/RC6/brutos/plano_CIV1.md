# Plano de correção da civ-1 (CIV1, 16/12/2026) — coleta África

Ordem: gravidade x tamanho x custo. Tudo é da coleta África (`quem_corrige` = coleta-africa). A civ-1 está no banco
local desde 16/12 (igual ao pacote) e ainda não está no site: nenhum alto está no ar.

## Antes da próxima liga (código comum, vale para as 14 ligas)
1. **CIV1-012** `coleta/comum-africa/rsssf_africa.py`: nota do jogo "played <mês> <dia>" (e "Jun 3 - inferred", "Aug 19 *")
   é a data do jogo; "played later"/"later" deixa o jogo sem data (como o `cabecalho_sem_dia`). Conferir nas outras ligas
   com o mesmo padrão (regressão contra o pacote de hoje).
2. **CIV1-019** `importar.py` (as 14 cópias), `classificacao()`: eliminados da mesma fase pelos pontos (D-02 A), não pela
   posição no grupo. Só muda a ordem do meio da tabela.

## civ-1
3. **CIV1-001** (alta) `importar.py` ORDEM_FINAL["2000"] (Africa 2º, Sabé 3º); `edicoes.py`: desempate depois da fase final.
4. **CIV1-002** (alta) `importar.py` SITUACAO_FIXA 2001: Toumodi e Daloa sem "rebaixado", com nota.
5. **CIV1-006, 007, 008, 009** `explicacoes.py` CORRIGE: mando de 14 jogos (fr), Korhogo 1-4 Bassam 1999, SOL 3-0 ASI
   2023/24 (+ ORDEM_FINAL["2023/24"]), Korhogo x Stella 1999 abandonado.
6. **CIV1-004, 005** `importar.py` (TABELAS_CLASS/parcial) e `edicoes.py`: 1997 e 1999 com a ordem e os pontos publicados
   dos grupos; 1999 "jogos incompletos" (faltam 9).
7. **CIV1-010, 011** `edicoes.py` e `ler_rsssf.py`: grupos de 2020/21 (A/B; formato "2 grupos + fase final"), 2003 r7 e
   rótulo dos grupos de 2002.
8. **CIV1-003, 021** `clubes_civ.py` depois da D-CIV1-1 e D-CIV1-2.
9. **CIV1-023** depois da D-CIV1-3: `baixar_soccerway.py` novo + EXTRAS (2011 e 2012).
10. Baixos de texto: **CIV1-014** (W.O. de 1997/2001/2002), **015** (`autores.py`: "(2/1 pen.)", "att:", apóstrofo),
    **016** (artilheiros pela fr), **017** (motivo do -6 de 2004), **018** (nota da Covid 2019/20), **020** (participantes de
    1993), **022** (local dos jogos de 1998), **013** (datas: só com 3ª fonte).

Fontes novas a usar: Wikipédia fr das temporadas (matrizes e rebaixados), Soccerway (2011, 2012 e 3ª opinião).

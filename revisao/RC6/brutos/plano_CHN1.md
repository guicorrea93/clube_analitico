# Plano de correção — Campeonato Chinês (`chn-1`), 1ª revisão de 16/12/2026 (grupo CHN1)

A `chn-1` não está no banco nem no site. Pela regra do Guilherme de 16/12, só entra depois do alto (CHN1-001).

## coleta-asia

1. **coleta/chn-1/wiki.py, `_tabela()`** — CHN1-001 (alto): somar `startpoints_X` ao ajuste (2026: 9 clubes). Rever o
   código comum da Ásia: o mesmo leitor pode existir nas outras ligas lidas da Wikipédia.
2. **coleta/chn-1/explicacoes.py `JOGO_CORRIGE` + regra em fontes.py/importar.py** — CHN1-008 (9 mandos do ogol), CHN1-009
   (17 datas), CHN1-010 (o jogo que falta em 2002, `CONSERTA_TEXTO` "Zhongyuan H,"), CHN1-011 (1997 Yanbian 2-0 Bayi),
   CHN1-014 (10 datas de 1999). Fontes: transfermarkt (gesamtspielplan CSL) e Soccerway (2002-2005, 2025). São os mesmos
   defeitos dos adendos da tha-1, mas-1, aus-1 e uzb-1: casar ogol x RSSSF pelo par sem mando e pela data; com duas
   fontes contra uma, vale o que as duas dizem.
3. **coleta/chn-1/importar.py, classificação** — CHN1-002 (5 rebaixados sem marca), CHN1-003 (2020 Cangzhou marcado; notas de
   readmissão), CHN1-006 (2014 Zhejiang 12º), CHN1-016 (nota do Wuhan 2008), CHN1-004 / CHN1-005 / CHN1-007 (notas de
   saída, motivos das punições, campanhas cassadas; dicionários em explicacoes.py).
4. **importar.py, artilheiros** — CHN1-012 (2001, 2002, 2005, 2009; D-75).
5. **importar.py, hora e observações** — CHN1-013 (hora de Brasília; código comum da Ásia), CHN1-015 (placar de campo).
6. **clubes_chn.py** — CHN1-017 (cidade de cada época); CHN1-019 só se o Guilherme responder B na CHN1-D1.

Depois: rodar importar.py, relatorio.py, documentar.py e testar_carga.py chn-1; avisar a revisão.

## banco-painel

- CHN1-018: bandeira `cn.png`.

## A parte 2 (1951 a 1993)

Antes de importar, o agente deve levar os consertos 1, 2 e 5 para o código que a parte 2 vai usar (o leitor da
Wikipédia, a regra de casamento ogol x RSSSF e a hora), para os defeitos não se repetirem.

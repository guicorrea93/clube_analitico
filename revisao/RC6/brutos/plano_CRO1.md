# Plano — CRO1 (cro-1), 16/12/2026

Nada disto está no site (a cro-1 só está no banco e no painel locais, gerados em 16/12). Fonte nova principal: hnl.hr
(arquivo oficial, uma página por temporada; leitor pronto em revisao/CRO1/hnl.py).

## coleta-europa

### coleta/cro-1/importar.py — classificação final
1. CRO1-001 (alta) 1995/96, 1997/98, 1998/99: tabela da última fase (D-74 A), bônus como ajuste positivo.
2. CRO1-002 (alta) 2005/06, 2009/10, 2010/11, 2011/12: ordem oficial da hnl.hr nos empates (confronto direto); texto de 2009/10.
3. CRO1-012 (baixa) 2011/12 Varaždin: observação com a tabela oficial (depende da CRO1-D1).

### coleta/cro-1/importar.py — jogos (CORRIGE_OGOL e o bloco "ogol x matriz")
4. CRO1-005 (media) 2009/10 Lokomotiva x Varaždin: inverter o mando em vez de trocar o placar; no código, testar o par
   invertido antes de trocar placar pela matriz (regra HUN1-007).
5. CRO1-003 (media) 1992/93 Cibalia x Varaždin, 2 placares.
6. CRO1-004 (media) 1995/96 Dinamo x Cibalia, mando (depende da CRO1-D2).
7. CRO1-007 (media) 1995/96 rodada 8 do play-off da liga A em 24/04/1996 (fecha a pendência da coleta).
8. CRO1-006 (media) 17 datas (transfermarkt + hnl.hr contra o ogol).
9. CRO1-008 (baixa) 12 rodadas trocadas (transfermarkt).

### coleta/cro-1/importar.py — artilheiros()
10. CRO1-009 (media) 2012/13 Benko 18.
11. CRO1-011 (baixa) grafia dos nomes (Wikipédia).
12. CRO1-010 (baixa) 1997/98 Baturina 18 ou 19: precisa de 3ª fonte.

## banco-painel

### painel/index.html (ou gerador de painel/dados)
13. CRO1-013 (baixa) "34 edições com jogos" (1992 e 1992/93 com o mesmo ano).

Parar a coleta? Não. Os dois altos são desta liga. A regra de código que se repete é a do CRO1-005 (testar o mando
invertido antes de trocar o placar pela matriz), que já vale desde a hun-1: conferir que ela entrou no código comum da Suécia.

# Plano de correção: Campeonato Botsuanês (`bot-1`), 1ª revisão (16/12/2026)

## coleta-africa

### coleta/bot-1/importar.py (SITUACAO_FIXA, ORDEM_FINAL, parcial_class)
1. BOT1-001 (alta): marcar os 14 rebaixados que faltam:
   - 1992 Comets;
   - 2000/01 BMC e Satmos;
   - perdedores da repescagem: 2004/05, 2005/06, 2008/09, 2009/10 e 2010/11;
   - 2011/12 Police XI, rebaixado fora de campo;
   - 1990, 1993 e 1996, sem posição.

   Fonte: a Wikipédia fr ("Tableau d'honneur") e as notas da RSSSF.
2. BOT1-002 (alta): tirar a marca do Notwane em 2011/12 (foi reintegrado).
3. BOT1-003 (alta, depois da BOT1-D2): a 2003/04 vira classificação incompleta, com os dois da repescagem no fim.
4. BOT1-011 (baixa): num_clubes de 2003 (12), 1993 e 1994 (12).
5. BOT1-012 (baixa): "bt"/"lt" sem W.O. Fazer junto com o CIV1-014.
6. BOT1-013 (baixa): país "Botsuana" no competicao.json.
7. BOT1-007 (baixa): aviso dos placares inferidos na observação das edições.

### coleta/comum-africa/rsssf_africa.py (data_com_texto, cabecalho_sem_dia)
8. BOT1-006 (média): os cabeçalhos "[May 16-29; ...]", "[between ... and ...]" e "[inferred, before ...]" devem ficar sem
   data (é o RC5-083/LBY1-017). O conserto vale para as próximas ligas.

### coleta/bot-1/explicacoes.py (CONSERTA_TEXTO, CORRIGE)
9. BOT1-005 (média): a rodada 28 de 2013/14 é de abril, não de março (Soccerway).
10. BOT1-004 (média): na 1999/00, tirar os jogos repetidos dos blocos "Other Matches" e conferir com a tabela final.
11. BOT1-008 (baixa): duas datas de 2011/12 pelo Soccerway e a nota de campo neutro no desempate de 2015/16.

### coleta/bot-1/ler_rsssf.py, edicoes.py, clubes_bot.py
12. BOT1-009 (baixa): rodada vazia nos desempates.
13. BOT1-010 (baixa): 2 pontos por vitória em 1993.
14. BOT1-015 e BOT1-016 (baixa): cidade do VTM FC e nome de época Wonder Sporting até 28/01/2014.

### Decisões antes
- BOT1-D1 (1999, BOT1-017) e BOT1-D2 (2003/04, BOT1-003).
- Registrar no `decisoes-guilherme.md` o escopo e as edições só com o campeão (BOT1-018).

## banco-painel
15. BOT1-014 (baixa): a bandeira `painel/bandeiras/bw.png`.
16. A carga da bot-1 no site só depois dos 4 altos (regra de 16/12).

## Fontes novas a usar
- Wikipédia fr, "Tableau d'honneur": rebaixados de 2004/05 a 2025/26.
- Soccerway: datas de 2010/11 em diante.

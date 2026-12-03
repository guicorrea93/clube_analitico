# Plano de correção — grupo CCC (jam-1, cuw-1, hai-1, tri-1, sur-1), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: listas da Wikipédia en (vices, 3º/4º), páginas de temporada da
Wikipédia en (datas), ogol (Jamaica 2008/09-2025/26).

## coleta-concacaf

### 1. Leitor comum — coleta/comum-concacaf/rsssf_concacaf.py (vale para as próximas ligas: corrigir ANTES da nca-1)
1. `ler().fixa_data`: o ano passa de `ano_fim` (`ano < ano_fim + 1`) e a virada depende da sequência das linhas; um adiado
   de janeiro no meio de dezembro empurra o resto da temporada +1 ano; e a regra "começa a página já no ano seguinte" jogou a
   T&T 2010/11 inteira para 2011. Conserto: ano pelo mês em relação ao mês de início da temporada, nunca além de `ano_fim`.
   Reimportar e comparar. Ids: JAM1-006, CUW1-003, HAI1-001, TRI1-009, SUR1-004 (2.002 jogos;
   lista com a data proposta em revisao/CCC/datas_ano_errado.csv). Atenção: o mesmo `ano < ano_fim + 1` está nos leitores
   rsssf_sul.py, rsssf_asia.py, rsssf_oce.py e rsssf_africa.py (aviso aos outros agentes; não conferi as ligas deles).
2. Data no título da fase/perna ("First Legs [May 15]", "Final [Jul 3]") e data com estádio no colchete ("[Oct 25,
   Stadion Ergilio Hato]"): hoje o jogo herda a data (e a rodada) do último jogo da liga. Ids: JAM1-007, HAI1-002, CUW1-004
   (lista em revisao/CCC/datas_mata_mata_herdadas.csv).
3. Conferência nova no importar.py de cada liga (ou no testar_carga.py): todo clube com jogo na fase de liga tem de estar
   na classificação; e toda linha "N.Nome ..." de tabela que o leitor não leu deve aparecer no relatório. Ela teria pego os
   ids 4 a 8 abaixo.

### 2. tri-1 — coleta/tri-1/
4. TRI1-001 (alta): W Connection perdido (ler_rsssf.py linhas(): "Vibe CT 105"); vices 2004, 2006, 2008.
5. TRI1-002 (alta): tabela agregada de 2004 e 2006-2009 (importar.py classificacao()); vice 2007 Joe Public.
6. TRI1-003 (alta): 1999 Final Table; vice Joe Public.
7. TRI1-004 (alta): 1908 ("19- ?"); vice Casuals, sem ajuste.
8. TRI1-005 (alta): 1976 FC Phoenix (nome com número) em 2023/24-2025/26.
9. TRI1-008 (alta): espera a D-CCC-01 (edicoes.py lista()).
10. TRI1-006 (média): fim do trecho em "Tier 2" (2023). TRI1-007 (média): 1998 com a Final Table (vice Caledonia AIA).
11. TRI1-010, TRI1-011 (baixa): vices antigos pela Wikipédia; nome TTPFL desde 2023.

### 3. cuw-1 — coleta/cuw-1/
12. CUW1-001 (alta): S.U.B.T. em 12 edições (ler_rsssf.py linhas(): "(Kintjan, Willemstad)").
13. CUW1-002 (alta): 2023/24 tabela inteira, sem vice.
14. CUW1-005 (média): 1980 (1993, 1994) com a tabela de J e pontos.

### 4. jam-1 — coleta/jam-1/
15. JAM1-001 (alta): Olympic Gardens 1998/99 (ler_rsssf.py linhas(): "(Kingston?)").
16. JAM1-002 (alta): pódio pelo D-02 com a disputa do 3º lugar (importar.py classificacao()).
17. JAM1-003 (alta) + JAM1-004 (média): 1997/98 — tabela publicada para o 5º-14º, Waterside fora, fase da liga, playoff
    lido uma vez, sem o jogo do meio da temporada (edicoes.py FINAIS, ler_rsssf.FASES).
18. JAM1-005 (média): 2000/01 sem a copa Jackie Bell (edicoes.py, fim do trecho).
19. JAM1-008, JAM1-011 (baixa): "Final de turno" com nome de desempate; ordem das fases 2000/01 e 2004/05.
20. JAM1-009 (baixa): jogos de 2011/12 pelo ogol.

### 5. sur-1 — coleta/sur-1/
21. SUR1-001 (alta): vice 1966 (importar.py: não renumerar a "Top Final Table").
22. SUR1-002 (alta): SV Moengotapoe e De Rest 1999/00 ("8. SV"), Transvaal 2025/26 (CORRECOES: 8-6-10).
23. SUR1-006 (média): tirar os "Wedstrijd van het Jaar" (edicoes.py fim do trecho) e datar a final de 1977/78.
24. SUR1-003 (média): 1963/64, 1973/74, 1975/76 com a tabela completa.

### 6. hai-1 — coleta/hai-1/
25. HAI1-003 (alta, confirmar antes): Clôture 2025/26 (Violette).
26. HAI1-001 (parte própria): Troisième phase de 2005/06 com ano de início 2006 (edicoes.py TORNEIOS).
27. HAI1-004 (espera a D-CCC-02), HAI1-005 (baixa): observação de 1996; Victory de Jacmel.

## banco-painel
28. JAM1-010 (baixa): edições sem classificação (abandonadas) no painel, com a nota (gerar_dashboard_v2.py
    edicoes_detalhe(), campeoes()); junto com o PN4-001 (ED x EDS do sur-1).
29. Lembrete: CUW1-002 — o painel não deveria pintar pódio (ouro/prata/bronze) em edição sem campeão.

## Parar a coleta?
Sim, por pouco tempo: os itens 1 e 2 (leitor comum) e a conferência do item 3 são erros sistemáticos que vão se repetir na
nca-1 e nas próximas ligas do Caribe (páginas com datas sem ano, mata-mata com a data no título, tabelas com nomes fora do
padrão). Corrigir o leitor, pôr a conferência e reimportar as 5 ligas antes de seguir.

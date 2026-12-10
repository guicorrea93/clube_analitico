# Revisão: 2ª divisão paraguaia (`par-2`)

Revisor PAR2, 10/12/2026 (4ª rodada, primeira revisão). Pacote `data/coleta/par-2/pacote/` (commits 74235d7c e 1df786b6);
ainda fora do banco e do site, então não há telas (bloco F).

**Resumo.** Campeões das 107 edições e vices de 1997-2025 batem com a RSSSF e as Wikipédias; placares de 2000-2025 batem em
~98% dos 2.200 jogos comparados com fontes independentes (Soccerway, transfermarkt, Wikipédia). Os erros sérios estão na
classificação: rebaixados não marcados em 13 edições (e um marcado errado em 2008), a ordem de 2013 e 2015 diferente das
tabelas publicadas, as fases finais de 1999-2003 ignoradas (D-02) e grupos falsos em 2018-2019. 22 achados: 5 altos,
10 médios, 6 baixos e 1 não-é-erro. Os 4 pontos do recado da coleta estão resolvidos (3 com correção, 1 confirmado).

## Bloco A — edições e títulos
- **Conferido:** campeão das 107 edições contra a lista da RSSSF (`para2champ`) e a Wikipédia en (APF División Intermedia):
  107 iguais. Vice de 1997-2025 contra a en: 28 iguais. Vices antigos: 1915 e 1918 batem com a página histórica da RSSSF.
- **Achados:** PAR2-001 (alta; 1929-1932 e 1937, a página histórica da RSSSF dá outros campeões; decisão D-PAR2-1);
  PAR2-012 (média; a edição 2026 terminou e falta, D-01/D-30); PAR2-016 (baixa; vice de 1917, decisão D-PAR2-2).
- **Ok:** 1913 River Plate (as duas páginas da RSSSF), 1920 Cerro Porteño B, times B como "(reservas)", 2020 cancelado.
- **Fontes:** https://www.rsssf.org/tablesp/parahist.html ; https://en.wikipedia.org/wiki/APF_Divisi%C3%B3n_Intermedia ;
  https://es.wikipedia.org/wiki/Divisi%C3%B3n_Intermedia_2026

## Bloco B — classificação final
- **Conferido:** as 29 edições com classificação contra as 424 linhas de tabelas publicadas do pacote, contra as tabelas da
  RSSSF que a coleta não leu (2012-2014, 2017) e contra a regra D-02; rebaixados de 1999-2025 contra a ficha da Wikipédia es
  e a presença no ano seguinte (par-2 e par-1); acesso par-2 x par-1 (`revisao/PAR2/checar.py`, `quedas.py`).
- **Achados:**
  - PAR2-002 (alta): sem "rebaixado" em 2000, 2001, 2009, 2015, 2017, 2021-2025; incompleto em 2002, 2016 e 2019.
  - PAR2-003 (alta): 2008 Fernando de la Mora marcado rebaixado (o playoff foi anulado; RSSSF). Regex "relegat" (PY-011).
  - PAR2-004 (alta): 2013 (Independiente CG 3º em vez de 6º; River 15º em vez de 13º) e 2015 (Fernando de la Mora 7º em vez de 4º).
  - PAR2-005 (alta): fase final ignorada ou fora da ordem dela (D-02): 1999, 2000 (2 de Mayo 14º, finalista), 2001, 2003.
  - PAR2-006 (média): desempates somados na tabela em 2002, 2003, 2011, 2014, 2016, 2018 (plano 2.2).
  - PAR2-013 (média): 2017 Ovetense com 11 vitórias e -3 inventado (RSSSF: 10V, sem punição).
  - PAR2-019 (baixa): 2024 Guaireña -3 sem motivo.
- **Ok:** acesso: o campeão de 1998-2025 está na par-1 do ano seguinte, e quem subiu da par-2 bate com os novos da par-1
  (2 por ano; 4 em 2021); quem caiu da par-1 aparece na par-2 seguinte (2000-2025); nenhum clube nas duas divisões no
  mesmo ano. Ajustes de 2011 (Caaguazú, Cerro Porteño PF) explicados pelas notas da Wikipédia.
- **Fontes:** https://www.rsssf.org/tablesp/para2013.html ; https://www.rsssf.org/tablesp/para00.html ;
  https://www.rsssf.org/tablesp/para08.html ; https://www.rsssf.org/tablesp/para2017.html ;
  https://www.national-football-teams.com/club/9431/2015_2/Fernando_De_La_Mora_Asuncion.html

## Bloco C — jogos
- **Amostra por década:** 1990s: os 9 jogos (1994 final = RSSSF para94; 1999 = para99). 2000s: 328 jogos (2002 finais e
  playoffs, 2003 playoffs, 2009 e 2010 inteiros) contra a Wikipédia es: 325 placares iguais (2 são o mando invertido da
  promoção de 2002, já explicado; 1 é erro da Wikipédia). 2010s: 1.164 jogos (2010-2019 sem 2017) contra o Soccerway:
  1.134 iguais; datas iguais em ~95%. 2020s: 480 jogos de 2021-2024 contra o Soccerway (479 iguais) e os 240 de 2025 contra
  o transfermarkt (240 iguais; datas iguais ou +1 dia de fuso em 239).
- **Itens do recado da coleta:** 2015 FdlM 0-4 Sport Colombia → 2-0 (PAR2-008); 2011 o protesto é o Cerro Porteño PF x
  Capiatá da rodada 19 (PAR2-009); os quatro jogos do Caaguazú em 2011 estão certos (PAR2-022, não é erro); 2013 River x
  12 de Octubre segue sem fonte (é do 1º turno; pelas tabelas, 2-2), mas a classificação deve vir da tabela publicada
  (PAR2-004).
- **Achados:** PAR2-007 (média; 2018 e 2019 com grupos A/B falsos), PAR2-010 (média; 4 placares que a tabela e o
  Soccerway desmentem), PAR2-011 (média; datas de 2014 rodada 24 e 2012 rodada 28), PAR2-018 (baixa; ordem das fases de
  desempate 2002-2003), PAR2-020 (baixa; 11 divergências de fonte única, manter), PAR2-021 (baixa; tabelas da RSSSF não lidas).
- **Varredura** (`revisao/PAR2/varredura_pacote.py`, adaptada para o pacote, com datas repetidas): nenhum clube contra ele
  mesmo, jogo repetido, clube com 2 jogos no mesmo dia ou data fora do ano; "fase em inglês" (Semifinal) é falso positivo.
- **Fontes:** https://int.soccerway.com/paraguay/division-intermedia-2015/results/ (e os outros anos) ;
  https://www.transfermarkt.com/division-intermedia/gesamtspielplan/wettbewerb/PAR2/saison_id/2024

## Bloco D — gols e artilheiros
- **Conferido:** os 6 anos com artilheiro (2003-2008) contra o "Topscorer" da RSSSF; soma dos gols com autor nunca passa do placar.
- **Achado:** PAR2-014 (média): 2004, 2007 e 2008 errados pela contagem parcial; 2009 sem artilheiro (RSSSF: Osvaldo Duarte, 11).
  2005 e 2006 certos.

## Bloco E — clubes
- **Conferido:** os 77 clubes contra a par-1 e a par-copa (mesmo nome, mesmo cadastro: todos iguais) e contra todos os
  pacotes de outros países (nenhum homônimo). Marte Atlético em Luque confirmado (parahist "Marte Atlético (Luque)").
  10 de Agosto à parte do Sportivo San Lorenzo está certo (o San Lorenzo nasceu em 1930 como Tacuary Sport).
- **Achados:** PAR2-015 (média; Deportivo Meilicke = General Caballero pela D-29 a; o mesmo vale para C.A.L.T. = Atlético
  Corrales na par-1), PAR2-017 (baixa; 12 de Octubre de Santo Domingo sem cidade).
- **Escudos:** não revisados (o pacote não traz escudos; ficam com o agente 1 na carga).

## O que não deu para conferir
- Vices de 1910-1996: só a lista da Wikipédia es tem; sem 3ª fonte (a en não dá vices antes de 1997).
- Datas da década de 2000 (a Wikipédia não tem datas em 2009-2010; o Soccerway não tem 2008-2009).
- O 1º turno de 2010-2024 (a página do Soccerway traz só o 2º turno) e o River x 12 de Octubre de 2013.

## Perguntas ao Guilherme
- **D-PAR2-1:** campeões de 1929-1932 e 1937 pelas listas (recomendado, com nota) ou pela página histórica da RSSSF?
- **D-PAR2-2:** 1917 com vice "Cerro Porteño (reservas)" (finalista, recomendado); 1940, 1954, 1967 e 1977 seguem sem vice, com nota.

Arquivos: achados, fontes, decisões e plano no scratchpad da sessão (achados_PAR2.csv, fontes_PAR2.md, decisoes_PAR2.md,
plano_PAR2.md); scripts em `revisao/PAR2/`; páginas baixadas em `data/cache/revisao/PAR2/`.

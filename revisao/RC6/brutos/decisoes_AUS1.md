# Decisões para o Guilherme: Campeonato Australiano (aus-1), 1ª revisão, 16/12/2026

### AUS1-D1 Aceitar o ozfootball.net para os jogos que faltam (1984 a 1993/94) e para conferir datas, mandos e artilheiros?
- **Hoje:** a aus-1 não tem os jogos da fase regular de 1984 a 1995/96 (menos 30 de 1987) nem a fase final de 1986, 1989/90 e
  1990/91; 436 jogos estão sem data; não há artilheiros de verdade (AUS1-005). A coleta já sugeria o ozfootball no recado.
- **Opções:**
  - A) aceitar o ozfootball (arquivo de John Punshon e Greg Stock, com a fonte de cada temporada, ex. "National Soccer
    League Season Guide 2002/3 by Andrew Howe"): importar os 2.259 jogos da fase regular de 1984 a 1993/94 e os 23 da fase
    final de 1986, 1989/90 e 1990/91, só nas temporadas em que a tabela calculada fecha com a da RSSSF, com a fonte no jogo
    e um aviso na edição; usar as datas dele onde o pacote não tem; usar a lista de artilheiros onde ela confere com a
    Wikipédia ou a RSSSF (D-75);
  - B) não usar (as edições seguem só com a tabela e a fase final).
- **Prova:** https://www.ozfootball.net/ark/NSL/NSL.shtml (índice); exemplo https://www.ozfootball.net/ark/NSL/1984/1984NSLResults.html
  (cada jogo com data, estádio, árbitro, público, escalações e autores). Na amostra desta revisão: as tabelas do ozfootball
  batem com as da RSSSF em 279 de 287 linhas (1977 a 1993/94; nas 8 diferentes o erro é do ozfootball em 5 e da RSSSF ou
  do pacote em 3); dos 1.446 jogos de 1977 a 1983, os placares batem com o ogol em todos menos 5 (e nesses 5 as tabelas
  fecham com o pacote); nos 781 jogos de 1996/97 a 2000/01, nenhum placar diferente da RSSSF. Os campeões da lista dele
  batem 28 de 28.
- **Recomendação:** A. É a única fonte com os jogos de 1984 a 1993/94, já conferida por amostra grande contra duas fontes
  (RSSSF e ogol), e é a que a Wikipédia en cita para as tabelas. O mesmo critério da D-98 (dimos na Malásia: só onde fecha
  com a RSSSF, com aviso).
- **Ids:** AUS1-018, AUS1-004, AUS1-005, AUS1-019.

### AUS1-D2 O Brisbane Lions da NSL (1977-1988) é o Brisbane Roar da A-League?
- **Hoje:** dois clubes: "Brisbane Lions" (12 temporadas da NSL, de 1977 a 1988) e "Brisbane Roar" (A-League desde 2005/06,
  3 títulos). A coleta marcou o caso como "a confirmar" em coleta/aus-1/clubes_aus.py, mas o recado diz "nada espera o
  Guilherme".
- **Opções:**
  - A) juntar: o Roar é o time do Lions que entrou na A-League (o clube conta a fundação em 1957 como Hollandia-Inala; o ogol
    já trata os dois como um só e põe "Brisbane Roar" na NSL de 1977 a 1983);
  - B) separados (como está): o Lions FC de 1957 continua existindo (NPL Queensland), com a sua própria história da NSL; o Roar
    foi a franquia nova da A-League, que o Lions dirigiu por três anos e depois largou ("relinquished ownership").
- **Prova:** https://en.wikipedia.org/wiki/Brisbane_Roar_FC ("founded 1957 as Hollandia-Inala"; "Queensland Lions ... withdrew
  their senior men's team from local competition to enter it as Queensland Roar ... after three financially challenging years,
  Queensland Lions relinquished ownership of the Roar and reformed their men's team in the local senior men's competition");
  https://en.wikipedia.org/wiki/Lions_FC (clube de 1957 em atividade; "for the A-League Men team formerly operated by the
  Queensland Lions SC, see Brisbane Roar"); ogol: os JSON da coleta (data/coleta/aus-1/ogol/) com "Brisbane Roar" de 1977 a
  1983.
- **Recomendação:** B. O clube que jogou a NSL é o Lions FC, que segue vivo com o nome e a história; o Roar é uma franquia
  nova da A-League (D-29 a 2: franquia que cria time novo = outro clube; parecido com a D-90, em que a vaga passou a outro
  dono). Muda pouco no painel (o Lions não tem título da NSL). Se escolher A, o "Brisbane Lions" vira nome de época do Roar.
- **Ids:** AUS1-021.

### AUS1-D3 Três identidades da NSL (partes a, b, c)
- **a) Newcastle Breakers (1991-2000) x Newcastle United / Newcastle Jets (2000 em diante)**
  - Hoje: separados.
  - Opções: A) como está (o Newcastle United de 2000 é clube novo, de Con Constantine, depois que a licença dos Breakers foi
    cassada); B) juntar (a RSSSF escreve "Newcastle Breakers were renamed Newcastle United").
  - Prova: https://www.rsssf.org/tablesa/aus01.html (NB da tabela); https://en.wikipedia.org/wiki/Newcastle_Jets_FC ("formed in
    2000 by Con Constantine from the remnants of the Newcastle Breakers. The Breakers were dissolved when Soccer Australia
    revoked its NSL license"); https://en.wikipedia.org/wiki/Newcastle_Breakers_FC ("dissolved 2000").
  - Recomendação: A (licença cassada e clube novo = outro clube, D-29 a 2).
  - Ids: AUS1-022.
- **b) Football Kingz (NSL 1999/00-2003/04) x New Zealand Knights (A-League 2005/06-2006/07)**
  - Hoje: separados.
  - Opções: A) como está; B) juntar (a Wikipédia en diz que os Knights foram "formed from the Football Kingz").
  - Prova: https://en.wikipedia.org/wiki/New_Zealand_Knights_FC ("founded 2004 (from disestablished Football Kingz FC)");
    https://en.wikipedia.org/wiki/Football_Kingz_FC ("dissolved 2004 (replaced by New Zealand Knights FC)").
  - Recomendação: A (o Kingz foi desfeito e substituído por uma licença nova da A-League; nenhuma fonte conta os dois como um
    só clube com uma história contínua).
  - Ids: AUS1-023.
- **c) Nome do clube de Morwell/Gippsland na NSL (1992/93 a 2000/01)**
  - Hoje: "Falcons 2000" (o nome do clube refundado em 2001, que nunca jogou a NSL), com Morwell Falcons, Gippsland Falcons e
    Eastern Pride de nomes de época.
  - Opções: A) "Eastern Pride" (o último nome do clube que jogou a NSL, como manda a regra da coleta para clube desfeito),
    com os nomes de época; B) como está.
  - Prova: https://en.wikipedia.org/wiki/Falcons_2000_SC ("dissolved = 2001 as Eastern Pride"; "The club was re-established in
    2001 as Falcons 2000 and rejoined the Tier 9 Latrobe Valley Soccer League").
  - Recomendação: A (refundação = outro clube, D-29 a 2; muda só o nome de exibição).
  - Ids: AUS1-024.

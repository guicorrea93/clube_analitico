### AS9-D1 kor-1: rodada de 1984 a 2012 pela Wikipédia ko (calendário) ou como está (ordem dos jogos de cada clube)?

- **Hoje:** antes de 2013 o portal da K League não dá a rodada; o pacote (92a877e96) tira a rodada da ordem dos jogos de cada
  clube quando os dois clubes batem (958 jogos sem rodada) e a classificação por rodada só sai de 2013 em diante. A coleta
  propõe a rodada do calendário das páginas "NNNN년 K리그의 경기 결과" da Wikipédia ko (874 jogos ganham rodada, 647 mudam);
  campeões, placares e datas não mudam.
- **Opções:** A) usar a rodada do calendário da Wikipédia ko de 1984 a 2012 (jogo adiado fica na rodada original); B) deixar
  como está.
- **Prova (amostra da revisão, revisao/RC6/AS9/kor_rodada.py e kor_rodada.txt):** casei as páginas ko com o transfermarkt
  (fonte independente, gesamtspielplan RSK1) por data e placar em 2000, 2003 e 2009: a rodada da ko é a mesma do transfermarkt
  em 570 de 570 jogos casados (2000: 96 de 96; 2003: 264 de 264; 2009: 210 de 210). A rodada de hoje do pacote difere do
  transfermarkt em 102 de 367 jogos casados (2000: 10 de 80; 2003: 15 de 181; 2009: 77 de 106). Em 2012 a rodada de hoje já bate
  com o transfermarkt (221 de 223). Nos anos que li (1985, 1987 a 1994, 1997 a 2003, 2008 a 2011) a ko dá rodada a 621 jogos sem
  rodada hoje e muda 384 (a contagem da coleta, 874 e 647, inclui os anos de formato que meu leitor não pegou: 1984, 1986, 1995,
  1996, 2004 a 2007, 2012).
  https://ko.wikipedia.org/wiki/2009년_K리그의_경기_결과 ;
  https://www.transfermarkt.com/k-league-1/gesamtspielplan/wettbewerb/RSK1/saison_id/2008 ;
  https://www.transfermarkt.com/k-league-1/gesamtspielplan/wettbewerb/RSK1/saison_id/2002 ;
  https://www.transfermarkt.com/k-league-1/gesamtspielplan/wettbewerb/RSK1/saison_id/1999
- **Recomendação:** A. A rodada da ko é a do calendário (a mesma do transfermarkt em todos os jogos da amostra) e é a regra
  de 2013 em diante (site oficial); a rodada por ordem erra em 1 de cada 4 jogos da amostra e deixa 958 sem rodada. Na nota da
  edição: "rodada do calendário (Wikipédia ko); jogo adiado fica na rodada original". Onde a ko não tem a rodada, fica como hoje.
- **Ids:** pergunta do recado "Pendências de fonte, lote 1 — 25/12/2026" (docs/coleta/pedidos-asia.md); item de rodada da
  kor-1 em documentar.PENDENCIAS.

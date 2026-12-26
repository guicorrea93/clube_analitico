# Campeonato Equato-Guineense (1ª divisão) — coleta de dados

Gerado por `python coleta/eqg-1/importar.py`. Pacote em `data/coleta/eqg-1/pacote/`.

**Edições:** 44, de 1979 a 2026, como a lista de campeões da RSSSF (`eqguineachamp.html`): 43 com campeão e a 2019/20 sem (abandonada pela Covid-19). Temporadas: ano civil de 1979 a 2015, duas metades de 2015/16 a 2021/22, "2023" em ano civil, 2023/24 e 2024/25 em duas metades e "2026" em ano civil (no papel a 2025/26). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** de 2000 em diante entram a 1ª fase em dois grupos regionais (Continental e Insular) e a Liguilla Nacional (em 2015/16, também o Top 4 e a semifinal e a final); a era colonial (1948/49 a 1978) fica de fora; 1993, 1994 e 1995 (campeão desconhecido em todas as fontes) ficam de fora; 2019/20 entra sem campeão, com as tabelas e os jogos da interrupção; 1990 entra com a tabela da Região Insular como classificação incompleta e 1987 só com o campeão; o campeão de 1997 é o Deportivo Mongomo; os rótulos são os da RSSSF.

**Fora do pacote:** a era colonial, 1993 a 1995, 2020/21 (não disputada), a 2026/27 (em curso), a Copa do Presidente, a Supercopa, os troféus, a 2ª e a 3ª divisões e os play-offs de acesso entre a 1ª e a 2ª divisão (2015 e 2015/16).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1979 a 2012 quase só o campeão, às vezes o vice, uma tabela parcial ou alguns jogos; de 2013 em diante os grupos regionais e a liguilla, com os jogos completos ou quase em 2015 a 2016/17, 2019/20, 2021/22 e de 2023 a 2024/25); ogol (Liga Guiné Equatorial: só os jogos das liguillas de 2018/19, 2021/22 e 2023, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; não há artigos de temporada).

**Clubes:** o nome mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/eqg-1/clubes_eqg.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos): a da liguilla dá as primeiras posições e as dos grupos regionais o resto. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp". Nas edições incompletas, a coluna do vice fica vazia quando a página não dá o vice nem a tabela final da fase decisiva.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real Rebola | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Mongomo | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Malabo | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Malabo | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragón FC de Bata | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1990 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só a classificação incompleta) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Akonanguí FC | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Café Bank Sportif | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Mongomo | sem jogos (só o campeão) |
| 1998 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão e o vice) |
| 1999 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Akonanguí FC | sem jogos (só o campeão e o vice) |
| 2000 | 8 | 8 (8) | 21 | 0 | 0 / 0 | Sony de Elá Nguema | jogos incompletos (só os resultados que a página traz) |
| 2001 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Akonanguí FC | sem jogos (só a classificação incompleta) |
| 2002 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só a classificação incompleta) |
| 2003 | 12 | 6 (6) | 10 | 0 | 0 / 0 | Atlético Malabo | jogos incompletos (só os resultados que a página traz) |
| 2004 | 3 | 3 (3) | 6 | 0 | 0 / 0 | Renacimiento FC | jogos incompletos (só os resultados que a página traz) |
| 2005 | 6 | 6 (6) | 7 | 1 | 0 / 0 | Renacimiento FC | jogos incompletos (só os resultados que a página traz) |
| 2006 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renacimiento FC | sem jogos (só o campeão) |
| 2007 | 7 | 5 (5) | 14 | 0 | 0 / 0 | Renacimiento FC | jogos incompletos (só os resultados que a página traz) |
| 2008 | 3 | 1 (1) | 3 | 0 | 0 / 0 | Akonanguí FC | jogos incompletos (só os resultados que a página traz) |
| 2009 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sony de Elá Nguema | sem jogos (só o campeão) |
| 2010 | 10 | 14 (14) | 35 | 0 | 0 / 0 | Deportivo Mongomo | jogos incompletos (só os resultados que a página traz) |
| 2011 | 10 | 5 (5) | 14 | 0 | 0 / 0 | Sony de Elá Nguema | jogos incompletos (só os resultados que a página traz) |
| 2012 | 16 | 36 (36) | 95 | 0 | 0 / 0 | Sony de Elá Nguema | jogos incompletos (só os resultados que a página traz) |
| 2013 | 20 | 44 (44) | 95 | 0 | 0 / 0 | Akonanguí FC | jogos incompletos (só os resultados que a página traz) |
| 2014 | 24 | 87 (87) | 201 | 0 | 0 / 0 | Sony de Elá Nguema | jogos incompletos (só os resultados que a página traz) |
| 2015 | 12 | 74 (74) | 148 | 0 | 3 / 0 | Racing de Micomeseng | 2 grupos + fase final |
| 2015/16 | 12 | 81 (81) | 211 | 0 | 4 / 0 | Sony de Elá Nguema | 2 grupos + mata-mata |
| 2016/17 | 22 | 131 (131) | 340 | 2 | 1 / 1 | Leones Vegetarianos | 2 grupos + fase final |
| 2017/18 | 23 | 0 (0) | 0 | 0 | 0 / 0 | Leones Vegetarianos | sem jogos (só a tabela final) |
| 2018/19 | 24 | 15 (15) | 37 | 0 | 0 / 0 | Cano Sport Academy | jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões) |
| 2019/20 | 24 | 132 (132) | 356 | 0 | 2 / 0 | — | temporada não terminada |
| 2021/22 | 24 | 280 (280) | 740 | 0 | 3 / 0 | Deportivo Mongomo | 2 grupos + fase final |
| 2023 | 16 | 111 (111) | 225 | 0 | 0 / 0 | Dragón FC de Bata | jogos incompletos (a 1ª fase da Região Continental tem só parte dos jogos; a Liguilla Nacional está completa, com dois jogos do ogol) |
| 2023/24 | 20 | 195 (195) | 492 | 0 | 3 / 0 | Deportivo Mongomo | 2 grupos + fase final |
| 2024/25 | 24 | 280 (280) | 713 | 0 | 3 / 0 | Fundación Bata | 2 grupos + fase final |
| 2026 | 24 | 15 (15) | 44 | 0 | 0 / 0 | 15 de Agosto (Akonibe) | jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões) |

## Conferência e correções, edição a edição

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- sem ocorrências

### 1985

- sem ocorrências

### 1986

- sem ocorrências

### 1987

- a página só traz o campeão (Elá Nguema, pela lista) e o topo de uma tabela que "provavelmente é só a da liga continental": 1. Unión Vesper, 2. Juvenil Reyes, 3. Dragons Mongomo

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- a classificação é a tabela final da Região Insular, só com os jogos e os pontos ("5 more points than warranted by 2-1-0 points system"); a página não tem dado da Região Continental

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- a página dá o Deportivo Mongomo campeão, com a nota "other sources have Elá Nguema with Atlético Malabo as runners-up"; o ogol e as quatro Wikipédias também dão o Deportivo Mongomo

### 1998

- sem ocorrências

### 1999

- sem ocorrências

### 2000

- jogos incompletos (só os resultados que a página traz)
- a página só traz as duas primeiras rodadas da Liguilla Nacional (8 jogos), os classificados de cada região e o campeão; o vice é dado como "Mangomeyen (Dvo Mongomo?)", sem certeza, e fica de fora
- tabela eqguinea00:51 fora da conferência: tabela da liguilla depois da 2ª rodada: não é a final

### 2001

- a liguilla teve só 4 clubes ("Sony (Elá Nguema) however insisted only 4 teams should be admitted"); o Café Bank Sportif desistiu depois de um jogo com o Akonanguí; a classificação é a ordem final da página, sem números

### 2002

- a classificação é a tabela final da liguilla, sem os gols; as campanhas do Deportivo Mongomo e do Racing de Micomeseng são "inferred from assumed format" (não confirmadas)

### 2003

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos da 1ª fase, a ordem final de cada região (Insular: Atlético Malabo, Sony de Elá Nguema, Renacimiento, Rayo Lasser, Deportivo UNGE; Continental: Deportivo Mongomo, Unión Vesper, Estrella de Añisok, Racing de Micomeseng, Real Boncoro de Kogo) e o campeão do play-off nacional, sem os jogos dele
- corrigido — Real Boncoro de Kogo x Akonanguí FC (None): a página não sabe quem foi o adversário do Real Boncoro de Kogo ("Akonanguí FC (or Nato de Akurema?)"): fica de fora
- não jogado — Racing de Micomeseng Deportivo Mongomo (s/d)

### 2004

- jogos incompletos (só os resultados que a página traz)
- a classificação é o topo da tabela final do play-off nacional (Renacimiento 15 pontos em 9 jogos, Sony de Elá Nguema 11, Akonanguí 10); o Deportivo Mongomo abandonou depois das rodadas de Bata

### 2005

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos da 1ª fase e o jogo da rodada final (Renacimiento 1-0 Akonanguí), sem dizer se ela era um jogo só ou a última rodada de um grupo
- W.O./pontos para o mandante — Dragón FC de Bata Akonanguí FC (s/d): bt
- W.O./pontos para o mandante — Dragón FC de Bata Deportivo Mongomo (s/d): bt

### 2006

- sem ocorrências

### 2007

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos, o topo das tabelas das regiões em junho (Continental: Akonanguí e Real Sanidad classificados; Insular: Renacimiento e Atlético Malabo) e um jogo da fase final

### 2008

- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo e o topo de uma tabela de novembro (Renacimiento, Akonanguí e Sony de Elá Nguema), com a nota "Akonanguí apparently won championship"

### 2009

- sem ocorrências

### 2010

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela do play-off nacional depois de 2 das 3 rodadas (a 3ª não tem resultado na página), com o Deportivo Mongomo campeão; da 1ª fase, só alguns jogos da Região Insular

### 2011

- jogos incompletos (só os resultados que a página traz)
- a página só traz uma rodada e o campeão: "Top Final table: 1.Sony de Ela Nguema 22 11 9 2 42 Champions"

### 2012

- jogos incompletos (só os resultados que a página traz)
- liga única de 16 clubes; a página só traz parte dos jogos e o topo de algumas tabelas (no fim: Sony de Elá Nguema 72 pontos, campeão; The Panther 3º com 51; Dragón 15º com 14); The Panther e Dragón foram excluídos e rebaixados em 02/10
- tabela eqguinea2012:76 fora da conferência: tabela depois da 3ª rodada (de 30): não é a final
- W.O./pontos para o mandante — Real Sanidad (Evinayong) Deportivo Mongomo (s/d): bt
- W.O./pontos para o mandante — Deportivo Mongomo Sony de Elá Nguema (s/d): bt
- W.O./pontos para o visitante — Real Castel (Mongomo) San Pablo de Nsork (2012-09-27): lt

### 2013

- jogos incompletos (só os resultados que a página traz)
- a liguilla tem 14 dos 16 jogos (os dois da última rodada que faltam não têm resultado na página); da 1ª fase, só as duas primeiras rodadas das duas regiões e os jogos do Leones Vegetarianos na Insular
- tabela eqguinea2013:93 fora da conferência: tabela da Região Continental depois da 2ª rodada (de 9): não é a final
- tabela eqguinea2013:108 fora da conferência: tabela da Região Insular depois da 2ª rodada (de 9): não é a final
- decidido fora de campo — Dragón FC de Bata Deportivo Mongomo (2013-05-04): awarded 0-3 against both teams; Dragón FC and Dep. Mongomo dns
- decidido fora de campo — Akonanguí FC Real Castel (Mongomo) (2013-05-04): awarded 3-0; Real Castel dns
- decidido fora de campo — Sony de Elá Nguema Real Equis Balompié (Malabo) (2013-05-04): awarded 0-3 against both teams; Sony Ela Nguema and Real Equis dns
- decidido fora de campo — Santa Rosa (Guiné Equatorial) Atlético Semu (2013-05-04): awarded 3-0; Atlético Semu dns
- decidido fora de campo — San Pablo de Nsork The Panther (Luba) (2013-05-05): awarded 0-3; San Pablo Nsork dns
- decidido fora de campo — Deportivo Unidad (Malabo) Atlético Malabo (2013-05-05): awarded 0-3 against both teams; Dep. Unidad and Atlético Malabo dns

### 2014

- A página dá o artilheiro ("Topscorer: 14 Marc Kawale (Sony de Ela Nguema)"), mas não há segunda fonte: fica fora do pacote (só artilheiros com duas fontes).
- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos da 1ª fase e as três primeiras rodadas da liguilla e um jogo da 4ª (a tabela da liguilla, sem os gols da 2ª rodada e com o Sony de Elá Nguema campeão, para antes do fim)
- W.O./pontos para o visitante — The Panther (Luba) Sony de Elá Nguema (2014-05-07): lt
- W.O./pontos para o visitante — Akonanguí FC Sony de Elá Nguema (2014-07-01): lt
- W.O./pontos para o mandante — Dragón FC de Bata Atlético Semu (2014-07-01): bt

### 2015

- decidido fora de campo — Deportivo Mongomo 0-0 Racing de Micomeseng (2015-03-18): awarded 0-3; originally 0-0; Dvo Mongomo fielded ineligible player

### 2015/16

- W.O./pontos para o mandante — 15 de Agosto (Akonibe) Águilas Verdes de Guadalupe (s/d): bt
- W.O./pontos para o visitante — Real Sanidad (Evinayong) Fundación Bata (2016-03-12): lt
- W.O./pontos para o mandante — 15 de Agosto (Akonibe) Akonanguí FC (2016-03-13): bt
- decidido fora de campo — Racing de Micomeseng Fundación Bata (2016-04-30): awarded 3-0, FC Bata dns
- não jogado — Akonanguí FC Fundación Bata (2016-05-28): presumably awarded 3-0
- não jogado — 15 de Agosto (Akonibe) Fundación Bata (2016-06-11): presumably awarded 3-0

### 2016/17

- Divergência que fica (sem terceira fonte): Racing de Micomeseng x Real Bumudi, da 3ª rodada ("[later]", sem data), está 0-1 na página; a tabela da Região Continental fecha com o placar invertido (1-0 para o Racing).
- A liguilla só tem 11 dos 18 jogos e a página não dá a classificação final (só o campeão, Leones Vegetarianos, com 44 pontos somados aos da 1ª fase): a ordem do 2º ao 6º sai das tabelas da 1ª fase e o vice fica vazio.
- tabela publicada x jogos — eqguinea2017:62: Racing de Micomeseng tabela [14, 11, 2, 1, 31, 8] jogos [14, 10, 2, 2, 30, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — eqguinea2017:62: Real Bumudi (Guiné Equatorial) tabela [13, 2, 2, 9, 14, 26] jogos [13, 3, 2, 8, 15, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Racing de Micomeseng 0-1 Real Bumudi (Guiné Equatorial) (None, eqguinea2017:200); com 1-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- jogos do Akonanguí FC anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- jogos do Deportivo Mongomo anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- jogos do Dragón FC de Bata anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- jogos do Deportivo Ebenezer anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- jogos do The Panther (Luba) anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- jogos do San Pablo de Nsork anulados: desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- tabela eqguinea2017:436 fora da conferência: tabela da liguilla depois da 1ª rodada, com os pontos da 1ª fase somados ("point totals first stage carried over"): não é a final
- tabela eqguinea2017:472 fora da conferência: tabela da liguilla "based on known results" (11 dos 18 jogos), com os pontos da 1ª fase somados: não é a final
- tabela eqguinea2017:483 fora da conferência: "Top Final Table" da liguilla, só com o campeão e com os pontos da 1ª fase somados (44): não fecha com os jogos da liguilla
- anulado — Akonanguí FC Fundación Bata (2017-01-22): awarded to Bata, Akonanguí FC dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Unión Vesper Deportivo Mongomo (2017-01-22): awarded to Vesper, Dvo Mongomo dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — 15 de Agosto (Akonibe) Dragón FC de Bata (2017-01-22): awarded to Quince, Dragón FC dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — San Pablo de Nsork Leones Vegetarianos (2017-01-22): awarded to Leones, San Pablo dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — The Panther (Luba) Deportivo Ebenezer (2017-01-22): awarded against both, neither team showed; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Dragón FC de Bata Akonanguí FC (2017-01-28): awarded against both, neither team showed; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Racing de Micomeseng Deportivo Mongomo (2017-01-29): awarded to Racing, Dvo Mongomo dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Sony de Elá Nguema The Panther (Luba) (2017-01-28): awarded to Sony, The Panther dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Deportivo Ebenezer Atlético Semu (2017-01-28): awarded to Semu, Dvo Ebenezer dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- anulado — Real Equis Balompié (Malabo) San Pablo de Nsork (2017-01-28): awarded to Equis, San Pablo dns; desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas
- W.O./pontos para o mandante — Nsok-Nsomo FC Real Bumudi (Guiné Equatorial) (s/d): bt
- decidido fora de campo — Unión Vesper Nsok-Nsomo FC (2017-04-22): awarded 3-0, Nsok-Nsomo dns

### 2017/18

- a página só traz as tabelas "reportadas" das duas regiões em 05/08 (não as finais) e os dois primeiros da liguilla (Leones Vegetarianos e Deportivo Unidad)

### 2018/19

- jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões)
- temporada 2018/19 no papel, mas jogada toda em 2019 ("only started in Jan 2019")
- ogol: 15 jogos casados (edição 154153 do ogol, 15 jogos)

### 2019/20

- temporada abandonada pela Covid-19 (suspensa em 16/03/2020 e abandonada em 08/06/2020) depois de 11 rodadas da 1ª fase; a Liguilla Nacional não foi jogada e não houve campeão

### 2021/22

- ogol: 15 jogos casados (edição 166132 do ogol, 15 jogos)
- decidido fora de campo — Futuro Kings Hacia Club Mbedumu (2021-11-25): awarded 3-0; Mbedumu dns
- decidido fora de campo — Atlético Semu Ceiba FC (Guiné Equatorial) (2021-10-31): awarded 3-0; Ceiba FC dns
- decidido fora de campo — Real Rebola UD Santa María (Guiné Equatorial) (2021-11-21): awarded 0-3; originally 3-0, Rebola fielded ineligible player
- anulado — UD Santa María (Guiné Equatorial) 0-3 Atlético Semu (2022-01-15): annulled, to be replayed
- decidido fora de campo — UD Santa María (Guiné Equatorial) Atlético Semu (s/d): awarded 0-3
- decidido fora de campo — 15 de Agosto (Akonibe) Hacia Club Mbedumu (2022-02-06): awarded 3-0; originally 1-3, Hacia fielded ineligible player
- decidido fora de campo — Inter Litoral (Guiné Equatorial) Deportivo Mongomo (2022-02-12): awarded 0-3; originally 3-1, Inter Litoral fielded ineligible player; data entre 12/02/2022 e 13/02/2022 (a página dá só o intervalo)
- decidido fora de campo — Cano Sport Academy Sony de Elá Nguema (2022-02-12): awarded 0-3; originally 4-1, Cano fielded ineligible player; data entre 12/02/2022 e 13/02/2022 (a página dá só o intervalo)
- decidido fora de campo — Deportivo Mongomo Hacia Club Mbedumu (2022-03-05): awarded 3-0; Hacia Club Mbedumu dns
- decidido fora de campo — Hacia Club Mbedumu AD Mongomo (2022-03-20): awarded 0-3

### 2023

- A ordem da liguilla sai dos 15 jogos (13 da RSSSF e 2 do ogol): Dragón 11 pontos, Deportivo Unidad 8, Cano Sport Academy 7, Leones Vegetarianos 6, Deportivo Mongomo 4 e Fundación Bata 2 (ORDEM_FINAL).
- jogos incompletos (a 1ª fase da Região Continental tem só parte dos jogos; a Liguilla Nacional está completa, com dois jogos do ogol)
- ogol: 13 jogos casados (edição 184188 do ogol, 15 jogos)
- jogo acrescentado à mão — Deportivo Mongomo 0-0 Fundación Bata: jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)
- jogo acrescentado à mão — Deportivo Unidad (Malabo) 0-0 Leones Vegetarianos: jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)
- tabela eqguinea2023:246 fora da conferência: tabela da Região Continental depois da 7ª rodada (de 14): não é a final
- tabela eqguinea2023:333 fora da conferência: tabela da liguilla depois da 4ª rodada (de 5): não é a final
- W.O./pontos para o mandante — Deportivo Unidad (Malabo) The Panther (Luba) (s/d): bt
- W.O./pontos para o mandante — Leones Vegetarianos Real Teka (Lampert) (s/d): bt
- W.O./pontos para o mandante — Real Teka (Lampert) Deportivo Ebenezer (s/d): bt
- W.O./pontos para o mandante — Deportivo Ebenezer The Panther (Luba) (s/d): bt
- W.O./pontos para o visitante — The Panther (Luba) Cano Sport Academy (s/d): lt
- W.O./pontos para o visitante — Deportivo Unidad (Malabo) Atlético Semu (2023-05-15): lt; data incerta
- não jogado — Futuro Kings Dragón FC de Bata (2023-02-18)
- não jogado — Estrella de Futuro (Guiné Equatorial) Fundación Bata (2023-02-19)
- não jogado — Akonanguí FC Estrella de Futuro (Guiné Equatorial) (2023-02-25)
- não jogado — Dragón FC de Bata Estrella de Futuro (Guiné Equatorial) (2023-03-05)
- não jogado — Akonanguí FC Futuro Kings (2023-03-12)
- não jogado — Estrella de Futuro (Guiné Equatorial) Inter Litoral (Guiné Equatorial) (2023-03-12)
- não jogado — Akonanguí FC Inter Litoral (Guiné Equatorial) (s/d)
- W.O./pontos para o visitante — Dragón FC de Bata Deportivo Mongomo (s/d): lt
- W.O./pontos para o visitante — Futuro Kings Akonanguí FC (s/d): lt

### 2023/24

- sem ocorrências

### 2024/25

- o Atlético Semu (Insular) e o Estrella de Futuro (Continental) desistiram ("apparently withdrew") e não têm jogo nem linha na tabela; o Inter Litoral perdeu 3 pontos e foi expulso depois da temporada ("Expelled")
- abandonado/suspenso, sem valer — Real Teka (Lampert) Sport Pison (2025-01-12)
- decidido fora de campo — Deportivo Ebenezer Leones Vegetarianos (2025-01-18): awarded 3-0, originally 0-1
- decidido fora de campo — The Panther (Luba) UD Santa María (Guiné Equatorial) (2025-03-08): awarded 0-3; originally 0-0
- decidido fora de campo — Deportivo Unidad (Malabo) Malabo United (2025-03-15): awarded 0-3; originally 1-0, Unidad fielded two ineligble players
- decidido fora de campo — Sport Pison Real Teka (Lampert) (2025-04-06): awarded 0-3, originally 4-2
- decidido fora de campo — Fundación Bata Inter Litoral (Guiné Equatorial) (2025-01-12): awarded 3-0, Inter forfeited

### 2026

- jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões)
- no papel a 2025/26, mas começou só em 21/02/2026 ("Nominally the 2025/26 season"); a Wikipédia em espanhol dá o The Panther campeão no quadro do topo, sem fonte (ele foi o vice da copa de 2026)


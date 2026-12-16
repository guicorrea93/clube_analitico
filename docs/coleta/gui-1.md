# Campeonato Guineense (1ª divisão) — coleta de dados

Gerado por `python coleta/gui-1/importar.py`. Pacote em `data/coleta/gui-1/pacote/`.

**Edições:** 55, de 1965 a 2025/26, como a lista de campeões da RSSSF (`guineachamp.html`, "since independence"): 54 campeões e 1997 (cancelado, sem campeão). Temporadas como as páginas (o "1988" da lista é a 1987/88, o "2005" a 2004/05 e o "2013" a 2012/13). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisões do Guilherme (16/12):** onde a Wikipédia en diverge (1965, 1969, 1970, 1973 a 1977, 1982), vale a RSSSF, com nota (como a D-44); 2004 entra sem jogos, com o Fello Star (vencedor da copa, campeão pela federação).

**Fora do pacote:** o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973 a 1977 e 1999), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; página de 1968/69, 1987/88, 1992 e de cada temporada de 1998 em diante: até 2008 poucos jogos e tabelas incompletas, a temporada inteira de 2008/09 em diante); Wikipédia em inglês (lista de campeões, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/gui-1/clubes_gui.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1967/68 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1968/69 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Hafia FC | mata-mata |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Conakry 2e arrondissement | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1992 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só a tabela final) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horoya AC | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1998 | 1 | 3 (3) | 11 | 0 | 0 / 0 | AS Kaloum Star | jogos incompletos (só os resultados que a página traz) |
| 1999/00 | 1 | 25 (25) | 66 | 0 | 0 / 0 | Horoya AC | jogos incompletos (só os resultados que a página traz) |
| 2001 | 1 | 20 (20) | 44 | 0 | 0 / 0 | Horoya AC | jogos incompletos (só os resultados que a página traz) |
| 2002 | 1 | 28 (28) | 65 | 5 | 0 / 0 | Satellite FC de Conakry | jogos incompletos (só os resultados que a página traz) |
| 2003 | 1 | 30 (30) | 54 | 0 | 0 / 0 | ASFAG | jogos incompletos (só os resultados que a página traz) |
| 2004 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fello Star | sem jogos (só o campeão) |
| 2004/05 | 6 | 50 (50) | 105 | 0 | 0 / 0 | Satellite FC de Conakry | jogos incompletos (só os resultados que a página traz) |
| 2006 | 20 | 177 (177) | 321 | 2 | 3 / 0 | Fello Star | 2 grupos + fase final |
| 2007 | 4 | 37 (37) | 76 | 0 | 0 / 0 | AS Kaloum Star | jogos incompletos (só os resultados que a página traz) |
| 2008 | 3 | 46 (46) | 56 | 0 | 0 / 0 | Fello Star | jogos incompletos (só os resultados que a página traz) |
| 2008/09 | 14 | 137 (137) | 196 | 3 | 0 / 1 | Fello Star | pontos corridos |
| 2009/10 | 14 | 182 (182) | 240 | 13 | 0 / 1 | Fello Star | pontos corridos |
| 2010/11 | 12 | 134 (134) | 266 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2011/12 | 12 | 132 (132) | 227 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2012/13 | 12 | 132 (132) | 231 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2013/14 | 12 | 132 (132) | 233 | 0 | 1 / 0 | AS Kaloum Star | pontos corridos |
| 2014/15 | 12 | 133 (133) | 270 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2015/16 | 12 | 132 (132) | 270 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2016/17 | 14 | 185 (185) | 374 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2017/18 | 14 | 182 (182) | 394 | 0 | 0 / 1 | Horoya AC | pontos corridos |
| 2018/19 | 14 | 182 (182) | 410 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2019/20 | 14 | 94 (94) | 183 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2020/21 | 14 | 183 (183) | 426 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2021/22 | 14 | 182 (182) | 411 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2022/23 | 14 | 184 (184) | 409 | 0 | 1 / 0 | Hafia FC | pontos corridos |
| 2023/24 | 14 | 183 (183) | 418 | 0 | 1 / 0 | Milo FC de Kankan | pontos corridos |
| 2024/25 | 14 | 182 (182) | 395 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2025/26 | 14 | 183 (183) | 389 | 0 | 1 / 0 | Horoya AC | pontos corridos |

## Conferência e correções, edição a edição

### 1965

- a RSSSF só traz a final (Conakry II 2-1 Kindia); a Wikipédia en dá o AS Kaloum Star campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- campeão diferente na Wikipédia: AS Kaloum Star (RSSSF: Hafia FC)

### 1966

- a RSSSF só traz o campeão

### 1967/68

- a RSSSF só traz o campeão

### 1968/69

- a RSSSF só traz a final; a Wikipédia en dá ainda um título de 1969 ao AS Kaloum Star e os de 1973 a 1977 ao Hafia FC, anos em que a RSSSF não tem campeonato (vale a RSSSF; decisão do Guilherme, 16/12/2026, como a D-44)

### 1970

- a RSSSF só traz o campeão; a Wikipédia en dá o AS Kaloum Star campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- campeão diferente na Wikipédia: AS Kaloum Star (RSSSF: Conakry 2e arrondissement)

### 1971

- a RSSSF só traz o campeão

### 1972

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz o campeão

### 1980

- a RSSSF só traz o campeão (final: AS Kaloum Star 1-0 Gbessia FC)

### 1981

- a RSSSF só traz o campeão

### 1982

- a RSSSF só traz o campeão (final: AS Kaloum Star 2-1 Kakimbo FC); a Wikipédia en dá o Hafia FC campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- campeão diferente na Wikipédia: Hafia FC (RSSSF: AS Kaloum Star)

### 1983

- a RSSSF só traz o campeão (final: Hafia FC 1-1, 3-3 e 1-0 Horoya AC)

### 1984

- a RSSSF só traz o campeão

### 1985

- a RSSSF só traz o campeão

### 1986

- a RSSSF só traz o campeão

### 1987

- a RSSSF só traz o campeão

### 1987/88

- a RSSSF só traz o campeão e uma tabela do fim de 1987, no meio da temporada (o AS Kaloum Star na frente, com 13 jogos)

### 1989

- a RSSSF só traz o campeão

### 1990

- a RSSSF só traz o campeão

### 1991

- a RSSSF só traz o campeão

### 1992

- a RSSSF só traz a tabela final (Makona e Dinguiraye desistiram; os jogos deles valeram derrota)

### 1993

- a RSSSF só traz o campeão

### 1994

- a RSSSF só traz o campeão

### 1995

- a RSSSF só traz o campeão

### 1996

- a RSSSF só traz o campeão

### 1997

- campeonato cancelado, sem campeão
- a RSSSF só traz o campeão

### 1998

- só 3 jogos e as tabelas dos grupos com os pontos (sem a ordem final): a classificação é só o campeão da lista (AS Kaloum Star)
- jogos incompletos (só os resultados que a página traz)

### 1999/00

- jogos dos dois grupos incompletos e tabelas sem números (só a ordem): a classificação é só o campeão da lista (Horoya AC)
- jogos incompletos (só os resultados que a página traz)
- decidido fora de campo — CO Kakandé Sankaran FC (1999-11-28): awarded 3-0

### 2001

- só os jogos do Satellite FC e a final (Horoya AC 3-1 Satellite FC): a classificação é só o campeão da lista
- jogos incompletos (só os resultados que a página traz)

### 2002

- só os jogos do Satellite FC, as duas primeiras rodadas e a final (abandonada; no jogo de novo, Satellite FC 3-2 AS Kaloum Star): a classificação é só o campeão da lista
- jogos incompletos (só os resultados que a página traz)
- abandonado/suspenso, sem valer — Satellite FC de Conakry AS Kaloum Star (2002-11-10): abandonedd due to incidents

### 2003

- só os jogos do Satellite FC e as tabelas da rodada 7 (só os pontos): a classificação é só o campeão da lista; a página: "ASFAG entered African Champions league 2004 so presumably won championship"
- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — AS Kaloum Star Gangan FC (2003-03-15): bt

### 2004

- não houve campeonato: o Fello Star ganhou a copa de 2004 e foi à Champions League da CAF de 2005, e a federação o considera campeão (a RSSSF o conta; a Wikipédia en dá "not held"; decisão do Guilherme, 16/12/2026)

### 2004/05

- a classificação é a tabela final da fase final (6 clubes, só os pontos; a 2ª volta foi boicotada pelos clubes); os rebaixados da 1ª fase (ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée) não estão nela
- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o visitante — Satellite FC de Conakry Milo FC de Kankan (2005-01-20): lt
- não jogado — AS Kaloum Star Satellite FC de Conakry (2005-10-02)
- não jogado — Horoya AC Hafia FC (2005-10-02)
- não jogado — Fello Star ASFAG (2005-10-02)
- W.O./pontos para o mandante — AS Kaloum Star ASFAG (2005-11-18): bt

### 2006

- W.O./pontos para o mandante — Ashanti GB ASM Sangarédi (2006-04-23): bt
- W.O./pontos para o visitante — Horoya AC AS Kaloum Star (2006-04-23): lt
- W.O./pontos para o visitante — Friguiagbé FC Hafia FC (2006-05-07): lt
- W.O./pontos para o visitante — Simandou FC UC Kankan (2006-05-07): lt
- W.O./pontos para o visitante — CI Kamsar Soumba FC (2006-05-07): lt
- decidido fora de campo — Milo FC de Kankan Fello Star (2006-05-07): awarded 0-2; Milo forfait
- W.O./pontos para o mandante — CO Kakandé ASM Sangarédi (2006-05-07): bt
- W.O./pontos para o visitante — Ashanti GB AS Kaloum Star (2006-05-07): lt
- W.O./pontos para o visitante — Baraka SSG Gangan FC (2006-05-07): lt
- W.O./pontos para o visitante — Etoile de Guinée Horoya AC (2006-05-07): lt
- W.O./pontos para o mandante — Sifo FC Soumba FC (2006-05-11): bt
- W.O./pontos para o mandante — AS Kaloum Star Gangan FC (2006-07-03): bt
- não jogado — Gangan FC ASM Sangarédi (2006-07-29): no ball to play!!!
- decidido fora de campo — AS Kaloum Star Atlético Coléah (2006-11-08): awarded 3-0; 0-0, abd at 85'

### 2007

- a página só traz o 1º e o 2º da tabela final (AS Kaloum Star 62, Fello Star 57) e os rebaixados (Soumba FC e Sifo FC)
- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Fello Star Atlético Coléah (2007-02-04): bt

### 2008

- a página só traz os três primeiros da tabela final (Fello Star 49, Horoya AC 45, CI Kamsar 45); rebaixados pela página: CO Kakandé e AS Kaloum Star (excluído na 1ª rodada; os jogos dele foram anulados), fora da classificação
- jogos incompletos (só os resultados que a página traz)
- jogos do AS Kaloum Star anulados: excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — CO Kakandé AS Kaloum Star (2008-03-01): awarded 3-0; Kaloum dns; annulled; Kaloum excluded; excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star Horoya AC (2008-03-05): Kaloum dns; Kaloum excluded; excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 1-1 ASFAG (s/d): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 0-0 Fello Star (2008-04-20): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 2-2 Fello Star (2008-04-22): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 2-1 Hafia FC (2008-05-11): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- W.O./pontos para o mandante — Fello Star CO Kakandé (2008-07-06): bt

### 2008/09

- a classificação é a "Reported Final Table" (só os pontos e o saldo); a tabela com os números é a "based on known results", que a conferência usa: o Espoir de Labé fica com 1 gol sofrido a menos ("also reported" nos placares do clube; sem terceira fonte)
- tabela publicada x jogos — guinea09:406: Espoir de Labé tabela [26, 8, 6, 12, 18, 24] jogos [26, 8, 6, 12, 18, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)

### 2009/10

- AS Baté Nafadji: 1 gol sofrido a mais nos jogos que na tabela (a página avisa: "missing goals of a number of matches"); sem terceira fonte
- tabela publicada x jogos — guinea2010:26: AS Baté Nafadji tabela [26, 9, 7, 10, 17, 17] jogos [26, 9, 7, 10, 17, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- W.O./pontos para o mandante — Hafia FC Satellite FC de Conakry (s/d): bt
- W.O./pontos para o mandante — Ashanti GB AS Baté Nafadji (s/d): bt
- W.O./pontos para o mandante — ASM Sangarédi Etoile de Guinée (s/d): bt
- W.O./pontos para o mandante — CI Kamsar Etoile de Guinée (s/d): bt
- W.O./pontos para o mandante — Fello Star AS Kaloum Star (2010-03-18): bt
- W.O./pontos para o visitante — Satellite FC de Conakry CI Kamsar (2010-03-24): lt
- W.O./pontos para o mandante — ASM Sangarédi Atlético Coléah (2010-03-28): bt
- W.O./pontos para o visitante — ASFAG Ashanti GB (s/d): lt
- W.O./pontos para o mandante — Etoile de Guinée Fello Star (s/d): bt
- W.O./pontos para o mandante — ASM Sangarédi ASFAG (s/d): bt
- W.O./pontos para o visitante — Ashanti GB CI Kamsar (2010-06-16): lt
- W.O./pontos para o mandante — ASFAG Horoya AC (s/d): bt
- W.O./pontos para o visitante — Atlético Coléah Hafia FC (s/d): lt
- W.O./pontos para o visitante — AS Kaloum Star ASFAG (s/d): lt
- W.O./pontos para o visitante — ASM Sangarédi Ashanti GB (s/d): lt
- W.O./pontos para o mandante — Satellite FC de Conakry AS Kaloum Star (s/d): bt
- W.O./pontos para o mandante — AS Baté Nafadji Ashanti GB (s/d): bt
- W.O./pontos para o mandante — Etoile de Guinée CI Kamsar (s/d): bt
- W.O./pontos para o mandante — Hafia FC Ashanti GB (2010-07-11): bt
- W.O./pontos para o mandante — ASM Sangarédi Horoya AC (2010-08-02): bt
- W.O./pontos para o mandante — CI Kamsar Satellite FC de Conakry (s/d): bt
- W.O./pontos para o mandante — Atlético Coléah ASM Sangarédi (s/d): bt

### 2010/11

- decidido fora de campo — Ashanti GB Etoile de Guinée (2011-02-04): awarded 0-3; originally 0-0
- decidido fora de campo — Espoir de Labé AS Baté Nafadji (2011-04-17): awarded 0-3; originally 3-0
- abandonado/suspenso, sem valer — Espoir de Labé Atlético Coléah (2011-06-19): due to rain
- decidido fora de campo — Sankaran FC Fello Star (2011-07-03): awarded 3-0; Fello Star dns
- abandonado/suspenso, sem valer — Hafia FC Horoya AC (2011-08-14): abd at 1-1 due to rain; to replay
- decidido fora de campo — Fello Star FC Séquence (2011-08-14): awarded 3-0; Séquence dns

### 2011/12

- decidido fora de campo — Fello Star Satellite FC de Conakry (2011-12-25): awarded 3-0; originally 1-1; Satellite fielded ineligible player
- W.O./pontos para o visitante — Satellite FC de Conakry Atlético Coléah (2012-04-07): lt
- W.O./pontos para o mandante — AS Kaloum Star Hafia FC (2012-04-14): bt
- W.O./pontos para o mandante — Atlético Coléah AS Baté Nafadji (s/d): bt
- W.O./pontos para o mandante — AS Kaloum Star Santoba FC (2012-05-03): bt; also reported 1-1
- W.O./pontos para o visitante — Santoba FC Fello Star (2012-05-16): lt
- W.O./pontos para o visitante — Ashanti GB Satellite FC de Conakry (s/d): lt
- W.O./pontos para o visitante — Santoba FC ASFAG (s/d): lt
- decidido fora de campo — Ashanti GB AS Baté Nafadji (2012-08-05): awarded 3-0; abd at 1-0 in 80' due four Baté players sent off

### 2012/13

- mando repetido em algum confronto (é o da página; a tabela fecha)

### 2013/14

- mando repetido em algum confronto (é o da página; a tabela fecha)
- decidido fora de campo — CI Kamsar Horoya AC (2014-01-12): awarded 0-3; bus Horoya not admitted to inside of stadium and attacked by home supporters
- decidido fora de campo — Satellite FC de Conakry Ashanti GB (2014-01-16): awarded 3-0; originally 1-2, Ashanti GB fielded ineligible player
- decidido fora de campo — AS Baté Nafadji Horoya AC (2014-06-15): awarded 3-0; originally 0-5, Horoya fielded ineligible player

### 2014/15

- mando repetido em algum confronto (é o da página; a tabela fecha)
- não jogado — Ashanti GB Gangan FC (2015-03-08): Gangan were involved in traffic accident
- decidido fora de campo — Ashanti GB Horoya AC (2015-05-04): awarded 0-3; abandoned at 0-1 in 41'
- decidido fora de campo — Soumba FC Atlético Coléah (2015-05-17): awarded 3-0; abandoned at 1-0 in 72'
- decidido fora de campo — AS Kaloum Star Fello Star (2015-05-27): awarded 0-3; abandoned at 0-1 in 60' due to crowd trouble

### 2015/16

- decidido fora de campo — Gangan FC CI Kamsar (2016-03-06): awarded 0-3, originally 3-0; Gangan fielded a suspended player (Bah Daouda)

### 2016/17

- decidido fora de campo — Gangan FC Horoya AC (2017-02-26): awarded 0-3; abandoned at 1-2 due to crowd trouble
- abandonado/suspenso, sem valer — Satellite FC de Conakry Wakriya AC (2017-05-21): abandoned at 0-1 in 28' due to rain
- abandonado/suspenso, sem valer — Gangan FC CI Kamsar (2017-05-27): abandoned at 2-1 in 75' due to rain
- abandonado/suspenso, sem valer — Horoya AC Fello Star (2017-08-01): abandoned at 0-0 in 55'

### 2017/18

- Hafia FC e Fello Star não fecham com a tabela (44-23 x 43-21 e 27-32 x 25-31), que a Wikipédia confirma: o Hafia FC 3-2 Fello Star ("possibly later awarded 2-0") ou o Fello Star 0-2 Hafia FC está diferente na fonte da tabela; sem fonte para dizer qual, ficam os placares da página
- tabela publicada x jogos — guinea2018:49: Hafia FC tabela [26, 15, 6, 5, 44, 23] jogos [26, 15, 6, 5, 43, 21] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — guinea2018:49: Fello Star tabela [26, 9, 5, 12, 27, 32] jogos [26, 9, 5, 12, 25, 31] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: Hafia FC 2-0 Fello Star (2017-12-03, guinea2018:134); com 3-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Fello Star 0-2 Hafia FC (2018-04-14, guinea2018:335); com 2-3 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — Hafia FC 3-2 Fello Star (2017-12-03): possibly later awarded 2-0

### 2018/19

- sem ocorrências

### 2019/20

- abandonado logo depois da metade; o líder, Horoya AC, foi à Champions League da CAF e é o campeão pela federação

### 2020/21

- abandonado/suspenso, sem valer — Académie SOAR Hafia FC (2021-06-06): abandoned at 1-0 in 18' due to heavy rain

### 2021/22

- decidido fora de campo — Horoya AC AS Kaloum Star (2022-04-20): awarded 3-0; abandoned at 1-0 in 70' due to crowd trouble

### 2022/23

- decidido fora de campo — Flamme Olympique CI Kamsar (2022-11-01): awarded 3-0, Kamsar dns
- abandonado/suspenso, sem valer — Satellite FC de Conakry CI Kamsar (2023-05-31): abandoned at 0-1 in 68'
- abandonado/suspenso, sem valer — Fello Star ASM Sangarédi (2023-06-06): abandoned at 1-1 at half-time due to heavy rain

### 2023/24

- decidido fora de campo — Gangan FC CI Kamsar (2024-05-15): awarded 0-3; abandoned at 1-1 in 86' due to crowd trouble
- decidido fora de campo — Loubha FC AS Kaloum Star (2024-05-25): awarded 3-0; abandoned at 2-1 in 85' due to crowd trouble apparently caused by away supporters, after which Kaloum refused to continue the match
- abandonado/suspenso, sem valer — AS Kaloum Star Milo FC de Kankan (2024-06-21): abandoned at 0-1 at half-time; Milo refused to play second half after crowd trouble had prevented them from reaching the changing rooms at half-time and one of their players had been injured

### 2024/25

- sem ocorrências

### 2025/26

- abandonado/suspenso, sem valer — Guinée Foot Elite AS Kaloum Star (2025-12-26): abandoned at 2-1 in 67' due to crowd trouble
- decidido fora de campo — Ashanti GB Hafia FC (2026-02-05): awarded 0-3; originally 1-0, Ashanti fielded ineligible player


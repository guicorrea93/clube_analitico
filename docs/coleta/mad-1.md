# Campeonato Malgaxe (1ª divisão) — coleta de dados

Gerado por `python coleta/mad-1/importar.py`. Pacote em `data/coleta/mad-1/pacote/`.

**Edições:** 62, de 1960 a 2025/26, como a lista de campeões da RSSSF (`madagchamp.html`, "National Championship"): 61 com campeão e a 2019/20 sem campeão (Pro League abandonada pela Covid-19). Temporadas: ano civil até 2019; depois 2019/20, 2021, 2021/22, 2022/23, 2024, 2024/25 e 2025/26, como a lista. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** começa em 1960 (fora 1956, da era colonial, e o regional de Antananarivo de 1935 a 1937); 1964 a 1966 fora (a RSSSF diz "not known"; as Wikipédias dão o COSFAP, sem fonte); 1969 com o US Fonctionnaires (RSSSF, Wikipédia pt e ogol; en e fr dão o USCA Foot); 1962 e 1963 com a AS Fortior e a nota de dúvida da RSSSF; até 2019 só a fase nacional entre os campeões regionais (sem as 22 ligas regionais); em 2019 a Phase 1 e a Division 1 (sem a Division 2, o 2º nível); a 2019/20 sem campeão, com a tabela da interrupção; a 2024/25 como a RSSSF (o grupo nacional único e o playoff; as conferências anuladas viram nota); os rótulos da lista da RSSSF; AS Saint-Michel = ASSM Elgeco Plus, CNaPS Sport e Disciples FC separados (fusão em 2021), BTM e BFV pela lista ano a ano.

**Fora do pacote:** 1956 e antes, 1957 a 1959, 1964 a 1966, 1976 e 1984 (sem campeonato), as ligas regionais, a Division 2 de 2019, a Ligue des Champions de 2020 em diante (o 2º nível), a Coupe de Madagascar, a Super Coupe e a 2026/27.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada de 1998 em diante, com a fase nacional: de 1998 a 2001 só parte dos jogos, de 2002 em diante todas as fases); ogol (Campeonato do Madagáscar: os jogos de 2014 em diante, poucos até 2019, para conferir data e placar); Wikipédia em francês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada de 2010 em diante, 3ª fonte, que citam a RSSSF).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas ("renamed", "aka", "formerly"); fusão faz clube novo. Regras em `coleta/mad-1/clubes_mad.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada: a da fase final (Poule des As) dá as primeiras posições e os outros clubes vêm pela fase em que pararam (a tabela do grupo dessa fase). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). Em 2010, 2011 e 2012 o empate ia aos pênaltis (2 pontos para quem ganhava a disputa, 1 para quem perdia): o ajuste de pontos da classificação é isso.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1960 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club de Antananarivo | sem jogos (só o campeão) |
| 1961 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fortior Club de la Côte Ouest | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Fortior | sem jogos (só o campeão) |
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Fortior | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club de Nosy Be | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fitarikandro | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Fonctionnaires de Antananarivo | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | MMM Toamasina | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASSM Elgeco Plus | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fortior Club de la Côte Ouest | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | JSA Antalaha | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Corps Enseignant | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Corps Enseignant | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Corps Enseignant | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASSM Elgeco Plus | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fortior Club de la Côte Ouest | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | MMM Toamasina | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Somasud | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dinamo Fima | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dinamo Fima | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Sotema | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | BTM Antananarivo | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | JOS Nosy Be | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | COSFAP | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Sotema | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASF Fianarantsoa | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Sotema | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Sotema | sem jogos (só o campeão) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | BTM Antananarivo | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Rainizafy | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Fobar | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC BFV | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Domoina Soavina Atsimondrano | sem jogos (só o campeão) |
| 1998 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Domoina Soavina Atsimondrano | jogos incompletos (só os resultados que a página traz) |
| 1999 | 7 | 8 (8) | 18 | 0 | 0 / 0 | AS Fortior | jogos incompletos (só os resultados que a página traz) |
| 2000 | 2 | 1 (1) | 5 | 5 | 0 / 0 | AS Fortior | jogos incompletos (só os resultados que a página traz) |
| 2001 | 4 | 5 (5) | 7 | 1 | 0 / 0 | Stade Olympique de l'Emyrne | jogos incompletos (só os resultados que a página traz) |
| 2002 | 9 | 34 (34) | 225 | 0 | 2 / 0 | AS Adema | pontos corridos + fase final |
| 2003 | 19 | 67 (67) | 127 | 1 | 8 / 0 | Ecoredipharm | 2 grupos + 4 grupos + 2 grupos + mata-mata |
| 2004 | 18 | 63 (63) | 201 | 3 | 4 / 0 | USJF/Ravinala | 3 grupos + pontos corridos + mata-mata |
| 2005 | 29 | 82 (82) | 230 | 4 | 3 / 0 | USCA Foot | 6 grupos + 2 grupos + pontos corridos + mata-mata |
| 2006 | 32 | 80 (80) | 227 | 12 | 7 / 0 | AS Adema | 8 grupos + 4 grupos + 2 grupos + fase final |
| 2007 | 31 | 84 (84) | 196 | 35 | 15 / 0 | Ajesaia | 8 grupos + 4 grupos + 2 grupos + fase final |
| 2008 | 22 | 68 (68) | 194 | 6 | 9 / 0 | Académie Ny Antsika | 4 grupos + fase final |
| 2009 | 20 | 35 (35) | 84 | 10 | 5 / 0 | Ajesaia | 6 grupos + desempate + 4 grupos + fase final |
| 2010 | 24 | 62 (62) | 153 | 14 | 13 / 0 | CNaPS Sport | 6 grupos + desempate + 4 grupos + fase final |
| 2011 | 24 | 78 (78) | 213 | 0 | 6 / 1 | Japan Actuel's FC | 4 grupos + 2 grupos + fase final |
| 2012 | 22 | 90 (90) | 210 | 0 | 7 / 0 | AS Adema | 4 grupos + 2 grupos + fase final |
| 2013 | 24 | 102 (102) | 313 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2014 | 23 | 97 (97) | 273 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2015 | 22 | 86 (86) | 282 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2016 | 24 | 102 (102) | 337 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2017 | 24 | 102 (102) | 408 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2018 | 23 | 92 (92) | 322 | 0 | 7 / 0 | CNaPS Sport | 4 grupos + 2 grupos + fase final |
| 2019 | 24 | 89 (89) | 239 | 0 | 5 / 0 | Fosa Juniors FC | 4 grupos + fase final |
| 2019/20 | 12 | 90 (90) | 275 | 0 | 1 / 0 | — | temporada não terminada |
| 2021 | 13 | 75 (75) | 223 | 0 | 3 / 0 | AS Adema | 2 grupos + fase final |
| 2021/22 | 16 | 126 (126) | 313 | 3 | 2 / 0 | CFFA | 2 grupos + mata-mata |
| 2022/23 | 16 | 126 (126) | 307 | 1 | 2 / 0 | Fosa Juniors FC | 2 grupos + desempate + mata-mata |
| 2024 | 16 | 81 (81) | 219 | 1 | 4 / 0 | Disciples FC | 2 grupos + grupo do rebaixamento + mata-mata |
| 2024/25 | 12 | 80 (80) | 184 | 0 | 1 / 0 | ASSM Elgeco Plus | pontos corridos + mata-mata |
| 2025/26 | 15 | 113 (113) | 312 | 0 | 2 / 0 | CFFA | 2 grupos + mata-mata |

## Conferência e correções, edição a edição

### 1960

- campeão só na RSSSF (fonte: o livro "Football...quand tu nous tiens", de Bertin Andriamiharinosy e Marius Rasoanaivo, 1989); as Wikipédias e o ogol começam em 1962

### 1961

- campeão só na RSSSF (fonte: o livro "Football...quand tu nous tiens", de Bertin Andriamiharinosy e Marius Rasoanaivo, 1989); as Wikipédias e o ogol começam em 1962

### 1962

- título que a RSSSF marca com dúvida: "on occasion of AS Fortior's title 2000 it was reported that they also won titles in 1962 and 1963, 27 (?!) years before" (as Wikipédias en, fr e pt e o ogol dão o mesmo campeão)

### 1963

- título que a RSSSF marca com dúvida: "on occasion of AS Fortior's title 2000 it was reported that they also won titles in 1962 and 1963, 27 (?!) years before" (as Wikipédias en, fr e pt e o ogol dão o mesmo campeão)

### 1967

- campeão da RSSSF (fonte: o livro de Andriamiharinosy e Rasoanaivo, 1989) e das Wikipédias; o ogol não tem a edição

### 1968

- sem ocorrências

### 1969

- Divergência que fica: as Wikipédias fr e en dão o USCA Foot; vale a RSSSF (US Fonctionnaires), com a Wikipédia pt e o ogol (decisão do Guilherme, 23/12).
- campeão US Fonctionnaires, como a RSSSF, a Wikipédia pt e o ogol; as Wikipédias en e fr dão o USCA Foot
- campeão diferente na Wikipédia: USCA Foot (RSSSF: US Fonctionnaires de Antananarivo)

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1977

- sem ocorrências

### 1978

- sem ocorrências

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

### 1985

- sem ocorrências

### 1986

- sem ocorrências

### 1987

- sem ocorrências

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- sem ocorrências

### 1998

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final da fase nacional (DSA 3-1 AS FTM)

### 1999

- jogos incompletos (só os resultados que a página traz)
- a página traz o torneio final incompleto: o grupo A com 3 jogos (o COJI Saifi não compareceu), o grupo B com 3 jogos (um abandonado) e 2 sem resultado, e a final (AS Fortior 0-0 DSA, 4-3 nos pênaltis)
- abandonado/suspenso, sem valer — AS Fortior FC BFV (1999-08-14)

### 2000

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final da fase nacional ("Ligue de Champions": AS Fortior 3-2 Club S Namakia, na prorrogação) e os eliminados (DSA e SOE); o resto da página é a liga de Antananarivo, abandonada

### 2001

- jogos incompletos (só os resultados que a página traz)
- a página só traz o 1º e o 2º de cada grupo (Pool A: AS Adema e AS Jirama de Fianarantsoa; Pool B: SOE e AS Fortior), as semifinais e a final (SOE 1-0 AS Adema)

### 2002

- Fase final, 6ª rodada: AS Adema 149-0 SOE, o recorde mundial de placar (gols contra do SOE em protesto); a linha da página tem placar de três algarismos e entra à mão (EXTRAS). USA x DSA, a última partida, não foi jogada ("DSA finished second so did not lose this match").
- jogo acrescentado à mão — AS Adema 149-0 Stade Olympique de l'Emyrne: o SOE marcou 149 gols contra em protesto contra uma decisão do árbitro ("SOE scored 149 own goals in protest over a refereeing decision"); a tabela da página conta o placar
- corrigido — Fortior Club de la Côte Ouest x Domoina Soavina Atsimondrano (2002-08-04): o FCO não compareceu ("awarded 0-0 win to DSA, cancelled?") e a tabela não conta o jogo (o DSA tem 6 jogos)
- jogos do FCE de Toamasina anulados: desistiu durante a 1ª fase ("FCE apparently withdrew during the competition"); o jogo com o AS Adema não foi jogado
- jogos do Fortior Club de la Côte Ouest anulados: não compareceu à 1ª rodada ("FCO dns") e saiu ("FCO replaced by Fortior (Toamasina)?"); a tabela não conta o jogo
- anulado — Fortior Club de la Côte Ouest Domoina Soavina Atsimondrano (2002-08-04): FCO dns, awarded 0-0 win to DSA, cancelled?; não compareceu à 1ª rodada ("FCO dns") e saiu ("FCO replaced by Fortior (Toamasina)?"); a tabela não conta o jogo
- anulado — AS Adema FCE de Toamasina (2002-08-18): desistiu durante a 1ª fase ("FCE apparently withdrew during the competition"); o jogo com o AS Adema não foi jogado

### 2003

- 2ª fase: o "FC Jirama" do grupo A é o de Mahajanga e o do grupo B o de Antsirabe, como as tabelas dos grupos (TROCA_FAIXA). 3ª fase, grupo A: o Lazan'Antalaha desistiu e os cinco jogos dele não foram jogados; a tabela dá 8 pontos ao FC Jirama de Antsirabe, com 2 vitórias e 1 empate (7): fica a tabela publicada.
- corrigido — Domoina Soavina Atsimondrano x Aigles de Sakaraha (2003-10-25): o Aigles não compareceu ("Aigles dns"): vitória do DSA, que a tabela conta sem gols ("w/o goals awarded match round 1")
- W.O./pontos para o mandante — Aigles de Sakaraha ASA de Marovoay (s/d): bt
- não jogado — Stade Olympique de l'Emyrne Lazan'Antalaha (2003-10-25): Lazan Antalaha dns
- não jogado — AS Jirama de Fianarantsoa Lazan'Antalaha (2003-10-27): Lazan Antalaha dns
- não jogado — AS Adema Lazan'Antalaha (2003-10-29): Lazan Antalaha dns
- não jogado — FC Jirama de Antsirabe Lazan'Antalaha (2003-10-31): Lazan Antalaha dns
- não jogado — FC Jirama de Mahajanga Lazan'Antalaha (2003-11-02): Lazan Antalaha dns
- W.O./pontos para o mandante — Domoina Soavina Atsimondrano Aigles de Sakaraha (2003-10-25): Aigles dns

### 2004

- decidido fora de campo — Ecoredipharm Kohinoor Sporting Club (2004-09-11): awarded 4-0; Kohinoor dns
- decidido fora de campo — AS Fortior Léopards Transfoot (2004-10-16): awarded 4-0; originally 1-1
- decidido fora de campo — Léopards Transfoot AS Jirama de Fianarantsoa (2004-10-18): awarded 0-4; originally 0-1
- decidido fora de campo — USJF/Ravinala Léopards Transfoot (2004-10-20): awarded 4-0; originally 0-0

### 2005

- 1ª fase: a página não traz tabelas (os clubes que não passaram de fase ficam com a campanha calculada) e lista no grupo F cinco jogos do grupo B (CORRIGE); o jogo do USERJ com o USJF/Ravinala foi dado ao USJF (jogador irregular), sem o placar dado.
- Final: 0-0 em 20/11/2005 (sem prorrogação); o jogo de desempate de 27/11 foi adiado e o de 04/06/2006 não foi jogado: o USJF/Ravinala se recusou e o USCA Foot ganhou por W.O. ("Uscafoot won by default"), campeão como na lista da RSSSF.
- corrigido — USERJ Fénérive Est x USJF/Ravinala (None): a página diz que o jogo foi dado ao USJF/Ravinala (o USERJ usou um jogador irregular), sem o placar dado
- corrigido — AS Andry x FC Ivato Ambositra (None): jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- corrigido — AS Fortior x ASCUM (None): jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- corrigido — Académie Ny Antsika x TAM Morondava (None): jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- corrigido — AS Fortior x Académie Ny Antsika (None): jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- corrigido — AS Fortior x AS Andry (None): jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- W.O./pontos para o mandante — FC2A Amboasary Atsimo EFFI PMU Itasy (s/d): bt
- W.O./pontos para o visitante — USERJ Fénérive Est 2-1 USJF/Ravinala (s/d)
- abandonado/suspenso, sem valer — USJF/Ravinala Ecoredipharm (2005-11-13): abandoned at 1-0 in 55'; Eco Rédipharm walked off
- W.O./pontos para o visitante — USJF/Ravinala USCA Foot (2006-06-04): w/o

### 2006

- jogos do VKT Vangaindrano anulados: desistiu antes de jogar ("VKT Vangaindrano withdrew")
- W.O./pontos para o mandante — FC Jirama de Sava Varatraza (2006-09-15): bt
- anulado — VKT Vangaindrano FC Boeny (2006-09-13): (VKT Vangaindrano withdrew); desistiu antes de jogar ("VKT Vangaindrano withdrew")
- W.O./pontos para o visitante — FC Tigre de Morondava MTM Maintirano (2006-09-13): lt
- W.O./pontos para o visitante — MTM Maintirano Ajesaia (2006-09-15): lt
- W.O./pontos para o visitante — AS Espoir Ambovombe Ajesaia (2006-10-04): w/o; Espoir Ambovombe forfait

### 2007

- 3ª fase, grupo 1: as linhas do FC Fagnany e do FC Tiko na tabela somam 2 resultados em 3 jogos; os jogos dão uma derrota a mais a cada um (CONSERTA_TEXTO). 1ª fase, grupo 5: a tabela dá 1 ponto ao FC JEM, com 1 jogo e 1 derrota (o W.O. sobre o FC Imango, excluído, não conta): fica a tabela publicada.
- jogos do COSMI Itasy anulados: excluído depois de não comparecer à 1ª rodada ("COSMI excluded after no show in first round"); a tabela do grupo 4 não conta os três W.O.
- jogos do FC Imango anulados: excluído depois de não comparecer à 1ª rodada ("FC Imango excluded after no show in first round"); a tabela do grupo 5 não conta os três W.O.
- anulado — Académie Ny Antsika COSMI Itasy (2007-08-29): w/o; excluído depois de não comparecer à 1ª rodada ("COSMI excluded after no show in first round"); a tabela do grupo 4 não conta os três W.O.
- anulado — Ma-Soci Soma COSMI Itasy (2007-08-31): w/o; excluído depois de não comparecer à 1ª rodada ("COSMI excluded after no show in first round"); a tabela do grupo 4 não conta os três W.O.
- anulado — AS St François Xavier COSMI Itasy (2007-09-02): w/o; excluído depois de não comparecer à 1ª rodada ("COSMI excluded after no show in first round"); a tabela do grupo 4 não conta os três W.O.
- anulado — Fomela Club FC Imango (2007-08-29): w/o; excluído depois de não comparecer à 1ª rodada ("FC Imango excluded after no show in first round"); a tabela do grupo 5 não conta os três W.O.
- anulado — Espoir Afoma FC Imango (2007-08-31): w/o; excluído depois de não comparecer à 1ª rodada ("FC Imango excluded after no show in first round"); a tabela do grupo 5 não conta os três W.O.
- anulado — FC JEM Manakara FC Imango (2007-09-02): w/o; excluído depois de não comparecer à 1ª rodada ("FC Imango excluded after no show in first round"); a tabela do grupo 5 não conta os três W.O.
- W.O./pontos para o mandante — COSRM 21 FC Betroka (2007-08-31): bt
- decidido fora de campo — Académie Ny Antsika COSRM 21 (2007-09-16): awarded 4-0, COSRM-21 dns
- não jogado — FC Tiko Ma-Soci Soma (2007-09-12): Ma-Soci Soma dns
- não jogado — AS Spoutnik Ma-Soci Soma (2007-09-14)
- não jogado — Varatraza Ma-Soci Soma (2007-09-16)

### 2008

- Carré d'As: os três jogos põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o Voromaherin'Alaotra (vencedor do grupo 2 da 2ª fase; o Varatraza foi 2º do grupo 4), com a campanha exata dos três jogos: o nome foi trocado nos jogos (CONSERTA_TEXTO).
- decidido fora de campo — Académie Ny Antsika FC Tigre de Morondava (2008-08-09): awarded 3-0
- decidido fora de campo — Ajesaia JSA Antalaha (2008-08-09): awarded 3-0

### 2009

- decidido fora de campo — 3FB Toliara AS Espoir Ambovombe (2009-09-02): awarded 3-0, Ambovombe witdhrew
- decidido fora de campo — Académie Ny Antsika Cotramad (2009-09-02): awarded 3-0, Cotramad showed late
- W.O./pontos para o mandante — AS Andry Voromaherin'Alaotra (2009-09-04): bt
- W.O./pontos para o mandante — AS Fortior AS Mananara (2009-09-04): bt
- W.O./pontos para o mandante — AS Andry AS Mananara (2009-09-06): bt
- abandonado/suspenso, sem valer — AS Fortior Voromaherin'Alaotra (2009-09-06): abandoned at 1-0 in 74'
- W.O./pontos para o mandante — ASCUM Cottonline FC (2009-09-15): bt

### 2010

- Dois empates triplos foram decididos num "Playoff" de três clubes em turno único (o grupo F da Phase 1 e o grupo 2 da Phase 2), com tabela própria ("all wins counted for 3 points and all losses for 0, whether after 90 minutes, extra time or penalties"): ficam como "Grupo de desempate".
- jogos do AS Espoir Ambovombe anulados: desistiu antes de jogar ("AS Espoir Ambovombe (withdrew)")
- jogos do PFV Vangaindrano anulados: desistiu antes de jogar ("PFV Vangaindrano (withdrew)")
- anulado — FC Real Vatovavy Fitovinany PFV Vangaindrano (2010-09-15): desistiu antes de jogar ("PFV Vangaindrano (withdrew)")
- anulado — PFV Vangaindrano FC Mania Ambositra (2010-09-17): desistiu antes de jogar ("PFV Vangaindrano (withdrew)")
- anulado — AS Jirama de Fianarantsoa PFV Vangaindrano (2010-09-19): desistiu antes de jogar ("PFV Vangaindrano (withdrew)")
- anulado — FCA Ilakaka AS Espoir Ambovombe (2010-09-15): desistiu antes de jogar ("AS Espoir Ambovombe (withdrew)")
- anulado — 3FB Toliara AS Espoir Ambovombe (2010-09-17): desistiu antes de jogar ("AS Espoir Ambovombe (withdrew)")
- anulado — AS Espoir Ambovombe Fils d'Eléphant (2010-09-19): desistiu antes de jogar ("AS Espoir Ambovombe (withdrew)")
- abandonado/suspenso, sem valer — CNaPS Sport AS Adema (2010-10-31): abandoned at 1-1 in 50' due to heavy rain

### 2011

- Divergência que fica (sem terceira fonte independente): na tabela do grupo 2 da Phase 2, o Académie Ny Antsika tem 2-2 nos gols, mas os três jogos somam 3-3 (2-0 ASJF Capricorne, 1-1 ASCUM, 0-2 FCE; os outros três clubes do grupo fecham); a Wikipédia fr copia a tabela da RSSSF.
- tabela publicada x jogos — madag2011:248: Académie Ny Antsika tabela [3, 1, 1, 1, 2, 2] jogos [3, 1, 1, 1, 3, 3] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos

### 2012

- W.O./pontos para o mandante — CNaPS Sport Voromaherin'Alaotra (2012-08-17): bt; by 5 goals?
- W.O./pontos para o visitante — Hery Fenerive Mitambatra Tana FC Formation (2012-08-17): lt; by 3 goals?
- W.O./pontos para o mandante — Toamasina FC AS Andry (2012-08-17): bt; by 1 goal?
- W.O./pontos para o mandante — AS Adema AS Jirama de Fianarantsoa (2012-08-17): bt; by 3 goals?
- W.O./pontos para o mandante — FC Vakinankaratra Sporting de Miandrivazo (2012-08-17): bt; by 1 goal?
- W.O./pontos para o visitante — Tanora Heranton'i Manakara FC FC2A Amboasary Atsimo (2012-08-17): lt; by 1 goal

### 2013

- sem ocorrências

### 2014

- ogol: 12 jogos casados (edição 88908 do ogol, 12 jogos)
- decidido fora de campo — Amazone FC JSA Antalaha (2014-08-22): awarded 3-0
- decidido fora de campo — ASSM Elgeco Plus ATSKA (2014-08-22): awarded 3-0

### 2015

- ogol: 6 jogos casados (edição 92614 do ogol, 6 jogos)

### 2016

- ogol: 12 jogos casados (edição 102749 do ogol, 12 jogos)
- anulado — Fosa Juniors FC 3-0 FC Joël (2016-09-30): annulled
- anulado — FC Joël 2-3 AS JET Mada (2016-10-02): annulled
- anulado — FC Joël 0-4 Ajesaia (2016-10-05): annulled
- decidido fora de campo — ASSM Elgeco Plus FC Joël (2016-10-07): awarded 3-0, Joel forfeited; later annulled
- não jogado — FC Joël FC Fitama (2016-10-09): not played, Joel forfeited

### 2017

- ogol: 12 jogos casados (edição 120646 do ogol, 12 jogos)
- decidido fora de campo — AS Espoir Ambovombe JSA de Ihorombe (2017-09-10): awarded 0-3, Espoir forfeited

### 2018

- ogol: 37 jogos casados (edição 128869 do ogol, 37 jogos)
- decidido fora de campo — FC Léopard (Madagascar) Ajesaia (2018-06-29): awarded 0-3, FC Léopard forfeited
- decidido fora de campo — MTM Maintirano FC Léopard (Madagascar) (2018-07-01): awarded 3-0, FC Léopard forfeited
- decidido fora de campo — FCA Alaotra Mangoro TAM Port Bergé (2018-07-22): awarded 0-3, FCA forfeited

### 2019

- entram a Phase 1 e a Division 1 (a fase final, em turno único); a Division 2 (os 3º a 5º da Phase 1, o 2º nível) fica de fora
- ogol: 28 jogos casados (edição 135666 do ogol, 28 jogos)
- jogos do 3FB Betsiboka anulados: desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- jogos do AJSM de Maintirano anulados: desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")
- abandonado/suspenso, sem valer — JSMS Ambanja Ajesaia (2019-03-09): abandoned at 1-1 in 82' due to rain
- anulado — Fosa Juniors FC 3FB Betsiboka (2019-03-09): desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- anulado — 3FB Betsiboka Ajesaia (2019-03-11): desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- anulado — JSMS Ambanja 3FB Betsiboka (2019-03-13): desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- anulado — JSA Antalaha 3FB Betsiboka (2019-03-15): desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- anulado — TAM Port Bergé 3FB Betsiboka (2019-03-17): desistiu antes de jogar ("3FB Betsiboka (withdrew)")
- anulado — Club Mananara AJSM de Maintirano (2019-03-08): desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")
- anulado — AJSM de Maintirano AS JET Mada (2019-03-10): desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")
- anulado — AS Adema AJSM de Maintirano (2019-03-13): desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")
- anulado — Tia Kitra AJSM de Maintirano (2019-03-15): desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")
- anulado — Voromaherin'Alaotra AJSM de Maintirano (2019-03-17): desistiu antes de jogar ("AJSM (Maintirano) (withdrew)")

### 2019/20

- Pro League suspensa em 20/03/2020 (Covid-19) e abandonada em 15/08/2020, sem campeão declarado (RSSSF: "abandoned"; Wikipédia en: "Not finished")
- decidido fora de campo — Fosa Juniors FC ASSM Elgeco Plus (2019-12-22): awarded 3-0; abandoned at 0-1 in 80'; Elgeco Plus walked off
- decidido fora de campo — AS JET Mada Zanak'Ala FC (2020-02-15): awarded 3-0; abandoned at 3-1 in 58' for security reasons
- abandonado/suspenso, sem valer — ASSM Elgeco Plus Club Mananara (2020-02-16): abandoned at 2-0 at half-time due to waterlogged pitch
- decidido fora de campo — CNaPS Sport Club Mananara (2020-03-07): awarded 3-0, Club M forfeited

### 2021

- O ogol tem 8 jogos de abril e maio de 2021 com o resultado "ANU" (não jogados: a RSSSF diz que os jogos que faltavam não foram disputados); ficam fora do casamento.
- os jogos que faltavam nas conferências não foram disputados e ninguém caiu ("the remaining matches were not played and no clubs were relegated"); o Championship Playoff foi um quadrangular
- ogol: 58 jogos casados (edição 154232 do ogol, 66 jogos)

### 2021/22

- O ogol põe a ida das quartas de final em 17/03/2022, antes do fim das conferências (27/03); fica a data da RSSSF (10/04), e os 4 jogos não casam (o placar é o mesmo).
- O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- ogol: 9 jogos casados (edição 165951 do ogol, 13 jogos)
- abandonado/suspenso, sem valer — AS JET-Kintana FC USCA Foot (2022-03-19): abandoned at 0-0 in 12' due to waterlogged pitch

### 2022/23

- ogol: 14 jogos casados (edição 184217 do ogol, 14 jogos)
- decidido fora de campo — ASA Diana USCA Foot (2023-04-30): awarded 3-0, USCA dns
- não jogado — ASA Diana Tsaramandroso Formation FC (2023-05-07)
- decidido fora de campo — Tsaramandroso Formation FC Ajesaia (2023-04-30): awarded 0-3, TFFC dns
- decidido fora de campo — 3FB Toliara CFFA (2023-04-12): awarded 0-3; 3FB dns, refusing to play this nominal home match in Antananarivo
- não jogado — 3FB Toliara Disciples FC (2023-05-04)

### 2024

- O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- ogol: 69 jogos casados (edição 187289 do ogol, 69 jogos)
- decidido fora de campo — Fosa Juniors FC AS Fanalamanga (2024-03-10): awarded 0-3; originally 2-1; Fosa used ineligible 'keeper Andrianirina Rajomazandry "Joma"
- decidido fora de campo — Mama FCA 3FB Toliara (2024-04-14): awarded 3-0; abandoned in 35' due to attack on referee
- não jogado — CFFA FC Rouge (2024-07-20): due to irrelevance

### 2024/25

- As três conferências do começo (Norte, Centro e Sul, de 30/11 a 15/12/2024) foram anuladas na reorganização: quatro clubes (3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC) se recusaram a jogar no formato novo e foram excluídos, e os outros doze foram para um grupo nacional único, com o resultado do primeiro jogo transportado. Entram, como a RSSSF, o grupo nacional e o playoff; o jogo da 2ª rodada da conferência Norte (Tsaramandroso Formation 1-2 Fosa Juniors) fica de fora ("annulled after reorganisation").
- O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- as três conferências do começo foram anuladas na reorganização (quatro clubes se recusaram a jogar e foram excluídos: 3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC); entram o grupo nacional único, com o 1º jogo de cada clube transportado, e o playoff
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 1 jogo (COSFA x ASSM Elgeco Plus (2025-07-13)); fica o mando da RSSSF.
- ogol: 78 jogos casados (edição 195587 do ogol, 79 jogos)
- tabela madag2025:149 fora da conferência: tabela do começo do grupo nacional ("Table at start": só o jogo transportado das conferências)
- placar diferente no ogol — Fosa Juniors FC x COSFA (2025-04-20): RSSSF 3-2, ogol 3-1; fica o da RSSSF
- abandonado/suspenso, sem valer — Mama FCA FC Rouge (2025-02-15): abandoned at 0-0 in 17' due to heavy rain

### 2025/26

- O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- o AS Fanalamanga desistiu antes de jogar ("withdrew"): a Conferência Norte ficou com 7 clubes
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 3 jogos (Fosa Juniors FC x Tsaramandroso Formation FC (2026-01-21); USCA Foot x AS Avenir Sainte-Anne (2026-02-04); AS Avenir Sainte-Anne x USCA Foot (2026-03-29)); fica o mando da RSSSF.
- ogol: 108 jogos casados (edição 214646 do ogol, 111 jogos)
- decidido fora de campo — Tsaramandroso Formation FC FC Clinique Zanatany (2026-01-17): awarded 3-0, Clinique Zanatany dns
- abandonado/suspenso, sem valer — ASSM Elgeco Plus USCA Foot (2026-01-17): abandoned at 0-0 in 7' due to rain
- anulado — Tsaramandroso Formation FC 3-2 FC Rouge (2026-01-25): annulled after protest
- decidido fora de campo — Tsaramandroso Formation FC COSFA (2026-03-08): awarded 0-3; not played due to damage to the venue
- decidido fora de campo — Antimo Record AS Avenir Sainte-Anne (2026-03-08): awarded 3-0; abandoned at 1-1 in second half
- abandonado/suspenso, sem valer — CFFA COSFA (2026-05-17): annulled; abandoned at 2-2 in 78', COSFA walked off


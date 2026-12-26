# Campeonato Guineense (1ª divisão) — coleta de dados

Gerado por `python coleta/gui-1/importar.py`. Pacote em `data/coleta/gui-1/pacote/`.

**Edições:** 55, de 1965 a 2025/26, como a lista de campeões da RSSSF (`guineachamp.html`, "since independence"): 54 campeões e 1997 (cancelado, sem campeão). Temporadas como as páginas (o "1988" da lista é a 1987/88, o "2005" a 2004/05 e o "2013" a 2012/13). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisões do Guilherme (16/12):** onde a Wikipédia en diverge (1965, 1969, 1970, 1973 a 1977, 1982), vale a RSSSF, com nota (como a D-44); 2004 entra sem jogos, com o Fello Star (vencedor da copa, campeão pela federação).

**Fora do pacote:** o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973 a 1977 e 1999), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; página de 1968/69, 1987/88, 1992 e de cada temporada de 1998 em diante: até 2008 poucos jogos e tabelas incompletas, a temporada inteira de 2008/09 em diante); Wikipédia em inglês (lista de campeões, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/gui-1/clubes_gui.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, com o resultado especial "vit_m"/"vit_v" (vitória sem placar, não W.O.); empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). "[tba]" e "[Apr ??]" sozinhos na linha são cabeçalho de data sem dia: os jogos de baixo ficam sem data (não são autores de gols, GUI1-007). Clubes que jogaram e estão fora de uma classificação incompleta ficam sem posição, na lista embaixo (D-38).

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
| 1980 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão e o vice) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Kaloum Star | sem jogos (só o campeão e o vice) |
| 1983 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Hafia FC | sem jogos (só o campeão e o vice) |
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
| 2001 | 2 | 20 (20) | 44 | 0 | 0 / 0 | Horoya AC | jogos incompletos (só os resultados que a página traz) |
| 2002 | 2 | 28 (28) | 65 | 5 | 0 / 0 | Satellite FC de Conakry | jogos incompletos (só os resultados que a página traz) |
| 2003 | 1 | 30 (30) | 54 | 0 | 0 / 0 | ASFAG | jogos incompletos (só os resultados que a página traz) |
| 2004 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fello Star | sem jogos (só o campeão) |
| 2004/05 | 18 | 52 (52) | 105 | 0 | 0 / 0 | Satellite FC de Conakry | jogos incompletos (só os resultados que a página traz) |
| 2006 | 20 | 177 (177) | 321 | 0 | 3 / 0 | Fello Star | 2 grupos + fase final |
| 2007 | 16 | 37 (37) | 76 | 0 | 0 / 0 | AS Kaloum Star | jogos incompletos (só os resultados que a página traz) |
| 2008 | 14 | 46 (46) | 56 | 0 | 0 / 0 | Fello Star | jogos incompletos (só os resultados que a página traz) |
| 2008/09 | 14 | 137 (137) | 196 | 0 | 0 / 1 | Fello Star | pontos corridos |
| 2009/10 | 14 | 182 (182) | 240 | 13 | 0 / 1 | Fello Star | pontos corridos |
| 2010/11 | 12 | 134 (134) | 266 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2011/12 | 12 | 132 (132) | 227 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2012/13 | 12 | 132 (132) | 231 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2013/14 | 12 | 132 (132) | 233 | 0 | 1 / 0 | AS Kaloum Star | pontos corridos |
| 2014/15 | 12 | 133 (133) | 270 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2015/16 | 12 | 133 (133) | 272 | 0 | 1 / 0 | Horoya AC | pontos corridos + desempate |
| 2016/17 | 14 | 185 (185) | 374 | 0 | 1 / 0 | Horoya AC | pontos corridos |
| 2017/18 | 14 | 182 (182) | 397 | 0 | 1 / 0 | Horoya AC | pontos corridos |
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

- a RSSSF só traz a final (Conakry II 2-1 Kindia); a Wikipédia en dá o AS Kaloum Star campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44); sem vice: o "Kindia" da final é a seleção do distrito (a RSSSF: "between independence and 1970, teams were formed at district level"), não um clube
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

- a RSSSF só traz o campeão e a final (AS Kaloum Star 1-0 Gbessia FC; vice pela D-115 A)

### 1981

- a RSSSF só traz o campeão

### 1982

- a RSSSF só traz o campeão e a final (vice pela D-115 A; AS Kaloum Star 2-1 Kakimbo FC); a Wikipédia en dá o Hafia FC campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- campeão diferente na Wikipédia: Hafia FC (RSSSF: AS Kaloum Star)

### 1983

- a RSSSF só traz o campeão e a final (Hafia FC 1-1, 3-3 e 1-0 Horoya AC; vice pela D-115 A)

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
- ajustado — guinea00, linhas 33 a 38: "Other known results" do grupo A, sem data (GUI1-006; herdavam o 28/11 da rodada 1)
- ajustado — guinea00, linhas 69 a 80: "Other known results" do grupo B, sem data (GUI1-006; herdavam o 28/11 da rodada 1)
- decidido fora de campo — CO Kakandé Sankaran FC (s/d): awarded 3-0

### 2001

- só os jogos do Satellite FC e a final (Horoya AC 3-1 Satellite FC): a classificação é só o campeão da lista e o vice, o perdedor da final (GUI1-003; a página de 2004/05: "runners-up in 2001")
- jogos incompletos (só os resultados que a página traz)

### 2002

- só os jogos do Satellite FC, as duas primeiras rodadas e a final (abandonada; no jogo de novo, Satellite FC 3-2 AS Kaloum Star): a classificação é só o campeão da lista e o vice, o perdedor da final (GUI1-003)
- jogos incompletos (só os resultados que a página traz)
- ajustado — guinea02, linhas 46 a 57: "Results Satellite: First Stage", sem data e sem rodada; os adversários do Satellite FC (Horoya, ASM Sangarédi, Hafia, Gangan, Niandan, Fello Star) são todos do grupo A, como o "Satellite Football Club bye" da rodada 1 (GUI1-005, GUI1-006, GUI1-012; herdavam o grupo B, o 21/04 e a rodada 2 de cima)
- ajustado — guinea02, linhas 60 a 64: jogos do Satellite FC na Super-Division, sem data e sem rodada (GUI1-006, GUI1-012; herdavam o 21/04 e a rodada 2)
- ajustado — guinea02, linhas 67 a 70: final e jogo de novo, sem rodada (GUI1-012; herdavam a rodada 2)
- abandonado/suspenso, sem valer — Satellite FC de Conakry AS Kaloum Star (2002-11-10): abandonedd due to incidents

### 2003

- só os jogos do Satellite FC e as tabelas da rodada 7 (só os pontos): a classificação é só o campeão da lista; a página: "ASFAG entered African Champions league 2004 so presumably won championship"
- jogos incompletos (só os resultados que a página traz)
- ajustado — guinea03, linhas 60 a 70: "Other results Satellite", sem rodada (GUI1-012; a "Round 8 [May 24,25]" de cima está vazia na página)
- vitória sem placar (só o vencedor), do mandante — AS Kaloum Star Gangan FC (2003-03-15): bt; data entre 15/03/2003 e 16/03/2003 (a página dá só o intervalo)

### 2004

- não houve campeonato: o Fello Star ganhou a copa de 2004 e foi à Champions League da CAF de 2005, e a federação o considera campeão (a RSSSF o conta, nota [*1]); as Wikipédias en ("not held") e fr ("annulé") não contam esse título (decisão D-114 A)

### 2004/05

- a classificação (D-74 A) é a tabela final da fase final em 1º a 6º (só os pontos; a 2ª volta foi boicotada pelos clubes) e, depois, os 12 eliminados da 1ª fase pela tabela da rodada 16 (guinea05, linhas 181 a 205): primeiro os que têm pontos na página, pelos pontos (D-02 A), depois os sem pontos, pela posição no grupo (o grupo A antes do B no empate); rebaixados pela lista da página ("Relegated: ...", linhas 241 a 244): ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée (GUI1-001)
- jogos incompletos (só os resultados que a página traz)
- texto da página corrigido — guinea05, linha 315: Horoya AC x Fello Star (rodada 9 da fase final): "1t" é "lt" (vitória do visitante); o Fello Star vai de 12 para 15 pontos nas "Top table" de antes e de depois da rodada
- texto da página corrigido — guinea05, linha 316: AS Kaloum Star x Hafia FC (rodada 9 da fase final): "1t" é "lt" (vitória do visitante); o AS Kaloum fica com 11 pontos nas "Top table" de antes e de depois da rodada
- ajustado — guinea05, linhas 71 a 74: rodada 5, "[Feb ?]": os 8 clubes são do grupo B e a lista termina com "Satellite bye" (GUI1-005; a página não repete o "Group B" e os jogos ficavam no grupo A)
- vitória sem placar (só o vencedor), do visitante — Satellite FC de Conakry Milo FC de Kankan (2005-01-20): lt; data entre 20/01/2005 e 22/01/2005 (a página dá só o intervalo)
- não jogado — AS Kaloum Star Satellite FC de Conakry (2005-10-02)
- não jogado — Horoya AC Hafia FC (2005-10-02)
- não jogado — Fello Star ASFAG (2005-10-02)
- vitória sem placar (só o vencedor), do visitante — Horoya AC Fello Star (2005-11-10): lt
- vitória sem placar (só o vencedor), do visitante — AS Kaloum Star Hafia FC (2005-11-10): lt
- vitória sem placar (só o vencedor), do mandante — AS Kaloum Star ASFAG (2005-11-18): bt

### 2006

- os eliminados da 1ª fase (7º a 20º) pelos pontos da campanha toda, depois o saldo e os gols pró (D-02 A; GUI1-010)
- texto da página corrigido — guinea06, linha 147: CI Kamsar x Soumba FC (rodada 7): a página dá "bt" (vitória do Kamsar), mas a tabela da 1ª fase dos dois clubes conta vitória do Soumba (Kamsar 5 vitórias e 7 derrotas, Soumba 3 e 7); só o vencedor é conhecido, os gols não mudam
- texto da página corrigido — guinea06, linha 406: AS Kaloum Star x Atlético Coléah, abandonado aos 85' (0-0), foi dado 3-0 ao Kaloum ("3-0 awarded"): vale o placar dado, que a tabela da fase final conta
- vitória sem placar (só o vencedor), do mandante — Ashanti GB ASM Sangarédi (2006-04-23): bt
- vitória sem placar (só o vencedor), do visitante — Horoya AC AS Kaloum Star (2006-04-23): lt
- vitória sem placar (só o vencedor), do visitante — Friguiagbé FC Hafia FC (2006-05-07): lt
- vitória sem placar (só o vencedor), do visitante — Simandou FC UC Kankan (2006-05-07): lt
- vitória sem placar (só o vencedor), do visitante — CI Kamsar Soumba FC (2006-05-07): lt
- decidido fora de campo — Milo FC de Kankan Fello Star (2006-05-07): awarded 0-2; Milo forfait
- vitória sem placar (só o vencedor), do mandante — CO Kakandé ASM Sangarédi (2006-05-07): bt
- vitória sem placar (só o vencedor), do visitante — Ashanti GB AS Kaloum Star (2006-05-07): lt
- vitória sem placar (só o vencedor), do visitante — Baraka SSG Gangan FC (2006-05-07): lt
- vitória sem placar (só o vencedor), do visitante — Etoile de Guinée Horoya AC (2006-05-07): lt
- vitória sem placar (só o vencedor), do mandante — Sifo FC Soumba FC (2006-05-11): bt
- vitória sem placar (só o vencedor), do mandante — AS Kaloum Star Gangan FC (2006-07-03): bt
- não jogado — Gangan FC ASM Sangarédi (2006-07-29): no ball to play!!!; data entre 29/07/2006 e 30/07/2006 (a página dá só o intervalo)
- decidido fora de campo — AS Kaloum Star Atlético Coléah (2006-11-08): awarded 3-0; 0-0, abd at 85'

### 2007

- a página só traz o 1º e o 2º da tabela final (AS Kaloum Star 62, Fello Star 57) e os rebaixados, 15º e 16º (Soumba FC e Sifo FC): ficam nessas posições (GUI1-002) e os outros 12 clubes vão para a lista dos que jogaram fora da classificação final (D-38)
- jogos incompletos (só os resultados que a página traz)
- vitória sem placar (só o vencedor), do mandante — Fello Star Atlético Coléah (2007-02-04): bt

### 2008

- a página só traz os três primeiros da tabela final (Fello Star 49, Horoya AC 45, CI Kamsar 45); os outros 9 clubes vão para a lista dos que jogaram fora da classificação final (D-38); rebaixados pela página ("Relegated: Club Olympique de Kankande and AS du Kaloum Star"), no fim, com a marca e a nota "posição desconhecida": CO Kakandé em 13º (o último na tabela de 3 de junho; a de 17 de junho põe o ASM Sangarédi em 13º, sem o resto) e AS Kaloum Star em 14º (excluído na 1ª rodada; os jogos dele foram anulados) (GUI1-001)
- jogos incompletos (só os resultados que a página traz)
- texto da página corrigido — guinea08, linha 41: a nota do COK x AS Kaloum Star continua na linha de baixo ("annulled; Kaloum excluded"): vai para a linha do jogo dela
- texto da página corrigido — guinea08, linha 42: (continuação da nota da linha de cima; sem isso o Horoya AC x Atlético Coléah saía anulado)
- ajustado — guinea08, linhas 169 a 174: "Round 18 [before May 11]": a data escrita não é a dos jogos (GUI1-012; ficavam em 11/05)
- jogos do AS Kaloum Star anulados: excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — CO Kakandé AS Kaloum Star (2008-03-01): awarded 3-0; Kaloum dns; annulled; Kaloum excluded; excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star Horoya AC (2008-03-05): Kaloum dns; Kaloum excluded; excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 1-1 ASFAG (s/d): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 0-0 Fello Star (2008-04-20): data incerta; excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 2-2 Fello Star (s/d): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- anulado — AS Kaloum Star 2-1 Hafia FC (s/d): excluído na 1ª rodada ("annulled; Kaloum excluded"; a tabela da rodada 2: "excluded"; a copa também: "AS Kaloum Star excluded") e rebaixado; os 4 jogos dele que a página traz depois, marcados "(?!)" (dois com o Fello Star em dois dias), ficam anulados com os outros
- vitória sem placar (só o vencedor), do mandante — Fello Star CO Kakandé (2008-07-06): bt

### 2008/09

- a classificação é a "Reported Final Table" (só os pontos e o saldo); a tabela com os números é a "based on known results", que a conferência usa: o Espoir de Labé fica com 1 gol sofrido a menos ("also reported" nos placares do clube; sem terceira fonte)
- texto da página corrigido — guinea09, linha 122: Espoir de Labé x AS Baraka Djoma, abandonado aos 88' com 0-1: "result stood" (o placar valeu, e a tabela da página conta o jogo)
- tabela publicada x jogos — guinea09:406: Espoir de Labé tabela [26, 8, 6, 12, 18, 24] jogos [26, 8, 6, 12, 18, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)

### 2009/10

- AS Baté Nafadji: 1 gol sofrido a mais nos jogos que na tabela (a página avisa: "missing goals of a number of matches"); sem terceira fonte
- tabela publicada x jogos — guinea2010:26: AS Baté Nafadji tabela [26, 9, 7, 10, 17, 17] jogos [26, 9, 7, 10, 17, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- vitória sem placar (só o vencedor), do mandante — Hafia FC Satellite FC de Conakry (s/d): bt
- vitória sem placar (só o vencedor), do mandante — Ashanti GB AS Baté Nafadji (s/d): bt
- vitória sem placar (só o vencedor), do mandante — ASM Sangarédi Etoile de Guinée (s/d): bt
- vitória sem placar (só o vencedor), do mandante — CI Kamsar Etoile de Guinée (s/d): bt
- vitória sem placar (só o vencedor), do mandante — Fello Star AS Kaloum Star (2010-03-18): bt
- vitória sem placar (só o vencedor), do visitante — Satellite FC de Conakry CI Kamsar (2010-03-24): lt
- vitória sem placar (só o vencedor), do mandante — ASM Sangarédi Atlético Coléah (2010-03-28): bt
- vitória sem placar (só o vencedor), do visitante — ASFAG Ashanti GB (s/d): lt
- vitória sem placar (só o vencedor), do mandante — Etoile de Guinée Fello Star (s/d): bt
- vitória sem placar (só o vencedor), do mandante — ASM Sangarédi ASFAG (s/d): bt
- vitória sem placar (só o vencedor), do visitante — Ashanti GB CI Kamsar (2010-06-16): lt
- vitória sem placar (só o vencedor), do mandante — ASFAG Horoya AC (s/d): bt
- vitória sem placar (só o vencedor), do visitante — Atlético Coléah Hafia FC (s/d): lt
- vitória sem placar (só o vencedor), do visitante — AS Kaloum Star ASFAG (s/d): lt
- vitória sem placar (só o vencedor), do visitante — ASM Sangarédi Ashanti GB (s/d): lt
- vitória sem placar (só o vencedor), do mandante — Satellite FC de Conakry AS Kaloum Star (s/d): bt
- vitória sem placar (só o vencedor), do mandante — AS Baté Nafadji Ashanti GB (s/d): bt
- vitória sem placar (só o vencedor), do mandante — Etoile de Guinée CI Kamsar (s/d): bt
- vitória sem placar (só o vencedor), do mandante — Hafia FC Ashanti GB (2010-07-11): bt
- vitória sem placar (só o vencedor), do mandante — ASM Sangarédi Horoya AC (2010-08-02): bt
- vitória sem placar (só o vencedor), do mandante — CI Kamsar Satellite FC de Conakry (s/d): bt
- vitória sem placar (só o vencedor), do mandante — Atlético Coléah ASM Sangarédi (s/d): bt

### 2010/11

- texto da página corrigido — guinea2011, linha 158: ASFAG x Ashanti GB: a página dá 1-2 "[or 0-1?]"; o 0-1 fecha com a tabela final dos dois clubes (18-16 e 19-17)
- decidido fora de campo — Ashanti GB Etoile de Guinée (2011-02-04): awarded 0-3; originally 0-0
- decidido fora de campo — Espoir de Labé AS Baté Nafadji (2011-04-17): awarded 0-3; originally 3-0
- abandonado/suspenso, sem valer — Espoir de Labé Atlético Coléah (2011-06-19): due to rain
- decidido fora de campo — Sankaran FC Fello Star (2011-07-03): awarded 3-0; Fello Star dns
- abandonado/suspenso, sem valer — Hafia FC Horoya AC (2011-08-14): abd at 1-1 due to rain; to replay
- decidido fora de campo — Fello Star FC Séquence (2011-08-14): awarded 3-0; Séquence dns

### 2011/12

- decidido fora de campo — Fello Star Satellite FC de Conakry (2011-12-25): awarded 3-0; originally 1-1; Satellite fielded ineligible player
- vitória sem placar (só o vencedor), do visitante — Satellite FC de Conakry Atlético Coléah (2012-04-07): lt
- vitória sem placar (só o vencedor), do mandante — AS Kaloum Star Hafia FC (2012-04-14): bt
- vitória sem placar (só o vencedor), do mandante — Atlético Coléah AS Baté Nafadji (s/d): bt
- vitória sem placar (só o vencedor), do mandante — AS Kaloum Star Santoba FC (2012-05-03): bt; also reported 1-1
- vitória sem placar (só o vencedor), do visitante — Santoba FC Fello Star (2012-05-16): lt
- vitória sem placar (só o vencedor), do visitante — Ashanti GB Satellite FC de Conakry (s/d): lt
- vitória sem placar (só o vencedor), do visitante — Santoba FC ASFAG (s/d): lt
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

- rebaixado o Flamme Olympique, 12º, que perdeu a repescagem para o Ashanti GB, 11º (2-0 em 03/08/2016; a página: "NB: Flamme Olympique relegated"); o jogo fica fora da tabela final, na fase "Desempate do rebaixamento" (GUI1-001)
- decidido fora de campo — Gangan FC CI Kamsar (2016-03-06): awarded 0-3, originally 3-0; Gangan fielded a suspended player (Bah Daouda)

### 2016/17

- decidido fora de campo — Gangan FC Horoya AC (2017-02-26): awarded 0-3; abandoned at 1-2 due to crowd trouble
- abandonado/suspenso, sem valer — Satellite FC de Conakry Wakriya AC (2017-05-21): abandoned at 0-1 in 28' due to rain
- abandonado/suspenso, sem valer — Gangan FC CI Kamsar (2017-05-27): abandoned at 2-1 in 75' due to rain
- abandonado/suspenso, sem valer — Horoya AC Fello Star (2017-08-01): abandoned at 0-0 in 55'

### 2017/18

- Hafia FC 3-2 Fello Star (03/12/2017) fica com o placar do campo: o "possibly later awarded 2-0" da página não é certo, e a tabela da RSSSF e a da Wikipédia en contam o 3-2 (Hafia 44-23, Fello Star 27-32); o Soccerway confirma o returno (Fello Star 0-2 Hafia FC, 14/04/2018). Com isso as duas linhas fecham (GUI1-008)
- corrigido — Hafia FC x Fello Star (2017-12-03): Hafia FC 3-2 Fello Star: o "possibly later awarded 2-0" não é certo; a tabela da RSSSF e a da Wikipédia en contam o 3-2 do campo (GUI1-008)

### 2018/19

- corrigido — Eléphant Coléah x AS Kaloum Star (2019-05-02): Eléphant Coléah x AS Kaloum Star (rodada 20, "[dates?]"): data do Soccerway, 02/05/2019 (GUI1-013)
- corrigido — ASFAG x Satellite FC de Conakry (2019-05-02): ASFAG x Satellite FC (rodada 20, "[dates?]"): data do Soccerway, 02/05/2019 (GUI1-013)

### 2019/20

- abandonado logo depois da metade; o líder, Horoya AC, foi à Champions League da CAF e é o campeão pela federação (a RSSSF, nota [*2]); a Wikipédia fr cita o presidente da LGFP ("aucun titre ne sera décerné", 30/04/2020), mas o palmarès da fr e a en contam o Horoya (decisão D-114 A)

### 2020/21

- abandonado/suspenso, sem valer — Académie SOAR Hafia FC (2021-06-06): abandoned at 1-0 in 18' due to heavy rain

### 2021/22

- decidido fora de campo — Horoya AC AS Kaloum Star (2022-04-20): awarded 3-0; abandoned at 1-0 in 70' due to crowd trouble

### 2022/23

- texto da página corrigido — guinea2023, linha 332: rodada 22: "Apr" é "May" (entre a rodada 21, até 20/05, e a 23, de 31/05; o Soccerway dá 26/05/2023)
- texto da página corrigido — guinea2023, linha 334: rodada 22: "Apr" é "May" (o Soccerway dá 27/05/2023)
- texto da página corrigido — guinea2023, linha 338: rodada 22: "Apr" é "May" (o Soccerway dá 28/05/2023)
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


# Campeonato Burquinense (1ª divisão) — coleta de dados

Gerado por `python coleta/bfa-1/importar.py`. Pacote em `data/coleta/bfa-1/pacote/`.

**Edições:** 64, de 1960/61 a 2025/26, como a lista de campeões da RSSSF (`burkfchamp.html`, "Number of Championships (63)") e as Wikipédias en e fr: 63 com campeão e a 2019/20 sem campeão (abandonada pela Covid-19). Temporadas pela página de cada ano da RSSSF, misturando ano civil (1962 a 1988, 1994 a 1997, 2000, 2001, 2002, 2007, 2013) e duas metades (1960/61, 1963/64, 1988/89 a 1992/93, 1997/98, 1998/99, 2002/03 a 2005/06, 2007/08 a 2011/12, 2013/14 em diante). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** começa em 1960/61 (a 1956/57, torneios regionais da era colonial, fica de fora); rótulos pela temporada real das páginas da RSSSF; a 2019/20 entra sem campeão, com os jogos e a tabela da interrupção; os anos só com o campeão entram sem jogos; 1997/98, 1998/99 e 2000 com o que a RSSSF tem; 2011/12 com os dois grupos e a fase final; USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc; a RSSSF é a fonte dos jogos e o ogol confere de 2014/15 em diante.

**Fora do pacote:** a 1956/57, 1981 e 1982 (sem campeonato), a 2026/27 (em andamento), a Coupe du Faso, a Supercoupe, a Coupe des Leaders, a 2ª e a 3ª divisões e os play-offs de acesso e de rebaixamento com os clubes da 2ª divisão (inclusive os de cota de Ouagadougou e de Bobo-Dioulasso, de 2004/05 a 2009/10).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 1997 só o campeão, a tabela ou a lista de participantes; 1997/98 com parte dos jogos; a temporada inteira de 1998/99 em diante, com resultados sem placar em 1998/99 e 2000); ogol (Liga da Burkina Faso: os jogos de 2014/15 a 2025/26, menos a 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, o palmarès do fr, e as tabelas dos artigos de temporada en e fr, 3ª fonte); gioscore (2ª fonte da 2025/26, conferido à mão na pesquisa de fontes de 25/12/2026: o ogol dessa temporada não é confiável).

**Pistas da pesquisa de fontes de 25/12/2026 (não aplicadas):** o gioscore tem também de 2016/17 a 2024/25 (para outra rodada de conferência); a lista `burkftops.html` da RSSSF traz os artilheiros de 13 anos que o pacote não tem, mas só ela (uma fonte): não entram (COD1-009).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/bfa-1/clubes_bfa.py`. Identidades conferidas na pesquisa de fontes de 25/12/2026: confirmadas o Majestic SC de Pô = o de Saponé (Burkina24, 11/12/2017) e o AS Kouritenga = AS Koupèla; com confiança média, ASFA-Yennenga = Jeanne d'Arc e USFA = ASFAN; a dúvida JC Boulkiende x Jeunesse Club (1997/98) fica para a revisão.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória, 2 por empate e 1 por derrota de 1988/89 a 1992/93). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols); jogo sem resultado na página ("---", "-", "ppd") fica de fora.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1960/61 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASF Bobo-Dioulasso | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | USFRAN | sem jogos (só o campeão) |
| 1963/64 | 2 | 1 (1) | 2 | 0 | 0 / 0 | USFRAN | jogos incompletos (só a ida da final; a volta: "Result not known") |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASF Bobo-Dioulasso | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Ouagadougou | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | USFRAN | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Forces Armées | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Forces Armées | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Forces Armées | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | RC Bobo-Dioulasso | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFA-Yennenga | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silures | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Ouagadougou | sem jogos (só o campeão) |
| 1984 | 5 | 0 (0) | 0 | 0 | 0 / 0 | US Forces Armées | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Forces Armées | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1988/89 | 14 | 0 (0) | 0 | 0 | 0 / 0 | ASFA-Yennenga | sem jogos (só a classificação incompleta) |
| 1989/90 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só a tabela final) |
| 1990/91 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só a tabela final) |
| 1991/92 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só a classificação incompleta) |
| 1992/93 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só a tabela final) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Filante de Ouagadougou | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASFA-Yennenga | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | RC Bobo-Dioulasso | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | RC Bobo-Dioulasso | sem jogos (só o campeão) |
| 1997/98 | 2 | 20 (20) | 58 | 0 | 0 / 0 | US Forces Armées | jogos incompletos (só os resultados que a página traz) |
| 1998/99 | 12 | 116 (116) | 288 | 0 | 0 / 0 | ASFA-Yennenga | jogos incompletos (só os resultados que a página traz) |
| 2000 | 12 | 123 (123) | 292 | 0 | 0 / 0 | US Forces Armées | jogos incompletos (só os resultados que a página traz) |
| 2001 | 12 | 132 (132) | 325 | 0 | 1 / 0 | Étoile Filante de Ouagadougou | pontos corridos |
| 2002 | 12 | 133 (133) | 276 | 0 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2002/03 | 12 | 132 (132) | 292 | 0 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2003/04 | 12 | 132 (132) | 268 | 0 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2004/05 | 14 | 182 (182) | 406 | 0 | 0 / 1 | Rail Club du Kadiogo | pontos corridos |
| 2005/06 | 14 | 183 (183) | 396 | 0 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2007 | 14 | 182 (182) | 293 | 0 | 1 / 0 | Commune FC | pontos corridos |
| 2007/08 | 14 | 182 (182) | 357 | 23 | 0 / 1 | Étoile Filante de Ouagadougou | pontos corridos |
| 2008/09 | 14 | 183 (183) | 308 | 32 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2009/10 | 14 | 182 (182) | 356 | 134 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2010/11 | 14 | 0 (0) | 0 | 0 | 0 / 0 | ASFA-Yennenga | sem jogos (só a tabela final) |
| 2011/12 | 20 | 236 (236) | 401 | 0 | 3 / 0 | ASFA-Yennenga | 2 grupos + fase final |
| 2013 | 16 | 240 (240) | 391 | 0 | 1 / 0 | ASFA-Yennenga | pontos corridos |
| 2013/14 | 16 | 240 (240) | 411 | 0 | 1 / 0 | Étoile Filante de Ouagadougou | pontos corridos |
| 2014/15 | 16 | 240 (240) | 393 | 0 | 1 / 0 | RC Bobo-Dioulasso | pontos corridos |
| 2015/16 | 16 | 240 (240) | 394 | 0 | 1 / 0 | Rail Club du Kadiogo | pontos corridos |
| 2016/17 | 16 | 242 (242) | 412 | 0 | 1 / 0 | Rail Club du Kadiogo | pontos corridos |
| 2017/18 | 16 | 241 (241) | 411 | 0 | 1 / 0 | ASF Bobo-Dioulasso | pontos corridos |
| 2018/19 | 16 | 240 (240) | 447 | 0 | 1 / 0 | Rahimo FC | pontos corridos |
| 2019/20 | 16 | 192 (192) | 382 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 18 | 306 (306) | 595 | 0 | 1 / 0 | AS Sonabel | pontos corridos |
| 2021/22 | 16 | 241 (241) | 420 | 0 | 1 / 0 | Rail Club du Kadiogo | pontos corridos |
| 2022/23 | 16 | 240 (240) | 427 | 0 | 1 / 0 | AS Douanes de Ouagadougou | pontos corridos |
| 2023/24 | 16 | 240 (240) | 415 | 0 | 1 / 0 | AS Douanes de Ouagadougou | pontos corridos |
| 2024/25 | 16 | 241 (241) | 446 | 0 | 1 / 0 | Rahimo FC | pontos corridos |
| 2025/26 | 16 | 240 (240) | 418 | 0 | 1 / 0 | Rahimo FC | pontos corridos |

## Conferência e correções, edição a edição

### 1960/61

- a RSSSF só traz o campeão (ASF Bobo-Dioulasso) e seis participantes de Bobo-Dioulasso (ASFB, Bobo Sport, USFRAN, Jeunesse Club, Modèle e RCB); a Wikipédia en chama a edição de "1961"

### 1962

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1963

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1963/64

- jogos incompletos (só a ida da final; a volta: "Result not known")
- a RSSSF só traz a ida da final (a volta: "Result not known") e o campeão (USFRAN)

### 1965

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1966

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1967

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1968

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1969

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1970

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1971

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1972

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1973

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1974

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1975

- a RSSSF só traz o campeão, com o placar "2-1 RC Kadiogo" ao lado (a lista não diz que jogo é esse: fica de fora)

### 1976

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1977

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1978

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1979

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1980

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1983

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1984

- a RSSSF só traz os pontos dos cinco primeiros ("Top Final Table"), e o 5º (Bobo Sport) aparece com 28, mais que o campeão (ASFAN, 24): a ordem é a da página; em agosto de 1984 o Alto Volta passou a chamar-se Burkina Faso

### 1985

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1986

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1987

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1988

- a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)

### 1988/89

- O "ASRAN (Ouagadougou)" é o Rail Club du Kadiogo ("Founded in 1967 as ASFRAN. In 1989 was renamed to RC Kadiogo", páginas de 2007/08 e 2008/09); a página diz que o ASRAN e o USFRAN não entraram em 1989/90 e dá o Rail Club Kadiogo como promovido: a revisão deve conferir a identidade.
- a RSSSF só traz os jogos e os pontos de cada clube (sem vitórias, empates, derrotas e gols)

### 1989/90

- O "BPS Bouloumpoukou" é o Bouloumpoukou FC ("BPS later known as BPFC"). A tabela não fecha nos gols ("NB: total goal difference -7", da própria página).
- a RSSSF só traz a tabela final, sem os jogos

### 1990/91

- O "AS Forces Armees Ouagadougou (ASFA)", 10º e rebaixado, é o US Forces Armées (o ASFA-Yennenga é o 5º). A tabela não fecha nos gols por 1 ("NB: total GD -1", da própria página).
- a RSSSF só traz a tabela final, sem os jogos; o ASF Bobo-Dioulasso, último, ficou na 1ª divisão ("Apparently, ASFB were allowed to remain in the first division")

### 1991/92

- a RSSSF só traz os jogos e os pontos de cada clube (e o saldo dos dois primeiros, empatados com 53: Etoile Filante +26, ASFA-Yennenga +22)

### 1992/93

- a RSSSF só traz a tabela final, sem os jogos

### 1994

- a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; rebaixados: USFRAN, Espérance de Ouagadougou e Bobo Sport

### 1995

- a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; rebaixados: Jeunesse Club de Bobo-Dioulasso e FC Boulgou

### 1996

- a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; o RC Kadiogo em 5º; rebaixados: Stade Yatenga e USFRAN

### 1997

- a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; o RC Kadiogo em 5º; os rebaixados não são conhecidos ("may have included AS Maya")

### 1997/98

- O campeão é o USFA (o "Top Final Table": 1. USFA, 2. Etoile Filante); a lista e a Wikipédia en dizem USFAN, o mesmo clube ("USFA [includes ASFAN and USFAN]"). Na poule B, o "Bongo Sports (Bobo-Dioulasso)" da tabela ("Bongo" nos jogos) é o Bobo Sport e o "JC Boulkiende (Koudougou)" é o "JCB" dos jogos; na poule A, "UFSA" é o USFA (ver clubes_bfa.py). Dois jogos do torneio final empatados foram decididos nos pênaltis ("ASFB won on pen", "USFA 6-5 on pen"): ficam como empate.
- O vice (Etoile Filante) é deduzido pela vaga na Copa da CAF: a versão de 2003 da página dizia "Apparently USFA won the title and Etoile Filante qualified for the CAF Cup (so finished second)", e a página da Copa da CAF de 1999 da RSSSF (afcup99) tem o Etoile Filante; não há tabela final completa que o confirme.
- Para a revisão: o "JC Boulkiende (Koudougou)" da poule B ("JCB" nos jogos) pode ser o Jeunesse Club de Bobo-Dioulasso, o "JCB" dos outros anos; nenhuma fonte achada na pesquisa de 25/12/2026 decide (fica o JC Boulkiende, como a tabela da página).
- Pesquisa de fontes de 25/12/2026: nenhuma fonte com os jogos que faltam (só a 9ª rodada das poules e quatro rodadas do torneio final); fica como está.
- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a 9ª rodada das duas poules (de 14) e as rodadas 3, 6, 7 e 8 do torneio final de 6 (de 10), as tabelas depois delas, só com os pontos, e o topo da tabela final (1. USFA, 2. Etoile Filante); a lista e a Wikipédia en chamam o campeão de USFAN

### 1998/99

- O "USC Ouagadougou" da tabela ("USCO" nos jogos) é o US Comoé: os 12 de 2000 são os de 1998/99 sem o Boulgou (rebaixado) e com o US Ouagadougou (promovido), e a tabela de 2000 dá "US de la Comoé (Banfora) [USCO]". O play-off de rebaixamento do Jeunesse Club com o Olympic de Pô ("JCB bt Pô"; o JCB ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- Pesquisa de fontes de 25/12/2026: a página não fecha (jogos sem resultado ou só com o vencedor) e nenhuma fonte traz os jogos que faltam; a classificação continua a tabela final da página; fica como está.
- jogos incompletos (só os resultados que a página traz)
- a página tem as 22 rodadas, mas uns 20 jogos sem resultado ("---", adiados) e uns poucos só com o vencedor; a classificação é a tabela final da página
- W.O./pontos para o visitante — Boulgou FC US Forces Armées (1999-02-14): lt; by 4 or 5 goals
- W.O./pontos para o visitante — Étoile Filante de Ouagadougou ASF Bobo-Dioulasso (1999-03-21): lt; won by ASFB by 3 or 4 goals
- W.O./pontos para o visitante — US Forces Armées Étoile Filante de Ouagadougou (1999-04-18): lt; by 1 or 2 goals
- W.O./pontos para o mandante — Santos FC Boulgou FC (1999-07-14): bt
- W.O./pontos para o visitante — USFRAN Rail Club du Kadiogo (1999-07-14): lt
- W.O./pontos para o mandante — US Comoé Jeunesse Club de Bobo-Dioulasso (1999-07-14): bt

### 2000

- A Wikipédia fr chama o campeão de USFAN (o mesmo USFA). O play-off de acesso do US Comoé (11º) com o Olympic de Pô ("Olympic won 2nd leg and promotion") fica de fora (com clubes da 2ª divisão, como o acesso). O US Comoé e o Jeunesse Club (12º) caíram (nenhum dos dois está na 2001).
- Pesquisa de fontes de 25/12/2026: a página não fecha (jogos sem resultado ou só com o vencedor, tabela final incompleta) e nenhuma fonte traz os jogos que faltam; a classificação continua a tabela final da página; fica como está.
- jogos incompletos (só os resultados que a página traz)
- a página tem as 22 rodadas, mas uns 25 jogos sem resultado ("-") ou só com o vencedor; a tabela final da página está incompleta (sem os números do 5º ao 7º e do 12º), e a classificação é ela; a tabela depois da 19ª rodada é completa
- tabela burkf00:168 fora da conferência: tabela depois da 19ª rodada (de 22): não é a final
- tabela burkf00:207 fora da conferência: linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)
- tabela burkf00:209 fora da conferência: linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)
- W.O./pontos para o mandante — ASF Bobo-Dioulasso Santos FC (2000-02-27): awarded to ASFB, originally 0-2
- W.O./pontos para o mandante — Étoile Filante de Ouagadougou ASEC Koudougou (2000-04-30): bt
- W.O./pontos para o visitante — US Comoé USFRAN (2000-04-30): lt
- W.O./pontos para o visitante — Jeunesse Club de Bobo-Dioulasso US Comoé (2000-05-07): lt
- W.O./pontos para o visitante — Santos FC US Comoé (2000-05-10): lt
- W.O./pontos para o mandante — ASF Bobo-Dioulasso RC Bobo-Dioulasso (2000-05-10): bt
- W.O./pontos para o mandante — US Ouagadougou Rail Club du Kadiogo (2000-05-10): bt
- W.O./pontos para o mandante — USFRAN Jeunesse Club de Bobo-Dioulasso (2000-05-10): bt
- W.O./pontos para o mandante — Jeunesse Club de Bobo-Dioulasso Santos FC (2000-05-14): bt
- W.O./pontos para o visitante — Rail Club du Kadiogo ASEC Koudougou (2000-05-14): lt
- W.O./pontos para o mandante — ASF Bobo-Dioulasso USFRAN (2000-05-14): bt
- W.O./pontos para o visitante — ASEC Koudougou Santos FC (2000-07-02): lt
- W.O./pontos para o mandante — RC Bobo-Dioulasso Jeunesse Club de Bobo-Dioulasso (2000-07-02): bt
- W.O./pontos para o mandante — US Forces Armées USFRAN (2000-07-02): bt
- W.O./pontos para o mandante — ASF Bobo-Dioulasso US Comoé (2000-08-02): bt
- W.O./pontos para o mandante — RC Bobo-Dioulasso ASEC Koudougou (2000-08-06): bt
- W.O./pontos para o mandante — US Comoé Jeunesse Club de Bobo-Dioulasso (2000-08-06): bt
- W.O./pontos para o visitante — US Ouagadougou ASFA-Yennenga (2000-08-09): lt
- W.O./pontos para o visitante — ASEC Koudougou ASFA-Yennenga (2000-08-17): lt
- W.O./pontos para o mandante — ASEC Koudougou Rail Club du Kadiogo (2000-08-20): bt; by 1

### 2001

- O play-off de rebaixamento do ASEC Koudougou (11º; o ASECK ficou: está na 2002) fica de fora (com clubes da 2ª divisão, como o acesso).
- a temporada foi de dezembro de 2000 a junho de 2001 (a RSSSF a chama de 2001)
- W.O./pontos para o mandante — RC Bobo-Dioulasso US Forces Armées (2001-02-18): bt; by 3 goals?
- W.O./pontos para o mandante — Olympic du Nahouri RC Bobo-Dioulasso (2001-02-27): bt; awarded without goals?
- W.O./pontos para o mandante — US Forces Armées Kiko FC (2001-02-27): bt; by 4 goals?
- W.O./pontos para o visitante — Rail Club du Kadiogo Santos FC (2001-02-27): lt; by 1 or 2 goals?

### 2002

- O play-off de acesso do US Comoé (11º) com o AS Sonabel ("USCO remained in 1st division") fica de fora (com clubes da 2ª divisão, como o acesso).
- abandonado/suspenso, sem valer — US Comoé RC Bobo-Dioulasso (2002-08-17): abandoned in 87' at 1-2 (or 0-1?) due to rain
- decidido fora de campo — US Comoé RC Bobo-Dioulasso (s/d): replay; RCB dns; awarded 3-0?; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Olympic du Nahouri Santos FC (2002-09-21): awarded 0-0 loss against both, originally 2-2

### 2002/03

- O play-off de acesso do US Comoé (11º) com o Olympic Nahouri (o acesso do Olympic foi anulado num protesto do USCO, que ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- decidido fora de campo — RC Bobo-Dioulasso US Forces Armées (2002-11-30): awarded 1-0, originally 1-2
- decidido fora de campo — Étoile Filante de Ouagadougou ASF Bobo-Dioulasso (2003-04-19): awarded 3-0; ASFB dns after one of their players died last week; their request for a postponement was rejected by the Burkinabe FA

### 2003/04

- O play-off de acesso do US Comoé (11º) com o ASEC Koudougou (três jogos; o USCO ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- Artilheiros (decisão do Guilherme, 26/12/2026): os dois da RSSSF (burkf04 e burkftops: "Hyacinthe Hermann P. Ouédraogo (USO) and Mamadou Kanté (ASFA-Y) 13 goals"). A 2ª fonte (national-football-teams) confirma o Ouédraogo, do US Ouagadougou, e os 13 gols; o Kanté, com 13, está também na caixa do artigo fr da temporada, que dá o Jonathan Pitroipa no lugar do Ouédraogo.

### 2004/05

- Divergência que fica: a linha do ASEC Koudougou na tabela tem 41 gols contra e a soma dos jogos dá 39; todas as outras linhas fecham com os jogos, e a tabela não fecha nos gols (406 pró, 408 contra): erro na linha da tabela da RSSSF (a Wikipédia fr a copia). O play-off da cota de Bobo-Dioulasso (Jeunesse Club x AS Maya, três jogos; o JCB ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- Pesquisa de fontes de 25/12/2026: nenhuma fonte dos jogos além da RSSSF para achar o jogo dos 2 gols contra do ASEC Koudougou; fica como está.
- tabela publicada x jogos — burkf05:18: ASEC Koudougou tabela [26, 3, 10, 13, 12, 41] jogos [26, 3, 10, 13, 12, 39] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — ASEC Koudougou RC Bobo-Dioulasso (2005-02-27): awarded 0-3; originally 1-1; ASEC-K fielded ineligible player
- decidido fora de campo — Rail Club du Kadiogo USFRAN (2005-06-04): awarded 3-0; originally 0-0

### 2005/06

- O USFRAN (13º) foi ao play-off da cota de Bobo-Dioulasso, que não está na página, e jogou a 2ª divisão em 2007 ("USFRAN won the second level promotion playoff"): rebaixado.
- corrigido — ASFA-Yennenga x Étoile Filante de Ouagadougou (2006-05-28): jogo abandonado pelos jogadores do Etoile Filante no 0-0, aos 90+3', e dado ao ASFA-Yennenga por 1-0 (a tabela conta o 1-0 nas linhas dos dois)
- decidido fora de campo — Rail Club du Kadiogo Étoile Filante de Ouagadougou (2006-01-14): awarded 0-3; originally 1-1; RCK fielded ineligible player Balamoussa Traoré
- abandonado/suspenso, sem valer — RC Bobo-Dioulasso Rail Club du Kadiogo (2006-05-14): 0-3 at 75' rained off; to replay
- decidido fora de campo — ASFA-Yennenga Étoile Filante de Ouagadougou (2006-05-28): awarded 1-0; EFO players abd 0-0 at 90+3'

### 2007

- A página diz que outras fontes dão 32 pontos ao Santos e 23 ao US Comoé; a tabela da página (33 e 22) fecha com os jogos: fica ela. O Santos, 8º dos clubes de Ouagadougou, caiu direto pela cota da cidade; o ASEC Koudougou, último, também. O play-off da cota de Bobo-Dioulasso (Bobo Sport x USFRAN; o Bobo Sport ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- tabela burkf07:357 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral; a linha do 5º vem com vírgula ("5,AS de la SONABEL")
- tabela burkf07:362 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- tabela burkf07:373 fora da conferência: tabela só com os clubes de fora de Ouagadougou ("Rest-Table"), tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- decidido fora de campo — ASEC Koudougou ASFA-Yennenga (2007-03-10): awarded 0-3; originally 1-0; ASECK fielded ineligible player
- decidido fora de campo — ASEC Koudougou AS Sonabel (2007-05-20): awarded 0-3; originally 1-0

### 2007/08

- As linhas do US Forces Armées (9-9-8, 35 pontos) e do Rail Club du Kadiogo (7-10-9, 32) não fecham com os próprios pontos; os jogos dão 9-8-9 e 7-11-8, que fecham com os 35 e os 32: erro nas colunas da tabela (a classificação usa os números dos jogos). O AS Sonabel, pior dos clubes de Ouagadougou, caiu pela cota da cidade. O play-off da cota de Bobo-Dioulasso (Jeunesse Club x Bobo Sport; o Bobo Sport ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- Pesquisa de fontes de 25/12/2026: nenhuma outra tabela da temporada para conferir as colunas do US Forces Armées e do Rail Club du Kadiogo; fica como está.
- tabela publicada x jogos — burkf08:51: US Forces Armées tabela [26, 9, 9, 8, 24, 20] jogos [26, 9, 8, 9, 24, 20] — os pontos da linha fecham com as vitórias e os empates dos jogos, não com os da linha: erro de digitação nas colunas da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — burkf08:51: Rail Club du Kadiogo tabela [26, 7, 10, 9, 20, 20] jogos [26, 7, 11, 8, 20, 20] — os pontos da linha fecham com as vitórias e os empates dos jogos, não com os da linha: erro de digitação nas colunas da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela burkf08:72 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- tabela burkf08:397 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral (repetida no fim da página)
- decidido fora de campo — Boulgou FC ASFA-Yennenga (2008-02-16): awarded 0-3; originally 0-0

### 2008/09

- O US Ouagadougou, pior dos clubes de Ouagadougou, caiu pela cota da cidade, e o Commune FC perdeu o play-off de Ouagadougou ("AS Sonabel promoted, CF Ouagadougou relegated"). O play-off de Ouagadougou (Commune FC x AS Sonabel) fica de fora (com clubes da 2ª divisão, como o acesso).
- tabela burkf09:78 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral; nela o Rail Club du Kadiogo tem 11-12-3, 21-13 e 45 pontos, e na geral 10-13-3, 20-13 e 43, como os jogos
- tabela burkf09:414 fora da conferência: tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral (repetida no fim da página)
- abandonado/suspenso, sem valer — Sourou Sport Rail Club du Kadiogo (2009-05-16): abandoned at 1-0 due to rain

### 2009/10

- US Comoé x Etoile Filante (15/5/2010) foi dado ao US Comoé por 2-0 (o 0-2 foi o do campo): ver CORRIGE. O Rail Club du Kadiogo, pior dos clubes de Ouagadougou (5º), perdeu o play-off da cidade ("USO promoted, RCK relegated"), que fica de fora.
- corrigido — US Comoé x Étoile Filante de Ouagadougou (2010-05-15): jogo dado ao US Comoé por 2-0 ("apparently awarded; reported 0-2": o 0-2 é o do campo); a tabela conta o 2-0 nas linhas dos dois
- W.O./pontos para o visitante — Sourou Sport AS Maya (2010-06-23): lt; by 1 goal; data incerta
- W.O./pontos para o mandante — ASFA-Yennenga Sama Sport (2010-06-23): bt; by 3 goals?; data incerta
- decidido fora de campo — US Comoé 2-0 Étoile Filante de Ouagadougou (2010-05-15): apparently awarded; reported 0-2

### 2010/11

- a RSSSF só traz a tabela final, sem os jogos; ninguém caiu ("no relegation as championship is extended to 20 clubs (in 2 groups of 10)")

### 2011/12

- A decisão do Guilherme (opção A) supunha os grupos regionais só com a tabela; a página traz também a tabela de confrontos de cada grupo, e os 180 jogos entram (sem datas nem rodadas; as tabelas dos dois grupos fecham com eles). A tabela de confrontos da Super Division repete os jogos das rodadas, que valem.
- os grupos A (com os clubes de Ouagadougou) e B (com os de Bobo-Dioulasso) da primeira fase só com a tabela de confrontos (sem datas nem rodadas); a fase final ("Super Division") com os 4 primeiros de cada grupo, em turno e returno

### 2013

- decidido fora de campo — AS Sonabel ASFA-Yennenga (2013-03-09): awarded 0-1; originally 1-1, Sonabel fielded ineligible player
- decidido fora de campo — US Forces Armées Rail Club du Kadiogo (2013-05-30): awarded 1-0; RCK walked off at 1-0 in 74' citing heavy rain

### 2013/14

- decidido fora de campo — ASF Bobo-Dioulasso ASFA-Yennenga (2014-03-16): awarded 2-0, originally 0-0
- decidido fora de campo — US Yatenga Majestic SC (2014-04-27): awarded 0-2, match abandoned at 1-0
- decidido fora de campo — Étoile Filante de Ouagadougou Bobo Sport (2014-06-15): awarded 2-0, originally 0-1

### 2014/15

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Majestic SC x Rail Club du Kadiogo e Etoile Filante x US Ouagadougou, que o ogol chama de "Ouagadougou"); fica o mando da RSSSF.
- O ogol dá a AS Sonabel x KOZAF (1-0) a data 28/12/2015, um ano depois da da RSSSF (28/12/2014): o jogo fica sem par no ogol.
- ogol: 237 jogos casados (edição 93155 do ogol, 240 jogos)
- decidido fora de campo — KOZAF Étoile Filante de Ouagadougou (2015-03-29): awarded 0-2; originally 2-2, KOZAF fielded ineligible player
- decidido fora de campo — Canon du Sud Étoile Filante de Ouagadougou (2015-05-03): awarded 0-2; originally 0-0, Canon du Sud fielded ineligible player

### 2015/16

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (os dois turnos de US Forces Armées x Majestic SC); fica o mando da RSSSF.
- O ogol dá como adiados ("ADI", 14/5/2016) três jogos que a RSSSF tem, com placar, em 25/5/2016 (Bouloumpoukou x RC Bobo-Dioulasso, Majestic x AS Sonabel e US Comoé x Rail Club du Kadiogo): fica a RSSSF.
- ogol: 235 jogos casados (edição 93169 do ogol, 240 jogos)
- placar diferente no ogol — Bouloumpoukou FC x AJEB (2016-01-02): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Bouloumpoukou FC x KOZAF (2016-04-30): RSSSF 0-0, ogol 3-3; fica o da RSSSF
- data diferente no ogol — Santos FC x US Yatenga: RSSSF 2016-05-24, ogol 2016-05-14; fica a da RSSSF
- data diferente no ogol — ASFA-Yennenga x ASF Bobo-Dioulasso: RSSSF 2016-05-24, ogol 2016-05-14; fica a da RSSSF
- data diferente no ogol — Étoile Filante de Ouagadougou x Bankuy Sport: RSSSF 2016-05-23, ogol 2016-05-14; fica a da RSSSF
- data diferente no ogol — KOZAF x US Forces Armées: RSSSF 2016-05-25, ogol 2016-05-15; fica a da RSSSF
- data diferente no ogol — Rail Club du Kadiogo x KOZAF: RSSSF 2016-06-25, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — AS Sonabel x Bouloumpoukou FC: RSSSF 2016-06-25, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — ASF Bobo-Dioulasso x Santos FC: RSSSF 2016-06-25, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — US Yatenga x ASFA-Yennenga: RSSSF 2016-06-25, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — US Forces Armées x US Comoé: RSSSF 2016-06-26, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — RC Bobo-Dioulasso x Majestic SC: RSSSF 2016-06-26, ogol 2016-07-17; fica a da RSSSF
- data diferente no ogol — Étoile Filante de Ouagadougou x US Ouagadougou: RSSSF 2016-06-26, ogol 2016-07-17; fica a da RSSSF
- decidido fora de campo — US Yatenga Rail Club du Kadiogo (2016-01-02): awarded 0-1 on Jan 6; abandoned at 1-0 in 90' after USY fans attacked referee who had awarded RCK a penalty

### 2016/17

- RC Bobo-Dioulasso x Santos FC (19/5/2017): vitória dada ao Santos, com os gols do campo (1-0 para o RC Bobo) mantidos, como a tabela conta: ver CORRIGE. O ogol dá outro placar em dois jogos (Rahimo x ASFA-Yennenga e Majestic x US Forces Armées, o resultado oposto); a tabela da RSSSF fecha com os da RSSSF: fica a RSSSF.
- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AJEB x Majestic SC); fica o mando da RSSSF.
- ogol: 239 jogos casados (edição 105645 do ogol, 240 jogos)
- corrigido — RC Bobo-Dioulasso x Santos FC (2017-05-19): vitória dada ao Santos FC com o placar do campo (1-0 para o RC Bobo-Dioulasso) mantido ("awarded as win to Santos but original score of 1-0 apparently stood"); a tabela conta assim
- placar diferente no ogol — Rahimo FC x ASFA-Yennenga (2017-03-31): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Majestic SC x US Forces Armées (2017-07-30): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- abandonado/suspenso, sem valer — US Ouagadougou RC Bobo-Dioulasso (2017-04-07): abandoned after 10' due to darkness
- abandonado/suspenso, sem valer — AS Sonabel AS Police de Ouagadougou (2017-04-22): abandoned due to power failure (SONABEL represent an electricity company!)
- W.O./pontos para o visitante — RC Bobo-Dioulasso Santos FC (2017-05-19): awarded as win to Santos but original score of 1-0 apparently stood

### 2017/18

- ogol: 240 jogos casados (edição 125150 do ogol, 240 jogos)
- data diferente no ogol — Salitas FC x AS Police de Ouagadougou: RSSSF 2018-02-04, ogol 2018-01-04; fica a da RSSSF
- abandonado/suspenso, sem valer — US Comoé Majestic SC (2018-04-07): abandoned at 0-1 in 60' due to rain

### 2018/19

- O ogol dá outra data, de 11 dias a dois meses antes, a seis jogos do Salitas FC (as datas marcadas de jogos adiados): fica a data da RSSSF.
- ogol: 240 jogos casados (edição 133899 do ogol, 240 jogos)
- data diferente no ogol — Salitas FC x AS Police de Ouagadougou: RSSSF 2018-12-26, ogol 2018-12-15; fica a da RSSSF
- data diferente no ogol — AS Police de Ouagadougou x Salitas FC: RSSSF 2019-04-03, ogol 2019-02-02; fica a da RSSSF
- data diferente no ogol — Salitas FC x Étoile Filante de Ouagadougou: RSSSF 2019-03-06, ogol 2019-02-23; fica a da RSSSF
- data diferente no ogol — Salitas FC x ASF Bobo-Dioulasso: RSSSF 2019-05-01, ogol 2019-03-02; fica a da RSSSF
- data diferente no ogol — ASFA-Yennenga x Salitas FC: RSSSF 2019-03-24, ogol 2019-03-09; fica a da RSSSF
- data diferente no ogol — ASEC Koudougou x Salitas FC: RSSSF 2019-04-17, ogol 2019-03-16; fica a da RSSSF

### 2019/20

- temporada abandonada pela Covid-19 depois de 24 de 30 rodadas, sem campeão nem rebaixados ("league abandoned on 4 May; no champions declared and no clubs relegated"; a federação anulou o campeonato em 5/5/2020, pela Wikipédia fr); a classificação é a tabela da interrupção

### 2020/21

- O jogo ASF Bobo-Dioulasso x Salitas FC foi dado como derrota por 0-3 para os dois ("neither club showed"): a tabela conta um jogo, uma derrota e 3 gols contra para cada um ("NB: two more losses than wins and overall goal difference -6").
- ogol: 306 jogos casados (edição 150101 do ogol, 306 jogos)
- decidido fora de campo — AS Police de Ouagadougou Rahimo FC (2020-09-18): awarded 3-0, Rahimo dns
- decidido fora de campo — ASFA-Yennenga Royal FC (2020-09-19): awarded 0-3, ASFA/Y dns
- decidido fora de campo — ASF Bobo-Dioulasso Salitas FC (2020-09-19): awarded 0-3 against both, neither club showed
- decidido fora de campo — AS Douanes de Ouagadougou Majestic SC (2020-09-19): awarded 3-0, Majestic dns
- decidido fora de campo — Étoile Filante de Ouagadougou US Forces Armées (2020-09-19): awarded 0-3, Etoile Filante dns
- decidido fora de campo — KOZAF US Ouagadougou (2020-09-20): awarded 0-3, KOZAF dns
- decidido fora de campo — ASFA-Yennenga Rahimo FC (2020-12-23): awarded 1-0; originally 0-0, Rahimo fielded suspended player (Abdoul Karim Komi)
- decidido fora de campo — Étoile Filante de Ouagadougou AS Sonabel (2021-05-15): awarded 0-3; abandoned at 0-2 in 78' due to injury of assistant referee hit by projectile

### 2021/22

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 13 jogos (quase todos do turno, de outubro de 2021 a janeiro de 2022); fica o mando da RSSSF.
- O ogol tem outro placar em seis jogos da última rodada (21/5/2022); a tabela da RSSSF fecha com os placares da RSSSF: fica a RSSSF.
- ogol: 227 jogos casados (edição 159966 do ogol, 240 jogos)
- placar diferente no ogol — AS Police de Ouagadougou x AS Douanes de Ouagadougou (2022-05-21): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — AS Sonabel x ASEC Koudougou (2022-05-21): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — ASF Bobo-Dioulasso x ASFA-Yennenga (2022-05-21): RSSSF 1-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Majestic SC x Kiko FC (2022-05-21): RSSSF 2-0, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Salitas FC x Royal FC (2022-05-21): RSSSF 3-0, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Vitesse FC x US Forces Armées (2022-05-21): RSSSF 1-0, ogol 3-3; fica o da RSSSF
- não jogado — Royal FC AS Koupèla (2021-11-29): not played due to colour clash shirts
- decidido fora de campo — AS Douanes de Ouagadougou AS Koupèla (2022-04-15): awarded 1-0; originally 1-1 but AS Koupela fielded a suspended player (Ibrahim Ouedraogo)

### 2022/23

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (da última rodada); fica o mando da RSSSF.
- Em cinco jogos da última rodada (31/3 a 2/4/2023) o ogol troca os dois clubes e deixa o placar na mesma ordem (o resultado fica o oposto); a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- ogol: 232 jogos casados (edição 167507 do ogol, 240 jogos)
- decidido fora de campo — AS Douanes de Ouagadougou ASEC Koudougou (2023-02-24): awarded 3-0, ASECK forfeited

### 2023/24

- O ogol dá outra data, cerca de um mês antes, a onze jogos (as datas marcadas de jogos adiados) e 0-0 a dois jogos de fevereiro de 2024 que a RSSSF tem com outro placar; a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- ogol: 240 jogos casados (edição 176493 do ogol, 240 jogos)
- placar diferente no ogol — AS Douanes de Ouagadougou x Rail Club du Kadiogo (2024-02-08): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — KOZAF x Étoile Filante de Ouagadougou (2024-02-09): RSSSF 2-3, ogol 0-0; fica o da RSSSF
- data diferente no ogol — AS Douanes de Ouagadougou x Sporting des Cascades: RSSSF 2023-10-17, ogol 2023-09-16; fica a da RSSSF
- data diferente no ogol — ASF Bobo-Dioulasso x Étoile Filante de Ouagadougou: RSSSF 2023-10-17, ogol 2023-09-17; fica a da RSSSF
- data diferente no ogol — US Forces Armées x Étoile Filante de Ouagadougou: RSSSF 2023-10-25, ogol 2023-09-29; fica a da RSSSF
- data diferente no ogol — KOZAF x AS Sonabel: RSSSF 2024-05-17, ogol 2024-04-05; fica a da RSSSF
- data diferente no ogol — ASF Bobo-Dioulasso x Vitesse FC: RSSSF 2024-05-18, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — Majestic SC x Sporting des Cascades: RSSSF 2024-05-18, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — US Forces Armées x ASFA-Yennenga: RSSSF 2024-05-19, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — ASEC Koudougou x Royal FC: RSSSF 2024-05-18, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — Rail Club du Kadiogo x Étoile Filante de Ouagadougou: RSSSF 2024-05-18, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — Rahimo FC x RC Bobo-Dioulasso: RSSSF 2024-05-17, ogol 2024-04-07; fica a da RSSSF
- data diferente no ogol — AS Douanes de Ouagadougou x Salitas FC: RSSSF 2024-05-17, ogol 2024-04-07; fica a da RSSSF

### 2024/25

- O ogol tem outro placar em sete jogos (seis deles 0-0 em novembro de 2024, provavelmente sem o resultado); a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- ogol: 240 jogos casados (edição 191189 do ogol, 240 jogos)
- placar diferente no ogol — US Comoé x Vitesse FC (2024-11-20): RSSSF 0-7, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASEC Koudougou x RC Bobo-Dioulasso (2024-11-20): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Majestic SC x ASEC Koudougou (2024-11-23): RSSSF 3-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — US Comoé x Majestic SC (2024-11-27): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASEC Koudougou x Sporting des Cascades (2024-11-27): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Réal du Faso x Rahimo FC (2024-11-27): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Vitesse FC x Majestic SC (2025-03-29): RSSSF 0-1, ogol 0-2; fica o da RSSSF
- decidido fora de campo — AS Sonabel Sporting des Cascades (2025-03-29): awarded 0-1; originally 0-0, Sonabel fielded suspended player
- não jogado — AS Sonabel US Forces Armées (2025-05-10): not played due to colour clash shirts; award of 3-0 revoked and refixtured
- não jogado — AS Sonabel US Forces Armées (2025-06-14): Sonabel dns claiming the contracts of 18 of their players had finished on May 31

### 2025/26

- O Etoile Filante (14º) perdeu o play-off de rebaixamento para o US Comoé, da 2ª divisão, e caiu; o AS Sonabel (13º) ganhou o dele. O play-off (Etoile Filante x US Comoé e AS Sonabel x KOZAF) fica de fora (com clubes da 2ª divisão, como o acesso).
- O ogol desta temporada não serve de 2ª fonte para boa parte do returno: só 189 dos 240 jogos casam; o ogol troca o mando em 6 jogos, troca os dois clubes deixando o placar na mesma ordem em 16 (o resultado fica o oposto) e tem outros jogos ou outros placares nos demais; a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF. O ogol de 2025/26 não é confiável.
- 2ª fonte desta temporada: o gioscore (gioscore.com, Burkina Faso Premier League, season=26540; pesquisa de fontes de 25/12/2026), conferido à mão: a tabela final é idêntica à da RSSSF nas 16 linhas e 232 dos 235 jogos são iguais. Das diferenças, US Forces Armées x AS Sonabel (rodada 10) passa a 24/11/2025, a data do ogol e do gioscore (ver CORRIGE); ASFA-Yennenga x ASF Bobo-Dioulasso fica em 25/10 (RSSSF e ogol; o gioscore dá 24/10).
- ogol: 189 jogos casados (edição 205888 do ogol, 241 jogos)
- corrigido — US Forces Armées x AS Sonabel (2025-11-24): data de 23/11/2025 (a do "[Nov 23]" da página) trocada por 24/11/2025, a do ogol e a do gioscore (pesquisa de fontes de 25/12/2026)
- data diferente no ogol — Étoile Filante de Ouagadougou x ASF Bobo-Dioulasso: RSSSF 2026-04-18, ogol 2026-04-10; fica a da RSSSF
- placar diferente no ogol — Rail Club du Kadiogo x Salitas FC (2026-04-19): RSSSF 4-1, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Rail Club du Kadiogo x Salitas FC: RSSSF 2026-04-19, ogol 2026-04-10; fica a da RSSSF
- placar diferente no ogol — Réal du Faso x Vitesse FC (2026-04-18): RSSSF 1-2, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Réal du Faso x Vitesse FC: RSSSF 2026-04-18, ogol 2026-04-11; fica a da RSSSF
- data diferente no ogol — ASFA-Yennenga x Sporting des Cascades: RSSSF 2026-04-17, ogol 2026-04-12; fica a da RSSSF
- placar diferente no ogol — US Forces Armées x Rahimo FC (2026-04-19): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — US Forces Armées x Rahimo FC: RSSSF 2026-04-19, ogol 2026-04-12; fica a da RSSSF
- data diferente no ogol — Majestic SC x CFFEB: RSSSF 2026-04-18, ogol 2026-04-12; fica a da RSSSF
- placar diferente no ogol — RC Bobo-Dioulasso x AS Sonabel (2026-04-18): RSSSF 1-0, ogol 1-2; fica o da RSSSF
- data diferente no ogol — RC Bobo-Dioulasso x AS Sonabel: RSSSF 2026-04-18, ogol 2026-04-12; fica a da RSSSF


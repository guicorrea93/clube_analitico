# Campeonato Djibutiano (1ª divisão) — coleta de dados

Gerado por `python coleta/dji-1/importar.py`. Pacote em `data/coleta/dji-1/pacote/`.

**Edições:** 36, de 1987 a 2025/26, como a lista de campeões da RSSSF (`djichamp.html`, "Number of Known Titles (36; since 1987)"): todas com campeão. Temporadas: ano civil em 1987, 1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 em diante. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Decisões do Guilherme (24/12, opção A em todas):** os campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS Boreh) seguem a RSSSF e a Wikipédia en; CDE e AS Arta/Solar7 são um clube só; FNS, FNP e Police Nationale também; o FC Arta (de 2024/25) é outro clube; a Super Ligue de 2017 a 2019 fica de fora; o jogo combinado FC Arta x Garde Côtes (2024/25) é derrota para os dois; rótulos da RSSSF ("1996" e depois "1996/97").

**Fora do pacote:** 1989, 1990, 1992 e 1993 (não disputados), a 2026/27 (em andamento), a Super Ligue (2017 a 2019), a Coupe du 27 Juin, a supercopa e a 2ª e a 3ª divisões.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: 1987, 1988 e 1991; de 2000/01 a 2010/11 alguns jogos e o topo da tabela; a temporada inteira de 2011/12 em diante; de 1994 a 1999/00 não há página); ogol (Liga Jibuti: os jogos de 2013/14 e de 2017/18 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a de artilheiros; as tabelas dos artigos de temporada de 2015/16 a 2022/23, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, sem o patrocinador; os nomes genéricos com "de Djibouti"; os que mudaram de nome são um só, pelas notas da lista e das páginas e pelas decisões do Guilherme. Regras em `coleta/dji-1/clubes_dji.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991). Nos anos antigos, a classificação incompleta da página: as posições que ela dá e, depois, os outros participantes, sem posição na página (observação "participante"). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1987 | 4 | 0 (0) | 0 | 0 | 0 / 0 | AS Etablissements Merill | sem jogos (só a classificação incompleta) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Arta/Solar7 | sem jogos (só o campeão) |
| 1991 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Aéroport de Djibouti | sem jogos (só a tabela final) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Force Nationale de Police de Djibouti | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Force Nationale de Police de Djibouti | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Force Nationale de Police de Djibouti | sem jogos (só o campeão) |
| 1996/97 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Forces Armées Djiboutiennes | sem jogos (só o campeão) |
| 1997/98 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Arta/Solar7 | sem jogos (só o campeão) |
| 1998/99 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Force Nationale de Police de Djibouti | sem jogos (só o campeão) |
| 1999/00 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Boreh | sem jogos (só o campeão) |
| 2000/01 | 10 | 2 (2) | 7 | 0 | 0 / 0 | Force Nationale de Police de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2001/02 | 11 | 18 (18) | 56 | 0 | 0 / 0 | AS Boreh | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 10 | 19 (19) | 31 | 0 | 0 / 0 | Gendarmerie Nationale de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2003/04 | 10 | 20 (20) | 55 | 0 | 0 / 0 | Gendarmerie Nationale de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2004/05 | 10 | 9 (9) | 22 | 0 | 0 / 0 | AS Arta/Solar7 | jogos incompletos (só os resultados que a página traz) |
| 2005/06 | 10 | 15 (15) | 45 | 0 | 0 / 0 | Société Immobilière de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2006/07 | 3 | 1 (1) | 2 | 0 | 0 / 0 | AS Arta/Solar7 | jogos incompletos (só os resultados que a página traz) |
| 2007/08 | 6 | 3 (3) | 5 | 0 | 0 / 0 | Société Immobilière de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2008/09 | 3 | 0 (0) | 0 | 0 | 0 / 0 | AS Ali Sabieh/Djibouti Télécom | sem jogos (só a classificação incompleta) |
| 2009/10 | 3 | 0 (0) | 0 | 0 | 0 / 0 | AS Port de Djibouti | sem jogos (só a classificação incompleta) |
| 2010/11 | 10 | 2 (2) | 7 | 0 | 0 / 0 | AS Port de Djibouti | jogos incompletos (só os resultados que a página traz) |
| 2011/12 | 10 | 90 (90) | 312 | 0 | 1 / 0 | AS Port de Djibouti | pontos corridos |
| 2012/13 | 10 | 90 (90) | 281 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2013/14 | 10 | 90 (90) | 308 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2014/15 | 10 | 90 (90) | 278 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2015/16 | 10 | 90 (90) | 274 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2016/17 | 10 | 90 (90) | 358 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2017/18 | 10 | 90 (90) | 321 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2018/19 | 10 | 90 (90) | 339 | 0 | 1 / 0 | AS Port de Djibouti | pontos corridos |
| 2019/20 | 10 | 90 (90) | 310 | 0 | 1 / 0 | Garde Républicaine de Djibouti | pontos corridos |
| 2020/21 | 10 | 90 (90) | 328 | 0 | 1 / 0 | AS Arta/Solar7 | pontos corridos |
| 2021/22 | 10 | 90 (90) | 276 | 0 | 1 / 0 | AS Arta/Solar7 | pontos corridos |
| 2022/23 | 9 | 72 (72) | 210 | 0 | 1 / 0 | Garde Républicaine de Djibouti | pontos corridos |
| 2023/24 | 10 | 90 (90) | 292 | 0 | 1 / 0 | AS Arta/Solar7 | pontos corridos |
| 2024/25 | 10 | 90 (90) | 229 | 0 | 1 / 0 | AS Ali Sabieh/Djibouti Télécom | pontos corridos |
| 2025/26 | 10 | 90 (90) | 261 | 0 | 1 / 0 | AS Port de Djibouti | pontos corridos |

## Conferência e correções, edição a edição

### 1987

- a página só traz o campeão (AS Merill, 19 pontos) e três outros participantes (AS Port, STID e CDE)

### 1988

- O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- a página só traz o campeão (CDE), a final da copa e a da supercopa

### 1991

- a página só traz a tabela final, sem jogos; o AS Port jogou uma rodada a menos ("why AS Port played one round less, or rather all the other teams played one extra round is unknown")

### 1994

- O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]").
- a RSSSF não tem página da temporada: só o campeão da lista

### 1995

- O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]").
- a RSSSF não tem página da temporada: só o campeão da lista

### 1996

- O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]"). A RSSSF e a Wikipédia en rotulam "1996" e depois "1996/97" (o ogol: 1995/96 e 1996/97).
- a RSSSF não tem página da temporada: só o campeão da lista

### 1996/97

- As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF (que diz seguir a federação desde 1996/97) e a Wikipédia en dão as Forces Armées Djiboutiennes (FAD): fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- a RSSSF não tem página da temporada: só o campeão da lista

### 1997/98

- As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF e a Wikipédia en dão o CDE: fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- a RSSSF não tem página da temporada: só o campeão da lista

### 1998/99

- A Wikipédia pt chama o campeão de Force Nationale Securité; a RSSSF, de Force Nationale de Police: o mesmo clube.
- a RSSSF não tem página da temporada: só o campeão da lista

### 1999/00

- A Wikipédia fr dá o AS Arta/Solar7 (o CDE) campeão e a pt o CDE; a RSSSF e a Wikipédia en dão o AS Boreh: fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- a RSSSF não tem página da temporada: só o campeão da lista

### 2000/01

- jogos incompletos (só os resultados que a página traz)
- a página só traz dois jogos do returno, o 1º, o 2º e o 5º da tabela final (Force Nationale de Police, CDE e Gendarmerie Nationale) e os outros participantes, sem posição

### 2001/02

- "Barwako" (Osman Darar 2-4 Barwako, rodada 14) é o Fratacci: "Fratacci (Balbala) (new name for promoted club FC Barwaqo)". O "M2I Bilal" dos jogos e das tabelas é o "ETS Bilal" da lista dos participantes.
- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos, os participantes e tabelas do meio da temporada só com os pontos; a última, depois da 16ª rodada (de 18), tem o AS Boreh campeão com 37 pontos, o AS Ali Sabieh e o Kartileh com 29 e a Gendarmerie com 26: fica só o campeão, os outros sem posição
- W.O./pontos para o visitante — Force Nationale de Police de Djibouti Fratacci (2002-03-18): lt; 3rd loss for FNP

### 2002/03

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final da página, com as 10 posições; jogos, vitórias, empates e derrotas só do 1º e do 2º, os pontos só do 1º ao 3º, sem os gols
- W.O./pontos para o mandante — AS Ali Sabieh/Djibouti Télécom FC Kartileh (2002-11-04): bt
- W.O./pontos para o mandante — AS Ali Sabieh/Djibouti Télécom Total de Djibouti (s/d): bt
- W.O./pontos para o mandante — AS Arta/Solar7 Coordination Associations Balbala (s/d): bt

### 2003/04

- O "Al-Gamil" da tabela de 31/03 é o FC Kartileh (na copa de 2007/08: "Kartileh-Al Gamil"; em 2004/05 a página dá "Al Gamil (?)" num jogo do Poste, com o Kartileh na lista de jogos): a conferir.
- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos, a tabela de 31/03 (só pontos) e o campeão da tabela final (Gendarmerie Nationale, 34 pontos); os outros clubes entram sem posição
- W.O./pontos para o mandante — FC Dikhil Office National du Tourisme (2004-02-09): bt

### 2004/05

- O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos (a maioria listada sem placar) e o topo da tabela depois da 17ª rodada (CDE e Poste de Djibouti com 36 pontos; o CDE foi campeão): fica só o campeão, os outros sem posição
- W.O./pontos para o visitante — AS Tadjourah Société Immobilière de Djibouti (2004-11-19): lt; Tadjourah scored 1 goal
- W.O./pontos para o visitante — Total de Djibouti Société Immobilière de Djibouti (2004-12-06): lt

### 2005/06

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos e tabelas do meio da temporada (a última, de 13/04, depois da 10ª rodada): fica só o campeão (SID), os outros sem posição
- tabela dji06:31 fora da conferência: tabela depois da 3ª rodada, só com a linha do 1º completa (as outras sem os números): não é a final

### 2006/07

- O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo, o campeão (CDE/Colas) e o vice (SID)

### 2007/08

- O 2º, "Kartileh FC (aka Sheraton Hôtel (?))", fica como o FC Kartileh (a própria página duvida do "aka Sheraton Hôtel"; o Sheraton Hôtel de 2005/06 fica separado).
- jogos incompletos (só os resultados que a página traz)
- a página só traz três jogos, o campeão (SID), o 2º (Kartileh FC, "aka Sheraton Hôtel (?)") e o 4º (CDE/Colas)
- W.O./pontos para o mandante — Garde Républicaine de Djibouti Société Immobilière de Djibouti (s/d): bt
- W.O./pontos para o mandante — Garde Républicaine de Djibouti Gendarmerie Nationale de Djibouti (s/d): bt

### 2008/09

- a página só traz o 1º (AS Ali Sabieh), o 2º (Guelleh Batal, gols 55-21) e o 5º (Kartileh DjibSat) da tabela final, sem jogos ("10 participants")

### 2009/10

- A tabela da página é "Top Final (?) Table", com o 2º e o 3º com 17 jogos: o vice (AS Ali Sabieh, à frente da Guelleh Batal com os mesmos 32 pontos) é o da página.
- a página só traz o topo da tabela ("Top Final (?) Table"), com o AS Port em 1º e o AS Ali Sabieh e a Guelleh Batal com 32 pontos em 17 jogos, sem jogos

### 2010/11

- jogos incompletos (só os resultados que a página traz)
- a página só traz a tabela final e dois jogos (os do AS Port com o Djibouti Télécom)

### 2011/12

- sem ocorrências

### 2012/13

- sem ocorrências

### 2013/14

- O ogol chama o Horizon Djibouti de "Onead" (com o código do ONEAD, que não jogou a 1ª divisão em 2013/14) nos 18 jogos dele: mesmas datas e mesmos placares da RSSSF.
- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AS Ali Sabieh x Gendarmerie Nationale, 21/02/2014); fica o mando da RSSSF.
- ogol: 89 jogos casados (edição 78474 do ogol, 90 jogos)

### 2014/15

- sem ocorrências

### 2015/16

- sem ocorrências

### 2016/17

- sem ocorrências

### 2017/18

- O ogol dá outra data (de 10 a 15 dias) em 5 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- ogol: 90 jogos casados (edição 130457 do ogol, 90 jogos)
- data diferente no ogol — Garde Républicaine de Djibouti x AS Tadjourah: RSSSF 2018-05-11, ogol 2018-05-01; fica a da RSSSF
- data diferente no ogol — FC Dikhil x AS Espérance Sportive Djibouti: RSSSF 2018-05-11, ogol 2018-05-18; fica a da RSSSF
- data diferente no ogol — AS Tadjourah x Arhiba: RSSSF 2018-04-10, ogol 2018-03-30; fica a da RSSSF
- data diferente no ogol — AS Ali Sabieh/Djibouti Télécom x Gendarmerie Nationale de Djibouti: RSSSF 2018-05-12, ogol 2018-05-01; fica a da RSSSF
- data diferente no ogol — AS Tadjourah x AS Kartileh: RSSSF 2018-05-03, ogol 2018-05-18; fica a da RSSSF

### 2018/19

- ogol: 90 jogos casados (edição 133548 do ogol, 90 jogos)

### 2019/20

- O ogol dá outra data (de 29/06/2020, um mês antes) em 5 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- parada depois da 12ª rodada (14/03/2020) e retomada em 29/07/2020 (Covid-19): as rodadas 13 a 18 foram de 29/07 a 05/09/2020; os 90 jogos foram disputados
- ogol: 90 jogos casados (edição 154083 do ogol, 90 jogos)
- data diferente no ogol — FC Dikhil x ACS Hayableh: RSSSF 2020-07-29, ogol 2020-06-29; fica a da RSSSF
- data diferente no ogol — AS Arta/Solar7 x EAD: RSSSF 2020-08-01, ogol 2020-06-29; fica a da RSSSF
- data diferente no ogol — Garde Républicaine de Djibouti x AS Ali Sabieh/Djibouti Télécom: RSSSF 2020-08-01, ogol 2020-06-29; fica a da RSSSF
- data diferente no ogol — AS Port de Djibouti x AS Espérance Sportive Djibouti: RSSSF 2020-08-02, ogol 2020-06-29; fica a da RSSSF
- data diferente no ogol — Gendarmerie Nationale de Djibouti x Institut Saoudien: RSSSF 2020-08-02, ogol 2020-06-29; fica a da RSSSF

### 2020/21

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Q5 x AS Ali Sabieh, 27/02/2021, e AS Port x AS Ali Sabieh, 15/04/2021); fica o mando da RSSSF.
- ogol: 88 jogos casados (edição 150163 do ogol, 90 jogos)

### 2021/22

- O ogol dá outro placar em 1 jogo (AS Ali Sabieh x EAD, 07/04/2022: o ogol 1-0, a RSSSF 0-1); fica o da RSSSF, que fecha com a tabela final da página.
- ogol: 90 jogos casados (edição 159972 do ogol, 90 jogos)
- placar diferente no ogol — AS Ali Sabieh/Djibouti Télécom x EAD (2022-04-07): RSSSF 0-1, ogol 1-0; fica o da RSSSF

### 2022/23

- a Police Nationale desistiu antes de começar ("withdrew"): 9 clubes, 72 jogos; Dikhil x SDC Group (2-0 em campo) foi dado 0-3
- ogol: 72 jogos casados (edição 171144 do ogol, 72 jogos)
- decidido fora de campo — FC Dikhil SDC Group (2023-05-20): awarded 0-3, originally 2-0

### 2023/24

- O ogol dá outro placar em 12 jogos (9 deles 0-0); fica o da RSSSF, que fecha com a tabela final da página.
- O ogol dá outra data (de 2 a 5 semanas antes, nos jogos de 15/04 a 11/05/2024) em 19 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- ogol: 90 jogos casados (edição 181379 do ogol, 90 jogos)
- placar diferente no ogol — Gendarmerie Nationale de Djibouti x AS Port de Djibouti (2023-12-15): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ACS Hayableh x AS Port de Djibouti (2024-01-15): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Ali Sabieh/Djibouti Télécom x AS Arta/Solar7 (2024-01-15): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — FC Dikhil x Garde Républicaine de Djibouti (2024-01-16): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Garde Républicaine de Djibouti x SDC Group (2024-01-23): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ACS Hayableh x Gendarmerie Nationale de Djibouti (2024-03-01): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — CDC Q7 x FC Dikhil (2024-05-04): RSSSF 0-6, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Gendarmerie Nationale de Djibouti x Garde Côtes de Djibouti (2024-05-24): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — SDC Group x AS Ali Sabieh/Djibouti Télécom (2024-04-15): RSSSF 0-4, ogol 0-0; fica o da RSSSF
- data diferente no ogol — SDC Group x AS Ali Sabieh/Djibouti Télécom: RSSSF 2024-04-15, ogol 2024-03-08; fica a da RSSSF
- placar diferente no ogol — Gendarmerie Nationale de Djibouti x Garde Républicaine de Djibouti (2024-04-15): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Gendarmerie Nationale de Djibouti x Garde Républicaine de Djibouti: RSSSF 2024-04-15, ogol 2024-03-08; fica a da RSSSF
- placar diferente no ogol — AS Arta/Solar7 x AS Port de Djibouti (2024-04-15): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — AS Arta/Solar7 x AS Port de Djibouti: RSSSF 2024-04-15, ogol 2024-03-08; fica a da RSSSF
- data diferente no ogol — CDC Q7 x ACS Hayableh: RSSSF 2024-04-15, ogol 2024-03-09; fica a da RSSSF
- data diferente no ogol — Garde Côtes de Djibouti x FC Dikhil: RSSSF 2024-04-15, ogol 2024-03-09; fica a da RSSSF
- data diferente no ogol — CDC Q7 x AS Arta/Solar7: RSSSF 2024-04-19, ogol 2024-03-28; fica a da RSSSF
- data diferente no ogol — FC Dikhil x AS Ali Sabieh/Djibouti Télécom: RSSSF 2024-04-19, ogol 2024-03-28; fica a da RSSSF
- data diferente no ogol — AS Port de Djibouti x Garde Républicaine de Djibouti: RSSSF 2024-04-20, ogol 2024-03-30; fica a da RSSSF
- data diferente no ogol — ACS Hayableh x Garde Côtes de Djibouti: RSSSF 2024-04-19, ogol 2024-03-30; fica a da RSSSF
- data diferente no ogol — SDC Group x Gendarmerie Nationale de Djibouti: RSSSF 2024-04-20, ogol 2024-03-31; fica a da RSSSF
- data diferente no ogol — ACS Hayableh x FC Dikhil: RSSSF 2024-04-26, ogol 2024-04-04; fica a da RSSSF
- data diferente no ogol — AS Port de Djibouti x Gendarmerie Nationale de Djibouti: RSSSF 2024-04-26, ogol 2024-04-04; fica a da RSSSF
- data diferente no ogol — Garde Républicaine de Djibouti x CDC Q7: RSSSF 2024-04-26, ogol 2024-04-05; fica a da RSSSF
- data diferente no ogol — AS Ali Sabieh/Djibouti Télécom x Garde Côtes de Djibouti: RSSSF 2024-04-27, ogol 2024-04-05; fica a da RSSSF
- data diferente no ogol — SDC Group x AS Arta/Solar7: RSSSF 2024-04-27, ogol 2024-04-06; fica a da RSSSF
- data diferente no ogol — AS Port de Djibouti x SDC Group: RSSSF 2024-05-04, ogol 2024-04-20; fica a da RSSSF
- data diferente no ogol — AS Ali Sabieh/Djibouti Télécom x AS Port de Djibouti: RSSSF 2024-05-10, ogol 2024-04-26; fica a da RSSSF
- data diferente no ogol — Garde Républicaine de Djibouti x AS Arta/Solar7: RSSSF 2024-05-10, ogol 2024-04-26; fica a da RSSSF
- placar diferente no ogol — Garde Côtes de Djibouti x CDC Q7 (2024-05-11): RSSSF 3-0, ogol 2-2; fica o da RSSSF
- data diferente no ogol — Garde Côtes de Djibouti x CDC Q7: RSSSF 2024-05-11, ogol 2024-04-27; fica a da RSSSF

### 2024/25

- O ogol dá outro placar em 4 jogos (2 deles 0-0); fica o da RSSSF, que fecha com a tabela final da página.
- O ogol dá outra data (de 15 a 21 dias antes) em 2 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- FC Arta x Garde Côtes (rodada 17, 1-2 em campo) foi dado como derrota para os dois (jogo combinado; decisão da Commission d'Appel de 22/05) e o Garde Côtes perdeu 3 pontos: o título foi para o AS Ali Sabieh
- ogol: 90 jogos casados (edição 192964 do ogol, 90 jogos)
- placar diferente no ogol — Gendarmerie Nationale de Djibouti x FC Dikhil (2024-12-12): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Gendarmerie Nationale de Djibouti x FC Arta (2024-12-20): RSSSF 3-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Q5 de Djibouti x Gendarmerie Nationale de Djibouti (2025-01-19): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- data diferente no ogol — AS Ali Sabieh/Djibouti Télécom x SDC Group: RSSSF 2025-05-24, ogol 2025-05-09; fica a da RSSSF
- placar diferente no ogol — Garde Républicaine de Djibouti x FC Arta (2025-06-01): RSSSF 1-0, ogol 3-0; fica o da RSSSF
- data diferente no ogol — Garde Républicaine de Djibouti x FC Arta: RSSSF 2025-06-01, ogol 2025-05-11; fica a da RSSSF
- decidido fora de campo — FC Arta Garde Côtes de Djibouti (2025-05-04): awarded 0-0 loss against both, originally 1-2; this match was ruled to be arranged ("truqué"); on May 17, the Commission de Discipline suspended both clubs for the rest of the season and relegated them to the second level; in addition they were to be deducted six points in the next season; however, on May 22 the Commission d Appel revoked the suspensions and relegations but awarded the match as a loss for both clubs and in addition deducted Garde Côtes 3 points, which handed the league title to Ali Sabieh

### 2025/26

- O ogol dá outro placar em 3 jogos; fica o da RSSSF, que fecha com a tabela final da página.
- O ogol dá outra data (de 14 dias antes) em 2 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Garde Républicaine x Garde Côtes, 03/01/2026); fica o mando da RSSSF. Um jogo do ogol vem sem placar (Gendarmerie x AS Arta/Solar7).
- três jogos dados 0-3 por não comparecimento ("dns") e 3 pontos a menos para o AS Arta/Solar7 e para a Garde Républicaine
- ogol: 89 jogos casados (edição 215489 do ogol, 90 jogos)
- placar diferente no ogol — AS Arta/Solar7 x Garde Côtes de Djibouti (2026-02-06): RSSSF 2-3, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — AS Jeunes Jago x AS Ali Sabieh/Djibouti Télécom (2026-02-07): RSSSF 1-3, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — FC Obock x Garde Républicaine de Djibouti (2026-06-12): RSSSF 0-1, ogol 1-2; fica o da RSSSF
- data diferente no ogol — Gendarmerie Nationale de Djibouti x AS Arta/Solar7: RSSSF 2026-04-17, ogol 2026-04-03; fica a da RSSSF
- data diferente no ogol — FC Obock x AS Port de Djibouti: RSSSF 2026-04-17, ogol 2026-04-03; fica a da RSSSF
- decidido fora de campo — Garde Républicaine de Djibouti AS Jeunes Jago (2026-04-18): awarded 0-3, Garde Républicaine dns
- decidido fora de campo — AS Arta/Solar7 AS Port de Djibouti (2026-04-24): awarded 0-3, AS Arta dns
- decidido fora de campo — Garde Républicaine de Djibouti FC Arta (2026-04-24): awarded 0-3, Garde Républicaine dns


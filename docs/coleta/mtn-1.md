# Campeonato Mauritano (1ª divisão) — coleta de dados

Gerado por `python coleta/mtn-1/importar.py`. Pacote em `data/coleta/mtn-1/pacote/`.

**Edições:** 47, de 1976 a 2025/26, como a lista de campeões da RSSSF (`maurchamp.html`): 47 campeões. Temporadas como as páginas: ano civil até 2005, duas metades de 2005/06 em diante (fora 2009 e 2010); a lista usa o ano do fim (o "2006" é a 2005/06 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisão do Guilherme (16/12, opção A):** em 2024/25 o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados, fora da disputa do título ("hors concours", por causa da guerra no Sudão): os jogos deles entram e a tabela fica como a página, com o Al-Hilal em 1º ("champion d'honneur"); o campeão é o FC Nouadhibou, 2º, e o vice o Chemal FC, 3º. Os dois clubes são os do banco (sdn-1).

**Fora do pacote:** a fase por regiões de 1973/74 a 1975 (campeão desconhecido; talvez seleções regionais), os anos sem campeonato (1980, 1989, 1996, 1997), a 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de 1988, 1990 a 1993, 1998, 1999 e de cada temporada de 2000 em diante: até 1999 só o campeão, a ordem do topo ou os pontos; 2000 a 2002 poucos jogos; a temporada inteira de 2003 em diante); ogol (Super D1: os jogos de 2017/18 a 2025/26, para conferir data e placar); Wikipédia em inglês (lista de campeões do artigo "Super D1", 2ª fonte; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/mtn-1/clubes_mtn.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Ksar | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Ksar | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só o campeão) |
| 1988 | 12 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só a classificação incompleta) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só o campeão) |
| 1991 | 5 | 0 (0) | 0 | 0 | 0 / 0 | ASC Police | sem jogos (só a classificação incompleta) |
| 1992 | 10 | 0 (0) | 0 | 0 | 0 / 0 | FC Ksar | sem jogos (só a classificação incompleta) |
| 1993 | 6 | 0 (0) | 0 | 0 | 0 / 0 | FC Ksar | sem jogos (só a classificação incompleta) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASC Sonalec | sem jogos (só o campeão) |
| 1998 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Garde Nationale | sem jogos (só o campeão) |
| 1999 | 1 | 0 (0) | 0 | 0 | 0 / 0 | SDPA Trarza | sem jogos (só o campeão) |
| 2000 | 2 | 3 (3) | 8 | 0 | 0 / 0 | ASC Mauritel | jogos incompletos (só os resultados que a página traz) |
| 2001 | 1 | 14 (14) | 17 | 1 | 0 / 0 | FC Nouadhibou | jogos incompletos (só os resultados que a página traz) |
| 2002 | 2 | 24 (24) | 48 | 0 | 0 / 0 | FC Nouadhibou | jogos incompletos (só os resultados que a página traz) |
| 2003 | 14 | 99 (99) | 204 | 0 | 0 / 0 | Nouakchott King's | jogos incompletos (só os resultados que a página traz) |
| 2004 | 14 | 124 (124) | 238 | 0 | 0 / 0 | FC Ksar | jogos incompletos (só os resultados que a página traz) |
| 2005 | 14 | 153 (153) | 238 | 0 | 0 / 1 | Nouakchott King's | pontos corridos |
| 2005/06 | 12 | 68 (68) | 134 | 0 | 3 / 1 | ASC Mauritel | 2 grupos + grupos do título e do rebaixamento |
| 2006/07 | 12 | 133 (133) | 305 | 0 | 1 / 0 | Nouakchott King's | pontos corridos |
| 2007/08 | 12 | 132 (132) | 259 | 35 | 1 / 0 | ASAC Concorde | pontos corridos |
| 2009 | 12 | 132 (132) | 267 | 0 | 1 / 0 | ASC SNIM | pontos corridos |
| 2010 | 12 | 135 (135) | 307 | 0 | 1 / 0 | ASC SNIM | pontos corridos |
| 2010/11 | 9 | 72 (72) | 157 | 22 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2011/12 | 14 | 184 (184) | 457 | 0 | 1 / 0 | FC Tevragh-Zeïne | pontos corridos |
| 2012/13 | 14 | 182 (182) | 434 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2013/14 | 14 | 126 (126) | 320 | 0 | 4 / 0 | FC Nouadhibou | 2 grupos + grupos do título e do rebaixamento |
| 2014/15 | 14 | 182 (182) | 472 | 0 | 1 / 0 | FC Tevragh-Zeïne | pontos corridos |
| 2015/16 | 13 | 156 (156) | 388 | 0 | 0 / 1 | FC Tevragh-Zeïne | pontos corridos |
| 2016/17 | 14 | 182 (182) | 446 | 0 | 1 / 0 | ASAC Concorde | pontos corridos |
| 2017/18 | 14 | 182 (182) | 465 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2018/19 | 14 | 183 (183) | 416 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2019/20 | 14 | 182 (182) | 379 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2020/21 | 16 | 176 (176) | 382 | 0 | 6 / 0 | FC Nouadhibou | 2 grupos + grupos do título e do rebaixamento |
| 2021/22 | 14 | 182 (182) | 419 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2022/23 | 14 | 183 (183) | 391 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2023/24 | 14 | 182 (182) | 433 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |
| 2024/25 | 16 | 240 (240) | 513 | 0 | 0 / 1 | FC Nouadhibou | pontos corridos |
| 2025/26 | 14 | 182 (182) | 452 | 0 | 1 / 0 | FC Nouadhibou | pontos corridos |

## Conferência e correções, edição a edição

### 1976

- a RSSSF só traz o campeão

### 1977

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz o campeão

### 1981

- a RSSSF só traz o campeão

### 1982

- a RSSSF só traz o campeão

### 1983

- a RSSSF só traz o campeão

### 1984

- a RSSSF só traz o campeão

### 1985

- a RSSSF só traz o campeão

### 1986

- a RSSSF só traz o campeão

### 1987

- a RSSSF só traz o campeão

### 1988

- a RSSSF só traz a tabela final, com os pontos ("Final(?) Table", a página: "1988 (1988/89?)"); 12 clubes em turno único (a soma dos pontos, 132, é a de 66 jogos com 2 pontos)

### 1990

- a RSSSF só traz o campeão e os outros clubes da 1ª divisão

### 1991

- a RSSSF só traz os cinco primeiros da tabela final, sem números

### 1992

- a RSSSF só traz a tabela final com os jogos e os pontos (10 clubes, turno e returno)

### 1993

- a RSSSF só traz os seis primeiros da tabela final, sem números

### 1994

- a RSSSF só traz o campeão

### 1995

- a RSSSF só traz o campeão

### 1998

- a RSSSF só traz o campeão e os outros clubes da 1ª divisão

### 1999

- a RSSSF só traz o campeão e os outros clubes da 1ª divisão

### 2000

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a fase final ("Championship Playoff", quatro clubes, um deles sem nome na página): a classificação são os dois primeiros
- linha lida como jogo e descartada (clube não reconhecido): maur00:15 «Mauritel x unknown team»
- linha lida como jogo e descartada (clube não reconhecido): maur00:16 «ASCAM x unknown team»

### 2001

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz as seis primeiras rodadas e o campeão (FC Nouadhibou); o SMCP e o ASC SNIM foram rebaixados, segundo a página ("SMCP (Nouadhibou) and ASC SNIM (Nouadhibou) were apparently relegated")

### 2002

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz algumas rodadas (o campeonato teve 36, quatro turnos) e os dois primeiros da tabela final
- decidido fora de campo — Delta FC Terrouzi FC (2002-08-09): awarded; Terrouzi dns; data entre 09/08/2002 e 10/08/2002 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Terrouzi FC FC Nouadhibou (2002-08-24): abd due rain

### 2003

- 1ª fase em dois grupos e fase final de seis clubes; muitos jogos da 1ª fase sem resultado na página ("---") e as tabelas dos grupos são de antes do fim dela (a do Delta FC fecha com os seus seis primeiros jogos, sem a vitória da rodada 13 sobre o ASC SNIM): a classificação abre com a tabela final da fase final e segue com os grupos, pelos pontos (D-02 A: os eliminados na mesma fase pelos pontos, depois saldo e gols pró; MTN1-012); rebaixados pela página ("Relegated: A: ASC Gendrim; B: ASC Armée"): só o AS Armée Nationale fica com a marca; o ASC Gendrim joga a 1ª divisão de 2004 e fica sem ela, com a nota (D-140 A; MTN1-003); o ASC Kédia não joga a 2004 (sem fonte do motivo), sem marca
- jogos incompletos (só os resultados que a página traz)
- decidido fora de campo — AS Garde Nationale FC Ksar (2003-06-27): awarded; Garde Nationale dns
- W.O./pontos para o mandante — FC Nouadhibou Delta FC (s/d): bt
- decidido fora de campo — FC Ksar Nouakchott King's (2003-09-19): awarded 0-3; ASC Ksar forfait
- W.O./pontos para o visitante — FC Nouadhibou ASC Police (s/d): lt
- W.O./pontos para o mandante — ASC Police Nouakchott King's (2003-10-07): bt

### 2004

- a tabela com os números ("based on known results") é a dos resultados que a página conhece, sem alguns jogos decididos fora de campo e só com o vencedor: fica de fora da conferência (jogos incompletos)
- o ASC Gendrim e o Terrouzi FC desistiram ("[forfeit] Relegated", sem números na tabela "on Oct 5"): entram em 13º e 14º, sem números, rebaixados (MTN1-002)
- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela da página "on Oct 5" (só os jogos, o saldo e os pontos); o ASC Gendrim e o Terrouzi FC desistiram (problemas financeiros; só os jogos do 1º turno contam) e foram rebaixados: estão no fim, em 13º e 14º, sem números (a página os lista sem posição, "[forfeit] Relegated")
- corrigido — ASC SNIM x ASC Mauritel (2004-07-02): o SNIM 0-0 Mauritel de 02/07/2004 está duas vezes na página ("Moved Matches" da rodada 16, l.242, e rodada 18, l.257): fica o da rodada 18 (MTN1-006)
- W.O./pontos para o mandante — ASC Entente Sebkha ASC Police (2004-02-24): bt
- não jogado — FC Ksar Terrouzi FC (2004-06-18)
- não jogado — ASC Police Terrouzi FC (2004-06-26): Terrouzi forfeit; data entre 26/06/2004 e 27/06/2004 (a página dá só o intervalo)
- não jogado — Terrouzi FC AS Garde Nationale (2004-07-02): Terrouzi forfeit
- W.O./pontos para o visitante — FC Nouadhibou ASC Mauritel (2004-07-16): lt
- decidido fora de campo — ASC Gendrim FC Nouadhibou (2004-09-07): awarded Nouadhibou; Gendrim forfeit
- decidido fora de campo — ASC Gendrim ASAC Concorde (s/d): awarded Concorde; Gendrim forfeit
- W.O./pontos para o visitante — ASC Mauritel Nouakchott King's (2004-10-05): lt

### 2005

- ASAC Concorde: 1 gol sofrido a mais nos jogos que na tabela ("Table (w/o some goals)": a página avisa que faltam gols); sem terceira fonte
- tabela publicada x jogos — maur05:18: ASAC Concorde tabela [26, 11, 6, 9, 21, 16] jogos [26, 11, 6, 9, 21, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- W.O./pontos para o mandante — Nouakchott King's ASC Air Mauritanie (2005-05-18): bt
- W.O./pontos para o mandante — ASAC Concorde Delta FC (s/d): bt
- W.O./pontos para o visitante — AS Garde Nationale ASAC Concorde (s/d): lt
- W.O./pontos para o visitante — ASC SNIM ASAC Concorde (2005-07-03): lt
- W.O./pontos para o visitante — ASAC Concorde ASC Mauritel (2005-07-23): lt
- W.O./pontos para o mandante — AS Armée Nationale ASAC Concorde (2005-08-16): bt

### 2005/06

- ASAC Concorde: 2 gols marcados a menos nos jogos que na tabela da 1ª fase ("Tables (w/o some goals)"; alguns jogos só com o vencedor); sem terceira fonte
- o ASC Air Mauritanie e o FC Nouadhibou desistiram ("NB: ASC Air Mauritanie (Nouakchott) and FC Nouadhibou withdrew"): 12 clubes; o "Play-down" parou na 2ª rodada (a 3ª ficou sem resultado) e a página não diz quem caiu: o ACAS Teyarett e o ASC Oasis d'Atar não jogam a 2006/07 (sem a marca de rebaixado)
- ogol: 12 jogos casados (edição 92623 do ogol, 12 jogos)
- tabela publicada x jogos — maur06:160: ASAC Concorde tabela [10, 6, 2, 2, 24, 5] jogos [10, 6, 2, 2, 22, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- W.O./pontos para o visitante — ACAS Teyarett Nouakchott King's (2006-02-04): lt
- W.O./pontos para o mandante — ASC Mauritel ASC Police (2006-02-04): bt
- W.O./pontos para o mandante — ASC Mauritel ACAS Teyarett (2006-02-11): bt

### 2006/07

- abandonado/suspenso, sem valer — Chemal FC Nouakchott King's (2006-11-04): abandoned at 1-2 in 82' due to no artificial light
- decidido fora de campo — FC Ksar ASAC Concorde (2006-11-05): awarded 0-3; originally 0-0; Ksar fielded ineligible player
- decidido fora de campo — FC Trarza ASAC Concorde (2007-02-18): awarded 3-0; originally 2-1; Concorde fielded ineligible player
- decidido fora de campo — ASC Entente Sebkha ASAC Concorde (2007-04-08): awarded 3-0; originally 1-3; Concorde fielded ineligible player
- W.O./pontos para o mandante — ASC Mauritel ASC Police (2007-04-14): bt
- W.O./pontos para o visitante — FC Ksar Nouakchott King's (2007-04-14): lt
- W.O./pontos para o mandante — AMSME Chemal FC (2007-04-14): bt
- W.O./pontos para o visitante — Chemal FC ASAC Concorde (2007-04-25): lt
- decidido fora de campo — ASAC Concorde FC Ksar (2007-04-29): awarded 0-3; originally 4-1; Concorde fielded ineligible player

### 2007/08

- sem ocorrências

### 2009

- corrigido — Chemal FC x FC Tevragh-Zeïne (2009-05-09): mando invertido: o Tevragh-Zeïne já era o mandante no 1º turno (18/04/2009); o Soccerway dá Chemal 1-0 Tevragh-Zeïne em 09/05/2009 (MTN1-010)
- decidido fora de campo — ASC Kédia FC Trarza (2009-04-03): awarded 3-0, forfait Trarza
- decidido fora de campo — ASC SNIM AS Garde Nationale (2009-07-10): awarded 3-0, forfait Garde
- decidido fora de campo — FC Nouadhibou ASAC Concorde (2009-07-25): awarded 0-3

### 2010

- não jogado — Chemal FC ASC Dar El Barka (2010-01-22)
- não jogado — ACAS Teyarett ASAC Concorde (2010-01-22)
- não jogado — ASC Dar Naïm FC Ksar (2010-01-23)
- decidido fora de campo — FC Nouadhibou Nouakchott King's (2010-01-30): awarded 0-3; Nouadhibou dns as sign of solidarity with the three excluded clubs

### 2010/11

- o ASC Nasr (Nouakchott King's), o ASC Mauritel e o ACAS Teyarett foram excluídos por não cumprirem o regulamento ("excluded for failing to comply with regulations"): 9 clubes
- decidido fora de campo — ASC Kédia 0-3 FC Nouadhibou (2010-12-24): originally reported 0-2; Aldiouma Diallo 90pen, Almami Traoré 90+] apparently awarded 0-3
- decidido fora de campo — FC Nouadhibou ASC Imraguens (2011-02-18): awarded 3-0; originally 0-0; Imraguens used suspended player

### 2011/12

- não jogado — FC Trarza Nadi Sporting ASC Police (2011-12-23): postponed due to traffic accident involving Police
- decidido fora de campo — ASAC Concorde FC Tevragh-Zeïne (2012-03-17): awarded 3-0; originally 1-2; Tevragh-Zeïne fielded ineligible player
- abandonado/suspenso, sem valer — FC Trarza Nadi Sporting Nouakchott King's (2012-05-05): abd 20' Mohamed Lemine M boye (Zem Zem) died victim of cardiac arrest, after being taken to hospital

### 2012/13

- decidido fora de campo — AS Armée Nationale ASC Kédia (2012-10-18): awarded 3-0; originally 0-1; Kédia fielded ineligible player
- decidido fora de campo — ASC SNIM ASC Imraguens (2012-10-19): awarded 0-3; originally 1-1; Cansado fielded ineligible player
- decidido fora de campo — ASAC Concorde Chemal FC (2012-10-20): awarded 0-3; originally 6-0; Concorde fielded ineligible player
- decidido fora de campo — FC Tevragh-Zeïne FC Ksar (2012-10-24): awarded 0-3; originally 2-0; Tevragh-Zeïne fielded ineligible player
- decidido fora de campo — ASC Imraguens ASC Police (2012-11-02): awarded 0-3; originally 2-1; Imraguens fielded ineligible player
- decidido fora de campo — ASC Kédia ASAC Concorde (2013-03-29): awarded 0-3; abandoned at 0-1 in 30' when Kédia had 6 players left (having started the match with 8
- decidido fora de campo — AS Armée Nationale ASC Imraguens (2013-04-06): awarded 3-0; originally 2-2; Imraguens fielded ineligible player

### 2013/14

- decidido fora de campo — FC Nouadhibou ASAC Concorde (2014-06-08): awarded 3-0; originally 1-3
- decidido fora de campo — FC Trarza Nadi Sporting AS Garde Nationale (2014-05-30): awarded 0-3

### 2014/15

- sem ocorrências

### 2015/16

- o ASC Guemeul desistiu ("FC Guemeul de Satara (Rosso) withdrew"): 13 clubes
- tabela publicada x jogos — maur2016:50: ASC Police tabela [24, 8, 6, 10, 26, 28] jogos [24, 8, 6, 10, 26, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — maur2016:50: ASC Kédia tabela [24, 3, 5, 16, 18, 47] jogos [24, 3, 5, 16, 17, 47] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: ASC Kédia 2-1 ASC Police (2015-12-26, maur2016:174); com 3-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: ASC Police 2-0 ASC Kédia (2016-05-01, maur2016:343); com 2-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- corrigido — AS Garde Nationale x FC Toujounine (2015-12-20): mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 3-0 Toujounine em 20/12/2015, como o Soccerway (MTN1-011)
- corrigido — AS Garde Nationale x ASAC Concorde (2016-01-03): mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 2-1 Concorde em 03/01/2016, como o Soccerway (MTN1-011)
- corrigido — ASC Police x ASC Kédia (2016-05-01): placar 2-0 (FFRIM TV "AS POLICE 2-0 ASC KEDIA 23em journée", Essirage e Soccerway); a RSSSF dá 2-1 (MTN1-011)
- decidido fora de campo — FC Ksar ASC SNIM (2015-12-13): awarded 0-3; originally 0-1, Ksar fielded ineligible player

### 2016/17

- decidido fora de campo — Nouakchott King's FC Tevragh-Zeïne (2016-09-24): awarded 3-0, originally 1-2; Tevragh-Zeïne fielded suspended player (Sidi Amar)

### 2017/18

- ogol: 158 jogos casados (edição 125155 do ogol, 169 jogos)
- corrigido — FC Teïssir x FC Tevragh-Zeïne (2017-12-19): mando invertido: o site da FFRIM e o Maurifoot dão Teïssir 2-8 Tevragh-Zeïne em 19/12/2017, como o Soccerway (MTN1-011)
- corrigido — Chemal FC x AS Garde Nationale (2018-02-24): mando invertido: o site da FFRIM e o FFRIM TV dão Chemal (Tidjikja) 2-0 Garde em 24/02/2018, como o Soccerway (MTN1-011)
- corrigido — Chemal FC x ASAC Concorde (2018-04-14): mando invertido: o Concorde já era o mandante no 1º turno (20/11/2017); o Soccerway dá Chemal 1-0 Concorde em 14/04/2018 (MTN1-010)
- corrigido — ASAC Concorde x FC Teïssir (2018-06-10): mando invertido: o site da FFRIM dá Concorde 2-1 Teïssir em 10/06/2018, como o Soccerway (MTN1-011)
- data diferente no ogol — FC Nouadhibou x Chemal FC: RSSSF 2017-12-21, ogol 2017-12-17; fica a da RSSSF
- data diferente no ogol — FC Nouadhibou x Nouakchott King's: RSSSF 2018-02-16, ogol 2018-02-11; fica a da RSSSF
- data diferente no ogol — ASC Kédia x FC Tevragh-Zeïne: RSSSF 2018-03-17, ogol 2018-03-21; fica a da RSSSF
- data diferente no ogol — FC Teïssir x FC Ksar: RSSSF 2018-03-17, ogol 2018-03-21; fica a da RSSSF
- data diferente no ogol — FC Deuz x FC Nouadhibou: RSSSF 2018-03-28, ogol 2018-03-21; fica a da RSSSF
- decidido fora de campo — AS Garde Nationale AJ Riadh (2017-10-01): awarded 3-0, originally 0-1

### 2018/19

- ogol: 179 jogos casados (edição 133550 do ogol, 182 jogos)
- corrigido — AS Armée Nationale x ASC Police (2019-01-25): mando invertido: o Police já era o mandante no 1º turno (28/09/2018); o Soccerway dá Armée 1-2 Police em 27/01/2019 (MTN1-010)
- corrigido — AS Garde Nationale x Nouakchott King's (2019-01-27): mando invertido: o King's já era o mandante no 1º turno (30/09/2018); o Soccerway dá Garde 1-1 King's em 27/01/2019 (MTN1-010)
- corrigido — FC Tevragh-Zeïne x Chemal FC (2019-01-27): mando invertido: o Chemal já era o mandante no 1º turno (29/09/2018); o Soccerway dá Tevragh-Zeïne 2-2 Chemal em 27/01/2019 (MTN1-010)
- data diferente no ogol — AS Garde Nationale x Kaédi FC: RSSSF 2018-10-23, ogol 2018-10-19; fica a da RSSSF
- data diferente no ogol — FC Nouadhibou x Nouakchott King's: RSSSF 2018-10-25, ogol 2018-10-19; fica a da RSSSF
- data diferente no ogol — Nouakchott King's x JAHE El Mina: RSSSF 2018-10-30, ogol 2018-10-26; fica a da RSSSF
- data diferente no ogol — FC Deuz x FC Nouadhibou: RSSSF 2018-10-30, ogol 2018-10-26; fica a da RSSSF
- data diferente no ogol — ASC SNIM x FC Nouadhibou: RSSSF 2018-12-11, ogol 2018-12-07; fica a da RSSSF
- data diferente no ogol — FC Nouadhibou x ASC Police: RSSSF 2019-01-14, ogol 2019-01-18; fica a da RSSSF
- data diferente no ogol — ASC Kédia x JAHE El Mina: RSSSF 2019-01-14, ogol 2019-01-18; fica a da RSSSF
- data diferente no ogol — FC Ksar x ASC SNIM: RSSSF 2019-01-14, ogol 2019-01-18; fica a da RSSSF
- data diferente no ogol — Nouakchott King's x FC Tevragh-Zeïne: RSSSF 2019-01-14, ogol 2019-01-18; fica a da RSSSF
- data diferente no ogol — AS Garde Nationale x Chemal FC: RSSSF 2019-04-23, ogol 2019-04-19; fica a da RSSSF
- data diferente no ogol — ASC Police x ASC Kédia: RSSSF 2019-04-23, ogol 2019-04-19; fica a da RSSSF
- data diferente no ogol — ASC SNIM x Nouakchott King's: RSSSF 2019-04-24, ogol 2019-04-19; fica a da RSSSF
- abandonado/suspenso, sem valer — FC Ksar Nouakchott King's (2018-12-10): abandoned at 0-2 in 76' due to fading light

### 2019/20

- dois jogos adiados do FC Nouadhibou (rodadas 7 e 8) foram jogados em setembro de 2020, depois da parada da covid-19: as datas vão pelo CORRIGE (MTN1-007)
- ogol: 168 jogos casados (edição 154160 do ogol, 182 jogos)
- corrigido — JAHE El Mina x FC Nouadhibou (2020-09-15): jogo adiado da rodada 7 ("[Sep 15]" depois dos jogos de 23 e 24/10/2019), jogado depois da parada da covid-19: 15/09/2020, como o Soccerway e o calendário da FFRIM (MTN1-007, RC5-220)
- corrigido — JAHE El Mina x ASC Police (2019-11-02): mando invertido: o calendário da FFRIM dá J.A.H.E. 0-0 Police em 02/11/2019 (J8), e o Police é o mandante no 2º turno (MTN1-010, RC5-220)
- corrigido — FC Sahel x FC Nouadhibou (2020-09-20): jogo adiado da rodada 8 ("[Sep 20]" depois dos jogos de 02 e 03/11/2019), jogado depois da parada da covid-19: 20/09/2020, como o Soccerway e o calendário da FFRIM (MTN1-007, RC5-220)
- data diferente no ogol — Chemal FC x FC Nouadhibou: RSSSF 2020-01-04, ogol 2019-12-31; fica a da RSSSF
- data diferente no ogol — Kaédi FC x FC Nouadhibou: RSSSF 2020-02-15, ogol 2020-02-11; fica a da RSSSF
- decidido fora de campo — FC Nouadhibou JAHE El Mina (2020-09-06): awarded 3-0; originally 3-1

### 2020/21

- o FC Sahel (8º) foi excluído ou desistiu ("AS Garde Nationale apparently remained at the top level due to the exclusion or withdrawal of FC Sahel"): rebaixado, fora de campo; o AS Garde Nationale (13º) ficou na 1ª divisão (MTN1-002)
- ogol: 176 jogos casados (edição 154235 do ogol, 176 jogos)
- placar diferente no ogol — FC Ksar x AS Armée Nationale (2021-04-26): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — FC Nouadhibou FC Ksar (2021-05-17): awarded 3-0; originally 2-1, Ksar fielded ineligible player

### 2021/22

- ogol: 180 jogos casados (edição 159616 do ogol, 182 jogos)
- placar diferente no ogol — AS Garde Nationale x FC Gourel Sangué (2022-05-19): RSSSF 4-0, ogol 5-0; fica o da RSSSF

### 2022/23

- ogol: 182 jogos casados (edição 169159 do ogol, 182 jogos)
- abandonado/suspenso, sem valer — AS Douanes Kaédi FC (2022-10-29): abandoned at 0-0 in 25' due to insect invasion

### 2023/24

- ogol: 182 jogos casados (edição 177600 do ogol, 182 jogos)
- decidido fora de campo — ASC SNIM ASC Entou (2023-09-16): awarded 0-3; originally 1-0; SNIM fielded suspended player (Salem Salem M bareck)
- decidido fora de campo — ASC Gendrim FC Ksar (2024-02-25): awarded 3-0, originally 1-1

### 2024/25

- FC Nzidane x AS Pompiers (rodada 27): 2-2, como o ogol, o Soccerway e a tabela da Wikipédia fr (a RSSSF dá 1-1); a classificação fica com os números dos jogos nesses dois clubes, um gol a mais para cada um que a tabela da RSSSF (Pompiers 31-30, Nzidane 31-42; pontos e posições iguais) (MTN1-008)
- o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados, por causa da guerra no Sudão, sem poder ganhar o título ("hors concours"): o Al-Hilal terminou em 1º ("champion d'honneur") e o campeão é o FC Nouadhibou, 2º (decisão do Guilherme, 16/12/2026, D-147 A: os jogos e a tabela como a página); em 2025/26 os dois foram jogar a liga de Ruanda
- ogol: 235 jogos casados (edição 189439 do ogol, 240 jogos)
- tabela publicada x jogos — maur2025:24: AS Pompiers tabela [30, 9, 11, 10, 30, 29] jogos [30, 9, 11, 10, 31, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — maur2025:24: FC Nzidane tabela [30, 6, 12, 12, 30, 41] jogos [30, 6, 12, 12, 31, 42] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- corrigido — FC Nzidane x AS Pompiers (2025-05-03): placar 2-2 (ogol, Soccerway e a tabela da Wikipédia fr 2024-2025); a RSSSF dá 1-1 (MTN1-008)
- placar diferente no ogol — ASC SNIM x Nouakchott King's (2024-10-19): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — ASC SNIM x FC Tevragh-Zeïne (2024-12-14): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Pompiers x AS Garde Nationale (2025-05-14): RSSSF 1-3, ogol 3-1; fica o da RSSSF
- decidido fora de campo — AS Garde Nationale FC Nzidane (2024-10-28): awarded 0-3; originally 0-0
- decidido fora de campo — FC Ksar Al-Hilal de Omdurman (2025-04-25): awarded 3-0; originally 1-1, Hilal fielded six foreign players; five are allowed

### 2025/26

- Kaédi FC 1-0 Nouakchott King's (rodada 13): RSSSF e ogol 1-0; o Soccerway e a tabela da Wikipédia fr dão 0-0: fica o da RSSSF, com a nota no jogo, até uma 5ª fonte (MTN1-009)
- ogol: 182 jogos casados (edição 206677 do ogol, 182 jogos)
- decidido fora de campo — Kaédi FC ASC Gendrim (2025-12-07): awarded 3-0, originally 0-0; Gendrim fielded six foreigners
- decidido fora de campo — FC Tevragh-Zeïne ASC Gendrim (2025-12-13): awarded 3-0, originally 1-2; Gendrim fielded six foreigners


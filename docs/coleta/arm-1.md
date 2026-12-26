# Campeonato Armênio — coleta de dados

Gerado por `python coleta/arm-1/importar.py`. Pacote em `data/coleta/arm-1/pacote/`.

**Edições:** 35, de 1992 a 2025/26: a liga da Armênia independente (a Liga Premier desde 1999). Os 34 títulos e a primavera de transição de 1995 (dois grupos de 6, sem campeão, como o 2021/22 do ukr-1). Ano civil de 1992 a 1995, outono-primavera em 1995/96 e 1996/97, o outono de transição de 1997, ano civil de 1998 a 2011, a temporada longa de 2012/13 (março de 2012 a maio de 2013) e outono-primavera desde 2013/14. 1992 com dois campeões (Shirak e Homenetmen, hoje Pyunik; coluna `co_campeao`, D-07). Ficam de fora a liga da RSS da Armênia (1936 a 1991), as barragens com a 2ª divisão e 2026/27 (escopo A, Guilherme, 22/12/2026).

**Total:** 4772 jogos (3375 com data, 3666 com rodada), 14623 gols, 49 clubes. Sem a ESPN e sem o football-data (não têm a liga armênia): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero, "liga-armenia"): base dos jogos desde 2007, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1993 a 2006 vêm vazias, e 1992 não está no seletor); calendários em `data/cache/ogol-arm-1/`. A página da competição não traz o seletor de edições: o baixador usa a de uma edição;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); em 2005, os dois jogos do grupo de rebaixamento vêm de "OneLegResult"; o jogo-desempate de 2008, da ficha "Decision game";
- RSSSF: a página de cada temporada (tablesa/arme92.html a arme09.html, arme95/arme96/arme97/arme97b para 1995 a 1997, arme2010.html a arme2026.html): as tabelas e, de 1996/97 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, voto na conferência do ogol; os jogos anulados (1999, 2001, 2020/21, 2021/22) com o placar de campo; a lista de campeões (armechamp.html) e a de artilheiros (armetops.html); as notas de W.O. das rodadas ("awarded", "Technical result") marcam "awd" também na era do ogol (`awd_rsssf`);
- transfermarkt (revisão de 26/12/2026): o calendário de 2007 a 2025/26 (`data/coleta/arm-1/transfermarkt/calendario.csv`, `baixar.py tm`), para as datas por duas fontes: quando o transfermarkt e a RSSSF (a data de um dia só da rodada ou da linha) concordam num dia diferente do ogol, fica o delas, com a nota (datas.py, `datas_duas_fontes`); a data do jogo adiado de 2011 (ARM1-009); o W.O. de 2011 (ARM1-005);
- Wikipédia ru (revisão de 26/12/2026, 3ª fonte, sem leitor no importador: as páginas que a revisão baixou em `data/cache/revisao/ARM1/`): os nomes dos artilheiros de 1998, 2000 e 2003 (ARM1-007), o 5-0 de 1998 (ARM1-011), a ordem de 2020/21 e os motivos das readmissões de 2010, 2024/25 e 2025/26.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado (D-18; revisão de 26/12/2026): só a zona de queda (a marca "R" da Wikipédia en e, onde ela não marca, a linha da RSSSF: `ZONA_EXTRA`), pelo `rebaixados.situacao_queda` comum; quem saiu da liga fora da zona não caiu (`NAO_REBAIXADOS`, com o motivo: fusão, desistência, dissolução, exclusão; a linha zerada "Withdrew" da temporada seguinte não conta como presença); quem estava na zona e jogou a seguinte fica sem a marca, com a nota "rebaixado em campo, readmitido" e o motivo (`READMITIDOS`). W.O. pela nota (revisão de 26/12/2026, ARM1-006): "Match awarded." e as outras formas, pelo leitor comum `fora_de_campo.ler`, marcam "awd" (os gols do 3-0 ficam quando as tabelas os contam). Datas da RSSSF pelo leitor comum `intervalos.py`: o intervalo fica sem data, com a nota "data entre ..." (D-228), e o dia com "?" fica, com a nota "data incerta" (D-246). Nomes de época (D-03): os da maior tabela da Wikipédia de cada temporada, pelo `epocas.py` comum (`epoca:` no `nomes_fonte`). Artilheiros: a lista da RSSSF, com o nome corrigido onde duas fontes (Wikipédia ru e o artigo en do jogador) se conferem (`CORRIGE_ARTILHEIRO`, D-75). Clube com os resultados anulados: os jogos ficam sem placar (n/p), com o de campo na observação, e ele no fim da classificação, sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Formatos:** pontos corridos, quase sempre em quatro turnos (8 clubes, 28 rodadas). 1992: dois grupos de 12 e depois o grupo do título e o de rebaixamento (12 cada), que levam só os jogos da 1ª fase entre os clubes do grupo (a classificação final usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`). 1995: dois grupos de 6, sem campeão. 1998, 2005 e 2019/20: fase regular e depois o grupo do título e o de rebaixamento (em 2005, o grupo do título leva só o confronto direto da 1ª fase). 2008: Pyunik e Ararat empatados no 1º lugar, título decidido num jogo extra (19/11/2008, Pyunik 2-1, na prorrogação). 2012/13: 8 clubes em 42 rodadas.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 36 tabelas, confronto direto em 5, número de vitórias em 4).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 24 | 408 | 1747 | 0 | 2 / 6 | Shirak e Pyunik | — |
| 1993 | 15 | 210 | 866 | 0 | 2 / 0 | Ararat Yerevan | — |
| 1994 | 15 | 210 | 820 | 0 | 2 / 0 | Shirak | — |
| 1995 | 12 | 60 | 205 | 0 | 2 / 2 | — (sem campeão) | — |
| 1995/96 | 12 | 132 | 508 | 0 | 2 / 0 | Pyunik | — |
| 1996/97 | 12 | 132 | 459 | 0 | 2 / 0 | Pyunik | — |
| 1997 | 10 | 90 | 291 | 0 | 2 / 0 | FC Yerevan | — |
| 1998 | 9 | 108 | 370 | 0 | 4 / 2 | Araks Ararat | — |
| 1999 | 10 | 158 | 485 | 0 | 2 / 0 | Shirak | — |
| 2000 | 8 | 112 | 365 | 0 | 2 / 0 | Araks Ararat | — |
| 2001 | 13 | 133 | 468 | 0 | 2 / 0 | Pyunik | — |
| 2002 | 12 | 132 | 459 | 0 | 2 / 0 | Pyunik | — |
| 2003 | 8 | 112 | 372 | 0 | 2 / 0 | Pyunik | — |
| 2004 | 8 | 112 | 323 | 0 | 2 / 0 | Pyunik | — |
| 2005 | 9 | 104 | 287 | 0 | 6 / 0 | Pyunik | — |
| 2006 | 8 | 112 | 364 | 0 | 2 / 0 | Pyunik | — |
| 2007 | 8 | 112 | 298 | 0 | 2 / 0 | Pyunik | — |
| 2008 | 8 | 113 | 257 | 0 | 2 / 0 | Pyunik | — |
| 2009 | 8 | 112 | 308 | 0 | 2 / 0 | Pyunik | — |
| 2010 | 8 | 112 | 316 | 0 | 2 / 0 | Pyunik | — |
| 2011 | 8 | 112 | 258 | 0 | 2 / 0 | Ulisses | — |
| 2012/13 | 8 | 168 | 414 | 0 | 1 / 1 | Shirak | — |
| 2013/14 | 8 | 112 | 288 | 0 | 1 / 1 | Urartu | — |
| 2014/15 | 8 | 112 | 318 | 0 | 2 / 0 | Pyunik | — |
| 2015/16 | 8 | 112 | 272 | 0 | 2 / 0 | Alashkert | — |
| 2016/17 | 6 | 90 | 198 | 0 | 2 / 0 | Alashkert | — |
| 2017/18 | 6 | 90 | 236 | 0 | 2 / 0 | Alashkert | Shirak -12 pontos |
| 2018/19 | 9 | 144 | 334 | 0 | 2 / 0 | Ararat-Armenia | — |
| 2019/20 | 10 | 125 | 340 | 0 | 5 / 0 | Ararat-Armenia | — |
| 2020/21 | 10 | 116 | 234 | 0 | 2 / 0 | Alashkert | — |
| 2021/22 | 10 | 157 | 348 | 0 | 2 / 0 | Pyunik | — |
| 2022/23 | 10 | 180 | 446 | 0 | 2 / 0 | Urartu | — |
| 2023/24 | 10 | 180 | 503 | 0 | 2 / 0 | Pyunik | — |
| 2024/25 | 11 | 165 | 518 | 0 | 2 / 0 | Noah | — |
| 2025/26 | 10 | 135 | 348 | 0 | 1 / 1 | Ararat-Armenia | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- 5 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 5 com o vencedor pelas tabelas
- tabela (grupo 2) da Wikipédia x jogos — Kasakh tabela [22, 8, 6, 8, 32, 37, 22] jogos [22, 8, 6, 8, 33, 37, 22]
- tabela (grupo 2) da Wikipédia x jogos — Armavir tabela [22, 2, 3, 17, 14, 78, 7] jogos [22, 2, 3, 17, 14, 79, 7]
- tabela (grupo 2) da RSSSF x jogos — Kasakh tabela [22, 8, 6, 8, 32, 37, 22] jogos [22, 8, 6, 8, 33, 37, 22]
- tabela (grupo 2) da RSSSF x jogos — Armavir tabela [22, 2, 3, 17, 14, 78, 7] jogos [22, 2, 3, 17, 14, 79, 7]
- tabela da Wikipédia x jogos — Urartu tabela [22, 17, 2, 3, 77, 26, 36] jogos [22, 17, 2, 3, 77, 25, 36]
- tabela da Wikipédia x jogos — BMA-Arai Echmiadzin tabela [22, 3, 5, 14, 30, 61, 11] jogos [22, 3, 5, 14, 29, 61, 11]
- tabela da RSSSF x jogos — Urartu tabela [22, 17, 2, 3, 77, 26, 36] jogos [22, 17, 2, 3, 77, 25, 36]
- tabela da RSSSF x jogos — BMA-Arai Echmiadzin tabela [22, 3, 5, 14, 30, 61, 11] jogos [22, 3, 5, 14, 29, 61, 11]
- tabela da Wikipédia x jogos — Kasakh tabela [22, 15, 3, 4, 60, 26, 33] jogos [22, 15, 3, 4, 61, 26, 33]
- tabela da Wikipédia x jogos — Shengavit tabela [22, 13, 5, 4, 53, 31, 31] jogos [22, 14, 5, 3, 56, 28, 33]
- tabela da Wikipédia x jogos — Impuls tabela [22, 13, 4, 5, 54, 33, 30] jogos [22, 13, 4, 5, 54, 36, 30]
- tabela da Wikipédia x jogos — Aznavour tabela [22, 11, 5, 6, 42, 29, 27] jogos [22, 11, 5, 6, 45, 29, 27]
- tabela da Wikipédia x jogos — Lori tabela [22, 9, 4, 9, 45, 63, 22] jogos [22, 9, 4, 9, 45, 53, 22]
- tabela da Wikipédia x jogos — Nig Aparan tabela [22, 6, 3, 13, 35, 52, 15] jogos [22, 5, 3, 14, 32, 55, 13]
- tabela da Wikipédia x jogos — Armavir tabela [22, 5, 5, 12, 28, 57, 15] jogos [21, 5, 5, 11, 30, 53, 15]
- tabela da Wikipédia x jogos — Akhtamar tabela [22, 5, 5, 12, 28, 42, 15] jogos [23, 5, 5, 13, 29, 47, 15]
- tabela da RSSSF x jogos — Kasakh tabela [22, 15, 3, 4, 60, 26, 33] jogos [22, 15, 3, 4, 61, 26, 33]
- tabela da RSSSF x jogos — Shengavit tabela [22, 13, 5, 4, 53, 31, 31] jogos [22, 14, 5, 3, 56, 28, 33]
- tabela da RSSSF x jogos — Impuls tabela [22, 13, 4, 5, 54, 33, 30] jogos [22, 13, 4, 5, 54, 36, 30]
- tabela da RSSSF x jogos — Aznavour tabela [22, 11, 5, 6, 42, 29, 27] jogos [22, 11, 5, 6, 45, 29, 27]
- tabela da RSSSF x jogos — Lori tabela [22, 9, 4, 9, 45, 63, 22] jogos [22, 9, 4, 9, 45, 53, 22]
- tabela da RSSSF x jogos — Nig Aparan tabela [22, 6, 3, 13, 35, 52, 15] jogos [22, 5, 3, 14, 32, 55, 13]
- tabela da RSSSF x jogos — Armavir tabela [22, 5, 5, 12, 28, 57, 15] jogos [21, 5, 5, 11, 30, 53, 15]
- tabela da RSSSF x jogos — Akhtamar tabela [22, 5, 5, 12, 28, 42, 15] jogos [23, 5, 5, 13, 29, 47, 15]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Nig Aparan', 'Akhtamar'])
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Lernagorts Kapan não está na temporada seguinte, mas não caiu: desistiu antes do começo de 1993 (Wikipédia en, 1993: "Syunik Kapan withdrew before start of the season")
- Kilikia (1992) não está na temporada seguinte, mas não caiu: fundiu-se com o Malatia no começo de 1993, e a vaga ficou com o Malatia-Kilikia (Wikipédia, artigo Kilikia FC: "At the beginning of 1993, the club merged with fellow financially struggling club FC Malatia")
- Shengavit não está na temporada seguinte, mas não caiu: o 14º lugar no grupo de rebaixamento o mantinha na liga (Wikipédia: "APL"), mas o clube deixou de existir em 1993 (Wikipédia, artigo Shengavit FC: "The clubs existed between 1990 and 1993"; "1993–2007 No Participation")
- Malatia: rebaixado em campo, readmitido: fundiu-se com o Kilikia (12º) no começo de 1993, e o Malatia-Kilikia jogou a liga de 1993 (Wikipédia en, 1993: "Kilikia FC merged with FC Malatia to form Malatia-Kilikia Yerevan")
- título dividido entre Shirak e Pyunik (D-07): Shirak e Homenetmen terminaram empatados em tudo no grupo do título e dividiram o título, sem jogo de desempate (RSSSF, arme92.html: "Shirak and Homenetmen shared the championship"; armechamp.html: "Shirak Gyumri and Homenetmen Yerevan")

### 1993

- Impuls não está na temporada seguinte, mas não caiu: desistiu antes do começo de 1994 e foi dissolvido (Wikipédia en, 1994: "Impuls withdrew before start of the season"; artigo Impuls FC: "In 1994, the club was dissolved due to financial difficulties")

### 1994

- sem ocorrências

### 1995

- tabela (grupo 2) da Wikipédia x jogos — Pyunik tabela [10, 5, 4, 1, 31, 8, 19] jogos [10, 5, 4, 1, 30, 7, 19]
- tabela (grupo 2) da Wikipédia x jogos — Kotayk tabela [10, 4, 3, 3, 18, 13, 15] jogos [10, 4, 3, 3, 17, 12, 15]
- tabela (grupo 2) da RSSSF x jogos — Pyunik tabela [10, 5, 4, 1, 31, 8, 19] jogos [10, 5, 4, 1, 30, 7, 19]
- tabela (grupo 2) da RSSSF x jogos — Kotayk tabela [10, 4, 3, 3, 18, 13, 15] jogos [10, 4, 3, 3, 17, 12, 15]
- a classificação final traz os números das tabelas publicadas (primeira fase), não a soma dos jogos
- sem campeão: primavera de transição para o calendário outono-primavera, em dois grupos de 6, sem campeão (RSSSF, armechamp.html: "transitional spring season (Shirak and Ararat won groups)"); o último de cada grupo caiu

### 1995/96

- sem ocorrências

### 1996/97

- RSSSF rodada a rodada: 130 de 132 jogos da matriz com a rodada (13 com a data)
- Van Yerevan não está na temporada seguinte, mas não caiu: faliu e foi dissolvido antes do começo de 1997 (Wikipédia en, 1997: "Van Yerevan were went into bankruptcy and disbanded before the start of the season")
- BKMA Yerevan não está na temporada seguinte, mas não caiu: faliu e desistiu depois do outono, e os jogos restantes foram dados por 3-0 aos adversários (Wikipédia: "went into bankruptcy and withdrew from the competition after autumn season"; RSSSF, arme97.html: "CSKA went into bankruptcy after the fall season")

### 1997

- placar diferente na RSSSF — Erebuni-Homenmen x Pyunik (rodada 15): matriz 3-0, RSSSF 4-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Pyunik x FC Yerevan (rodada 18): matriz 1-3, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- Araks Ararat x Shirak (rodada 1): fica 0-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- RSSSF rodada a rodada: 62 de 90 jogos da matriz com a rodada (0 com a data); 2 jogos da RSSSF sem par na matriz (ex.: Karabakh - Dvin 0-0 Aug 20, rodada 2)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Araks Ararat', 'Ararat Yerevan'])
- Kotayk não está na temporada seguinte, mas não caiu: excluído antes do começo de 1998, por não pagar a taxa de inscrição (Wikipédia en, 1998: "Kotayk were expelled from the competition because did not pay the start tax"; RSSSF, arme98.html: "Kotayk Abovyan failed to pay the start tax and do not participate")

### 1998

- Erebuni-Homenmen x FC Yerevan (rodada 3): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- RSSSF rodada a rodada: 92 de 108 jogos da matriz com a rodada (0 com a data); 7 jogos da RSSSF sem par na matriz (ex.: Pyunik 3-0 Kotayk, rodada 1)
- tabela da Wikipédia x jogos — Shirak tabela [16, 13, 3, 0, 41, 8, 42] jogos [16, 13, 3, 0, 42, 9, 42]
- tabela da Wikipédia x jogos — Araks Ararat tabela [16, 12, 3, 1, 43, 10, 39] jogos [16, 12, 3, 1, 44, 11, 39]
- tabela da Wikipédia x jogos — FC Yerevan tabela [16, 8, 3, 5, 25, 16, 27] jogos [16, 8, 3, 5, 26, 17, 27]
- tabela da Wikipédia x jogos — Erebuni-Homenmen tabela [16, 7, 4, 5, 19, 13, 25] jogos [16, 7, 4, 5, 22, 17, 25]
- tabela da Wikipédia x jogos — Ararat Yerevan tabela [16, 5, 5, 6, 14, 18, 20] jogos [16, 5, 5, 6, 20, 23, 20]
- tabela da Wikipédia x jogos — Pyunik tabela [16, 5, 3, 8, 17, 28, 18] jogos [16, 5, 3, 8, 18, 29, 18]
- tabela da Wikipédia x jogos — Dvin Artashat tabela [16, 4, 5, 7, 19, 24, 17] jogos [16, 4, 5, 7, 24, 30, 17]
- tabela da Wikipédia x jogos — Lernayin Artsakh tabela [16, 2, 5, 9, 14, 28, 11] jogos [16, 2, 5, 9, 18, 29, 11]
- tabela da RSSSF x jogos — Shirak tabela [16, 13, 3, 0, 41, 8, 42] jogos [16, 13, 3, 0, 42, 9, 42]
- tabela da RSSSF x jogos — Araks Ararat tabela [16, 12, 3, 1, 43, 10, 39] jogos [16, 12, 3, 1, 44, 11, 39]
- tabela da RSSSF x jogos — FC Yerevan tabela [16, 8, 3, 5, 25, 16, 27] jogos [16, 8, 3, 5, 26, 17, 27]
- tabela da RSSSF x jogos — Erebuni-Homenmen tabela [16, 7, 4, 5, 19, 13, 25] jogos [16, 7, 4, 5, 22, 17, 25]
- tabela da RSSSF x jogos — Ararat Yerevan tabela [16, 5, 5, 6, 14, 18, 20] jogos [16, 5, 5, 6, 20, 23, 20]
- tabela da RSSSF x jogos — Pyunik tabela [16, 5, 3, 8, 17, 28, 18] jogos [16, 5, 3, 8, 18, 29, 18]
- tabela da RSSSF x jogos — Dvin Artashat tabela [16, 4, 5, 7, 19, 24, 17] jogos [16, 4, 5, 7, 24, 30, 17]
- tabela da RSSSF x jogos — Lernayin Artsakh tabela [16, 2, 5, 9, 14, 28, 11] jogos [16, 2, 5, 9, 18, 29, 11]
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Pyunik não está na temporada seguinte, mas não caiu: o Kilikia ficou com a vaga dele em 1999 (RSSSF, arme98.html: "Pyunik become Kilikia"; Wikipédia, artigo Kilikia FC: "In 1999, Kilikia F.C. had replaced the financially struggling club Pyunik Yerevan in the Premier League")
- artilheiro Ara Hakobyan: Ara Hakobyan (nascido em 1980), não o irmão Aram: a Wikipédia ru da temporada ("Ара Акопян") e o artigo en de Ara Hakobyan (clubes Dvin, Tsement/Araks e Banants; "Armenian Premier League Record For Most Goals Scored in a Season: 45 goals (2003)"); a RSSSF escreve "Aram" (ARM1-007)

### 1999

- 14 jogos do Lernayin Artsakh anulados (n/p, sem placar; o de campo na observação): o Karabakh Stepanakert foi excluído por problemas financeiros e os resultados dele foram anulados, porque jogou menos da metade dos jogos (RSSSF, arme99.html: "Karabakh (Stepanakert) were expelled for financial problems, their results were annulled"; Wikipédia: "expelled during the season due to financial trouble")
- RSSSF rodada a rodada: 141 de 158 jogos da matriz com a rodada (117 com a data); 18 jogos da RSSSF sem par na matriz (ex.: Karabakh 0-1 Yerevan, rodada 1)
- FC Yerevan não está na temporada seguinte, mas não caiu: desistiu antes do começo de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season"; Wikipédia en, 2000: "Withdrew")
- Erebuni-Homenmen não está na temporada seguinte, mas não caiu: desistiu antes do começo de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season"; Wikipédia en, 2000: "Withdrew")
- Kilikia: rebaixado em campo, readmitido: perdeu o play-off com o Mika-Kasakh (0-1, 12/12/1999) e ficou porque o FK Yerevan e o Erebuni desistiram antes de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season; because of this, Kilikia kept their place")

### 2000

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- Araks Ararat não está na temporada seguinte, mas não caiu: em agosto de 2001 o Spartak Yerevan ficou com o lugar dele na liga (Wikipédia, 2001: "Araks Ararat FC were dissolved and Spartak Yerevan took their place in the championship"; RSSSF, arme01.html: "Araks Ararat changed name to Spartak Yerevan")
- artilheiro Ara Hakobyan: Ara Hakobyan (nascido em 1980), não o irmão Aram: a Wikipédia ru da temporada ("Ара Акопян") e o artigo en de Ara Hakobyan (clubes Dvin, Tsement/Araks e Banants; "Armenian Premier League Record For Most Goals Scored in a Season: 45 goals (2003)"); a RSSSF escreve "Aram" (ARM1-007)

### 2001

- 1 jogos do Kilikia anulados (n/p, sem placar; o de campo na observação): o Kilikia foi expulso depois de 1 jogo, por não pagar a taxa de inscrição e se recusar a jogar duas vezes, e o resultado foi anulado (RSSSF, arme01.html: "Kilikia did not play entrance fee and refused to play twice, leading to their expulsion"; Wikipédia: "expelled after playing a one match")
- RSSSF rodada a rodada: 131 de 133 jogos da matriz com a rodada (131 com a data); 2 jogos da RSSSF sem par na matriz (ex.: Pyunik 3-2 Kilikia, rodada 1)
- Lori: rebaixado em campo, readmitido: o Malatia foi dissolvido antes de 2002 e o Lori ficou com a vaga (Wikipédia en, 2002: "Malatia were disbanded before the season began, therefore FC Lori were given the chance to stay up", sem fonte citada)

### 2002

- RSSSF rodada a rodada: 132 de 132 jogos da matriz com a rodada (132 com a data)
- Spartak Yerevan não está na temporada seguinte, mas não caiu: fundiu-se com o Banants antes de 2003 (RSSSF, arme03.html: "Banants and Spartak have merged")
- Ararat Yerevan não está na temporada seguinte, mas não caiu: excluído antes do começo de 2003 (Wikipédia en, 2003: "Ararat Yerevan were expelled before start of the season")
- Zvartnots-AAL não está na temporada seguinte, mas não caiu: desistiu antes do começo de 2003 (Wikipédia en, 2003: "Lernayin Artsakh, Zvartnots-AAL and Armavir were withdraw before start of the season")
- Lernayin Artsakh não está na temporada seguinte, mas não caiu: desistiu antes do começo de 2003 (Wikipédia en, 2003: "Lernayin Artsakh, Zvartnots-AAL and Armavir were withdraw before start of the season")

### 2003

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- artilheiro Ara Hakobyan: Ara Hakobyan (nascido em 1980), não o irmão Aram: a Wikipédia ru da temporada ("Ара Акопян") e o artigo en de Ara Hakobyan (clubes Dvin, Tsement/Araks e Banants; "Armenian Premier League Record For Most Goals Scored in a Season: 45 goals (2003)"); a RSSSF escreve "Aram" (ARM1-007)

### 2004

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- Shirak: rebaixado em campo, readmitido: em dezembro de 2004 a federação revogou o rebaixamento, como primeiro passo do aumento da liga para 14 clubes (RSSSF, arme04.html: "the executive committee of the AFA decided to revoke the relegation of Shirak")

### 2005

- 2 jogos da fase Grupo de rebaixamento pelos resultados da Wikipédia ("OneLegResult"), sem a matriz
- RSSSF rodada a rodada: 104 de 104 jogos da matriz com a rodada (104 com a data); 30 jogos da RSSSF sem par na matriz (ex.: Mika-2 Ashtarak 0-2 Pyunik Yerevan, rodada 1)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Kotayk não está na temporada seguinte, mas não caiu: dissolvido antes do começo de 2006 (Wikipédia en, 2006: "Kotayk were disbanded before start of the season"; RSSSF, arme06.html: "Esteghlal-Kotayk disbanded just before season")
- Lernagorts Kapan não está na temporada seguinte, mas não caiu: o Lernagorts-Ararat, que a RSSSF chama de Ararat Yerevan, foi dissolvido depois da temporada (RSSSF, arme06.html: "Ararat Yerevan disbanded and newly promoted Ararat-2 reverted to their old name - Ararat")
- Lernayin Artsakh não está na temporada seguinte, mas não caiu: desistiu depois de 11 jogos, e os jogos restantes foram dados por 0-3 contra ele (RSSSF, arme05.html: "Lernayin Artsakh Yerevan withdrew after playing 11 matches"; Wikipédia: "withdrew after 11 matches")

### 2006

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)

### 2007

- Shirak x Pyunik (2007-09-23): rodada 14, não R21 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 14ª rodada nesta data)
- Shirak 1-5 Pyunik (2007-09-26): fica Pyunik 0-0 Shirak (o ogol repete neste jogo o resultado e o mando do outro jogo do par, de 23/09/2007; a RSSSF (21ª rodada) e a matriz da Wikipédia dão Pyunik 0-0 Shirak)
- Pyunik x Shirak (2007-09-26): rodada 21, não R14 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 21ª rodada nesta data)
- datas por duas fontes (datas.py): 24 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas

### 2008

- datas por duas fontes (datas.py): 111 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Pyunik x Ararat Yerevan: ogol 0-1, 1-0, 2-1; Wikipédia 1-0, 0-1
- ordem da RSSSF diferente da Wikipédia en (as fontes divergem na ordem (Wikipédia en, RSSSF) e nenhuma dupla concorda): fica a en; a RSSSF dá 1º Ararat Yerevan, 2º Pyunik

### 2009

- Gandzasar Kapan x Pyunik (2009-04-26): fica 0-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-3, que fecha pior com as tabelas
- Ararat Yerevan x Urartu (2009-06-14): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-2, que fecha pior com as tabelas
- Ararat Yerevan 0-3 Urartu (2009-06-14): W.O. pela nota da RSSSF ("awarded 0-3; originally 0-2,"), que o ogol e a matriz não marcavam
- datas por duas fontes (datas.py): 112 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas

### 2010

- Gandzasar Kapan x Pyunik (2010-06-26): fica Pyunik 0-1 Gandzasar Kapan (mando da matriz da Wikipédia); o ogol dá Gandzasar Kapan 1-0 Pyunik
- Pyunik x Gandzasar Kapan (2010-09-14): fica Gandzasar Kapan 0-3 Pyunik (mando da matriz da Wikipédia); o ogol dá Pyunik 3-0 Gandzasar Kapan
- Pyunik x Kilikia (2010-05-05): fica Kilikia 0-3 Pyunik (mando da matriz da Wikipédia); o ogol dá Pyunik 3-0 Kilikia
- Kilikia x Pyunik (2010-07-03): fica Pyunik 4-2 Kilikia (mando da matriz da Wikipédia); o ogol dá Kilikia 2-4 Pyunik
- Impuls (2009) x Kilikia (2010-06-13): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-3, que fecha pior com as tabelas
- Impuls (2009) 0-3 Kilikia (2010-06-13): W.O. pela nota da RSSSF ("awarded 0-3; originally 2-3; Impuls fielded"), que o ogol e a matriz não marcavam
- Gandzasar Kapan 3-0 Kilikia (2010-09-26): W.O. pela nota da RSSSF ("awarded 3-0, Kilikia dns"), que o ogol e a matriz não marcavam
- datas por duas fontes (datas.py): 112 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas
- Kilikia não está na temporada seguinte, mas não caiu: dissolvido depois da temporada, o que salvou o Shirak da queda (RSSSF, arme2010.html: "Kilikia were dissolved after the season, saving Shirak from relegation"; Wikipédia: "Kilikia decided not to participate in 2011")
- Shirak: rebaixado em campo, readmitido: o Kilikia foi dissolvido depois da temporada, e o comitê executivo da federação manteve o Shirak em 12/11/2010 (RSSSF, arme2010.html: "Kilikia were dissolved after the season, saving Shirak from relegation"; Wikipédia ru, 2011)

### 2011

- Pyunik x Impuls (2009): data e placar corrigidos para 2-2 em 2011-10-14 (o ogol dá Pyunik 1-0 Impuls em 18/09/2011, a data da 22ª rodada; o transfermarkt dá o jogo adiado, 2-2 em 14/10/2011 (o placar da matriz da Wikipédia e da RSSSF, arme2011.html))
- 2 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Mika x Shirak (2011-07-24, 17:00 no ogol); Ararat Yerevan x Urartu (2011-07-24, 17:00 no ogol)
- Shirak x Gandzasar Kapan (2011-10-02): fica 3-0 (W.O. dado ao Shirak; em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2011.html: "Shirak-Gandzasar awarded 3-0 (original score 1-0)"; o transfermarkt dá 3-0; as tabelas da Wikipédia en, da RSSSF e da ru contam o 3-0))
- datas por duas fontes (datas.py): 112 jogos do ogol casados com o transfermarkt e 0 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Shirak x Gandzasar Kapan: ogol 0-2, 3-0; Wikipédia 0-2, 1-0

### 2012/13

- Impuls (2009) x Ararat Yerevan: placar corrigido para 4-1 (o ogol dá Impuls 4-0 Ararat Yerevan; a RSSSF (arme2013.html) e a matriz da Wikipédia dão 4-1, que fecha com as tabelas)
- Gandzasar Kapan x Ararat Yerevan: placar corrigido para 2-0 (o ogol dá Gandzasar Kapan 1-0 Ararat Yerevan; a RSSSF (arme2013.html) e a matriz da Wikipédia dão 2-0, que fecha com as tabelas)
- datas por duas fontes (datas.py): 168 jogos do ogol casados com o transfermarkt e 168 com a data da RSSSF; 6 com outro dia nas duas: Ararat Yerevan x Pyunik: 2012-05-05 (data do transfermarkt e da RSSSF; o ogol dá 06/05/2012); Ulisses x Urartu: 2012-05-05 (data do transfermarkt e da RSSSF; o ogol dá 06/05/2012); Impuls (2009) x Gandzasar Kapan: 2013-05-03 (data do transfermarkt e da RSSSF; o ogol dá 04/05/2013); Urartu x Mika: 2013-05-03 (data do transfermarkt e da RSSSF; o ogol dá 04/05/2013); Ararat Yerevan x Ulisses: 2013-05-03 (data do transfermarkt e da RSSSF; o ogol dá 04/05/2013); Pyunik x Shirak: 2013-05-03 (data do transfermarkt e da RSSSF; o ogol dá 04/05/2013)
- tabela da Wikipédia x jogos — Mika tabela [42, 24, 7, 11, 57, 39, 79] jogos [42, 24, 7, 11, 57, 40, 79] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Ararat Yerevan tabela [42, 9, 6, 27, 27, 70, 33] jogos [42, 9, 6, 27, 28, 69, 33] (a tabela da RSSSF fecha com os jogos)
- Impuls (2009) não está na temporada seguinte, mas não caiu: dissolvido no fim da temporada (RSSSF, arme2013.html: "Impuls were dissolved at the end of the season"; Wikipédia: "the team was dissolved by the decision of the owners")

### 2013/14

- datas por duas fontes (datas.py): 111 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas
- tabela da Wikipédia x jogos — Ulisses tabela [28, 7, 4, 17, 21, 46, 25] jogos [28, 7, 4, 17, 21, 45, 25] (a tabela da RSSSF fecha com os jogos)

### 2014/15

- datas por duas fontes (datas.py): 112 jogos do ogol casados com o transfermarkt e 112 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Urartu x Gandzasar Kapan: ogol 2-0, 3-3; Wikipédia 3-3, 3-0

### 2015/16

- Urartu 0-0 Gandzasar Kapan (2016-05-21): fica Gandzasar Kapan 0-0 Urartu (o ogol dá Urartu 0-0 Gandzasar (21/05/2016), o que deixaria o Urartu com 3 jogos em casa contra o Gandzasar num campeonato de 4 turnos; a RSSSF (arme2016.html, 28ª rodada: "Gandzasar 0-0 Banants", 22/05) e o transfermarkt dão o jogo em Kapan (a matriz da Wikipédia, que também difere da RSSSF em outro jogo do par, dá o 0-0 em Yerevan))
- Ulisses x Shirak (2016-03-02): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Gandzasar Kapan x Ulisses (2016-03-13): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Alashkert x Ulisses (2016-03-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ulisses x Mika (2016-03-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Pyunik x Ulisses (2016-04-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ulisses x Urartu (2016-04-09): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Ulisses x Ararat Yerevan (2016-04-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Shirak x Ulisses (2016-04-24): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ulisses x Gandzasar Kapan (2016-04-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Ulisses x Alashkert (2016-05-08): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Mika x Ulisses (2016-05-15): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Urartu x Ulisses (2016-05-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ulisses x Pyunik (2016-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 13 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- Gandzasar Kapan 3-0 Ulisses (2015-08-15): W.O. pela nota da RSSSF ("awarded 3-0"), que o ogol e a matriz não marcavam
- Ulisses 0-3 Alashkert (2015-10-25): W.O. pela nota da RSSSF ("awarded 0-3"), que o ogol e a matriz não marcavam
- datas por duas fontes (datas.py): 99 jogos do ogol casados com o transfermarkt e 99 com a data da RSSSF; 5 com outro dia nas duas: Urartu x Ulisses: 2015-11-21 (data do transfermarkt e da RSSSF; o ogol dá 25/11/2015); Urartu x Alashkert: 2016-03-12 (data do transfermarkt e da RSSSF; o ogol dá 15/03/2016); Gandzasar Kapan x Urartu: 2016-04-03 (data do transfermarkt e da RSSSF; o ogol dá 02/04/2016); Urartu x Pyunik: 2016-04-23 (data do transfermarkt e da RSSSF; o ogol dá 24/04/2016); Gandzasar Kapan x Urartu: 2016-05-22 (data do transfermarkt e da RSSSF; o ogol dá 21/05/2016)
- placar diferente na matriz da Wikipédia — Ararat Yerevan x Ulisses: ogol 2-0, 3-1; Wikipédia 2-0, 3-0
- placar diferente na matriz da Wikipédia — Urartu x Gandzasar Kapan: ogol 0-1, 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Gandzasar Kapan x Urartu: ogol 0-0, 2-1; Wikipédia 1-1, 2-1
- Mika não está na temporada seguinte, mas não caiu: desistiu antes de 2016/17, por problemas financeiros (RSSSF, arme2017.html: "Mika (Yerevan) withdrew for financial reasons")
- Ulisses não está na temporada seguinte, mas não caiu: expulso nas férias de inverno, com os jogos restantes dados por 0-3 contra ele (RSSSF, arme2016.html: "Ulysses were expelled during the winter break"; Wikipédia: "Ulisses were expelled from the league after their licence was revoked")

### 2016/17

- datas por duas fontes (datas.py): 90 jogos do ogol casados com o transfermarkt e 90 com a data da RSSSF; 1 com outro dia nas duas: Pyunik x Shirak: 2017-05-06 (data do transfermarkt e da RSSSF; o ogol dá 24/05/2017)

### 2017/18

- Ararat Yerevan x Gandzasar Kapan (2017-09-17): fica 0-3 (W.O. dado ao Gandzasar; em campo, 0-2, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2018.html: "awarded 0-3; originally 0-2"; as tabelas da Wikipédia e da RSSSF contam o 0-3))
- Shirak x Pyunik (2018-05-20): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- datas por duas fontes (datas.py): 90 jogos do ogol casados com o transfermarkt e 85 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Ararat Yerevan x Gandzasar Kapan: ogol 0-3, 1-0, 1-6; Wikipédia 0-2, 1-0, 1-6

### 2018/19

- datas por duas fontes (datas.py): 144 jogos do ogol casados com o transfermarkt e 144 com a data da RSSSF; 1 com outro dia nas duas: Ararat Yerevan x Urartu: 2018-10-31 (data do transfermarkt e da RSSSF; o ogol dá 08/11/2018)

### 2019/20

- jogo do ogol fora do pacote: Lori x Ararat Yerevan (14/07/2020, grupo do título de 2019/20, "ANU" no ogol): cancelado, sem pontos para ninguém (Wikipédia: "cancelled on 10 July, with no points being awarded"; RSSSF, arme2020.html: "Lori n/p Ararat [cancelled due to Covid-19 case with Lori and irrelevance of the match]")
- FC Yerevan x Alashkert (2020-02-28): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Urartu x FC Yerevan (2020-03-07): DA no ogol; fica 3-0 pela matriz da Wikipédia
- FC Yerevan x Gandzasar Kapan (2020-03-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 3 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- datas por duas fontes (datas.py): 120 jogos do ogol casados com o transfermarkt e 122 com a data da RSSSF; 0 com outro dia nas duas
- FC Yerevan não está na temporada seguinte, mas não caiu: desistiu nas férias de inverno, por problemas financeiros, e os jogos restantes foram dados por 0-3 contra ele (RSSSF, arme2020.html: "Yerevan withdrew during the winter break for financial reasons")

### 2020/21

- Alashkert x Gandzasar Kapan (2020-09-30): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Gandzasar Kapan x Noah (2020-10-02): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Gandzasar Kapan x Ararat-Armenia (2020-11-03): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Lori (2017) x Gandzasar Kapan (2020-11-21): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Pyunik x Gandzasar Kapan (2020-11-25): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Shirak x Gandzasar Kapan (2020-11-29): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Gandzasar Kapan x Alashkert (2020-12-04): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Noah x Gandzasar Kapan (2021-02-28): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Gandzasar Kapan x Ararat Yerevan (2021-03-05): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- Urartu x Gandzasar Kapan (2021-03-16): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Gandzasar Kapan): fora do pacote
- 8 jogos do Gandzasar Kapan anulados (n/p, sem placar; o de campo na observação): o Gandzasar desistiu em 03/11/2020, por causa da guerra de Nagorno-Karabakh, e todos os resultados dele foram anulados (RSSSF, arme2021.html: "Gandzasar withdrew on Nov 3; all their results were annulled"; Wikipédia: "Gandzasar were excluded from the league")
- Urartu x Lori (2017) (2020-08-17): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Ararat Yerevan x Lori (2017) (2021-03-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Lori (2017) x Ararat-Armenia (2021-04-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Shirak x Lori (2017) (2021-04-23): "DA" no ogol; fica 3-0 (W.O.: o Lori foi excluído depois de 16 jogos e os 8 restantes (um contra cada clube) foram dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches; their remaining 8 matches ... were awarded 0-3 losses against them"; Wikipédia: "declared 3–0 forfeits"))
- Lori (2017) x Urartu (2021-05-02): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Noah x Lori (2017) (2021-05-09): "DA" no ogol; fica 3-0 (W.O.: o Lori foi excluído depois de 16 jogos e os 8 restantes (um contra cada clube) foram dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches; their remaining 8 matches ... were awarded 0-3 losses against them"; Wikipédia: "declared 3–0 forfeits"))
- Lori (2017) x Pyunik (2021-05-14): "DA" no ogol; fica 0-3 (W.O.: o Lori foi excluído depois de 16 jogos e os 8 restantes (um contra cada clube) foram dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches; their remaining 8 matches ... were awarded 0-3 losses against them"; Wikipédia: "declared 3–0 forfeits"))
- Ararat Yerevan x Lori (2017) (2021-05-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Lori (2017) x Alashkert (2021-05-30): "DA" no ogol; fica 0-3 (W.O.: o Lori foi excluído depois de 16 jogos e os 8 restantes (um contra cada clube) foram dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches; their remaining 8 matches ... were awarded 0-3 losses against them"; Wikipédia: "declared 3–0 forfeits"))
- Van x Lori (2017) (2021-05-30): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 10 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- datas por duas fontes (datas.py): 98 jogos do ogol casados com o transfermarkt e 98 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Alashkert x Lori (2017): ogol 2-1; Wikipédia 2-1, 3-0
- placar diferente na matriz da Wikipédia — Ararat Yerevan x Van: ogol 0-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Lori (2017) x Alashkert: ogol 0-1, 0-3; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Lori (2017) x Noah: ogol 2-0; Wikipédia 2-0, 0-3
- placar diferente na matriz da Wikipédia — Lori (2017) x Pyunik: ogol 0-3, 1-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Lori (2017) x Shirak: ogol 3-2; Wikipédia 3-2, 0-3
- placar diferente na matriz da Wikipédia — Noah x Lori (2017): ogol 3-0, 3-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Pyunik x Lori (2017): ogol 1-1; Wikipédia 1-1, 3-0
- placar diferente na matriz da Wikipédia — Shirak x Lori (2017): ogol 0-1, 3-0; Wikipédia 0-1
- ordem da RSSSF diferente da Wikipédia en (as fontes divergem na ordem (Wikipédia en, RSSSF) e nenhuma dupla concorda): fica a en; a RSSSF dá 8º Shirak, 9º Lori (2017)
- Lori (2017) não está na temporada seguinte, mas não caiu: excluído depois de 16 jogos, com os 8 restantes dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches"; Wikipédia: "declared 3–0 forfeits")

### 2021/22

- 9 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Pyunik x Sevan (2022-04-04, 19:00 no ogol); Sevan x Ararat-Armenia (2022-04-09, 19:00 no ogol); Noah x Sevan (2022-04-13, 19:00 no ogol); Noravank x Sevan (2022-04-24, 19:00 no ogol); Ararat Yerevan x Sevan (2022-04-28, 19:00 no ogol); e mais 4
- Sevan x Alashkert (2021-11-17): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- BKMA Yerevan (2019) x Sevan (2021-11-26): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Pyunik (2021-12-03): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Ararat-Armenia x Sevan (2021-12-08): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Noah (2022-02-19): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Van (2022-02-23): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Urartu x Sevan (2022-02-26): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Noravank (2022-03-02): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Ararat Yerevan (2022-03-06): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Alashkert x Sevan (2022-03-10): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x BKMA Yerevan (2019) (2022-03-15): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Pyunik x Sevan (2022-04-04): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Ararat-Armenia (2022-04-09): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Noah x Sevan (2022-04-13): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Van x Sevan (2022-04-19): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Urartu (2022-04-22): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Noravank x Sevan (2022-04-24): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Ararat Yerevan x Sevan (2022-04-28): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Alashkert (2022-05-02): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- BKMA Yerevan (2019) x Sevan (2022-05-09): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Pyunik (2022-05-15): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Ararat-Armenia x Sevan (2022-05-22): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- Sevan x Noah (2022-05-27): "ANU" no ogol, sem o jogo anulado na RSSSF (não houve: depois da saída do Sevan): fora do pacote
- 13 jogos do Sevan anulados (n/p, sem placar; o de campo na observação): o Sevan foi excluído em 01/12/2021, depois de dois W.O. seguidos, e todos os resultados dele foram anulados (RSSSF, arme2022.html: "Sevan excluded after two successive no-shows; all results annulled"; Wikipédia: "Sevan was expelled from the league on 1 December 2021")
- datas por duas fontes (datas.py): 144 jogos do ogol casados com o transfermarkt e 144 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Ararat Yerevan x BKMA Yerevan (2019): ogol 1-2, 2-1; Wikipédia 3-2, 1-2
- placar diferente na matriz da Wikipédia — Ararat-Armenia x BKMA Yerevan (2019): ogol 0-0, 3-2; Wikipédia 2-1, 0-0
- Noravank não está na temporada seguinte, mas não caiu: dissolvido depois da temporada (RSSSF, arme2022.html: "the dissolution of cup winners SC Noravank" e "the exclusion or withdrawal of Noravank for the 2022/23")
- artilheiro por dois clubes na temporada (Ararat Yerevan/Pyunik): fica o primeiro, Ararat Yerevan

### 2022/23

- Pyunik x Van (2022-08-21): rodada 4, não R13 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 4ª rodada nesta data)
- Pyunik x Lernayin Artsakh (2022-09-03): rodada 6, não R15 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 6ª rodada nesta data)
- Lernayin Artsakh x Ararat Yerevan (2022-09-09): rodada 7, não R16 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 7ª rodada nesta data)
- Pyunik 1-0 Lernayin Artsakh (2022-11-06): fica Lernayin Artsakh 1-1 Pyunik (o ogol repete neste jogo o resultado e o mando do outro jogo do par, de 03/09/2022; a RSSSF (15ª rodada) e a matriz da Wikipédia dão Lernayin Artsakh 1-1 Pyunik)
- Lernayin Artsakh x Pyunik (2022-11-06): rodada 15, não R6 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 15ª rodada nesta data)
- Lernayin Artsakh 2-1 Ararat Yerevan (2022-11-12): fica Ararat Yerevan 0-0 Lernayin Artsakh (o ogol repete neste jogo o resultado e o mando do outro jogo do par, de 09/09/2022; a RSSSF (16ª rodada) e a matriz da Wikipédia dão Ararat Yerevan 0-0 Lernayin Artsakh)
- Ararat Yerevan x Lernayin Artsakh (2022-11-12): rodada 16, não R7 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 16ª rodada nesta data)
- Pyunik 0-1 Van (2023-02-24): fica Van 0-3 Pyunik (o ogol repete neste jogo o resultado e o mando do outro jogo do par, de 21/08/2022; a RSSSF (13ª rodada) e a matriz da Wikipédia dão Van 0-3 Pyunik)
- Van x Pyunik (2023-02-24): rodada 13, não R4 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 13ª rodada nesta data)
- datas por duas fontes (datas.py): 180 jogos do ogol casados com o transfermarkt e 180 com a data da RSSSF; 0 com outro dia nas duas
- placar diferente na matriz da Wikipédia — Pyunik x Ararat Yerevan: ogol 0-1, 2-0; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Pyunik x Ararat-Armenia: ogol 2-1, 4-1; Wikipédia 0-1, 4-1

### 2023/24

- datas por duas fontes (datas.py): 179 jogos do ogol casados com o transfermarkt e 179 com a data da RSSSF; 0 com outro dia nas duas
- RSSSF — West Armenia x Ararat-Armenia: ogol 1-4, 0-1, RSSSF 1-1
- BKMA Yerevan (2019): rebaixado em campo, readmitido: a liga passou a 11 clubes em 2024/25 (RSSSF, arme2025.html: "BKMA weren't relegated, and the league has been expanded to 11 teams")

### 2024/25

- Pyunik x West Armenia (2024-11-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Gandzasar Kapan x Ararat Yerevan (2025-04-28): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Alashkert x West Armenia (2025-05-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- West Armenia x Gandzasar Kapan (2025-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Shirak x West Armenia (2025-05-27): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Urartu x West Armenia (2024-09-18): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- West Armenia x Ararat-Armenia (2025-05-09): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Urartu 3-0 West Armenia (2024-09-18): W.O. pela nota da RSSSF ("Technical result. Original score (1-2) canceled"), que o ogol e a matriz não marcavam
- West Armenia 0-3 Ararat-Armenia (2025-05-09): W.O. pela nota da RSSSF ("Technical result"), que o ogol e a matriz não marcavam
- datas por duas fontes (datas.py): 163 jogos do ogol casados com o transfermarkt e 165 com a data da RSSSF; 2 com outro dia nas duas: West Armenia x Alashkert: 2024-10-31 (data do transfermarkt e da RSSSF; o ogol dá 30/10/2024); Shirak x Gandzasar Kapan: 2024-10-31 (data do transfermarkt e da RSSSF; o ogol dá 30/10/2024)
- placar diferente na matriz da Wikipédia — Ararat Yerevan x Gandzasar Kapan: ogol 1-1; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Gandzasar Kapan x Ararat Yerevan: ogol 0-2, 0-3; Wikipédia 0-3
- West Armenia não está na temporada seguinte, mas não caiu: expulso em 17/05/2025, com os jogos restantes dados por 0-3 contra ele (Wikipédia: "On 17 May 2025, they were officially expelled")
- Gandzasar Kapan: rebaixado em campo, readmitido: o West Armenia foi excluído e a liga de 2025/26 ficou com 10 clubes, com o Gandzasar (Wikipédia ru, 2025/26: «Гандзасар» сохранил прописку, а «Вест Армения» была дисквалифицирована)

### 2025/26

- nota de W.O. da RSSSF com outro placar: BKMA Yerevan (2019) 0-1 Urartu (2026-03-20); RSSSF 0-3 [Technical result. Originally 0-1:]
- datas por duas fontes (datas.py): 134 jogos do ogol casados com o transfermarkt e 134 com a data da RSSSF; 1 com outro dia nas duas: Ararat-Armenia x Shirak: 2025-12-01 (data do transfermarkt e da RSSSF; o ogol dá 30/11/2025)
- RSSSF — BKMA Yerevan (2019) x Urartu: ogol 1-1, 0-1, RSSSF 0-3
- tabela da RSSSF x jogos — Urartu tabela [27, 14, 7, 6, 45, 26, 49] jogos [27, 14, 7, 6, 43, 26, 49] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — BKMA Yerevan (2019) tabela [27, 4, 11, 12, 30, 44, 23] jogos [27, 4, 11, 12, 30, 42, 23] (a tabela da Wikipédia fecha com os jogos)
- Shirak: rebaixado em campo, readmitido: a liga passou a 12 clubes em 2026/27 (Wikipédia ru, 2026/27: em 08/06/2026 o comitê executivo da federação aprovou o aumento, e o Shirak «сохранил прописку»)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_arm.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026: o Banants com o Urartu, o Tsement com o Araks Ararat, o Artsakh de 2018/19 com o Noah, o Zvartnots Echmiadzin com o BMA-Arai. O Karabakh Stepanakert de 1999 liga ao Lernayin Artsakh (país ARM, com a observação de Nagorno-Karabakh na coluna `observacao` do clubes.csv).
- D-235 (Guilherme, 26/12/2026; ARM1-001): o Pyunik é um clube só, o Homenetmen/Pyunik [I] (1992 a 1998) e o Pyunik [II] (desde 2001), como a federação e a Wikipédia en (16 títulos), com a nota no Pyunik e no Kilikia (a RSSSF e a Wikipédia ru dizem que o de 1992-1998 virou o Kilikia em 1999).
- D-234 (Guilherme, 26/12/2026; ARM1-002, ARM1-003; D-29 a: refundação = outro clube): os dissolvidos e revividos ficam à parte, por temporada (`clubes_arm.por_temporada`), com a nota "o clube atual se diz o mesmo": Lori (1992 a 2002) e Lori (2017); Impuls (1992 e 1993) e Impuls (2009); BKMA Yerevan (o CSKA de 1996/97) e BKMA Yerevan (2019); Araks Ararat (1993 a 2000) e Araks Ararat (2002); Kilikia (1992) à parte do Kilikia de 1999 a 2010.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Tsement", "Gyumri", "Gharabagh") entre os clubes da temporada (`nome_rs_curto`), e os que só valem numa temporada em `RSSSF_APELIDOS_T` (o "Ararat" de 2004 e 2005 é o Lernagorts-Ararat, de Kapan; o "Araks" de 2001 é o Spartak Yerevan, que ficou com o lugar dele).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1992 a 1998:** o ogol não tem os jogos e a RSSSF só tem matrizes (1992 a 1995/96) ou rodadas sem o dia (1996/97 tem 4 datas; 1997 e 1998, nenhuma); de 1992 a 1995/96, nem as rodadas. O transfermarkt só tem a liga jogo a jogo desde 2007 (em 2007, 24 jogos).
- **1995, 1997 a 1999 (ARM1-011):** a matriz da Wikipédia ru difere da en em 27 jogos; nos que a RSSSF tem, ela concorda com a en (fica a en: 1995, os 5; 1997, Ararat x Dvin, que a ru dá com o mando trocado), menos o Ararat 5-0 Aragats de 1998 (RSSSF e ru, que fecha os grupos finais: `CORRIGE_MATRIZ`). Em 1998 as três fontes trocam o mando de pares inteiros (Ararat x Pyunik, Araks x Dvin) e nenhuma dupla concorda nos dois jogos: fica a en; a tabela da 1ª fase de 1998 não fecha em nenhuma fonte (a RSSSF dá rodadas "without goals").
- **2025/26:** a RSSSF dá BKMA 0-3 Urartu (20/03/2026) como "Technical result. Originally 0-1"; o ogol, a matriz e a tabela da Wikipédia en dão o 0-1, que fica (o vencedor é o mesmo).
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores em 2000, de 2002 a 2010 e desde 2022/23 (fonte possível para depois).

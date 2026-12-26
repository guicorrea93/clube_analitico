# Campeonato Armênio (`arm-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/arm-1/pacote/` e do importador `coleta/arm-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/arm-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2025/26.
- **Jogos:** 4772; **gols:** 14623; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 49; **artilheiros:** 34 temporadas com artilheiro (41 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 25 temporadas.
- **Tabelas publicadas guardadas para conferência:** 789 linhas, de 70 tabelas.
- **Observação da competição:** A liga da Armênia independente, desde 1992 (a Liga Premier desde 1999): ano civil até 1995, outono-primavera em 1995/96 e 1996/97, ano civil de 1997 a 2011 e outono-primavera desde 2012/13. 1995 foi uma primavera de transição, sem campeão.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-armenia"): base dos jogos desde 2007, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1993 a 2006 vêm vazias, e 1992 não está no seletor); calendários em `data/cache/ogol-arm-1/`. A página da competição não traz o seletor de edições: o baixador usa a de uma edição;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); em 2005, os dois jogos do grupo de rebaixamento vêm de "OneLegResult"; o jogo-desempate de 2008, da ficha "Decision game";
- RSSSF: a página de cada temporada (tablesa/arme92.html a arme09.html, arme95/arme96/arme97/arme97b para 1995 a 1997, arme2010.html a arme2026.html): as tabelas e, de 1996/97 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, voto na conferência do ogol; os jogos anulados (1999, 2001, 2020/21, 2021/22) com o placar de campo; a lista de campeões (armechamp.html) e a de artilheiros (armetops.html); as notas de W.O. das rodadas ("awarded", "Technical result") marcam "awd" também na era do ogol (`awd_rsssf`);
- transfermarkt (revisão de 26/12/2026): o calendário de 2007 a 2025/26 (`data/coleta/arm-1/transfermarkt/calendario.csv`, `baixar.py tm`), para as datas por duas fontes: quando o transfermarkt e a RSSSF (a data de um dia só da rodada ou da linha) concordam num dia diferente do ogol, fica o delas, com a nota (datas.py, `datas_duas_fontes`); a data do jogo adiado de 2011 (ARM1-009); o W.O. de 2011 (ARM1-005);
- Wikipédia ru (revisão de 26/12/2026, 3ª fonte, sem leitor no importador: as páginas que a revisão baixou em `data/cache/revisao/ARM1/`): os nomes dos artilheiros de 1998, 2000 e 2003 (ARM1-007), o 5-0 de 1998 (ARM1-011), a ordem de 2020/21 e os motivos das readmissões de 2010, 2024/25 e 2025/26.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado (D-18; revisão de 26/12/2026): só a zona de queda (a marca "R" da Wikipédia en e, onde ela não marca, a linha da RSSSF: `ZONA_EXTRA`), pelo `rebaixados.situacao_queda` comum; quem saiu da liga fora da zona não caiu (`NAO_REBAIXADOS`, com o motivo: fusão, desistência, dissolução, exclusão; a linha zerada "Withdrew" da temporada seguinte não conta como presença); quem estava na zona e jogou a seguinte fica sem a marca, com a nota "rebaixado em campo, readmitido" e o motivo (`READMITIDOS`). W.O. pela nota (revisão de 26/12/2026, ARM1-006): "Match awarded." e as outras formas, pelo leitor comum `fora_de_campo.ler`, marcam "awd" (os gols do 3-0 ficam quando as tabelas os contam). Datas da RSSSF pelo leitor comum `intervalos.py`: o intervalo fica sem data, com a nota "data entre ..." (D-228), e o dia com "?" fica, com a nota "data incerta" (D-246). Nomes de época (D-03): os da maior tabela da Wikipédia de cada temporada, pelo `epocas.py` comum (`epoca:` no `nomes_fonte`). Artilheiros: a lista da RSSSF, com o nome corrigido onde duas fontes (Wikipédia ru e o artigo en do jogador) se conferem (`CORRIGE_ARTILHEIRO`, D-75). Clube com os resultados anulados: os jogos ficam sem placar (n/p), com o de campo na observação, e ele no fim da classificação, sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 36 tabelas, confronto direto em 5, número de vitórias em 4).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 76 tabelas fecham com os jogos e 13 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 1992, 1995, 1998, 2012/13, 2013/14, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: 1999 (158 de 144), 2001 (133 de 132), 2020/21 (116 de 108), 2021/22 (157 de 144).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1508 | 9% | 0% | 29% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1154 | 100% | 18% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1177 | 99% | 90% | 97% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 933 | 99% | 99% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 24 clubes
- 1993 a 1994: 15 clubes
- 1995 a 1996/97: 12 clubes
- 1997: 10 clubes
- 1998: 9 clubes
- 1999: 10 clubes
- 2000: 8 clubes
- 2001: 13 clubes
- 2002: 12 clubes
- 2003 a 2004: 8 clubes
- 2005: 9 clubes
- 2006 a 2015/16: 8 clubes
- 2016/17 a 2017/18: 6 clubes
- 2018/19: 9 clubes
- 2019/20 a 2023/24: 10 clubes
- 2024/25: 11 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1992 a 1998: Campeonato Armênio (Liga Superior)
- 1999 a 2025/26: Liga Premier da Armênia

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1995: Primeira fase (grupos, pontos_corridos)
- 1998: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 28 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 7 temporadas
- pontos, confronto direto, saldo de gols: 4 temporadas
- pontos, número de vitórias, saldo de gols: 3 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas
- jogo único; empate, jogo extra: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2017/18: punições: Shirak -12 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Pyunik: 15
- Shirak: 4
- Alashkert: 4
- Ararat-Armenia: 3
- Araks Ararat: 2
- Urartu: 2
- Ararat Yerevan: 1
- FC Yerevan: 1
- Ulisses: 1
- Noah: 1
- Sem campeão: 1995

**Rebaixamentos:** 29 no total; quem mais caiu: Lori (4), Aznavour (2), Arabkir (2), Aragats Gyumri (2), Yeghvard (1).

**Punições em pontos:**

- 2017/18: Shirak -12

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/arm-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1992 · Kilikia (1992):** fundiu-se com o Malatia no começo de 1993, e a vaga ficou com o Malatia-Kilikia (Wikipédia, artigo Kilikia FC: "At the beginning of 1993, the club merged with fellow financially struggling club FC Malatia")
- **1992 · Shengavit:** o 14º lugar no grupo de rebaixamento o mantinha na liga (Wikipédia: "APL"), mas o clube deixou de existir em 1993 (Wikipédia, artigo Shengavit FC: "The clubs existed between 1990 and 1993"; "1993–2007 No Participation")
- **1998 · Pyunik:** o Kilikia ficou com a vaga dele em 1999 (RSSSF, arme98.html: "Pyunik become Kilikia"; Wikipédia, artigo Kilikia FC: "In 1999, Kilikia F.C. had replaced the financially struggling club Pyunik Yerevan in the Premier League")
- **2005 · Lernagorts Kapan:** o Lernagorts-Ararat, que a RSSSF chama de Ararat Yerevan, foi dissolvido depois da temporada (RSSSF, arme06.html: "Ararat Yerevan disbanded and newly promoted Ararat-2 reverted to their old name - Ararat")
- **2005 · Lernayin Artsakh:** desistiu depois de 11 jogos, e os jogos restantes foram dados por 0-3 contra ele (RSSSF, arme05.html: "Lernayin Artsakh Yerevan withdrew after playing 11 matches"; Wikipédia: "withdrew after 11 matches")
- **2015/16 · Ulisses:** expulso nas férias de inverno, com os jogos restantes dados por 0-3 contra ele (RSSSF, arme2016.html: "Ulysses were expelled during the winter break"; Wikipédia: "Ulisses were expelled from the league after their licence was revoked")
- **2015/16 · Mika:** desistiu antes de 2016/17, por problemas financeiros (RSSSF, arme2017.html: "Mika (Yerevan) withdrew for financial reasons")
- **2021/22 · Noravank:** dissolvido depois da temporada (RSSSF, arme2022.html: "the dissolution of cup winners SC Noravank" e "the exclusion or withdrawal of Noravank for the 2022/23")
- **2024/25 · West Armenia:** expulso em 17/05/2025, com os jogos restantes dados por 0-3 contra ele (Wikipédia: "On 17 May 2025, they were officially expelled")
- **1996/97 · BKMA Yerevan:** faliu e desistiu depois do outono, e os jogos restantes foram dados por 3-0 aos adversários (Wikipédia: "went into bankruptcy and withdrew from the competition after autumn season"; RSSSF, arme97.html: "CSKA went into bankruptcy after the fall season")
- **2000 · Araks Ararat:** em agosto de 2001 o Spartak Yerevan ficou com o lugar dele na liga (Wikipédia, 2001: "Araks Ararat FC were dissolved and Spartak Yerevan took their place in the championship"; RSSSF, arme01.html: "Araks Ararat changed name to Spartak Yerevan")
- **2002 · Spartak Yerevan:** fundiu-se com o Banants antes de 2003 (RSSSF, arme03.html: "Banants and Spartak have merged")
- **2010 · Kilikia:** dissolvido depois da temporada, o que salvou o Shirak da queda (RSSSF, arme2010.html: "Kilikia were dissolved after the season, saving Shirak from relegation"; Wikipédia: "Kilikia decided not to participate in 2011")
- **2019/20 · FC Yerevan:** desistiu nas férias de inverno, por problemas financeiros, e os jogos restantes foram dados por 0-3 contra ele (RSSSF, arme2020.html: "Yerevan withdrew during the winter break for financial reasons")
- **2020/21 · Lori (2017):** excluído depois de 16 jogos, com os 8 restantes dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches"; Wikipédia: "declared 3–0 forfeits")
- **2012/13 · Impuls (2009):** dissolvido no fim da temporada (RSSSF, arme2013.html: "Impuls were dissolved at the end of the season"; Wikipédia: "the team was dissolved by the decision of the owners")
- **1992 · Lernagorts Kapan:** desistiu antes do começo de 1993 (Wikipédia en, 1993: "Syunik Kapan withdrew before start of the season")
- **1993 · Impuls:** desistiu antes do começo de 1994 e foi dissolvido (Wikipédia en, 1994: "Impuls withdrew before start of the season"; artigo Impuls FC: "In 1994, the club was dissolved due to financial difficulties")
- **1996/97 · Van Yerevan:** faliu e foi dissolvido antes do começo de 1997 (Wikipédia en, 1997: "Van Yerevan were went into bankruptcy and disbanded before the start of the season")
- **1997 · Kotayk:** excluído antes do começo de 1998, por não pagar a taxa de inscrição (Wikipédia en, 1998: "Kotayk were expelled from the competition because did not pay the start tax"; RSSSF, arme98.html: "Kotayk Abovyan failed to pay the start tax and do not participate")
- **1999 · FC Yerevan:** desistiu antes do começo de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season"; Wikipédia en, 2000: "Withdrew")
- **1999 · Erebuni-Homenmen:** desistiu antes do começo de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season"; Wikipédia en, 2000: "Withdrew")
- **2002 · Ararat Yerevan:** excluído antes do começo de 2003 (Wikipédia en, 2003: "Ararat Yerevan were expelled before start of the season")
- **2002 · Lernayin Artsakh:** desistiu antes do começo de 2003 (Wikipédia en, 2003: "Lernayin Artsakh, Zvartnots-AAL and Armavir were withdraw before start of the season")
- **2002 · Zvartnots-AAL:** desistiu antes do começo de 2003 (Wikipédia en, 2003: "Lernayin Artsakh, Zvartnots-AAL and Armavir were withdraw before start of the season")
- **2005 · Kotayk:** dissolvido antes do começo de 2006 (Wikipédia en, 2006: "Kotayk were disbanded before start of the season"; RSSSF, arme06.html: "Esteghlal-Kotayk disbanded just before season")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1992 · Malatia:** fundiu-se com o Kilikia (12º) no começo de 1993, e o Malatia-Kilikia jogou a liga de 1993 (Wikipédia en, 1993: "Kilikia FC merged with FC Malatia to form Malatia-Kilikia Yerevan")
- **1999 · Kilikia:** perdeu o play-off com o Mika-Kasakh (0-1, 12/12/1999) e ficou porque o FK Yerevan e o Erebuni desistiram antes de 2000 (RSSSF, arme00.html: "FK Yerevan and Erebuni withdrew before the season; because of this, Kilikia kept their place")
- **2001 · Lori:** o Malatia foi dissolvido antes de 2002 e o Lori ficou com a vaga (Wikipédia en, 2002: "Malatia were disbanded before the season began, therefore FC Lori were given the chance to stay up", sem fonte citada)
- **2004 · Shirak:** em dezembro de 2004 a federação revogou o rebaixamento, como primeiro passo do aumento da liga para 14 clubes (RSSSF, arme04.html: "the executive committee of the AFA decided to revoke the relegation of Shirak")
- **2010 · Shirak:** o Kilikia foi dissolvido depois da temporada, e o comitê executivo da federação manteve o Shirak em 12/11/2010 (RSSSF, arme2010.html: "Kilikia were dissolved after the season, saving Shirak from relegation"; Wikipédia ru, 2011)
- **2023/24 · BKMA Yerevan (2019):** a liga passou a 11 clubes em 2024/25 (RSSSF, arme2025.html: "BKMA weren't relegated, and the league has been expanded to 11 teams")
- **2024/25 · Gandzasar Kapan:** o West Armenia foi excluído e a liga de 2025/26 ficou com 10 clubes, com o Gandzasar (Wikipédia ru, 2025/26: «Гандзасар» сохранил прописку, а «Вест Армения» была дисквалифицирована)
- **2025/26 · Shirak:** a liga passou a 12 clubes em 2026/27 (Wikipédia ru, 2026/27: em 08/06/2026 o comitê executivo da federação aprovou o aumento, e o Shirak «сохранил прописку»)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2017/18 · Ararat Yerevan · Gandzasar Kapan · 2017-09-17:** [0, 3] W.O. dado ao Gandzasar; em campo, 0-2, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2018.html: "awarded 0-3; originally 0-2"; as tabelas da Wikipédia e da RSSSF contam o 0-3)
- **2011 · Shirak · Gandzasar Kapan · 2011-10-02:** [3, 0] W.O. dado ao Shirak; em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2011.html: "Shirak-Gandzasar awarded 3-0 (original score 1-0)"; o transfermarkt dá 3-0; as tabelas da Wikipédia en, da RSSSF e da ru contam o 3-0)

## 8. O que não deu para coletar

- **Datas de 1992 a 1998:** o ogol não tem os jogos e a RSSSF só tem matrizes (1992 a 1995/96) ou rodadas sem o dia (1996/97 tem 4 datas; 1997 e 1998, nenhuma); de 1992 a 1995/96, nem as rodadas. O transfermarkt só tem a liga jogo a jogo desde 2007 (em 2007, 24 jogos).
- **1995, 1997 a 1999 (ARM1-011):** a matriz da Wikipédia ru difere da en em 27 jogos; nos que a RSSSF tem, ela concorda com a en (fica a en: 1995, os 5; 1997, Ararat x Dvin, que a ru dá com o mando trocado), menos o Ararat 5-0 Aragats de 1998 (RSSSF e ru, que fecha os grupos finais: `CORRIGE_MATRIZ`). Em 1998 as três fontes trocam o mando de pares inteiros (Ararat x Pyunik, Araks x Dvin) e nenhuma dupla concorda nos dois jogos: fica a en; a tabela da 1ª fase de 1998 não fecha em nenhuma fonte (a RSSSF dá rodadas "without goals").
- **2025/26:** a RSSSF dá BKMA 0-3 Urartu (20/03/2026) como "Technical result. Originally 0-1"; o ogol, a matriz e a tabela da Wikipédia en dão o 0-1, que fica (o vencedor é o mesmo).
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores em 2000, de 2002 a 2010 e desde 2022/23 (fonte possível para depois).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 1998: o ogol só tem os jogos desde 2007, e o transfermarkt também (em 2007, só 24 jogos). A RSSSF tem só matrizes até 1995/96 e rodadas quase sem o dia de 1996/97 a 1998 (13 datas em 1996/97, nenhuma em 1997 e 1998). De 1992 a 1995/96 também não há rodadas. Nenhuma página da RSSSF da Armênia dá intervalo de dias ou dia com '?' (D-228 e D-246 sem caso). Sem autores dos gols nem cartões: a ESPN e o football-data não têm a liga. A RSSSF traz os autores em 2000, de 2002 a 2010 e desde 2022/23, fonte possível para depois.
- 1998: os jogos da matriz da Wikipédia (e os das rodadas da RSSSF) não fecham com as tabelas publicadas da 1ª fase, e a RSSSF dá rodadas 'without goals'. A matriz en, a ru e as rodadas da RSSSF trocam o mando de pares inteiros (Ararat x Pyunik, Araks x Dvin), sem que duas fontes concordem nos dois jogos do par: fica a matriz en. O Ararat 5-0 Aragats (RSSSF e ru; a en dá 3-0) fecha as tabelas dos grupos finais (ARM1-011). A classificação final usa os números publicados dos grupos finais. O mesmo vale para 1995 (um gol de diferença em 2 clubes; nos 5 jogos em que a ru difere, a matriz da RSSSF dá o placar da en) e para 1992 (diferença pequena nas tabelas dos grupos).
- W.O. do clube que saiu no meio da temporada (Ulisses em 2015/16, FC Yerevan em 2019/20, Lori em 2020/21): o jogo não houve. Fica sem data, e a data marcada no ogol vai para a observação.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga da RSS da Armênia (1936 a 1991), as barragens com a 2ª divisão e 2026/27.
- Fontes que divergem e ficam como estão. 2020/21: a RSSSF põe o Lori (excluído) em último; a Wikipédia en e a ru o põem em 8º pelos pontos, acima do Shirak, e fica a en. 2023/24: a RSSSF e o transfermarkt dão West Armenia 1-1 Ararat-Armenia (28/02/2024) em casa do West Armenia, o que daria a ele 3 mandos contra 1 no par; o ogol e a matriz da Wikipédia põem o jogo no Ararat-Armenia, e fica o ogol. 2025/26: a RSSSF dá BKMA 0-3 Urartu (20/03/2026) como 'Technical result. Originally 0-1'; o ogol, a matriz e a tabela da Wikipédia en dão o 0-1, que fica (o vencedor é o mesmo).
- Artilheiro de 2025/26 (ARM1-008): Bruno Michel (Urartu) nas três fontes, mas com 17 gols na RSSSF, 18 no transfermarkt e 19 na Wikipédia ru. Nenhuma dupla confere o número (D-75). Fica o 17 da RSSSF até a decisão do Guilherme. O 23 de 2023/24 (Miranyan) tem duas fontes, a RSSSF e o transfermarkt.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2007, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto). De 1992 a 2006, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF de 1996/97 a 2006 (casar_rsssf). O rodadas_rsssf foi adaptado: lê "A - B 1-0" em 1996/97 e 1997, "(annulled)" no fim da linha e o índice no topo das páginas desde 2019/20. A página da competição no ogol não tem o seletor de edições, e o baixador usa a de uma edição. 2 pontos por vitória de 1992 a 1994.
- Formatos: em 1992, grupos e grupos finais com o confronto direto da 1ª fase (LEVA_SO_DO_GRUPO; classificação pelas tabelas finais, ULTIMA_FASE), e o título dividido (CO_CAMPEAO, coluna co_campeao = Pyunik, D-07). 1995 sem campeão (SEM_CAMPEAO). Em 2005, a tabela de partida do grupo do título fica fora (TABELAS_FORA) e o grupo de rebaixamento vem do "OneLegResult". O desempate de 2008 entra por EXTRAS_OGOL. 1994: um 14-1 da matriz vira 4-1 pela matriz da RSSSF.
- Correções do ogol: nos jogos adiados de 2007 e 2022/23, o ogol repete o resultado e o mando do outro jogo do par e troca as rodadas (4 jogos, CORRIGE_MANDO e CORRIGE_RODADA). Também foram corrigidos 2 placares de 2012/13, o W.O. de 2017/18 (0-2 em campo, 0-3 valendo), o W.O. de 2011 Shirak 3-0 Gandzasar (1-0 em campo; ARM1-005), o jogo adiado de 2011 Pyunik 2-2 Impuls em 14/10 (o ogol dá 1-0 em 18/09; ARM1-009), o mando de 2015/16 Gandzasar 0-0 Urartu (RSSSF e transfermarkt) e o Lori x Ararat de 2019/20 (cancelado, fica fora). Anulados (n/p, com o placar de campo da RSSSF): Karabakh Stepanakert em 1999, Kilikia em 2001, Gandzasar em 2020/21 e Sevan em 2021/22. Rebaixado só na zona (D-18, rebaixados.situacao_queda): a marca R da en, mais a linha da RSSSF onde a en não marca (ZONA_EXTRA). Não caíram (NAO_REBAIXADOS): Kilikia (1992), Lernagorts Kapan e Shengavit (1992), Impuls (1993), Van Yerevan e BKMA (1996/97), Kotayk (1997 e 2005), Pyunik (1998), FC Yerevan e Erebuni (1999), Araks Ararat (2000), Spartak Yerevan, Ararat Yerevan, Lernayin Artsakh e Zvartnots-AAL (2002), Lernagorts Kapan e Lernayin Artsakh (2005), Kilikia (2010), Impuls (2009) (2012/13), Ulisses e Mika (2015/16), FC Yerevan (2019/20), Lori (2017) (2020/21), Noravank (2021/22) e West Armenia (2024/25). Rebaixados em campo e readmitidos (READMITIDOS, com o motivo): Malatia (1992), Kilikia (1999), Lori (2001), Shirak (2004, 2010 e 2025/26), BKMA Yerevan (2019) (2023/24) e Gandzasar (2024/25). 1995: os rebaixados da RSSSF, com a nota da divergência (D-244).
- Identidade 1 (22/12/2026) com as decisões de 26/12: 49 clubes. Banants = Urartu, Tsement = Araks Ararat, Artsakh = Noah, Zvartnots Echmiadzin = BMA-Arai, Lori Vanadzor = Lori. D-235: o Pyunik junta o [I] e o [II] (o de 2001 assumiu a história, como a federação), com nota no Pyunik e no Kilikia. D-234 (refundação = outro clube): Kilikia (1992), Lori (2017), Impuls (2009), BKMA Yerevan (2019) e Araks Ararat (2002) à parte, por temporada (clubes_arm.por_temporada), com a nota 'o clube atual se diz o mesmo'. O Karabakh Stepanakert de 1999 é o Lernayin Artsakh. Lernayin Artsakh e Yerazank (Nagorno-Karabakh) têm país ARM, com a observação na coluna observacao do clubes.csv.
- Revisão de 26/12/2026 (1ª revisão, docs/revisao/arm-1.md). W.O. pela nota, com o leitor comum fora_de_campo.ler: os 26 'Match awarded.' da matriz e 7 notas das rodadas da RSSSF (2009, 2010, 2015/16 e os 'Technical result' de 2024/25) agora têm 'awd'. Datas por duas fontes (datas.data_por_fontes): o transfermarkt (data/coleta/arm-1/transfermarkt/calendario.csv, baixar.py tm; o saison_id de 2007 e 2008 é o ano anterior) e a data de um dia só da RSSSF contra o ogol mudam 16 datas, com a nota. As datas da RSSSF passam pelo intervalos.py (D-228, D-246). Os nomes de época saem pelo epocas.py (21 entradas). A ordem da en é conferida com a da RSSSF pelo ordem.ordem_oficial (só diverge em 2008, pelo desempate, e em 2020/21, onde a ru dá a ordem da en); a trava 'pontos fora de ordem' passa com --estrito. Artilheiros: Ara Hakobyan em 1998, 2000 e 2003 (CORRIGE_ARTILHEIRO, pela ru e pelo artigo en). A Wikipédia ru entra como 3ª fonte nos casos do parecer, pelas páginas baixadas pela revisão.

## 10. Arquivos

- Código: `coleta/arm-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_arm.py`.
- Fontes baixadas: `data/coleta/arm-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-arm-1/`.
- Pacote: `data/coleta/arm-1/pacote/`; relatório: `docs/coleta/arm-1.md`.
- Refazer do zero: `python coleta/arm-1/baixar.py ...` (ver o docstring), `python coleta/arm-1/importar.py`, `python coleta/comum-europa/testar_carga.py arm-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


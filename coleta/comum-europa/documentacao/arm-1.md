# Campeonato Armênio (`arm-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/arm-1/pacote/` e do importador `coleta/arm-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/arm-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2025/26.
- **Jogos:** 4772; **gols:** 14619; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 44; **artilheiros:** 34 temporadas com artilheiro (41 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 25 temporadas.
- **Tabelas publicadas guardadas para conferência:** 789 linhas, de 70 tabelas.
- **Observação da competição:** A liga da Armênia independente, desde 1992 (a Liga Premier desde 1999): ano civil até 1995, outono-primavera em 1995/96 e 1996/97, ano civil de 1997 a 2011 e outono-primavera desde 2012/13. 1995 foi uma primavera de transição, sem campeão.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-armenia"): base dos jogos desde 2007, com data, hora e rodada (as edições de 1993 a 2006 vêm vazias, e 1992 não está no seletor); calendários em `data/cache/ogol-arm-1/`. A página da competição não traz o seletor de edições: o baixador usa a de uma edição;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); em 2005, os dois jogos do grupo de rebaixamento vêm de "OneLegResult"; o jogo-desempate de 2008, da ficha "Decision game";
- RSSSF: a página de cada temporada (tablesa/arme92.html a arme09.html, arme95/arme96/arme97/arme97b para 1995 a 1997, arme2010.html a arme2026.html): as tabelas e, de 1996/97 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, voto na conferência do ogol; os jogos anulados (1999, 2001, 2020/21, 2021/22) com o placar de campo; a lista de campeões (armechamp.html) e a de artilheiros (armetops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda). Clube com os resultados anulados: os jogos ficam sem placar (n/p), com o de campo na observação, e ele no fim da classificação, sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 36 tabelas, confronto direto em 5, número de vitórias em 4).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 70 tabelas fecham com os jogos e 19 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1998, 2011.
- Temporadas com alguma tabela divergente: 1992, 1995, 1998, 2011, 2012/13, 2013/14, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: 1999 (158 de 144), 2001 (133 de 132), 2020/21 (116 de 108), 2021/22 (157 de 144).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1508 | 9% | 0% | 29% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1154 | 100% | 18% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1177 | 99% | 91% | 97% | 0% | 0% | 0% | 0% | 0% | 0.0 |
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

- **1992 · Kilikia:** fundiu-se com o Malatia no começo de 1993, e a vaga ficou com o Malatia-Kilikia (Wikipédia, artigo Kilikia FC: "At the beginning of 1993, the club merged with fellow financially struggling club FC Malatia")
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
- **2020/21 · Lori:** excluído depois de 16 jogos, com os 8 restantes dados por 0-3 contra ele (RSSSF, arme2021.html: "Lori excluded after playing 16 matches"; Wikipédia: "declared 3–0 forfeits")
- **2012/13 · Impuls:** dissolvido no fim da temporada (RSSSF, arme2013.html: "Impuls were dissolved at the end of the season"; Wikipédia: "the team was dissolved by the decision of the owners")

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- re.compile('(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused', re.IGNORECASE)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2017/18 · Ararat Yerevan · Gandzasar Kapan · 2017-09-17:** [0, 3] W.O. dado ao Gandzasar; em campo, 0-2, o placar do ogol e da matriz da Wikipédia (RSSSF, arme2018.html: "awarded 0-3; originally 0-2"; as tabelas da Wikipédia e da RSSSF contam o 0-3)

## 8. O que não deu para coletar

- **Datas de 1992 a 1998:** o ogol não tem os jogos e a RSSSF só tem matrizes (1992 a 1995/96) ou rodadas sem o dia (1996/97 tem 4 datas; 1997 e 1998, nenhuma); de 1992 a 1995/96, nem as rodadas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores em 2000, de 2002 a 2010 e desde 2022/23 (fonte possível para depois).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 1998: o ogol só tem os jogos desde 2007, e a RSSSF tem só matrizes até 1995/96 e rodadas sem o dia de 1996/97 a 1998 (apenas 4 datas em 1996/97). De 1992 a 1995/96 também não há rodadas. Sem autores dos gols nem cartões: a ESPN e o football-data não têm a liga. A RSSSF traz os autores em 2000, de 2002 a 2010 e desde 2022/23, fonte possível para depois.
- 1998: os jogos da matriz da Wikipédia (e os das rodadas da RSSSF) não fecham com as tabelas publicadas da 1ª fase. A Wikipédia e a RSSSF concordam entre si, e há três jogos que a RSSSF dá só como "home win"/"away win". A classificação final usa os números publicados dos grupos finais. O mesmo vale para 1995 (um gol de diferença em 2 clubes). Em 1992, a diferença é pequena nas tabelas dos grupos, e a classificação usa as tabelas publicadas dos grupos finais. 2011: as duas tabelas dão 2 gols a mais num jogo Gandzasar x Shirak que o ogol e a matriz não têm. Fica o placar dos jogos.
- W.O. do clube que saiu no meio da temporada (Ulisses em 2015/16, FC Yerevan em 2019/20, Lori em 2020/21): o jogo não houve. Fica sem data, e a data marcada no ogol vai para a observação.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga da RSS da Armênia (1936 a 1991), as barragens com a 2ª divisão e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2007, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto). De 1992 a 2006, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF de 1996/97 a 2006 (casar_rsssf). O rodadas_rsssf foi adaptado: lê "A - B 1-0" em 1996/97 e 1997, "(annulled)" no fim da linha e o índice no topo das páginas desde 2019/20. A página da competição no ogol não tem o seletor de edições, e o baixador usa a de uma edição. 2 pontos por vitória de 1992 a 1994.
- Formatos: em 1992, grupos e grupos finais com o confronto direto da 1ª fase (LEVA_SO_DO_GRUPO; classificação pelas tabelas finais, ULTIMA_FASE), e o título dividido (CO_CAMPEAO, coluna co_campeao = Pyunik, D-07). 1995 sem campeão (SEM_CAMPEAO). Em 2005, a tabela de partida do grupo do título fica fora (TABELAS_FORA) e o grupo de rebaixamento vem do "OneLegResult". O desempate de 2008 entra por EXTRAS_OGOL. 1994: um 14-1 da matriz vira 4-1 pela matriz da RSSSF.
- Correções do ogol: nos jogos adiados de 2007 e 2022/23, o ogol repete o resultado e o mando do outro jogo do par e troca as rodadas (4 jogos, CORRIGE_MANDO e CORRIGE_RODADA). Também foram corrigidos 2 placares de 2012/13, o W.O. de 2017/18 (0-2 em campo, 0-3 valendo) e o Lori x Ararat de 2019/20 (cancelado, fica fora). Anulados (n/p, com o placar de campo da RSSSF): Karabakh Stepanakert em 1999, Kilikia em 2001, Gandzasar em 2020/21 e Sevan em 2021/22. Não caíram: Kilikia e Shengavit (1992), BKMA (1996/97), Pyunik (1998), Araks Ararat (2000), Spartak Yerevan (2002), Lernagorts Kapan e Lernayin Artsakh (2005), Kilikia (2010), Impuls (2012/13), Ulisses e Mika (2015/16), FC Yerevan (2019/20), Lori (2020/21), Noravank (2021/22) e West Armenia (2024/25).
- Identidade 1 (22/12/2026): 44 clubes. Banants = Urartu, Tsement = Araks Ararat, Artsakh = Noah, Zvartnots Echmiadzin = BMA-Arai, Lori Vanadzor = Lori, e os dois Impuls num clube só. O Pyunik junta o [I] e o [II]; o Kilikia fica à parte, e o Kilikia de 1992 entra nele pelo link. O Karabakh Stepanakert de 1999 é o Lernayin Artsakh. Lernayin Artsakh e Yerazank (Nagorno-Karabakh) têm país ARM, com a observação na coluna observacao do clubes.csv.

## 10. Arquivos

- Código: `coleta/arm-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_arm.py`.
- Fontes baixadas: `data/coleta/arm-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-arm-1/`.
- Pacote: `data/coleta/arm-1/pacote/`; relatório: `docs/coleta/arm-1.md`.
- Refazer do zero: `python coleta/arm-1/baixar.py ...` (ver o docstring), `python coleta/arm-1/importar.py`, `python coleta/comum-europa/testar_carga.py arm-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


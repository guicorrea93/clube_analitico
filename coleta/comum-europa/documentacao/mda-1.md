# Campeonato Moldavo (`mda-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/mda-1/pacote/` e do importador `coleta/mda-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/mda-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2025/26.
- **Jogos:** 5365; **gols:** 14174; **gols com autor:** 4260 (30%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 52; **artilheiros:** 35 temporadas com artilheiro (39 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 23 temporadas.
- **Tabelas publicadas guardadas para conferência:** 810 linhas, de 70 tabelas.
- **Observação da competição:** A liga da Moldávia independente, desde 1992 (Divizia Națională até 2021/22, Super Liga de 2022/23 a 2024/25, Liga em 2025/26): a primavera de 1992, outono-primavera de 1992/93 a 2016/17, o outono de transição de 2017, ano civil em 2018 e 2019 e outono-primavera desde 2020/21.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-moldava"): base dos jogos desde 2007/08, com data, hora (a do ogol, sem converter) e rodada; as edições de 1992 a 2006/07 vêm vazias. Os rótulos são o ano do fim até 2014/15 e há dois "2017" (2016/17 e o outono de 2017): o baixador usa o id de cada edição (`OGOL_ID` em edicoes.py). Em 2008/09, 2010/11 e 2014/15 o calendário do ogol para em março: o resto vem da matriz da Wikipédia, com a data e a rodada das rodadas da RSSSF. Calendários em `data/cache/ogol-mda-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006/07 e, desde 2022/23, das duas fases, com a data e a hora do ogol pelo par e pelo placar; nas outras, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); os jogos de ouro de 2015/16 e 2016/17, das fichas;
- RSSSF: a página de cada temporada (tablesm/mold92.html a mold2026.html; 2017 = mold2017a, 2020/21 = mold2020): as tabelas e, desde 1995/96, os jogos rodada a rodada (a rodada, a data desde 1996/97, o 3º placar quando a matriz não fecha com as tabelas, `casar_rsssf`, e os autores dos gols quando a conta fecha com o placar: de 1997/98 a 2008/09 e desde 2022/23); desde 2007/08, voto na conferência do ogol; a lista de campeões (moldchamp.html) e a de artilheiros (moldtops.html). As páginas misturam UTF-8, entidades e bytes ISO-8859-2: `texto_rsssf` lê os três.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte). Os resultados anulados (2002/03 FC Hîncești, 2007/08 Rapid Ghidighici, 2014/15 Costuleni e Veris) ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. Pontos: 2 por vitória em 1992, 1992/93 e 1993/94; 3 desde 1994/95.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 8, número de vitórias em 3).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 77 tabelas fecham com os jogos e 5 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1994/95.
- Temporadas com alguma tabela divergente: 1992/93, 1994/95, 2001/02, 2002/03.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1758 | 24% | 0% | 55% | 0% | 0% | 0% | 0% | 21% | 0.0 |
| 2000s | 1352 | 98% | 22% | 99% | 0% | 0% | 0% | 0% | 69% | 0.0 |
| 2010s | 1591 | 94% | 75% | 94% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 664 | 100% | 97% | 100% | 0% | 0% | 0% | 0% | 53% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 12 clubes
- 1992/93 a 1993/94: 16 clubes
- 1994/95: 14 clubes
- 1995/96 a 1996/97: 16 clubes
- 1997/98: 14 clubes
- 1998/99 a 1999/00: 10 clubes
- 2000/01 a 2001/02: 8 clubes
- 2002/03: 7 clubes
- 2003/04 a 2005/06: 8 clubes
- 2006/07: 10 clubes
- 2007/08 a 2008/09: 11 clubes
- 2009/10: 12 clubes
- 2010/11: 14 clubes
- 2011/12 a 2013/14: 12 clubes
- 2014/15: 9 clubes
- 2015/16: 10 clubes
- 2016/17: 11 clubes
- 2017: 10 clubes
- 2018 a 2019: 8 clubes
- 2020/21: 10 clubes
- 2021/22 a 2025/26: 8 clubes

**Pontos por vitória:**

- 1992 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1992 a 2021/22: Divizia Națională
- 2022/23 a 2024/25: Super Liga da Moldávia
- 2025/26: Liga da Moldávia

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1998/99: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2016/17: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 28 temporadas
- pontos, confronto direto, saldo de gols: 8 temporadas
- pontos, número de vitórias, saldo de gols: 3 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 2 temporadas
- jogo único; empate, jogo extra: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1992/93: a RSSSF (mold93.html) dá 22 pontos ao FC Tighina, 2 a menos que as 8 vitórias e 8 empates; a Wikipédia deixou a punição comentada, sem fonte ("2 points deducted?"); fica a soma dos jogos (24), sem mudar a ordem
- 1994/95: a matriz da Wikipédia dá ao FC Bălți (Olimpia) 1 gol a mais e ao FC Tighina 1 a menos que as tabelas da Wikipédia e da RSSSF (mold95.html), que concordam entre si; sem outra fonte jogo a jogo, a classificação fica com os números publicados
- 1997/98: punições: Speranța Nisporeni -2 pontos
- 1998/99: punições: Nistru Otaci -1 pontos
- 2001/02: a tabela da RSSSF (mold02.html) dá 13 vitórias e 9 empates ao Zimbru e 10 e 7 ao FC Tiraspol; a da Wikipédia e os jogos (com a RSSSF rodada a rodada) dão 12 e 10, e 11 e 6, com os mesmos pontos
- 2002/03: a tabela da RSSSF (mold03.html) dá 22 pontos ao Agro-Goliador, 2 a mais que as 4 vitórias e 8 empates; a da Wikipédia e os jogos dão 20; resultados anulados, fora do pacote: Petrocub Hîncești (o FC Hîncești desistiu nas férias de inverno e os resultados dele foram anulados (RSSSF, mold03.html: "FC Hîncesti withdrew during the winter break; their results were annulled; their record was: 14 0 0 14 4-36 0"; Wikipédia: "withdrew from the league in the winter break and their results were annulled"); os 14 jogos ficam fora, como na tabela oficial (a mesma regra aprovada para 2007/08 e 2014/15))
- 2007/08: resultados anulados, fora do pacote: Rapid Ghidighici (2005–2008) (o Rapid Ghidighici desistiu por volta de 13/11/2007, depois da 16ª rodada, e todos os resultados dele foram anulados (RSSSF, mold08.html: "withdrew around Nov 13; all results annulled; record at withdrawal 16 6 4 6 19-15 22"; Wikipédia: "withdrew from the league in November after the conclusion of round 16"); os 16 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- 2013/14: punições: Rapid Ghidighici -2 pontos; Speranța Crihana Veche -3 pontos
- 2014/15: resultados anulados, fora do pacote: FC Costuleni (o Costuleni foi expulso em 20/11/2014 e todos os resultados dele foram anulados (RSSSF, mold2015.html: "on Nov 20, Costuleni were expelled from the championship; all their results were annulled"); os jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026)); resultados anulados, fora do pacote: Veris Chișinău (o Veris foi expulso em 05/12/2014 e todos os resultados dele foram anulados (RSSSF, mold2015.html: "on Dec 5, Veris were expelled from the championship; all their results were annulled"); os jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- 2021/22: punições: FC Florești -6 pontos
- 2022/23: punições: Dinamo-Auto Tiraspol -6 pontos
- 2025/26: pontos de bônus da Faza 1 na Faza 2 (a metade dos pontos entre os 6 primeiros, arredondada para baixo) (em ajuste_pontos): Petrocub Hîncești 15; Sheriff Tiraspol 11; Zimbru Chișinău 14; Milsami Orhei 10; FC Bălți 8; Dacia Buiucani 1

## 6. Campeões, rebaixados e punições

**Títulos:**

- Sheriff Tiraspol: 21
- Zimbru Chișinău: 8
- Milsami Orhei: 2
- Petrocub Hîncești: 2
- FC Tiraspol: 1
- Dacia Chișinău: 1

**Rebaixamentos:** 41 no total; quem mais caiu: Speranța Nisporeni (2), FC Tighina (2), FC Bălți (2), Prut Leova (1), Cahul-2005 (1).

**Punições em pontos:**

- 1997/98: Speranța Nisporeni -2
- 1998/99: Nistru Otaci -1
- 2013/14: Rapid Ghidighici -2
- 2013/14: Speranța Crihana Veche -3
- 2021/22: FC Florești -6
- 2022/23: Dinamo-Auto Tiraspol -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mda-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1996/97 · Spumante Cricova:** expulso depois de faltar pela 2ª vez a um jogo, na 21ª rodada (RSSSF, mold97.html: "Spumante were expelled from the championship after their second failure to show up for a match")
- **1998/99 · Unisport-Auto Chișinău:** fundiu-se com o Nistru Otaci, que ficou com a vaga como Nistru-Unisport Otaci (RSSSF, mold00.html: "Nistru Otaci and Unisport Chisinau merged into Nistru-Unisport Otaci")
- **2000/01 · Politehnica UTM Chișinău:** o Haiduc-Sporting, que a Wikipédia liga ao Politehnica, desistiu antes da barragem (RSSSF, mold01.html: "Haiduc-Sporting-USM withdrew, Petrocub-Condor promoted")
- **2008/09 · Tiligul-Tiras Tiraspol:** o clube acabou depois da temporada, por problemas financeiros (RSSSF, mold09.html: "after the season, Tiligul-Tiras folded due to financial problems")
- **2012/13 · Iskra-Stal:** desistiu no fim da temporada, com os jogos restantes dados por 0-3 contra ele, e não entrou em 2013/14 (RSSSF, mold2013.html: "Iskra-Stal withdrew; all remaining matches awarded 0-3 against them"; "do not enter 2013/14")
- **2013/14 · Rapid Ghidighici:** excluído da liga em 11/03/2014, com os jogos restantes dados por 0-3 contra ele (RSSSF, mold2014.html: "they were excluded from the league on Mar 11 and all remaining matches are awarded 0-3 losses against them")
- **2014/15 · FC Tiraspol:** dissolvido no fim da temporada (RSSSF, mold2015.html: "FC Tiraspol were dissolved at the end of the season")
- **2016/17 · Academia Chișinău:** desistiu pouco antes do campeonato de transição de 2017 (RSSSF, mold2017.html: "FC Academia and FC Saxan ... withdrew just before the start of the (transitional) 2017 championship")
- **2016/17 · Saksan:** desistiu pouco antes do campeonato de transição de 2017 (RSSSF, mold2017.html: "FC Academia and FC Saxan ... withdrew just before the start of the (transitional) 2017 championship")
- **2017 · Dacia Chișinău:** desistiu antes da temporada de 2018, o que manteve o Dinamo-Auto na liga (RSSSF, mold2017a.html: "as FC Dacia withdrew before the start of the 2018 season, FC Dinamo-Auto remained at the top level")
- **2020/21 · Dacia Buiucani:** desistiu para a 2ª divisão em 2021/22 (RSSSF, mold2020.html: "Dacia Buiucani withdrew to the second level for the 2021/22 season")
- **2020/21 · Speranța Nisporeni:** excluído em 21/05/2021, depois de faltar a dois jogos, com os dois restantes dados por 0-3 contra ele (RSSSF, mold2020.html: "Speranța were excluded from the league on May 21 after two no shows")
- **2021/22 · FC Florești:** excluído nas férias de inverno, com 6 pontos a menos por manipulação de resultados, e os jogos restantes dados por 0-3 contra ele (RSSSF, mold2022.html: "Florești were excluded and relegated to Divizia A during the winter break; all remaining matches are awarded 0-3 against them")
- **2022/23 · Sfîntul Gheorghe:** o clube acabou depois da temporada (RSSSF, mold2024.html: "Sfîntul Gheorghe (Suruceni) has ceased to be")
- **2022/23 · Dinamo-Auto Tiraspol:** ficou na Super Liga pelo grupo de acesso (3º, "[SL]"), mas não obteve a licença (RSSSF, mold2024.html: "Dinamo-Auto (Tiraspol) has failed to obtain the Super Liga license")

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- re.compile('(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused', re.IGNORECASE)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1992:** Zimbru e Tiligul-Tiras terminaram empatados em pontos (35); o título ficou com o Zimbru porque o Tiligul se recusou a jogar o desempate (RSSSF, mold92.html: "Zimbru were awarded the championship after Tiligul refused to participate in a playoff"); a ordem é a oficial, não a de um critério calculado
- **2013/14:** depois da exclusão do Rapid Ghidighici (11/03/2014), os jogos restantes dele foram dados por 0-3; em 5 pares, o ogol ("DA") e a matriz da Wikipédia põem o W.O. em casas diferentes (fica o do ogol: o jogo não houve, e as tabelas fecham)
- **1993/94:** o Progresul Briceni (Vilia Briceni) tem a marca de rebaixado na Wikipédia, mas jogou a 1ª divisão de 1994/95; a RSSSF (mold94.html) dá só três rebaixados: "Relegated: Sinteza, Moldova, Speranta"

## 8. O que não deu para coletar

- **Datas de 1992 a 1995/96:** o ogol não tem os jogos e a RSSSF só tem tabelas (1992 a 1994/95) ou rodadas sem a data (1995/96); de 1992 a 1994/95, nem as rodadas. Em 1996/97 e 1997/98, só parte das rodadas tem a data.
- **Datas de 2010/11 depois de março de 2011:** o ogol para em 06/03/2011 e a página da RSSSF dessa temporada não tem as rodadas: 91 jogos sem data.
- **Autores dos gols:** a RSSSF não tem os autores de 1992 a 1996/97 nem de 2009/10 a 2021/22; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 1995/96. O ogol não tem esses jogos. A RSSSF só traz as tabelas até 1994/95 e as rodadas sem o dia em 1995/96. De 1992 a 1994/95 não há nem as rodadas. Em 1996/97 e 1997/98, só parte das rodadas tem a data. Em 2010/11, 91 jogos ficam sem data: o ogol para em 06/03/2011 e a página da RSSSF não tem as rodadas.
- Autores dos gols só pelas rodadas da RSSSF, de 1997/98 a 2008/09 e desde 2022/23, e só quando a conta fecha com o placar. De 2005/06 a 2021/22 os autores vêm sem o minuto ou faltam. Não há cartões: a ESPN e o football-data não têm a liga.
- 1994/95: a matriz da Wikipédia não fecha com as tabelas em 2 clubes, e a RSSSF só tem a tabela. A classificação fica com os números publicados.
- Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato da RSS da Moldávia (1940, 1945 a 1991/92), as barragens e os grupos de acesso com a Liga 1, e 2026/27. Os resultados anulados ficam fora do pacote, como na tabela oficial: o FC Hîncești em 2002/03, o Rapid Ghidighici (2005–2008) em 2007/08, o Costuleni e o Veris em 2014/15.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2007/08, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que votam e dão os autores. Em 2008/09, 2010/11 e 2014/15 o ogol para em março; o resto vem da matriz, com a data e a rodada da RSSSF. Antes de 2007/08, a base é a matriz, com a rodada, a data, os autores e o 3º placar das rodadas da RSSSF (casar_rsssf, desde 1995/96). Desde 2022/23, a matriz das duas fases, com a data do ogol (MATRIZ_COM_DATAS_OGOL), e o 2º quadro "match2_" da Faza 2. Pontos: 2 até 1993/94, 3 desde 1994/95.
- Fases: 1998/99 tem o grupo do título e o de rebaixamento, com os pontos levados. Na Faza 2, 2022/23 a 2024/25 começam do zero e 2025/26 começa com a metade dos pontos entre os 6 (BONUS). Os jogos de ouro de 2015/16 (Dacia 0-1 Sheriff) e de 2016/17 (1-1, 0-3 nos pênaltis) estão na fase "Desempate". FORA_ANULADOS tira os jogos anulados do ogol, da matriz e da RSSSF. Não caíram (D-18): Spumante 1996/97, Unisport 1998/99, Haiduc/Politehnica 2000/01, Tiligul-Tiras 2008/09, Iskra-Stal 2012/13, Rapid 2013/14, FC Tiraspol 2014/15, Academia e Saksan 2016/17, Dacia 2017, Dacia Buiucani e Speranța 2020/21, Florești 2021/22, Sfîntul Gheorghe e Dinamo-Auto 2022/23.
- Correções com fonte: no ogol, Iskra-Stal 1-0 Nistru (2011/12), Zimbru 3-1 FC Tiraspol (2014/15) e duas datas e duas rodadas trocadas (Saksan 2016/17, Petrocub x Codru 2020/21). Na matriz, FC Tiraspol 4-0 Dinamo-Auto (2014/15). Fica sem data o Moldova-Gaz x Unisport de 1998/99 (a data da RSSSF é impossível). Identidade 1 (23/12/2026): o Constructorul fica com o FC Tiraspol, o Victoria Cahul de 1996 a 1998 e o CSCA-Steaua de 2007/08 com o Rapid Ghidighici, o Steaua de 2004/05 com o Rapid Ghidighici (2005–2008), o Haiduc-Sporting com o Politehnica UTM e o FC Hîncești com o Petrocub, todos pelos links. A RSSSF mistura UTF-8, entidades e bytes ISO-8859-2 (texto_rsssf).

## 10. Arquivos

- Código: `coleta/mda-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_mda.py`.
- Fontes baixadas: `data/coleta/mda-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-mda-1/`.
- Pacote: `data/coleta/mda-1/pacote/`; relatório: `docs/coleta/mda-1.md`.
- Refazer do zero: `python coleta/mda-1/baixar.py ...` (ver o docstring), `python coleta/mda-1/importar.py`, `python coleta/comum-europa/testar_carga.py mda-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


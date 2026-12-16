# Campeonato Azerbaijano (`aze-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/aze-1/pacote/` e do importador `coleta/aze-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/aze-1.md`.

## 1. O que temos

- **Edições:** 33, de 1992 a 2025/26.
- **Jogos:** 5937; **gols:** 15254; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 55; **artilheiros:** 33 temporadas com artilheiro (38 linhas, com empates).
- **Classificação final:** 33 temporadas; **rodada a rodada:** 22 temporadas.
- **Tabelas publicadas guardadas para conferência:** 995 linhas, de 65 tabelas.
- **Observação da competição:** A liga do Azerbaijão independente: a Top League de 1992 a 2006/07 e a Premier League desde 2007/08. Não inclui 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve) nem os campeonatos da república soviética do Azerbaijão (1928 a 1991), abaixo da liga soviética.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "premyer-liqasi"): base dos jogos desde 2003/04, com data, hora e rodada; calendários em `data/cache/ogol-aze-1/` (as edições de antes vêm vazias);
- Wikipédia (en): matriz de resultados (base dos jogos de 1992 a 2000/01, sem datas; depois, conferência jogo a jogo), tabelas (ordem oficial, punições, notas), as fichas das semifinais e da final de 1993 e a lista de campeões do artigo da liga (com os artilheiros);
- RSSSF: a página de cada temporada (tablesa/azerYY.html; a tabela, conferida com a da Wikipédia) e a lista de campeões (azerchamp.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. W.O. sem placar na matriz ("–", com a nota de resultado dado fora de campo): o vencedor pelas tabelas publicadas, com o 3-0 sem os gols. Quando a matriz não fecha com as tabelas, a classificação fica com os números publicados. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu"); em 2000/01, a marca da Wikipédia.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 34 tabelas, confronto direto em 9, número de vitórias em 7).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 69 tabelas fecham com os jogos e 30 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1999/00, 2000/01.
- Temporadas com alguma tabela divergente: 1992, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2009/10, 2011/12, 2012/13, 2013/14.
- Temporadas com número de jogos diferente do turno e returno completo: 1997/98 (181 de 186), 1999/00 (129 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1986 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1493 | 88% | 18% | 87% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1496 | 98% | 82% | 96% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 962 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 26 clubes
- 1993: 20 clubes
- 1993/94: 16 clubes
- 1994/95: 13 clubes
- 1995/96: 11 clubes
- 1996/97: 16 clubes
- 1997/98: 15 clubes
- 1998/99: 14 clubes
- 1999/00: 12 clubes
- 2000/01: 11 clubes
- 2003/04: 14 clubes
- 2004/05: 18 clubes
- 2005/06: 14 clubes
- 2006/07: 13 clubes
- 2007/08 a 2008/09: 14 clubes
- 2009/10 a 2012/13: 12 clubes
- 2013/14 a 2015/16: 10 clubes
- 2016/17 a 2021/22: 8 clubes
- 2022/23 a 2024/25: 10 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1992 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1992 a 2006/07: Top League
- 2007/08 a 2025/26: Premier League

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1993: Primeira fase (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1998/99: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo intermediário (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2004/05: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 2009/10: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2010/11: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 25 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 9 temporadas
- pontos, número de vitórias, saldo de gols: 6 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 3 temporadas
- jogo único; empate, jogo extra: 3 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2015/16: punições: Rəvan Bakı -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Qarabağ: 12
- Neftçi Bakı: 9
- Kəpəz: 3
- Şəmkir: 2
- FK Bakı: 2
- Şamaxı: 2
- Turan Tovuz: 1
- Xəzər Lənkəran: 1
- Sabah Bakı: 1

**Rebaixamentos:** 56 no total; quem mais caiu: MOİK Bakı (4), Xəzər Sumqayıt (3), Bakılı Bakı (3), Avtomobilçi Yevlax (2), Göyəzən Qazax (2).

**Punições em pontos:**

- 2015/16: Rəvan Bakı -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aze-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1994/95 · ABN Bərdə:** desistiu antes do fim do campeonato (RSSSF: "Pambygchi withdrew before the end of the championship")
- **1997/98 · Xəzri Buzovna:** desistiu depois de 8 rodadas, e a seleção sub-18 ficou com a vaga (RSSSF: "Khazri withdrew after 8 rounds; their place was taken by U18")
- **1998/99 · Şahdağ Qusar:** desistiu depois do 1º turno (Wikipédia: "withdrew after the first round fixtures"); os jogos que faltavam viraram W.O.
- **1999/00 · ANS Pivani Bakı:** dissolvido por problemas financeiros (RSSSF: "ANS Pivani ceased to be due to financial problems"), o que salvou do rebaixamento o Xəzər Universiteti
- **2000/01 · Şahdağ Qusar:** desistiu depois da pausa de inverno; os jogos que faltavam viraram W.O. (RSSSF: "Shahdagh withdrew after the winter break")
- **2004/05 · Şəfa Bakı:** desistiu na pausa de inverno por razões financeiras; os jogos que faltavam viraram 0-3 (Wikipédia: "Safa withdrew during the winter break for financial reasons")
- **2006/07 · İmişli:** dissolvido: a UEFA declarou o MKT-Araz extinto em 13/08/2007 (Wikipédia, 2007/08)
- **2007/08 · Viləş Masallı:** desistiu de 2008/09 em 08/07/2008, por problemas financeiros e de competição (Wikipédia, 2008/09)
- **2010/11 · Muğan Salyan:** desistiu de 2011/12 por falta de patrocínio e foi substituído pelo Simurq (Wikipédia, 18/07/2011)
- **2015/16 · Rəvan Bakı:** teve a licença para 2016/17 negada, e nenhum clube da 2ª divisão ficou com a vaga (Wikipédia, 13/06/2016)
- **2014/15 · Simurq Zaqatala:** recusou-se a disputar 2015/16 por problemas financeiros e foi substituído pelo Rəvan Bakı (Wikipédia, 21/06/2015)

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- re.compile('(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused', re.IGNORECASE)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2025/26 · İmişli · Sumqayıt · 2025-09-13:** [0, 3] resultado técnico, 0-3; o placar de campo, 1-0, foi anulado (RSSSF: "Technical result. Original score (1-0) canceled"); as tabelas da Wikipédia e da RSSSF contam o 0-3, e a matriz da Wikipédia ainda dá o 1-0

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1995/96:** a liga passou de 11 para 16 clubes em 1996/97: o MOİK Bakı e o Pambıqçı Neftçala, marcados como rebaixados na tabela da Wikipédia, jogaram 1996/97 (não houve rebaixamento)
- **2000/01:** sem campeonato válido em 2001/02 (abandonado, resultados anulados) e em 2002/03 (não houve): os rebaixados são a marca da tabela da Wikipédia, não a ausência em 2003/04
- **2004/05:** Neftçi Bakı e Xəzər Lənkəran empataram em pontos no 1º lugar: o título foi decidido num jogo extra (Neftçi 2-1)
- **2010/11:** o Simurq Zaqatala, marcado como rebaixado, jogou 2011/12 no lugar do Muğan Salyan, que desistiu (Wikipédia)
- **1997/98:** rebaixados como na RSSSF ("Relegated: Kur Nur, U18 and Garabagh (Barda)"); a tabela da Wikipédia marca o Xəzri Buzovna, que desistiu depois de 8 rodadas
- **2011/12:** não houve rebaixamento: nenhum clube da 2ª divisão foi admitido na Premyer Liqası (RSSSF: "no relegation as no clubs from the 2nd level were admitted"); a tabela da Wikipédia marca o Sumqayıt e o Turan Tovuz

## 8. O que não deu para coletar

- **Datas de 1992 a 2000/01:** o ogol não tem os jogos (só os de 1993, as fichas da Wikipédia); a RSSSF dá as datas de algumas rodadas, não de todas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga. A RSSSF traz os autores nas páginas das temporadas recentes (fonte possível para depois).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 2000/01 (o ogol não tem os jogos; só as da fase final de 1993, pelas fichas da Wikipédia) e sem autores dos gols e cartões (a ESPN e o football-data não têm a liga; a RSSSF traz os autores nas páginas recentes).
- 1992 a 2000/01: a matriz da Wikipédia não fecha com as tabelas em vários clubes (gols e W.O.): ficam os números publicados na classificação. W.O. sem placar ("–") com o vencedor pelas tabelas; em 1993/94, 2 sem decidir (n/p).
- Rebaixados sem o motivo nas fontes: Fərid Bakı (1996/97) e Xəzər Sumqayıt (1999/00), que não estão na temporada seguinte.
- Fora do escopo (decisão do Guilherme, 16/12/2026): 2001/02 (abandonado, resultados anulados), 2002/03 (não houve), os campeonatos da república soviética do Azerbaijão (1928 a 1991), as barragens e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- 1992: dois grupos e os grupos finais (com os números da 1ª fase); o Nicat Maştağa, retirado do grupo A, perde por W.O. os jogos que faltavam e fica no fim, sem números. 1993: dois grupos, semifinais e final (fichas da Wikipédia).
- W.O. e jogos decididos fora de campo: "–" na matriz com a nota (vencedor pelas tabelas), "ANU"/"DA"/"SUSP" no ogol (placar da matriz) e o resultado técnico de 2025/26 (İmişli 0-3 Sumqayıt, RSSSF). 2014/15: o Araz-Naxçıvan desistiu, resultados anulados, no fim sem números.
- Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos: Şamaxı = İnter Bakı = Keşla; FK Bakı = Dinamo Bakı; Kəpəz com o FK Gəncə; o código "Araz FK" do ogol é o MKT-Araz (İmişli) até 2006/07.
- Não caiu (D-18): 11 desistências e dissoluções, com o motivo; 1995/96 e 2011/12 sem rebaixamento; 2000/01 pela marca da Wikipédia (a seguinte é 2003/04).

## 10. Arquivos

- Código: `coleta/aze-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_aze.py`.
- Fontes baixadas: `data/coleta/aze-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-aze-1/`.
- Pacote: `data/coleta/aze-1/pacote/`; relatório: `docs/coleta/aze-1.md`.
- Refazer do zero: `python coleta/aze-1/baixar.py ...` (ver o docstring), `python coleta/aze-1/importar.py`, `python coleta/comum-europa/testar_carga.py aze-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


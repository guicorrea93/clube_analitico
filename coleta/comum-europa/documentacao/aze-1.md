# Campeonato Azerbaijano (`aze-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/aze-1/pacote/` e do importador `coleta/aze-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/aze-1.md`.

## 1. O que temos

- **Edições:** 33, de 1992 a 2025/26.
- **Jogos:** 5938; **gols:** 15261; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 55; **artilheiros:** 32 temporadas com artilheiro (36 linhas, com empates).
- **Classificação final:** 33 temporadas; **rodada a rodada:** 22 temporadas.
- **Tabelas publicadas guardadas para conferência:** 995 linhas, de 65 tabelas.
- **Observação da competição:** A liga do Azerbaijão independente: a Top League de 1992 a 2006/07 e a Premier League desde 2007/08. Não inclui 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve) nem os campeonatos da república soviética do Azerbaijão (1928 a 1991), abaixo da liga soviética.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "premyer-liqasi"): base dos jogos desde 2003/04, com data, hora (no horário de Brasília; no pacote, a hora local do Azerbaijão) e rodada; calendários em `data/cache/ogol-aze-1/` (as edições de antes vêm vazias);
- Wikipédia (en): matriz de resultados (base dos jogos de 1992 a 2000/01, sem datas; depois, conferência jogo a jogo), tabelas (ordem oficial, punições, notas), as fichas das semifinais e da final de 1993 e a lista de campeões do artigo da liga (com os artilheiros);
- RSSSF: a página de cada temporada (tablesa/azerYY.html; a tabela, conferida com a da Wikipédia; a matriz de 1993/94; os jogos rodada a rodada, para as datas; a lista de artilheiros) e a lista de campeões (azerchamp.html);
- transfermarkt (desde 2008/09; `data/coleta/aze-1/transfermarkt/cal/`): as datas e o mando, só quando concordam com a RSSSF;
- Wikipédia ru (`data/coleta/aze-1/wikipedia_ru/`): 3ª fonte da ordem das tabelas e dos artilheiros (D-75).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. W.O. sem placar na matriz ("–", com a nota de resultado dado fora de campo): o vencedor pelas tabelas publicadas, com o 3-0 sem os gols. Quando a matriz não fecha com as tabelas, a classificação fica com os números publicados; nas temporadas com grupos finais, os da tabela publicada da última fase (D-74). W.O. da nota da matriz ("Walkover.") com a marca awd. Ordem: a da Wikipédia en, menos quando a RSSSF e a Wikipédia ru concordam noutra. Rebaixado só na zona de queda (D-18): a marca da Wikipédia ou a linha da RSSSF; quem saiu da liga fora dela não caiu (com o motivo, quando as fontes o dão), e quem estava nela e jogou a seguinte foi readmitido. Datas do ogol trocadas só quando o transfermarkt e a RSSSF concordam noutro dia. Artilheiros só com duas fontes (D-75).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 33 tabelas, confronto direto em 9, número de vitórias em 8).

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
| 2000s | 1494 | 88% | 18% | 87% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1496 | 98% | 81% | 96% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 962 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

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
- 2000/01: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2004/05: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 2009/10: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2010/11: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 24 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 9 temporadas
- pontos, número de vitórias, saldo de gols: 7 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- jogo único; empate, jogo extra: 4 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 3 temporadas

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

**Rebaixamentos:** 49 no total; quem mais caiu: MOİK Bakı (4), Bakılı Bakı (3), Avtomobilçi Yevlax (2), Göyəzən Qazax (2), Şahdağ Qusar (2).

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
- **1993 · Daşqın Zaqatala:** rebaixado pela federação por problemas financeiros, fora da zona de queda (Wikipédia: "Daşqın Zaqatala were relegated due to their financial problems"), o que salvou o Şahdağ Qusar (Neftəqaz)
- **2014/15 · Araz-Naxçıvan:** desistiu da liga em 03/11/2014, com os resultados anulados (Wikipédia; ANULADOS_OGOL)
- **2003/04 · Lokomotiv İmişli:** excluído do campeonato depois da 15ª rodada, com os jogos que faltavam em 0-3 (RSSSF: "Lokomotiv were taken out of the championship after round 15"), e dissolvido (Wikipédia: "Team Dissolved")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1993 · Şahdağ Qusar:** ficou com a vaga do Daşqın Zaqatala, rebaixado por problemas financeiros (Wikipédia: "Nefteqaz were spared relegation")
- **1995/96 · MOİK Bakı:** a liga passou de 11 para 16 clubes em 1996/97 (não houve rebaixamento)
- **1995/96 · Pambıqçı Neftçala:** a liga passou de 11 para 16 clubes em 1996/97 (não houve rebaixamento)
- **1996/97 · Azerbaijan U-18:** a seleção sub-18 manteve o lugar (Wikipédia ru: "Команда U-18 сохранила место в высшей лиге")
- **1999/00 · Şamaxı:** ficou com a vaga do ANS Pivani Bakı, dissolvido (RSSSF: "Hazar Universiteti later saved from relegation due to dissolving of ANS Pivani")
- **2000/01 · Araz-Naxçıvan:** jogou a liga de 2001/02, abandonada e com os resultados anulados (Wikipédia ru 2001/02)
- **2004/05 · MOİK Bakı:** admitido em 2005/06 para deixar par o número de clubes (RSSSF 2005/06: "MOIK were admitted to make the number of participants even")
- **2010/11 · Simurq Zaqatala:** ficou com a vaga do Muğan Salyan, que desistiu de 2011/12 (Wikipédia)
- **2011/12 · Sumqayıt:** não houve rebaixamento: nenhum clube da 2ª divisão foi admitido (RSSSF: "no relegation as no clubs from the 2nd level were admitted")
- **2011/12 · Turan Tovuz:** não houve rebaixamento: nenhum clube da 2ª divisão foi admitido (RSSSF: "no relegation as no clubs from the 2nd level were admitted")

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
- 1992 a 2000/01: a matriz da Wikipédia não fecha com as tabelas em vários clubes (gols e W.O.), e a classificação fica com os números publicados. W.O. sem placar ("–") com o vencedor pelas tabelas; os 2 de 1993/94 (İnşaatçı Bakı x Viləş Masallı) pela matriz da RSSSF ("+:-"). Os gols do İnşaatçı em 1993/94 não fecham com nenhuma das tabelas, que divergem entre si.
- Saída sem motivo nas fontes: o Fərid Bakı (7º em 1996/97) não está em 1997/98. Fica 'não caiu' (D-18), sem o motivo. 1997/98: o Kür-Nur (Energetik Mingəçevir) fica rebaixado pela RSSSF ('Relegated: Kur Nur, U18 and Garabagh'); a Wikipédia en diz que ele desistiu no fim da temporada.
- Fora do escopo (decisão do Guilherme, 16/12/2026): 2001/02 (abandonado, resultados anulados), 2002/03 (não houve), os campeonatos da república soviética do Azerbaijão (1928 a 1991), as barragens e 2026/27.
- Artilheiros só com 2 fontes (D-75): a lista da Wikipédia en conferida com a Wikipédia ru e com a RSSSF. Ficam fora 2000/01 (Pasha Aliyev: en 12, ru 13, sem 3ª fonte) e dois dos quatro de 2019/20 (Babaei e Dabo, só na en).
- Datas: o transfermarkt só tem a liga desde 2008/09. As datas do ogol só mudam quando o transfermarkt e a RSSSF concordam noutro dia (43 jogos); as outras diferenças com a RSSSF ficam as do ogol e estão contadas na ficha.

**Com o agente de revisão:** decisões da coleta que ele confere.

- 1992: dois grupos e depois os grupos finais. A classificação traz os números das tabelas publicadas dos grupos finais (D-74, AZE1-004), que contam as vitórias por W.O. contra o Nicat Maştağa, retirado do grupo A (nota em cada linha); o Nicat fica no fim, sem números. 1995/96, 1998/99 e 2009/10 também usam a tabela publicada da última fase (ULTIMA_FASE, AZE1-003). 1993: dois grupos, semifinais e final; os outros pelos pontos por jogo (D-02, D-247).
- W.O. e jogos decididos fora de campo: "–" na matriz com a nota (vencedor pelas tabelas; os 2 de 1993/94 pela matriz da RSSSF). Os 147 W.O. que a matriz marca só na nota ("Walkover.", "Match rated as walkover") ganham a marca awd (AZE1-006), e a célula [[Walkover|3–0]] de 2014/15 também (Sumqayıt 3-0 Qarabağ, em campo 0-3). "ANU"/"DA"/"SUSP" no ogol levam o placar da matriz; o resultado técnico de 2025/26 (İmişli 0-3 Sumqayıt) vem da RSSSF. 2014/15: o Araz-Naxçıvan desistiu, os resultados foram anulados e ele fica no fim, sem números. 2000/01: o jogo extra pelo título, Şəmkir 1-0 Neftçi Bakı em 15/05/2001 (AZE1-007), fica fora da tabela.
- Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos: Şamaxı = İnter Bakı = Keşla; FK Bakı = Dinamo Bakı; Kəpəz com o FK Gəncə; o código "Araz FK" do ogol é o MKT-Araz (İmişli) até 2006/07.
- Rebaixado só na zona de queda (D-18, AZE1-001; rebaixados.situacao_queda): a zona é a marca da Wikipédia, ou a linha da RSSSF ou o regulamento (ZONA_QUEDA). Quem saiu da liga fora da zona não caiu, com o motivo: desistências e dissoluções; 1993 Daşqın (rebaixado por finanças); 2003/04 Lokomotiv (excluído) e Xəzər Sumqayıt (dissolvido); 2004/05 Karat e Şəmkir. Quem estava na zona e jogou a seguinte foi readmitido, com o motivo: 1993 Şahdağ, 1995/96, 1996/97 U-18, 1999/00 Xəzər Universiteti, 2000/01 Araz, 2004/05 MOİK, 2010/11 Simurq e 2011/12.
- Ordem oficial (AZE1-002; ordem.ordem_oficial): a da RSSSF e da Wikipédia ru quando as duas concordam contra a en. Valeu em 1996/97 (do 9º ao 12º) e em 2012/13 (Rəvan Bakı 8º, Xəzər Lənkəran 9º). A trava 'pontos fora de ordem' não acusa nada com --estrito.
- Datas e rodadas do ogol (AZE1-008, AZE1-014): 43 datas trocadas onde o transfermarkt e a RSSSF concordam (datas.data_por_fontes), sem a hora do ogol, entre elas os 10 de 2023/24 e os 5 de 2017/18. Os pares de 2023/24 (Kəpəz x Qarabağ) e 2024/25 (Şamaxı x Qarabağ) estão incluídos. 2024/25 Zirə x Şamaxı: as rodadas são as da RSSSF. A troca de mando por duas fontes (corrigir_par) está ligada e não mudou nenhum jogo.

## 10. Arquivos

- Código: `coleta/aze-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_aze.py`.
- Fontes baixadas: `data/coleta/aze-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-aze-1/`.
- Pacote: `data/coleta/aze-1/pacote/`; relatório: `docs/coleta/aze-1.md`.
- Refazer do zero: `python coleta/aze-1/baixar.py ...` (ver o docstring), `python coleta/aze-1/importar.py`, `python coleta/comum-europa/testar_carga.py aze-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


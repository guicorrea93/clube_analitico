# Campeonato Sueco (`swe-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/swe-1/pacote/` e do importador `coleta/swe-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/swe-1.md`.

## 1. O que temos

- **Edições:** 132, de 1896 a 2026.
- **Jogos:** 17506; **gols:** 54668; **gols com autor:** 12056 (22%); **cartões:** 14878; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 171; **artilheiros:** 102 temporadas com artilheiro (117 linhas, com empates).
- **Classificação final:** 132 temporadas; **rodada a rodada:** 87 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2688 linhas, de 203 tabelas.
- **Observação da competição:** Os 126 títulos que a federação (SvFF) reconhece: a copa Svenska Mästerskapet de 1896 a 1925 e a Allsvenskan desde 1930/31 (com o play-off do título de 1982 a 1990 e a Mästerskapsserien em 1991 e 1992). As seis primeiras edições da Allsvenskan (1924/25 a 1929/30) não davam o título e entram como não oficiais; não inclui a Svenska Serien (1910 a 1924).

## 2. Fontes e regras

**Fontes:**

- Wikipédia (sv): a copa de cada ano ("Svenska mästerskapet i fotboll 1912"), com rodada, data, estádio, público e árbitro;
- Wikipédia (en): matriz de resultados da Allsvenskan (base dos jogos até 1938/39) e tabelas (ordem oficial, punições);
- ogol (zerozero): base dos jogos desde 1939/40, com data, hora e rodada; calendários em `data/cache/ogol-swe-1/`;
- ESPN (desde 2009): hora, estádio, público, gols e cartões; football-data (desde 2012): conferência de placar e hora;
- RSSSF: tabelas finais (zwedhist.html até 1997 e a página de cada temporada desde 1998), lista de campeões e de artilheiros.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1989 e 3-1-0 desde 1990. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram "não caiu"). Mando invertido no ogol: vale a matriz da Wikipédia quando ela tem o par ao contrário com o mesmo placar. Copa: o vencedor do W.O. é quem joga a fase seguinte (a marca da página às vezes fica no clube que desistiu); na final, o campeão da RSSSF.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 70 tabelas, confronto direto em 0, média de gols em 34).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 188 tabelas fecham com os jogos e 17 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1930/31, 1933/34, 1943/44, 1948/49, 1953/54, 1985, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925.
- Temporadas com alguma tabela divergente: 1930/31, 1933/34, 1943/44, 1946/47, 1948/49, 1953/54, 1969, 1985, 1997, 2004, 2008.
- Temporadas com número de jogos diferente do turno e returno completo: 1933/34 (110 de 116).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1890s | 4 | 100% | 0% | 0% | 0% | 25% | 75% | 0% | 0% | 0.0 |
| 1900s | 156 | 99% | 0% | 0% | 6% | 6% | 6% | 0% | 1% | 0.0 |
| 1910s | 296 | 100% | 0% | 0% | 5% | 6% | 5% | 0% | 4% | 0.0 |
| 1920s | 1027 | 23% | 0% | 0% | 1% | 1% | 1% | 0% | 1% | 0.0 |
| 1930s | 1298 | 10% | 0% | 10% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 1320 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1254 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1320 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1670 | 100% | 1% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1493 | 100% | 0% | 95% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1652 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1936 | 100% | 55% | 100% | 19% | 16% | 0% | 0% | 18% | 0.6 |
| 2010s | 2400 | 100% | 100% | 100% | 98% | 77% | 0% | 0% | 96% | 3.1 |
| 2020s | 1680 | 100% | 100% | 100% | 100% | 79% | 0% | 0% | 99% | 3.7 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1924/25 a 1972: 12 clubes
- 1973 a 1981: 14 clubes
- 1982 a 1990: 12 clubes
- 1991 a 1992: 10 clubes
- 1993 a 2007: 14 clubes
- 2008 a 2026: 16 clubes
- 1896 a 1900: 2 clubes
- 1901: 4 clubes
- 1902: 2 clubes
- 1903: 4 clubes
- 1904: 22 clubes
- 1905: 53 clubes
- 1906: 8 clubes
- 1907: 16 clubes
- 1908: 18 clubes
- 1909: 26 clubes
- 1910: 16 clubes
- 1911: 21 clubes
- 1912: 27 clubes
- 1913: 19 clubes
- 1914 a 1915: 28 clubes
- 1916: 26 clubes
- 1917: 31 clubes
- 1918: 34 clubes
- 1919: 40 clubes
- 1920: 46 clubes
- 1921: 57 clubes
- 1922: 68 clubes
- 1923: 25 clubes
- 1924: 13 clubes
- 1925: 8 clubes

**Pontos por vitória:**

- 1924/25 a 1989: 2
- 1990 a 2026: 3
- 1896 a 1925: 2

**Nome oficial:**

- 1924/25 a 1990: Allsvenskan
- 1991 a 1992: Allsvenskan e Mästerskapsserien
- 1993 a 2026: Allsvenskan
- 1896 a 1925: Svenska Mästerskapet

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1982: Liga (liga, pontos_corridos); Play-off · Quartas de final (mata_mata, ida_volta); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1983: Liga (liga, pontos_corridos); Play-off · Quartas de final (mata_mata, ida_volta); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1984: Liga (liga, pontos_corridos); Play-off · Quartas de final (mata_mata, ida_volta); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1985: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1986: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1987: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1988: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1989: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1990: Liga (liga, pontos_corridos); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1991: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1992: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1896: Final (mata_mata, jogo_unico)
- 1897: Final (mata_mata, jogo_unico)
- 1898: Final (mata_mata, jogo_unico)
- 1899: Final (mata_mata, jogo_unico)
- 1900: Final (mata_mata, jogo_unico)
- 1901: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1902: Final (mata_mata, jogo_unico)
- 1903: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1904: Eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1905: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1906: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1907: Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1908: Eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1909: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1910: Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1911: Eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1912: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1913: Eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1914: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1915: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1916: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1917: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1918: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1919: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); 3ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1920: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); 3ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1921: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); 3ª eliminatória (mata_mata, jogo_unico); 4ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1922: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); 3ª eliminatória (mata_mata, jogo_unico); 4ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1923: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Eliminatória (mata_mata, jogo_unico); Fase principal (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- jogo único; empate, prorrogação e novo jogo: 134 temporadas
- pontos, saldo de gols: 70 temporadas
- pontos, média de gols (goal average): 34 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 21 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1924/25: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1925/26: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1926/27: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1927/28: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1928/29: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1929/30: edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)
- 1991: pontos de bônus levados da 1ª fase para a Mästerskapsserien (a metade dos pontos da 1ª fase, arredondada para cima; Wikipédia sueca e inglesa) (em ajuste_pontos): IFK Göteborg 17; IFK Norrköping 11; Örebro SK 17; Malmö FF 15; Djurgårdens IF 13; AIK 14
- 1992: pontos de bônus levados da 1ª fase para a Mästerskapsserien (a metade dos pontos da 1ª fase, arredondada para cima; Wikipédia sueca e inglesa) (em ajuste_pontos): AIK 14; IFK Norrköping 18; Östers IF 15; Trelleborgs FF 14; IFK Göteborg 12; Malmö FF 13
- 2006: punições: Hammarby IF -3 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Malmö FF: 24
- IFK Göteborg: 18
- IFK Norrköping: 13
- AIK: 12
- Djurgårdens IF: 12
- Örgryte IS: 12
- IF Elfsborg: 6
- Helsingborgs IF: 5
- GAIS: 4
- Östers IF: 4
- Halmstads BK: 4
- Åtvidabergs FF: 2
- IK Sleipner: 1
- Hammarby IF: 1
- Kalmar FF: 1
- BK Häcken: 1
- Mjällby AIF: 1
- IK Sirius: 1
- Göteborgs IF: 1
- IFK Eskilstuna: 1
- Fässbergs IF: 1
- Brynäs IF: 1
- Vencedores das edições não oficiais (fora da contagem): GAIS 2, Örgryte IS 2, Helsingborgs IF 2

**Rebaixamentos:** 219 no total; quem mais caiu: Halmstads BK (12), Hammarby IF (10), Djurgårdens IF (9), GAIS (9), GIF Sundsvall (9).

**Punições em pontos:**

- 2006: Hammarby IF -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/swe-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2004 · GIF Sundsvall · Örgryte IS · 2004-04-18:** [3, 0] 1-1 em campo; vitória dada ao GIF Sundsvall pela SvFF em 05/11/2004 (jogadores estrangeiros irregulares no Örgryte IS; Wikipédia sueca, "Fotbollsallsvenskan 2004", com a decisão da SvFF)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2004:** Örebro SK (8º) rebaixado pela federação: a comissão de licenças negou a licença da Allsvenskan de 2005 pela situação financeira do clube; o Assyriska FF subiu no lugar (Wikipédia)
- **1901:** final: o AIK venceu o Örgryte IS 2 por W.O. no mesmo dia da semifinal (08/09/1901), como a Wikipédia sueca e a RSSSF dão
- **1905:** IFK Sala x IF Norden de 18/06 anulado e jogado de novo em 09/07 (Wikipédia sueca); a mesma página dá o IFK Sala 0-14 IFK Köping (2ª eliminatória) também em 09/07, sem outra fonte
- **2000:** rodada 21: o ogol põe os 7 jogos em 20/09, o dia do Örgryte x Elfsborg adiado da 19ª; a RSSSF dá de 20 a 26/09. Corrigidos pela RSSSF os dois que ficavam com dois jogos do mesmo clube no dia (Örgryte x Halmstad 24/09, Elfsborg x Västra Frölunda 25/09) e, desde 24/12/2026, mais 4 pelo transfermarkt, igual à RSSSF (SWE1-008); o Hammarby x AIK fica em 20/09 (ogol e RSSSF; o transfermarkt dá 21/09)
- **1998:** Örgryte IS 0-1 AIK (1ª rodada) fica sem data (PE-54, decisão do Guilherme de 24/12/2026): o ogol dá 05/04/1998, a data da rodada, que está errada; o transfermarkt dá 11/06/1998 e a RSSSF, 12/06/1998, e não há uma 3ª fonte; as datas ficam na observação do jogo
- **1933/34:** Malmö FF excluído depois de 13 rodadas por pagar os jogadores (regras do amadorismo); os resultados dele foram apagados e não estão na matriz: fica em 12º, sem números, e rebaixado (Wikipédia e RSSSF)

## 8. O que não deu para coletar

- **Datas da Allsvenskan antes de 1939/40:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.
- **Autores dos gols antes de 2009:** sem a ESPN; na copa, só os das fichas da Wikipédia em sueco.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas na Allsvenskan antes de 1939/40 (o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz) e sem autores dos gols antes de 2009 (sem a ESPN), fora os das fichas da copa na Wikipédia em sueco.
- Algumas temporadas antigas em que a matriz (a Wikipédia en) não fecha por um gol ou um resultado com as duas tabelas (Wikipédia e RSSSF), que concordam entre si: fica a matriz nos jogos e os números publicados na classificação.
- Fora do escopo (decisão do Guilherme, 16/12/2026): a Svenska Serien (1910 a 1924), a Kvalsvenskan de 1991 e 1992 (com a 2ª divisão) e 2027.
- A hora é a local de Estocolmo (PE-T1): pela ESPN desde 2008 e pelo ogol (no horário de Brasília, convertida) desde 2005; de 1939/40 a 2004 quase não há hora, porque o ogol só dá a marca de hora desconhecida (00:00, ou o 00:00 de Lisboa, que ele mostra como 19:00 a 21:00 de Brasília).

**Com o agente de revisão:** decisões da coleta que ele confere.

- A copa Svenska Mästerskapet (1896 a 1925) pela Wikipédia em sueco (modelos {{Resultat}}): o vencedor do W.O. é quem joga a fase seguinte (a marca "w.o." da página às vezes fica no clube que desistiu); na final, o campeão da RSSSF; W.O. dos dois lados = não disputado. Classificação como no ger-1 antes da Bundesliga: campeão, vice, depois a fase alcançada e a campanha.
- Allsvenskan de 1924/25 a 1929/30: edições não oficiais (oficial = não), com o vencedor e o vice. Play-off do título (1982 a 1990): o campeão e o vice em 1º e 2º, depois a ordem da liga; os jogos do play-off ficam fora dos números. 1991 e 1992: a Mästerskapsserien com a metade dos pontos da 1ª fase.
- Identidade pelos links das duas Wikipédias (os mesmos artigos); "Örgryte IS 2" é o segundo time do Örgryte nas finais de 1897 e 1901. 1933/34: o Malmö FF, excluído depois de 13 rodadas, sem números.
- PE-52: o IK Sleipner 1-3 IFK Stockholm da 1ª eliminatória de 1915 sai (a ficha copia a do jogo de 06/09/1914); PE-54: o Örgryte IS 0-1 AIK de 1998 fica sem data (ogol 05/04, transfermarkt 11/06, RSSSF 12/06).
- D-228 e D-245 (intervalo de datas): nenhum jogo do pacote perde a data por um intervalo. A data da Allsvenskan é a do ogol (o dia exato); ela só é trocada pela do transfermarkt quando esta é igual ao dia da RSSSF ou à do football-data. Só 1998 tem rodadas de vários dias na página (zwed98, "[Apr 25-26]"): são 146 jogos, todos com o dia do ogol dentro do intervalo. Os 109 que o importador casa levam "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026). Os outros 37 aparecem na página com nomes que o cadastro não lê ("Oster", "V Frolunda"). Se o dia do ogol cair fora do intervalo, a observação do jogo diz. Na copa (1896 a 1925, Wikipédia em sueco), os 703 campos de data dão o dia exato, sem intervalo.
- W.O. pela nota da matriz da Wikipédia (parecer de 26/12/2026, item 4; WO_NOTA): 1930/31 IFK Göteborg x Sandvikens IF foi W.O. para o Sandvikens, contado 0-0 nas tabelas com os 2 pontos (em campo 4-1), e fica marcado awd.

## 10. Arquivos

- Código: `coleta/swe-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_swe.py`.
- Fontes baixadas: `data/coleta/swe-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-swe-1/`.
- Pacote: `data/coleta/swe-1/pacote/`; relatório: `docs/coleta/swe-1.md`.
- Refazer do zero: `python coleta/swe-1/baixar.py ...` (ver o docstring), `python coleta/swe-1/importar.py`, `python coleta/comum-europa/testar_carga.py swe-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.


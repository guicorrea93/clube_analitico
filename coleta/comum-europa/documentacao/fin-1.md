# Campeonato Finlandês (`fin-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/fin-1/pacote/` e do importador `coleta/fin-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/fin-1.md`.

## 1. O que temos

- **Edições:** 117, de 1908 a 2026.
- **Jogos:** 13060; **gols:** 40422; **gols com autor:** 2830 (7%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 159; **artilheiros:** 90 temporadas com artilheiro (105 linhas, com empates).
- **Classificação final:** 117 temporadas; **rodada a rodada:** 27 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2464 linhas, de 186 tabelas.
- **Observação da competição:** O campeonato da Finlândia desde 1908: em copa (Mestaruuskilpailu) até 1929 e em 1940 e 1942; a Mestaruussarja desde 1930 (de 1945 a 1947, com a fase final entre os clubes da SPL e do TUL), a Futisliiga em 1990 e 1991 e a Veikkausliiga desde 1992. 1914 e 1943 não foram disputados.

## 2. Fontes e regras

**Fontes:**

- Artilheiros (ajustes de 25/12/2026): votam a lista da RSSSF (tablesf/fintops.html, a principal; as da 1ª fase e da liga interna da SPL ficam fora), a ficha de cada artigo e as listas "Top scorers" dos artigos "Mestaruussarja" e "Veikkausliiga" (en), a lista "Maalikuninkaat" do "Veikkausliiga" (fi), as estatísticas de cada edição do ogol (desde 2008; antes ele não tem os autores dos gols) e a lista do transfermarkt (só nas temporadas de fase única: nas outras ela é só da 1ª fase). Duas fontes de sites diferentes que concordam valem contra uma (PE-T2; o artigo da temporada e a lista na mesma Wikipédia contam como um site); o nome é o da Wikipédia em inglês e o clube o que mais fontes dão, entre os da classificação (`artilheiros`, `coleta/fin-1/artilheiros_fontes.py`);
- Wikipédia (fi): os artigos da era de copa ("Jalkapallon suomenmestaruuskilpailut 1908" a 1929, 1942, 1945 a 1947; "Jalkapallon cup-kilpailu 1940"), com as tabelas de cada rodada, as chaves ({{4RoundBracket-Byes}}, {{Turnauspuu16}}) e as fichas ({{Jalkapallo-ottelu}}: data, estádio, público, árbitro, autores dos gols), e as ligas internas da SPL de 1945 a 1947 (tabela e matriz {{Fb r}}); leitor `coleta/fin-1/wiki_fi.py`;
- ogol (zerozero: "liga-finlandesa"): base dos jogos em 1991, 1992, 2000, 2001 e desde 2003, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-fin-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1930 a 1990 e de 1993 a 1999 e 2002; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas);
- RSSSF: a finhist.html (as tabelas de 1930 a 2019, os desempates, o mata-mata do título de 1984, 1985 e 1990, as semifinais e as finais da era de copa e as ligas internas da SPL), a página de cada temporada de 1993 a 2025 (tablesf/fin93.html a fin2025.html: as tabelas e, desde 1998, os jogos rodada a rodada, com os autores dos gols de 1999 a 2001 e de 2004 a 2006; nos anos sem o ogol, a rodada, a data e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência) e a lista de campeões (finchamp.html); leitor `coleta/fin-1/rsssf_fin.py`;
- football-data (FIN.csv, desde 2012): 3ª fonte dos placares e das datas.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. A matriz que não fecha com as duas tabelas publicadas, que concordam entre si: a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória até 1990, 3 desde 1991. Os desempates entre clubes da 1ª divisão (título, rebaixamento, posição) ficam na fase "Desempate", fora dos números da liga. No mata-mata (a era de copa, 1940, 1942, a copa de 1945): o campeão (o da lista da RSSSF), o vice, depois a fase alcançada e a campanha (D-02); a Wikipédia em finlandês (que cita os jornais da época) fica quando difere da RSSSF, com a diferença nas ocorrências.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 115 tabelas, média de gols em 1, confronto direto em 3, número de vitórias em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 215 tabelas fecham com os jogos e 26 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1908, 1909, 1910, 1911, 1912, 1913, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1940, 1942, 1951, 1953, 1958, 1963, 1971, 1973, 1987, 1989, 1994.
- Temporadas com alguma tabela divergente: 1947, 1951, 1953, 1958, 1963, 1971, 1973, 1987, 1989, 1994, 2005, 2015.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 9 | 100% | 0% | 0% | 11% | 0% | 11% | 0% | 0% | 0.0 |
| 1910s | 77 | 82% | 0% | 0% | 1% | 1% | 1% | 0% | 2% | 0.0 |
| 1920s | 193 | 88% | 0% | 0% | 1% | 1% | 1% | 0% | 0% | 0.0 |
| 1930s | 499 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 608 | 7% | 0% | 0% | 7% | 3% | 3% | 0% | 2% | 0.0 |
| 1950s | 904 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1320 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1399 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1511 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1674 | 35% | 0% | 41% | 0% | 0% | 0% | 0% | 9% | 0.0 |
| 2000s | 1804 | 100% | 48% | 75% | 0% | 0% | 0% | 0% | 50% | 0.0 |
| 2010s | 1928 | 100% | 100% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1134 | 100% | 100% | 81% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1908: 5 clubes
- 1909: 4 clubes
- 1910: 6 clubes
- 1911: 8 clubes
- 1912: 5 clubes
- 1913: 6 clubes
- 1915 a 1916: 10 clubes
- 1917: 13 clubes
- 1918: 8 clubes
- 1919: 9 clubes
- 1920: 10 clubes
- 1921: 14 clubes
- 1922: 21 clubes
- 1923: 25 clubes
- 1924: 21 clubes
- 1925: 14 clubes
- 1926: 17 clubes
- 1927: 21 clubes
- 1928: 20 clubes
- 1929: 22 clubes
- 1940: 18 clubes
- 1942: 15 clubes
- 1945: 88 clubes
- 1946: 9 clubes
- 1947: 10 clubes
- 1930 a 1944: 8 clubes
- 1948: 16 clubes
- 1949: 12 clubes
- 1950 a 1959: 10 clubes
- 1960 a 1970: 12 clubes
- 1971: 14 clubes
- 1972 a 1993: 12 clubes
- 1994 a 1995: 14 clubes
- 1996: 12 clubes
- 1997 a 1998: 10 clubes
- 1999 a 2002: 12 clubes
- 2003 a 2005: 14 clubes
- 2006: 13 clubes
- 2007 a 2010: 14 clubes
- 2011 a 2026: 12 clubes

**Pontos por vitória:**

- 1908 a 1990: 2
- 1991 a 2026: 3

**Nome oficial:**

- 1908 a 1942: Mestaruuskilpailu (campeonato em copa)
- 1945 a 1947: Mestaruussarja e fase final SPL x TUL
- 1930 a 1989: Mestaruussarja
- 1990 a 1991: Futisliiga
- 1992 a 2026: Veikkausliiga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1908: Rodada preliminar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1909: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1910: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1911: Rodada preliminar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1912: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1913: Rodada preliminar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1915: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1916: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1917: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1918: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1919: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1920: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1921: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1922: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1923: Rodada preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Rodada preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928: Rodada preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929: Rodada preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1940: Rodada preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1942: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1945: Liga interna da SPL (grupos, pontos_corridos); Final da SPL (mata_mata, jogo_unico); Qualificação (mata_mata, jogo_unico); Qualificação · 2ª rodada (mata_mata, jogo_unico); 1ª rodada (mata_mata, jogo_unico); 2ª rodada (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1946: Liga interna da SPL (liga, pontos_corridos); Final (mata_mata, jogo_unico); Desempate da final (mata_mata, jogo_unico)
- 1947: Liga interna da SPL (liga, pontos_corridos); Fase final (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico); Desempate da SPL (mata_mata, jogo_unico)
- 1930: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1938: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1944: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1948: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1953: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1955: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1958: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1975: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1979: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1980: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1981: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1982: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1983: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1984: Fase regular (liga, pontos_corridos); Desempate (mata_mata, jogo_unico); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Disputa do 3º lugar (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1985: Fase regular (liga, pontos_corridos); Desempate (mata_mata, jogo_unico); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Disputa do 3º lugar (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1988: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1989: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1990: Fase regular (liga, pontos_corridos); Desempate (mata_mata, jogo_unico); Play-off · Quartas de final (mata_mata, ida_volta); Play-off · Semifinal (mata_mata, ida_volta); Play-off · Disputa do 3º lugar (mata_mata, ida_volta); Play-off · Final (mata_mata, ida_volta)
- 1993: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1996: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1999: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2019: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2022: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2026: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- jogo único; empate, prorrogação e novo jogo: 103 temporadas
- pontos, saldo de gols, gols marcados: 86 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 29 temporadas
- jogo único; empate, jogo extra: 11 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 10 temporadas
- pontos, média de gols: 4 temporadas
- pontos, confronto direto, saldo de gols: 3 temporadas
- dois jogos, pelos pontos; empate, jogo extra: 1 temporadas
- pontos, média de gols (goal average): 1 temporadas
- pontos, número de vitórias, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1945: campeão interno da SPL: TPS (RSSSF, finchamp.html: "The SPL champions during those years were"); o campeão finlandês saiu da fase final entre os clubes da SPL e do TUL (a federação operária), que até 1944 não jogavam o campeonato
- 1946: campeão interno da SPL: Vasa IFK (RSSSF, finchamp.html: "The SPL champions during those years were"); o campeão finlandês saiu da fase final entre os clubes da SPL e do TUL (a federação operária), que até 1944 não jogavam o campeonato
- 1947: campeão interno da SPL: Vasa IFK (RSSSF, finchamp.html: "The SPL champions during those years were"); o campeão finlandês saiu da fase final entre os clubes da SPL e do TUL (a federação operária), que até 1944 não jogavam o campeonato
- 1939: abandonado pela guerra (14 rodadas previstas) e a tabela declarada final, com os clubes com 11 a 13 jogos (RSSSF, finhist.html: "The league was abandoned due to World War II ... The above table was declared final")
- 1941: a liga de 1940/41 (o título de 1941, na lista da RSSSF), abandonada pela guerra e com a tabela declarada final (RSSSF, finhist.html); o Sudet mandou os jogos em Helsinque
- 1944: a liga de 1943/44 (o título de 1944), em turno único, com o desempate VIFK 5-1 TPS; o MKV Turku e o TPV Tampere, do TUL, desistiram antes da última rodada e todos os jogos deles foram anulados (fora do pacote: a RSSSF só dá a campanha deles, e a matriz da Wikipédia não os tem)
- 1948: temporada de transição de outono: os 8 clubes da SPL e 8 do TUL em turno único, com o desempate VPS 3-0 TPS (RSSSF, finhist.html); a liga interna da SPL de 1947/48, terminada na primavera, fica fora (decisão do Guilherme, 23/12/2026)
- 1980: punições: OPS -17 pontos; Haka -15 pontos; HJK -15 pontos; TPS -15 pontos; KTP -12 pontos; Ilves -9 pontos; Sepsi-78 -9 pontos; KuPS -8 pontos
- 1981: punições: HJK -14 pontos; Koparit -15 pontos; Haka -13 pontos; TPS -14 pontos; Ilves -12 pontos; KTP -13 pontos; KuPS -11 pontos; OPS -12 pontos
- 1982: punições: Kuusysi -12 pontos; HJK -12 pontos; Haka -14 pontos; TPS -14 pontos; Koparit -14 pontos; KPV -12 pontos; Ilves -13 pontos; KuPS -10 pontos
- 1983: punições: Ilves -14 pontos; HJK -14 pontos; Haka -14 pontos; TPS -16 pontos; Kuusysi -14 pontos; KPV -11 pontos; Koparit -10 pontos; RoPS -12 pontos
- 2006: 13 clubes: o Allianssi não recebeu a licença e desistiu (RSSSF, finhist.html)
- 2016: punições: PK-35 Vantaa -6 pontos
- 2020: a fase final (o grupo do título e o de rebaixamento) foi cancelada em 28/10/2020 pela covid-19, e a tabela depois das 22 rodadas valeu como a final (Wikipédia: "it was decided to cancel the championship and relegation round ... the regular season standings after 22 rounds would be considered final"; RSSSF, fin2020.html: "cancelled on Oct 29 due to Covid-19 pandemic"); a liga não foi interrompida: todos os jogos da fase regular foram disputados

## 6. Campeões, rebaixados e punições

**Títulos:**

- HJK: 33
- HPS: 9
- Haka: 9
- TPS: 8
- KuPS: 8
- HIFK: 7
- Kuusysi: 5
- Kiffen: 4
- Åbo IFK: 3
- Vasa IFK: 3
- Reipas Lahti: 3
- Tampere United: 3
- VPS: 2
- KTP: 2
- OPS: 2
- Jazz: 2
- Inter Turku: 2
- Unitas: 1
- PUS: 1
- Sudet: 1
- Toverit Helsinki: 1
- Ilves-Kissat: 1
- Pyrkivä Turku: 1
- KPV: 1
- Ilves: 1
- TPV: 1
- MyPa: 1
- SJK: 1
- IFK Mariehamn: 1

**Rebaixamentos:** 175 no total; quem mais caiu: VPS (10), KTP (8), TPS (7), OTP (6), RoPS (6).

**Punições em pontos:**

- 1980: OPS -17
- 1980: Haka -15
- 1980: HJK -15
- 1980: TPS -15
- 1980: KTP -12
- 1980: Ilves -9
- 1980: Sepsi-78 -9
- 1980: KuPS -8
- 1981: HJK -14
- 1981: Koparit -15
- 1981: Haka -13
- 1981: TPS -14
- 1981: Ilves -12
- 1981: KTP -13
- 1981: KuPS -11
- 1981: OPS -12
- 1982: Kuusysi -12
- 1982: HJK -12
- 1982: Haka -14
- 1982: TPS -14
- 1982: Koparit -14
- 1982: KPV -12
- 1982: Ilves -13
- 1982: KuPS -10
- 1983: Ilves -14
- 1983: HJK -14
- 1983: Haka -14
- 1983: TPS -16
- 1983: Kuusysi -14
- 1983: KPV -11
- 1983: Koparit -10
- 1983: RoPS -12
- 2016: PK-35 Vantaa -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/fin-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1991 · Oulun Työväen Palloilijat:** ficou na 1ª divisão pela barragem e se fundiu com o OLS no FC Oulu antes de 1992 (RSSSF, finhist.html: "OTP Oulu stayed in Premier Division" e "# merger of OTP Oulu and OLS Oulu")
- **1998 · PK-35:** o PK-35 virou o Jokerit antes de 1999 (RSSSF, fin99.html: "PK-35 Helsinki changed name to Jokerit Helsinki before this season"; finhist.html: "a new club founded on the divisional place of PK-35 Helsinki"); a Wikipédia tem artigos separados para os dois
- **2001 · Atlantis:** o Atlantis virou o AC Allianssi antes de 2002 (RSSSF, fin02.html: "Atlantis were renamed Allianssi"; finhist.html: "a new club founded on the divisional place of Atlantis Helsinki"); a Wikipédia tem artigos separados para os dois
- **2003 · Jokerit:** desistiu da 1ª divisão antes de 2004, e a vaga ficou com o KooTeePee (RSSSF, finhist.html: "Jokerit Helsinki withdrew; their divisional place was inherited by KooTeePee Kotka")
- **2005 · Allianssi:** não recebeu a licença para 2006 e desistiu (RSSSF, finhist.html: "Allianssi Vantaa did not get a licence to the Premier Division and withdrew")
- **2010 · Tampere United:** banido de todas as competições nacionais em 2011 por causa da ligação com uma empresa de apostas ilegais (RSSSF, finhist.html: "TamU Tampere were banned from all domestic competitions")
- **2010 · AC Oulu:** não recebeu a licença para 2011 e jogou a 2ª divisão (RSSSF, finhist.html: "AC Oulu did not get a licence to the Premier Division and played in Division One instead")
- **2014 · Myllykosken Pallo −47:** 8º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a licença para 2015 por problemas financeiros (RSSSF: "MyPa-47 and Honka were refused licenses for 2015 for financial reasons")
- **2014 · Honka:** 11º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a licença para 2015 por problemas financeiros (RSSSF: "MyPa-47 and Honka were refused licenses for 2015 for financial reasons")
- **2023 · Honka:** 5º, no grupo do título: ficou sem a licença da 1ª divisão para 2024 e foi para a 4ª divisão (RSSSF, fin2023.html: "Honka were denied a first level license for the 2024 season ... they therefore were relegated to the fourth level"; Wikipédia, 2024 Veikkausliiga: "Honka were demoted due to bankruptcy"); a vaga ficou com o Gnistan

## 8. O que não deu para coletar

- **Datas de 1930 a 1990 e de 1993 a 1997:** a matriz não tem as datas e a RSSSF só tem as tabelas (fora os desempates e o mata-mata de 1984, 1985 e 1990, sem data); 1911, 1915 e a copa de 1945 também sem data.
- **Mando no mata-mata da era de copa:** o artigo em finlandês nem sempre diz quem jogou em casa (a ordem é a dele).
- **Autores dos gols:** só as rodadas da RSSSF de 1999 a 2001 e de 2004 a 2006 (2002 e 2003 sem os autores) e as fichas das finais na Wikipédia em finlandês; sem cartões (a ESPN não tem os jogos).
- **Artilheiros:** fora da liga não há artilheiro (a era de copa, 1940, 1942 e a fase final SPL x TUL de 1945 a 1947: a RSSSF só dá o artilheiro da liga interna da SPL, a 1ª fase, que não é o da temporada inteira). Sem artilheiro, porque as fontes divergem e nenhuma versão tem duas fontes: 1968 (ver as ocorrências).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1930 a 1990 e de 1993 a 1997: a matriz da Wikipédia não tem as datas, e a RSSSF só tem as tabelas, os desempates e o mata-mata de 1984, 1985 e 1990, também sem data. Também não têm data 1911, parte de 1915 e a copa de 1945. Em 1998, a RSSSF dá as rodadas como intervalo de dias ('[May 2-4]'), e 110 jogos ficam sem data, com 'data entre ... (a página dá só o intervalo)' (D-228). Autores dos gols só nas rodadas da RSSSF de 1999 a 2001 e de 2004 a 2006 (2002 e 2003 vêm sem eles) e nas fichas das finais da Wikipédia em finlandês. Sem cartões: a ESPN tem a liga, mas sem jogos. Artilheiros desde 1930, pelo voto das fontes (RSSSF, Wikipédia en e fi, ogol e transfermarkt). Não há artilheiro fora da liga (a era de copa, 1940, 1942 e a fase final de 1945 a 1947). 1968 também fica sem: a RSSSF dá 22 gols a Tommy Lindholm e a Wikipédia 23, sem 3ª fonte.
- Nove temporadas de matriz (1951, 1953, 1958, 1963, 1971, 1973, 1987, 1989 e 1994) e a liga interna da SPL de 1946/47: a matriz não fecha com as tabelas da Wikipédia e da RSSSF, que concordam entre si. A matriz da Wikipédia em finlandês é igual à inglesa, então não serve de 3ª fonte. Ficam os números publicados, com a observação na linha.
- Era de copa (1908 a 1929, 1940, 1942 e a copa de 1945): em 5 das 72 semifinais e finais, a RSSSF dá outro placar ou não traz o jogo anulado ou o empate antes do jogo extra (1909, 1911, 1913, 1918 e 1929). Fica a Wikipédia em finlandês, que cita os jornais da época. O mando no mata-mata nem sempre é informado (fica a ordem do artigo). Em 1945, 'Visa' e 'T. Yritys' vêm sem link e ficam com o nome do artigo.
- Fora do escopo (decisão do Guilherme, 23/12/2026): 1914 e 1943 (não houve), os grupos de acesso e rebaixamento com a 2ª divisão (1979 a 1983, 1993 e 2002), as barragens, o play-off da vaga europeia (desde 2019), as ligas do TUL, a liga interna da SPL de 1947/48 e 2027 ('2026/27' no ogol). Em 1943/44, os jogos anulados do MKV e do TPV também ficam fora.
- Sem hora em 2004 (e em parte de 2005): o ogol só tem a hora que ele põe quando não a tem. Nos outros anos do ogol, a hora local, convertida do horário de Brasília. Desde 2012 ela é conferida com o football-data. Pela ordem da PE-57 (duas que concordam valem contra uma; sem isso, ESPN, depois football-data, depois ogol), fica a do football-data nos 19 jogos em que os dois diferem, e 1 jogo de 2013 ganha a hora dele.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: a Wikipédia em finlandês na era de copa (1908 a 1929, 1940 e 1942: montar_copa, com as tabelas das rodadas, as chaves e as fichas) e de 1945 a 1947 (montar_fase_final: a liga interna da SPL e a fase final com o TUL). Na liga, o ogol em 1991, 1992, 2000, 2001 e desde 2003, conferido com a matriz da Wikipédia (trava do isr-1), com as rodadas da RSSSF e com o football-data. Nos outros anos, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF em 1998, 1999 e 2002 (casar_rsssf). 2 pontos por vitória até 1990, 3 desde 1991.
- Fases: o grupo do título, com os pontos levados, de 1979 a 1983, em 1988, 1989, 1993, 1996, 1999, 2002 e desde 2019 (menos 2020, em que a fase final foi cancelada pela covid e a tabela das 22 rodadas valeu). O mata-mata do título de 1984, 1985 e 1990 vem da finhist.html, sem datas. 11 desempates entre clubes da 1ª divisão (finhist.html) ficam na fase 'Desempate'. Em 2019, as tabelas da fase regular e dos grupos vêm da RSSSF, porque a Wikipédia só tem a tabela final. Correções do ogol: AC Oulu 0-3 Inter Turku em 2022 (W.O.; RSSSF: 'awarded 0-3; originally 1-0'); o fase '' do ogol em 2023 e 2024 é o play-off europeu (fora).
- Identidade 1 (23/12/2026), 159 clubes. Nome de exibição (PE-T3, decisão do Guilherme, 24/12/2026, como na isl-1): os 32 clubes de nome por extenso aparecem com o nome curto do artigo ou das tabelas (HJK, TPS, KuPS, MyPa, VPS, KTP, RoPS, SJK...); a chave do cadastro não muda (EXIBICAO em clubes_fin.py). Juntos o clube poliesportivo e o futebol de HIFK, Ilves e TPS (o mesmo time aparece ligado aos dois artigos na mesma temporada). Separados: IKissat e Ilves (o redirecionamento 'IKissat Tampere' -> 'Ilves' engana); Kuusysi e FC Lahti antes de 1996. O código 1906 do ogol é o KooTeePee até 2008 e o KTP desde 2015. Não caíram (D-18): OTP 1991 (fusão no FC Oulu), PK-35 1998 (virou o Jokerit), Atlantis 2001 (virou o Allianssi), Jokerit 2003 (desistiu), Allianssi 2005 (sem licença), Tampere United 2010 (banido) e AC Oulu 2010 (sem licença).
- Artilheiros (ajustes de 25/12/2026): a lista da RSSSF (fintops.html, a principal; as da 1ª fase e da liga interna da SPL ficam fora) vota com a ficha de cada artigo, as 'Top scorers' dos artigos Mestaruussarja e Veikkausliiga (en), a 'Maalikuninkaat' do Veikkausliiga (fi), as estatísticas do ogol (desde 2008) e a lista do transfermarkt (só nas temporadas de fase única). PE-T2: vale o fato (jogador e gols) que dois sites dão, e o artigo e a lista da mesma Wikipédia contam como um site. O nome é o da Wikipédia em inglês e o clube o que mais fontes dão (coleta/fin-1/artilheiros_fontes.py). O que ficou de fora de cada temporada está nas ocorrências; por exemplo, o Kimmo Tarkkio de 1990 e o Leo Turunen de 1944, cujo clube é o Sudet pela RSSSF e o HJK nas outras fontes.
- Ajustes de 26/12/2026 (parecer da revisão do lote 1, item 1; D-18): o MyPa (8º) e o Honka (11º) de 2014 ficaram sem licença para 2015 por problemas financeiros, e o Honka de 2023 (5º, grupo do título) ficou sem a licença da 1ª divisão para 2024 (RSSSF, fin2014.html e fin2023.html). Os três deixam de ser rebaixados ('não caiu', NAO_REBAIXADOS). Conferi com a linha tracejada e os grupos de rebaixamento da RSSSF os outros rebaixados que ficam fora do fim da tabela (1955, 1958, 1971, 1975, 1980, 1982, 1989, 2002, 2005, 2015, 2017, 2018, 2020): todos estão na zona ou perderam a barragem.

## 10. Arquivos

- Código: `coleta/fin-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_fin.py`.
- Fontes baixadas: `data/coleta/fin-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-fin-1/`.
- Pacote: `data/coleta/fin-1/pacote/`; relatório: `docs/coleta/fin-1.md`.
- Refazer do zero: `python coleta/fin-1/baixar.py ...` (ver o docstring), `python coleta/fin-1/importar.py`, `python coleta/comum-europa/testar_carga.py fin-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

